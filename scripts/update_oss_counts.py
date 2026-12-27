#!/usr/bin/env python3
"""Sync live open-source PR, issue, star, and fork counts into README.md and local SVG badges."""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

USERNAME = os.environ.get("GH_PROFILE_USER", "Haseebx162006")
README_PATH = Path(os.environ.get("README_PATH", "README.md"))
BADGES_DIR = Path(os.environ.get("BADGES_DIR", README_PATH.parent / "badges"))
API_BASE = "https://api.github.com"

FEATURED_REPOS = [
    ("OWASP/cve-lite-cli", "owasp-cve-lite-cli"),
    ("AOSSIE-Org/OpenVerifiableLLM", "aossie-openverifiablellm"),
    ("AOSSIE-Org/Gitcord-GithubDiscordBot", "aossie-gitcord"),
    ("gbowne1/codestream", "codestream"),
    ("gdgcuiadmin/gdgoc-cui-website", "gdgoc-web-platform"),
]


def gh_get_json(url: str, token: str | None) -> dict:
    """Perform a GET request against the GitHub REST API."""
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-oss-counter",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")[:300]
        raise RuntimeError(f"GitHub API {exc.code} for {url!r}: {body}") from exc


def gh_search_all(query: str, token: str | None) -> list[dict]:
    """Fetch all items matching a GitHub issue/PR search query."""
    items: list[dict] = []
    page = 1
    while True:
        params = urllib.parse.urlencode({"q": query, "per_page": 100, "page": page})
        data = gh_get_json(f"{API_BASE}/search/issues?{params}", token)

        if data.get("incomplete_results"):
            raise RuntimeError(f"Incomplete search results returned for {query!r}")

        batch = data.get("items", [])
        items.extend(batch)
        total = int(data.get("total_count", len(items)))
        if len(items) >= total or not batch or page >= 10:
            break
        page += 1

    return items


def repo_from_item(item: dict) -> str:
    """Extract 'owner/repo' from a search result item's repository_url."""
    repo_url = item.get("repository_url", "")
    marker = "/repos/"
    if marker in repo_url:
        return repo_url.split(marker, 1)[1].strip("/")
    return ""


def approx_text_width(text: str) -> int:
    """Estimate pixel width for Verdana 11px badge text."""
    width = 0.0
    for ch in text:
        if ch in "ilIj.,:;|! ":
            width += 3.6
        elif ch in "ftjr()-/":
            width += 4.6
        elif ch in "mwMW":
            width += 9.2
        elif ch.isupper():
            width += 7.6
        elif ch.isdigit():
            width += 6.6
        else:
            width += 6.2
    return int(round(width))


def render_badge_svg(
    label: str,
    value: str,
    value_color: str,
    label_color: str = "#555555",
    radius: int = 3,
    height: int = 20,
) -> str:
    """Generate a crisp, valid, self-hosted shields-style SVG badge."""
    pad_x = 12
    label_w = approx_text_width(label) + pad_x
    value_w = approx_text_width(value) + pad_x
    total_w = label_w + value_w
    label_x = label_w / 2
    value_x = label_w + value_w / 2
    esc_label = xml_escape(label)
    esc_value = xml_escape(value)
    aria = xml_escape(f"{label}: {value}")
    clip_id = "r"

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{total_w}" height="{height}" '
        f'role="img" aria-label="{aria}">\n'
        f"  <title>{aria}</title>\n"
        f'  <clipPath id="{clip_id}">\n'
        f'    <rect width="{total_w}" height="{height}" rx="{radius}" fill="#fff"/>\n'
        f"  </clipPath>\n"
        f'  <g clip-path="url(#{clip_id})">\n'
        f'    <rect width="{label_w}" height="{height}" fill="{label_color}"/>\n'
        f'    <rect x="{label_w}" width="{value_w}" height="{height}" fill="{value_color}"/>\n'
        f"  </g>\n"
        f'  <g fill="#fff" text-anchor="middle" '
        f'font-family="Verdana,Geneva,DejaVu Sans,sans-serif" font-size="11">\n'
        f'    <text x="{label_x:.1f}" y="14">{esc_label}</text>\n'
        f'    <text x="{value_x:.1f}" y="14" font-weight="600">{esc_value}</text>\n'
        f"  </g>\n"
        f"</svg>\n"
    )


def write_badge_if_changed(filename: str, svg: str) -> bool:
    """Write an SVG file inside BADGES_DIR only when contents changed."""
    BADGES_DIR.mkdir(parents=True, exist_ok=True)
    path = BADGES_DIR / filename
    if path.exists() and path.read_text(encoding="utf-8") == svg:
        return False
    path.write_text(svg, encoding="utf-8")
    return True


def replace_block(text: str, marker: str, replacement: str) -> str:
    start = f"<!-- {marker}_START -->"
    end = f"<!-- {marker}_END -->"
    pattern = re.compile(rf"{re.escape(start)}.*?{re.escape(end)}", re.DOTALL)
    if not pattern.search(text):
        raise RuntimeError(f"Missing markers {start} ... {end} in {README_PATH}")
    return pattern.sub(f"{start}{replacement}{end}", text, count=1)


def replace_inline_repo_badge(
    text: str, kind: str, repo: str, slug: str, count: int
) -> tuple[str, bool]:
    """Generate and link a self-hosted stars/forks SVG badge."""
    svg_name = f"{kind}-{slug}.svg"
    changed = write_badge_if_changed(
        svg_name,
        render_badge_svg(kind, str(count), "#0969da", "#4b5563", radius=3, height=20),
    )

    tag = kind.upper()
    start = f"<!-- {tag}:{repo} -->"
    end = f"<!-- /{tag}:{repo} -->"
    pattern = re.compile(rf"{re.escape(start)}.*?{re.escape(end)}", re.DOTALL)
    if not pattern.search(text):
        raise RuntimeError(f"Missing markers {start} ... {end} in {README_PATH}")
    tab = "stargazers" if kind == "stars" else "forks"
    alt = "Stars" if kind == "stars" else "Forks"
    badge = (
        f'<a href="https://github.com/{repo}/{tab}">'
        f'<img src="./badges/{svg_name}" height="20" alt="{alt}: {count}">'
        f"</a>"
    )
    return pattern.sub(f"{start}{badge}{end}", text, count=1), changed


def replace_inline_merged(text: str, repo: str, count: int) -> str:
    start = f"<!-- MERGED:{repo} -->"
    end = f"<!-- /MERGED:{repo} -->"
    pattern = re.compile(rf"{re.escape(start)}.*?{re.escape(end)}", re.DOTALL)
    if not pattern.search(text):
        raise RuntimeError(f"Missing markers {start} ... {end} in {README_PATH}")
    encoded_repo = urllib.parse.quote(repo, safe="")
    search_url = (
        f"https://github.com/search?type=pullrequests&q="
        f"is%3Apr%20is%3Amerged%20author%3A{USERNAME}%20repo%3A{encoded_repo}"
    )
    return pattern.sub(f"{start}[{count}]({search_url}){end}", text, count=1)


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not README_PATH.exists():
        print(f"ERROR: {README_PATH} not found", file=sys.stderr)
        return 1

    merged_prs = gh_search_all(f"author:{USERNAME} is:pr is:merged -user:{USERNAME}", token)
    open_owasp_prs = gh_search_all(f"author:{USERNAME} is:pr is:open repo:OWASP/cve-lite-cli", token)
    issues = gh_search_all(f"author:{USERNAME} is:issue -user:{USERNAME}", token)
    aossie_all_prs = gh_search_all(f"author:{USERNAME} is:pr org:AOSSIE-Org", token)

    merged_by_repo = Counter(repo_from_item(p) for p in merged_prs)
    featured_total = sum(merged_by_repo[r] for r, _ in FEATURED_REPOS)
    total_external_merged = len(merged_prs)
    other_merged = max(0, total_external_merged - featured_total)
    owasp_open_count = len(open_owasp_prs)
    issues_count = len(issues)

    aossie_merged = sum(
        count for repo, count in merged_by_repo.items() if repo.lower().startswith("aossie-org/")
    )
    aossie_total = len(aossie_all_prs)
    aossie_rate = round((aossie_merged / aossie_total) * 100) if aossie_total else 0

    print(
        f"Counts -> featured={featured_total}, other={other_merged}, "
        f"total_merged={total_external_merged}, owasp_open={owasp_open_count}, "
        f"issues={issues_count}, aossie={aossie_merged}/{aossie_total} ({aossie_rate}%)"
    )

    original = README_PATH.read_text(encoding="utf-8")
    updated = original
    any_badge_changed = False

    open_word = "PR" if owasp_open_count == 1 else "PRs"
    merged_word = "PR" if featured_total == 1 else "PRs"
    summary_text = (
        f"\n\n**{featured_total} merged {merged_word}** across open-source security tooling, AI verification, "
        f"distributed automation, and full-stack web platforms — plus **{owasp_open_count} open {open_word}** "
        f"at OWASP and **{issues_count} issues & security audits** reported.\n\n"
    )
    updated = replace_block(updated, "OSS_SUMMARY", summary_text)

    merged_badge_msg = (
        f"{featured_total}" if other_merged == 0 else f"{featured_total} (+{other_merged} other)"
    )
    summary_badges = [
        ("merged-prs.svg", "Merged PRs", merged_badge_msg, "#8957e5"),
        ("owasp-open-prs.svg", "OWASP Open PRs", str(owasp_open_count), "#2ea44f"),
        ("issues-reported.svg", "Issues & Audits Reported", str(issues_count), "#d97706"),
        (
            "aossie-merge-rate.svg",
            "AOSSIE-Org Merge Rate",
            f"{aossie_merged}/{aossie_total} ({aossie_rate}%)",
            "#10b981",
        ),
    ]
    badge_lines = []
    for fname, lbl, val, color in summary_badges:
        if write_badge_if_changed(
            fname, render_badge_svg(lbl, val, color, "#4b5563", radius=2, height=20)
        ):
            any_badge_changed = True
        badge_lines.append(f'<img src="./badges/{fname}" height="20" alt="{xml_escape(lbl)}: {xml_escape(val)}">')
    updated = replace_block(updated, "OSS_BADGES", "\n" + "\n".join(badge_lines) + "\n")

    for repo, slug in FEATURED_REPOS:
        repo_meta = gh_get_json(f"{API_BASE}/repos/{repo}", token)
        stars = int(repo_meta["stargazers_count"])
        forks = int(repo_meta["forks_count"])
        updated, sc = replace_inline_repo_badge(updated, "stars", repo, slug, stars)
        updated, fc = replace_inline_repo_badge(updated, "forks", repo, slug, forks)
        any_badge_changed = any_badge_changed or sc or fc
        updated = replace_inline_merged(updated, repo, merged_by_repo[repo])
        print(f"  {repo}: stars={stars}, forks={forks}, merged={merged_by_repo[repo]}")

    if updated != original:
        README_PATH.write_text(updated, encoding="utf-8")
        print("Updated README.md.")
    if any_badge_changed:
        print("Updated SVG badges in badges/.")
    if updated == original and not any_badge_changed:
        print("No changes needed; README.md and badges/ are already up to date.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

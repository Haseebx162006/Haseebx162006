#!/usr/bin/env python3
"""Sync live open-source PR and issue counts into README.md."""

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

USERNAME = os.environ.get("GH_PROFILE_USER", "Haseebx162006")
README_PATH = Path(os.environ.get("README_PATH", "README.md"))
API_BASE = "https://api.github.com"

FEATURED_REPOS = [
    "OWASP/cve-lite-cli",
    "AOSSIE-Org/OpenVerifiableLLM",
    "AOSSIE-Org/Gitcord-GithubDiscordBot",
    "gbowne1/codestream",
    "gdgcuiadmin/gdgoc-cui-website",
]


def gh_get_json(url: str, token: str | None) -> dict:
    """Perform an authenticated GET request against the GitHub REST API."""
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


def shield_badge(label: str, message: str, color: str, logo: str) -> str:
    """Build a shields.io flat-square badge with safe escaping."""
    safe_label = urllib.parse.quote(label.replace("-", "--").replace(" ", "_"), safe="_")
    safe_msg = urllib.parse.quote(message.replace("-", "--").replace(" ", "_"), safe="_()")
    return (
        f"![{label}](https://img.shields.io/badge/{safe_label}-{safe_msg}-{color}"
        f"?style=flat-square&logo={logo}&logoColor=white)"
    )


def replace_block(text: str, marker: str, replacement: str) -> str:
    start = f"<!-- {marker}_START -->"
    end = f"<!-- {marker}_END -->"
    pattern = re.compile(rf"{re.escape(start)}.*?{re.escape(end)}", re.DOTALL)
    if not pattern.search(text):
        raise RuntimeError(f"Missing markers {start} ... {end} in {README_PATH}")
    return pattern.sub(f"{start}{replacement}{end}", text, count=1)


def replace_inline_repo_badge(text: str, kind: str, repo: str, count: int) -> str:
    """Update a static shields.io stars/forks badge wrapped in HTML comment markers."""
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
        f'<img src="https://img.shields.io/badge/{kind}-{count}-0969da?style=flat" height="22" alt="{alt}">'
        f'</a>'
    )
    return pattern.sub(f"{start}{badge}{end}", text, count=1)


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
    featured_total = sum(merged_by_repo[r] for r in FEATURED_REPOS)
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
    for repo in FEATURED_REPOS:
        print(f"  {repo}: {merged_by_repo[repo]}")

    original = README_PATH.read_text(encoding="utf-8")
    updated = original

    open_word = "PR" if owasp_open_count == 1 else "PRs"
    merged_word = "PR" if featured_total == 1 else "PRs"
    summary_text = (
        f"\n\n**{featured_total} merged {merged_word}** across open-source security tooling, AI verification, "
        f"distributed automation, and full-stack web platforms — plus **{owasp_open_count} open {open_word}** "
        f"at OWASP and **{issues_count} issues & security audits** reported.\n\n"
    )
    updated = replace_block(updated, "OSS_SUMMARY", summary_text)

    merged_badge_msg = f"{featured_total}" if other_merged == 0 else f"{featured_total} (+{other_merged} other)"
    badges_text = "\n" + "\n".join(
        [
            shield_badge("Merged PRs", merged_badge_msg, "8957e5", "git"),
            shield_badge("OWASP Open PRs", str(owasp_open_count), "2ea44f", "github"),
            shield_badge("Issues & Audits Reported", str(issues_count), "f0883e", "github"),
            shield_badge(
                "AOSSIE-Org Merge Rate",
                f"{aossie_merged}/{aossie_total} ({aossie_rate}%)",
                "10b981",
                "githubactions",
            ),
        ]
    ) + "\n"
    updated = replace_block(updated, "OSS_BADGES", badges_text)

    for repo in FEATURED_REPOS:
        repo_meta = gh_get_json(f"{API_BASE}/repos/{repo}", token)
        stars = int(repo_meta["stargazers_count"])
        forks = int(repo_meta["forks_count"])
        updated = replace_inline_repo_badge(updated, "stars", repo, stars)
        updated = replace_inline_repo_badge(updated, "forks", repo, forks)
        updated = replace_inline_merged(updated, repo, merged_by_repo[repo])
        print(f"  {repo}: stars={stars}, forks={forks}, merged={merged_by_repo[repo]}")

    if updated == original:
        print("No changes needed; README.md is already up to date.")
        return 0

    README_PATH.write_text(updated, encoding="utf-8")
    print("Updated README.md with latest open-source counts.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

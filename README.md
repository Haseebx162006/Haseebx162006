# Haseeb Ahmad

**Open Source Contributor · AI/ML & Backend Engineer**

Building reliable AI systems, backend services, and full-stack software — with an active focus on open-source tooling, RAG pipelines, and distributed reliability.

---

## 🌐 Work in Open Source

<!-- OSS_SUMMARY_START -->

**15 merged PRs** across open-source security tooling, AI verification, distributed automation, and full-stack web platforms — plus **2 open PRs** at OWASP and **19 issues & security audits** reported.

<!-- OSS_SUMMARY_END -->

Full Proof of Work & technical write-ups: **[`Haseebx162006/Open_Source`](https://github.com/Haseebx162006/Open_Source)**.

<div align="center">

<!-- OSS_BADGES_START -->
![Merged PRs](https://img.shields.io/badge/Merged_PRs-15_(%2B1_other)-8957e5?style=flat-square&logo=git&logoColor=white)
![OWASP Open PRs](https://img.shields.io/badge/OWASP_Open_PRs-2-2ea44f?style=flat-square&logo=github&logoColor=white)
![Issues & Audits Reported](https://img.shields.io/badge/Issues_%26_Audits_Reported-19-f0883e?style=flat-square&logo=github&logoColor=white)
![AOSSIE-Org Merge Rate](https://img.shields.io/badge/AOSSIE--Org_Merge_Rate-5%2F5_(100%25)-10b981?style=flat-square&logo=githubactions&logoColor=white)
<!-- OSS_BADGES_END -->

</div>

<br/>

| Project | Stars | Forks | Merged | What I did |
| :-- | :-: | :-: | :-: | :-- |
| <a href="https://github.com/OWASP/cve-lite-cli"><b>OWASP&nbsp;CVE&nbsp;Lite&nbsp;CLI</b></a> | <a href="https://github.com/OWASP/cve-lite-cli/stargazers"><img src="https://img.shields.io/github/stars/OWASP/cve-lite-cli?style=flat&label=stars" height="22" alt="Stars"></a> | <a href="https://github.com/OWASP/cve-lite-cli/forks"><img src="https://img.shields.io/github/forks/OWASP/cve-lite-cli?style=flat&label=forks" height="22" alt="Forks"></a> | <!-- MERGED:OWASP/cve-lite-cli -->[2](https://github.com/search?type=pullrequests&q=is%3Apr%20is%3Amerged%20author%3AHaseebx162006%20repo%3AOWASP%2Fcve-lite-cli)<!-- /MERGED:OWASP/cve-lite-cli --> | Fixed debug bundle redaction to treat `--output` and `--report` as structured values instead of global substring secrets ([PR&nbsp;#2361](https://github.com/OWASP/cve-lite-cli/pull/2361)), and fixed the Yarn resolution parser for parent/child and `**/pkg` override keys to stop false-positive OA001 deletions ([PR&nbsp;#2264](https://github.com/OWASP/cve-lite-cli/pull/2264)). **Open:** PyPI advisory syncing with `--ecosystem` ([PR&nbsp;#2429](https://github.com/OWASP/cve-lite-cli/pull/2429)), single-folder `--fix --ratchet` checks ([PR&nbsp;#2405](https://github.com/OWASP/cve-lite-cli/pull/2405)), and bug report [#2462](https://github.com/OWASP/cve-lite-cli/issues/2462). |
| <a href="https://github.com/AOSSIE-Org/OpenVerifiableLLM"><b>AOSSIE&nbsp;OpenVerifiableLLM</b></a> | <a href="https://github.com/AOSSIE-Org/OpenVerifiableLLM/stargazers"><img src="https://img.shields.io/github/stars/AOSSIE-Org/OpenVerifiableLLM?style=flat&label=stars" height="22" alt="Stars"></a> | <a href="https://github.com/AOSSIE-Org/OpenVerifiableLLM/forks"><img src="https://img.shields.io/github/forks/AOSSIE-Org/OpenVerifiableLLM?style=flat&label=forks" height="22" alt="Forks"></a> | <!-- MERGED:AOSSIE-Org/OpenVerifiableLLM -->[1](https://github.com/search?type=pullrequests&q=is%3Apr%20is%3Amerged%20author%3AHaseebx162006%20repo%3AAOSSIE-Org%2FOpenVerifiableLLM)<!-- /MERGED:AOSSIE-Org/OpenVerifiableLLM --> | Enforced expected Sigstore OIDC signer identity and fail-closed verification against untrusted manifests to prevent model spoofing ([PR&nbsp;#204](https://github.com/AOSSIE-Org/OpenVerifiableLLM/pull/204)). Reported overconstrained `torch`/`numpy` dependency pins ([#216](https://github.com/AOSSIE-Org/OpenVerifiableLLM/issues/216)) and zero-segment false-PASS verification bugs ([#319](https://github.com/AOSSIE-Org/OpenVerifiableLLM/issues/319)). *([Proof&nbsp;of&nbsp;Work](https://github.com/Haseebx162006/Open_Source))* |
| <a href="https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot"><b>AOSSIE&nbsp;Gitcord</b></a> | <a href="https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/stargazers"><img src="https://img.shields.io/github/stars/AOSSIE-Org/Gitcord-GithubDiscordBot?style=flat&label=stars" height="22" alt="Stars"></a> | <a href="https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/forks"><img src="https://img.shields.io/github/forks/AOSSIE-Org/Gitcord-GithubDiscordBot?style=flat&label=forks" height="22" alt="Forks"></a> | <!-- MERGED:AOSSIE-Org/Gitcord-GithubDiscordBot -->[4](https://github.com/search?type=pullrequests&q=is%3Apr%20is%3Amerged%20author%3AHaseebx162006%20repo%3AAOSSIE-Org%2FGitcord-GithubDiscordBot)<!-- /MERGED:AOSSIE-Org/Gitcord-GithubDiscordBot --> | Reordered ingestion cursor commits to run only after notifications succeed for at-least-once delivery ([PR&nbsp;#125](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/pull/125)), guarded bulk role sync against HTTP 429 false grants & DM spam ([PR&nbsp;#103](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/pull/103)), added deferred slash-command error boundaries ([PR&nbsp;#86](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/pull/86)), and separated `pr_merged` from `prs_opened` metrics ([PR&nbsp;#106](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/pull/106)). Audited Identity-Linking DoS ([#159](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/issues/159)), phishing regex bypass ([#87](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/issues/87)), ReDoS ([#197](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/issues/197)), and rate-limit bypass ([#226](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/issues/226)). *([Proof&nbsp;of&nbsp;Work](https://github.com/Haseebx162006/Open_Source))* |
| <a href="https://github.com/gbowne1/codestream"><b>CodeStream</b></a> | <a href="https://github.com/gbowne1/codestream/stargazers"><img src="https://img.shields.io/github/stars/gbowne1/codestream?style=flat&label=stars" height="22" alt="Stars"></a> | <a href="https://github.com/gbowne1/codestream/forks"><img src="https://img.shields.io/github/forks/gbowne1/codestream?style=flat&label=forks" height="22" alt="Forks"></a> | <!-- MERGED:gbowne1/codestream -->[3](https://github.com/search?type=pullrequests&q=is%3Apr%20is%3Amerged%20author%3AHaseebx162006%20repo%3Agbowne1%2Fcodestream)<!-- /MERGED:gbowne1/codestream --> | Implemented the live streaming feature ([PR&nbsp;#61](https://github.com/gbowne1/codestream/pull/61)), added HTTP request logging with Morgan ([PR&nbsp;#56](https://github.com/gbowne1/codestream/pull/56)), and fixed issue #51 ([PR&nbsp;#58](https://github.com/gbowne1/codestream/pull/58)). |
| <a href="https://github.com/gdgcuiadmin/gdgoc-cui-website"><b>GDGoC&nbsp;Web&nbsp;Platform</b></a> | <a href="https://github.com/gdgcuiadmin/gdgoc-cui-website/stargazers"><img src="https://img.shields.io/github/stars/gdgcuiadmin/gdgoc-cui-website?style=flat&label=stars" height="22" alt="Stars"></a> | <a href="https://github.com/gdgcuiadmin/gdgoc-cui-website/forks"><img src="https://img.shields.io/github/forks/gdgcuiadmin/gdgoc-cui-website?style=flat&label=forks" height="22" alt="Forks"></a> | <!-- MERGED:gdgcuiadmin/gdgoc-cui-website -->[5](https://github.com/search?type=pullrequests&q=is%3Apr%20is%3Amerged%20author%3AHaseebx162006%20repo%3Agdgcuiadmin%2Fgdgoc-cui-website)<!-- /MERGED:gdgcuiadmin/gdgoc-cui-website --> | Completed the site migration ([PR&nbsp;#2](https://github.com/gdgcuiadmin/gdgoc-cui-website/pull/2)), built the automated certification generation & download system ([PR&nbsp;#3](https://github.com/gdgcuiadmin/gdgoc-cui-website/pull/3)), triggered redeploys ([PR&nbsp;#4](https://github.com/gdgcuiadmin/gdgoc-cui-website/pull/4)), and refined certification styling ([PR&nbsp;#14](https://github.com/gdgcuiadmin/gdgoc-cui-website/pull/14), [PR&nbsp;#15](https://github.com/gdgcuiadmin/gdgoc-cui-website/pull/15)). |

<details>
<summary><b>📄 Dedicated Open-Source Proof of Work & PR Index</b></summary>
<br/>

See **[`Haseebx162006/Open_Source`](https://github.com/Haseebx162006/Open_Source)** for root-cause analyses, architectural write-ups, and impact summaries covering AOSSIE-Org contributions (5/5 merged PRs + security audits):

- **OWASP / cve-lite-cli:** [PR #2361](https://github.com/OWASP/cve-lite-cli/pull/2361) (`merged`, +365/−8) · [PR #2264](https://github.com/OWASP/cve-lite-cli/pull/2264) (`merged`, +1,152/−58) · [PR #2429](https://github.com/OWASP/cve-lite-cli/pull/2429) (`open`, +1,699/−148) · [PR #2405](https://github.com/OWASP/cve-lite-cli/pull/2405) (`open`, +502/−134) · [Issue #2462](https://github.com/OWASP/cve-lite-cli/issues/2462)
- **AOSSIE-Org / OpenVerifiableLLM:** [PR #204](https://github.com/AOSSIE-Org/OpenVerifiableLLM/pull/204) → [#200](https://github.com/AOSSIE-Org/OpenVerifiableLLM/issues/200) (`merged`) · [Issue #216](https://github.com/AOSSIE-Org/OpenVerifiableLLM/issues/216) · [Issue #319](https://github.com/AOSSIE-Org/OpenVerifiableLLM/issues/319)
- **AOSSIE-Org / Gitcord-GithubDiscordBot:** [PR #125](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/pull/125) → [#120](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/issues/120) · [PR #103](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/pull/103) → [#95](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/issues/95) · [PR #86](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/pull/86) → [#82](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/issues/82) · [PR #106](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/pull/106) → [#104](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/issues/104) · Audits [#159](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/issues/159), [#87](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/issues/87), [#197](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/issues/197), [#226](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/issues/226)
- **CodeStream:** [PR #61](https://github.com/gbowne1/codestream/pull/61) · [PR #58](https://github.com/gbowne1/codestream/pull/58) · [PR #56](https://github.com/gbowne1/codestream/pull/56)
- **GDGoC Web Platform:** [PR #15](https://github.com/gdgcuiadmin/gdgoc-cui-website/pull/15) · [PR #14](https://github.com/gdgcuiadmin/gdgoc-cui-website/pull/14) · [PR #4](https://github.com/gdgcuiadmin/gdgoc-cui-website/pull/4) · [PR #3](https://github.com/gdgcuiadmin/gdgoc-cui-website/pull/3) · [PR #2](https://github.com/gdgcuiadmin/gdgoc-cui-website/pull/2)

</details>

---

## Projects

- **[CampusLift](https://github.com/Haseebx162006/Campus_lift)** — Spatial corridor carpooling platform with SQL Server `GEOGRAPHY` prefiltering, polyline scoring, deadlock-safe atomic seat booking, Argon2id auth, and real-time WebSocket chat. (`Next.js 16`, `FastAPI`, `SQL Server`)
- **[DelaySense](https://github.com/Haseebx162006/DelaySense)** ([Live](https://delay-sense.vercel.app)) — Supply-chain delay prediction engine using a LightGBM/CatBoost/XGBoost stacking ensemble on 180K+ freight records (~89.5% precision, 0.855 PR-AUC). (`Python`, `FastAPI`, `Next.js`, `Docker`)
- **[Examify](https://github.com/Ehtesham-Zahid/examguard)** ([Live](https://examguard-28zl.onrender.com/)) — Failure-resilient local-first AI examination platform with IndexedDB outbox, Bayesian blueprint balancing, Ed25519 QR certificates, and SHA-256 hash-chained audit logs. 1st Place, Technoverse 5.0. (`TypeScript`, `React 19`, `Express 5`, `PostgreSQL`)
- **[MentorX](https://github.com/Haseebx162006/MentorX)** ([Live](https://mentor-x-beryl.vercel.app)) — Agentic academic guidance platform with an adaptive LangGraph Corrective-RAG pipeline, Qdrant vector search, and PDF ingestion. (`LangGraph`, `Qdrant`, `FastAPI`, `Next.js`)
- **[CodeCrew](https://github.com/Haseebx162006/CodeCrew)** ([Live](https://codecrew-ashen.vercel.app)) — Multi-agent LangGraph platform automating repo analysis, architecture planning, code generation, testing, and PR creation. (`Python`, `LangGraph`, `FastAPI`, `React`)
- **[NeuroPilot](https://github.com/Haseebx162006/NeuroPilot)** — Neuro-symbolic autonomous racing agent with fuzzy corner braking, collision-risk modeling, and trajectory planning. (`Python`, `Fuzzy Logic`)
- **[PlainSpeak](https://github.com/Haseebx162006/PlainSpeak)** — Fine-tuned LLM assistant translating bills, bank SMS alerts, and official notices into plain 5-point Urdu summaries with scam detection. (`Python`, `Gradio`)

---

## Stack

**Development**  
![Python](https://img.shields.io/badge/-Python-3776AB?style=flat-square&logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/-TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![JavaScript](https://img.shields.io/badge/-JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![Java](https://img.shields.io/badge/-Java-007396?style=flat-square&logo=java&logoColor=white)
![Go](https://img.shields.io/badge/-Go-00ADD8?style=flat-square&logo=go&logoColor=white)
![FastAPI](https://img.shields.io/badge/-FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![Node.js](https://img.shields.io/badge/-Node.js-339933?style=flat-square&logo=node.js&logoColor=white)
![Express](https://img.shields.io/badge/-Express-000000?style=flat-square&logo=express&logoColor=white)
![React](https://img.shields.io/badge/-React-61DAFB?style=flat-square&logo=react&logoColor=black)
![Next.js](https://img.shields.io/badge/-Next.js-000000?style=flat-square&logo=next.js&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/-Tailwind_CSS-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white)

**AI & ML**  
![LangGraph](https://img.shields.io/badge/-LangGraph-1C3C3C?style=flat-square&logo=langchain&logoColor=white)
![LangChain](https://img.shields.io/badge/-LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/-Scikit--Learn-F7931E?style=flat-square&logo=scikit-learn&logoColor=white)
![TensorFlow](https://img.shields.io/badge/-TensorFlow-FF6F00?style=flat-square&logo=tensorflow&logoColor=white)
![XGBoost](https://img.shields.io/badge/-XGBoost-EC6B23?style=flat-square)
![Qdrant](https://img.shields.io/badge/-Qdrant-DC244C?style=flat-square)

**Data**  
![PostgreSQL](https://img.shields.io/badge/-PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![SQL Server](https://img.shields.io/badge/-SQL_Server-CC2927?style=flat-square&logo=microsoftsqlserver&logoColor=white)
![MongoDB](https://img.shields.io/badge/-MongoDB-47A248?style=flat-square&logo=mongodb&logoColor=white)
![Prisma](https://img.shields.io/badge/-Prisma-2D3748?style=flat-square&logo=prisma&logoColor=white)

**DevOps**  
![Docker](https://img.shields.io/badge/-Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/-GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![Git](https://img.shields.io/badge/-Git-F05032?style=flat-square&logo=git&logoColor=white)
![Linux](https://img.shields.io/badge/-Linux-FCC624?style=flat-square&logo=linux&logoColor=black)
![Vercel](https://img.shields.io/badge/-Vercel-000000?style=flat-square&logo=vercel&logoColor=white)

---

## Connect

[![LinkedIn](https://img.shields.io/badge/-LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://linkedin.com/in/haseeb-ahmad-6b506a355)
[![Portfolio](https://img.shields.io/badge/-Portfolio-000000?style=flat-square&logo=vercel&logoColor=white)](https://portfolio-x-zeta-lilac.vercel.app)
[![Open Source PoW](https://img.shields.io/badge/-Open_Source_PoW-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/Haseebx162006/Open_Source)
[![Email](https://img.shields.io/badge/-Email-EA4335?style=flat-square&logo=gmail&logoColor=white)](mailto:haseebahmad0160@gmail.com)

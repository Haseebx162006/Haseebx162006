<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:0c2d23,100:10b981&height=190&section=header&text=Haseeb%20Ahmad&fontSize=54&fontColor=f0fdf4&animation=fadeIn&fontAlignY=38&desc=Open%20Source%20Contributor%20%E2%80%A2%20AI%2FML%20%26%20Security%20Engineer&descAlignY=60&descSize=17&descColor=a7f3d0" />
  <source media="(prefers-color-scheme: light)" srcset="https://capsule-render.vercel.app/api?type=waving&color=0:064e3b,55:047857,100:10b981&height=190&section=header&text=Haseeb%20Ahmad&fontSize=54&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Open%20Source%20Contributor%20%E2%80%A2%20AI%2FML%20%26%20Security%20Engineer&descAlignY=60&descSize=17&descColor=d1fae5" />
  <img alt="Haseeb Ahmad Header" src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:0c2d23,100:10b981&height=190&section=header&text=Haseeb%20Ahmad&fontSize=54&fontColor=f0fdf4&animation=fadeIn&fontAlignY=38&desc=Open%20Source%20Contributor%20%E2%80%A2%20AI%2FML%20%26%20Security%20Engineer&descAlignY=60&descSize=17&descColor=a7f3d0" width="100%" />
</picture>

[![Typing SVG](https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=19&duration=2800&pause=900&color=10B981&center=true&vCenter=true&width=720&height=36&lines=Contributing+to+OWASP+%2F+AOSSIE-Org+%2F+Kubeflow;Supply+Chain+Security+%E2%80%A2+AppSec+%E2%80%A2+Reliability;Building+Agentic+AI+%26+RAG+Systems+in+Production;FastAPI+%E2%80%A2+Next.js+%E2%80%A2+LangGraph+%E2%80%A2+TypeScript)](https://git.io/typing-svg)

<p>
  I build <strong>reliable AI systems, security tooling, and full-stack software</strong> — with an active focus on<br/>
  <strong>open-source supply chain security, distributed pipeline integrity, and agentic architectures.</strong>
</p>

<a href="https://portfolio-x-zeta-lilac.vercel.app"><img src="https://img.shields.io/badge/Portfolio-10b981?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio"/></a>
<a href="https://github.com/Haseebx162006/Open_Source"><img src="https://img.shields.io/badge/Open_Source_PoW-0d1117?style=for-the-badge&logo=github&logoColor=34d399" alt="Open Source Proof of Work"/></a>
<a href="https://linkedin.com/in/haseeb-ahmad-6b506a355"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
<a href="mailto:haseebahmad0160@gmail.com"><img src="https://img.shields.io/badge/Email-1f2937?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/></a>

</div>

<br/>

## 🌐 Open Source Contributions

> Active contributor focusing on **supply-chain & AppSec hardening**, **CLI vulnerability tooling**, **distributed concurrency guarantees**, and **resilient backend automation**.

<div align="center">

![External PRs Merged](https://img.shields.io/badge/External_PRs_Merged-16-8957e5?style=flat-square&logo=git&logoColor=white)
![Active PRs Open](https://img.shields.io/badge/Active_PRs_Open-3-2ea44f?style=flat-square&logo=github&logoColor=white)
![Issues & Audits](https://img.shields.io/badge/Issues_%26_Audits_Reported-19-f0883e?style=flat-square&logo=github&logoColor=white)
![AOSSIE Merge Rate](https://img.shields.io/badge/AOSSIE--Org_Merge_Rate-5%2F5_(100%25)-10b981?style=flat-square&logo=githubactions&logoColor=white)

</div>

### 🛡️ [OWASP / cve-lite-cli](https://github.com/OWASP/cve-lite-cli) — *Dependency Vulnerability Scanner (TypeScript)*

Recent engineering work improving redaction safety, lockfile/override parsing accuracy, and offline Python advisory scanning:

| Type | Link | Summary | Status |
| :--- | :--- | :--- | :---: |
| `PR` | [#2361](https://github.com/OWASP/cve-lite-cli/pull/2361) → [#2341](https://github.com/OWASP/cve-lite-cli/issues/2341) | **Debug bundle redaction fix:** treated `--output` and `--report` as structured values instead of global substring secrets *(+365 / −8)* | ![Merged](https://img.shields.io/badge/merged-8957e5?style=flat-square) |
| `PR` | [#2264](https://github.com/OWASP/cve-lite-cli/pull/2264) → [#2255](https://github.com/OWASP/cve-lite-cli/issues/2255) | **Yarn resolution parser:** accurately parsed parent/child and `**/pkg` override keys to stop false-positive OA001 deletions *(+1,152 / −58)* | ![Merged](https://img.shields.io/badge/merged-8957e5?style=flat-square) |
| `PR` | [#2429](https://github.com/OWASP/cve-lite-cli/pull/2429) → [#2411](https://github.com/OWASP/cve-lite-cli/issues/2411) | **Offline Python scanning:** added `--ecosystem` support for syncing PyPI advisories *(+1,699 / −148)* | ![Open](https://img.shields.io/badge/open-2ea44f?style=flat-square) |
| `PR` | [#2405](https://github.com/OWASP/cve-lite-cli/pull/2405) → [#2368](https://github.com/OWASP/cve-lite-cli/issues/2368) | **Scan ratchet fix:** enforced ratchet gating & post-fix checks after single-folder `--fix` rescans *(+502 / −134)* | ![Open](https://img.shields.io/badge/open-2ea44f?style=flat-square) |
| `Issue` | [#2462](https://github.com/OWASP/cve-lite-cli/issues/2462) | **Bug report:** `overrides --debug` failing to emit the redacted debug bundle | ![Open](https://img.shields.io/badge/open-2ea44f?style=flat-square) |

### 🔐 [AOSSIE-Org](https://github.com/AOSSIE-Org) — *Security, AI Verification & Distributed Reliability*

**5/5 PRs merged (100% acceptance rate)** and **12 issues & security audits** reported across flagship repositories. Full technical write-up: **[`Haseebx162006/Open_Source`](https://github.com/Haseebx162006/Open_Source)**.

| Repository | Pull Request / Issue | Technical Impact | Status |
| :--- | :--- | :--- | :---: |
| **`OpenVerifiableLLM`** | [PR #204](https://github.com/AOSSIE-Org/OpenVerifiableLLM/pull/204) → [#200](https://github.com/AOSSIE-Org/OpenVerifiableLLM/issues/200) | Enforced expected **Sigstore OIDC signer identity** and fail-closed verification — neutralized third-party model spoofing | ![Merged](https://img.shields.io/badge/merged-8957e5?style=flat-square) |
| **`Gitcord-GithubDiscordBot`** | [PR #125](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/pull/125) → [#120](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/issues/120) | Reordered ingestion cursor commits to run **only after dispatch success** — eliminated silent event drops (at-least-once semantics) | ![Merged](https://img.shields.io/badge/merged-8957e5?style=flat-square) |
| **`Gitcord-GithubDiscordBot`** | [PR #103](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/pull/103) → [#95](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/issues/95) | Added **HTTP 429 backoff guards** in bulk role sync to prevent false role grants and cascading DM spam loops | ![Merged](https://img.shields.io/badge/merged-8957e5?style=flat-square) |
| **`Gitcord-GithubDiscordBot`** | [PR #86](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/pull/86) → [#82](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/issues/82) | Added error boundaries for deferred slash commands so failures return clean ephemeral webhook followups | ![Merged](https://img.shields.io/badge/merged-8957e5?style=flat-square) |
| **`Gitcord-GithubDiscordBot`** | [PR #106](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/pull/106) → [#104](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/issues/104) | Disentangled `pr_merged` from `prs_opened` in aggregation pipelines to restore leaderboard metric accuracy | ![Merged](https://img.shields.io/badge/merged-8957e5?style=flat-square) |
| **`AppSec Audits`** | [#159](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/issues/159) · [#87](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/issues/87) · [#197](https://github.com/AOSSIE-Org/Gitcord-GithubDiscordBot/issues/197) · [#319](https://github.com/AOSSIE-Org/OpenVerifiableLLM/issues/319) | Reported **Identity-Linking DoS**, hostname regex phishing bypass, **ReDoS / regex injection**, and zero-segment verification false `PASS` | ![Closed](https://img.shields.io/badge/reported-cb2431?style=flat-square) |

### ☸️ More Upstream Contributions

- **[`kubeflow/mcp-server`](https://github.com/kubeflow/mcp-server)** — [PR #615](https://github.com/kubeflow/mcp-server/pull/615) → [#612](https://github.com/kubeflow/mcp-server/issues/612) `open`: Validate HPO trial bounds in optimizer spec preview and reject booleans *(+160 / −28)*
- **[`gdgcuiadmin/gdgoc-cui-website`](https://github.com/gdgcuiadmin/gdgoc-cui-website)** — **5 merged PRs**: community platform migration, automated certification generation & UI refinements
- **[`gbowne1/codestream`](https://github.com/gbowne1/codestream)** — **3 merged PRs**: live streaming feature, Morgan HTTP logging, and bug fixes

<br/>

## 🚀 Recent & Featured Projects

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🚗 <a href="https://github.com/Haseebx162006/Campus_lift">CampusLift</a></h3>
      <p><strong>Spatial Corridor Carpooling & Real-Time Ride Platform</strong></p>
      <p>Matches drivers & passengers along real driving routes via two-stage <strong>SQL Server <code>GEOGRAPHY</code></strong> prefiltering and Python polyline scoring, with deadlock-safe atomic seat booking (<code>UPDLOCK, ROWLOCK</code>), Argon2id auth, rotating refresh cookies, and live WebSocket chat.</p>
      <p><code>Next.js 16</code> <code>FastAPI</code> <code>SQL Server</code> <code>OSRM</code> <code>WebSockets</code></p>
    </td>
    <td width="50%" valign="top">
      <h3>📦 <a href="https://github.com/Haseebx162006/DelaySense">DelaySense</a> &nbsp;<sup><a href="https://delay-sense.vercel.app">Live ↗</a></sup></h3>
      <p><strong>AI Supply Chain Delay Prediction & Risk Engine</strong></p>
      <p>Stacking ensemble (<strong>LightGBM · CatBoost · XGBoost</strong> + L2 meta-learner) trained on 180K+ freight records achieving <strong>~89.5% precision</strong> & 0.855 PR-AUC, with batch CSV manifest inference, corridor telemetry, and what-if stress testing.</p>
      <p><code>Python</code> <code>FastAPI</code> <code>Next.js</code> <code>XGBoost</code> <code>Docker</code></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>🛡️ <a href="https://github.com/Ehtesham-Zahid/examguard">Examify</a> &nbsp;<sup><a href="https://examguard-28zl.onrender.com/">Live ↗</a></sup></h3>
      <p><strong>Failure-Resilient AI Assessment Platform — 🥇 1st Place</strong></p>
      <p>Technoverse 5.0 winner built local-first with an <strong>IndexedDB outbox</strong>, outage time compensation, Bayesian blueprint balancing, prompt-injection-resistant Claude grading, Ed25519 QR certificates, and SHA-256 hash-chained audit logs.</p>
      <p><code>TypeScript</code> <code>React 19</code> <code>Express 5</code> <code>PostgreSQL</code> <code>Claude AI</code></p>
    </td>
    <td width="50%" valign="top">
      <h3>🎓 <a href="https://github.com/Haseebx162006/MentorX">MentorX</a> &nbsp;<sup><a href="https://mentor-x-beryl.vercel.app">Live ↗</a></sup></h3>
      <p><strong>Agentic Academic Intelligence & Corrective-RAG</strong></p>
      <p>Adaptive <strong>LangGraph RAG pipeline</strong> with relevance grading, conditional query rewriting, and Tavily fallback — backed by hybrid <strong>Qdrant</strong> vector retrieval, PostgreSQL/SQLAlchemy, Google OAuth, and an admin PDF ingestion pipeline.</p>
      <p><code>LangGraph</code> <code>Qdrant</code> <code>FastAPI</code> <code>Next.js</code> <code>Gemini</code></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>🤖 <a href="https://github.com/Haseebx162006/CodeCrew">CodeCrew</a> &nbsp;<sup><a href="https://codecrew-ashen.vercel.app">Live ↗</a></sup></h3>
      <p><strong>Autonomous Multi-Agent Software House</strong></p>
      <p>Stateful <strong>LangGraph</strong> multi-agent workflow orchestrating Planner, Backend, Frontend, Database, Testing, and Docs agents — automating repo cloning, branch creation, implementation, CI checks, and verified Pull Requests.</p>
      <p><code>Python</code> <code>LangGraph</code> <code>FastAPI</code> <code>React</code> <code>PostgreSQL</code></p>
    </td>
    <td width="50%" valign="top">
      <h3>🏎️ <a href="https://github.com/Haseebx162006/NeuroPilot">NeuroPilot</a></h3>
      <p><strong>Neuro-Symbolic Autonomous Racing Agent</strong></p>
      <p>Hybrid autonomous control architecture combining <strong>fuzzy logic controllers</strong> (corner braking & collision-risk assessment), symbolic decision rules, sensor pipelines, and trajectory planning inside a custom racing environment.</p>
      <p><code>Python</code> <code>Fuzzy Logic</code> <code>Neuro-Symbolic AI</code> <code>Planning</code></p>
    </td>
  </tr>
</table>

<details>
<summary><b>➕ More Recent Work</b></summary>
<br/>

- **[PlainSpeak](https://github.com/Haseebx162006/PlainSpeak)** — Fine-tuned LLM assistant turning complex utility bills, bank SMS alerts, and official notices into a structured 5-point plain Urdu summary with automated scam detection (`Python · Fine-Tuning · Gradio`)
- **[Society Management System](https://github.com/Haseebx162006/Society-Management-System-)** ([Live](https://society-management-system-beige.vercel.app)) — Full-stack RBAC events, attendance & QR workflows (`TypeScript · Next.js · Node.js · MongoDB`)
- **AXRAY** — OpenTelemetry + SigNoz observability for AI agents, built for the WeMakeDevs × SigNoz Hackathon
- **[Portfolio_X](https://github.com/Haseebx162006/Portfolio_X)** ([Live](https://portfolio-x-zeta-lilac.vercel.app)) — Editorial minimal portfolio built with Next.js, TypeScript & Tailwind CSS

</details>

<br/>

## 🛠️ Tech Stack

<div align="center">

**Languages & Core**  
<img src="https://skillicons.dev/icons?i=python,ts,js,java,go" alt="Languages"/>

**Backend, Data & Frontend**  
<img src="https://skillicons.dev/icons?i=fastapi,nodejs,express,nextjs,react,tailwind,postgres,mongodb,prisma" alt="Full Stack"/>

**DevOps & Tooling**  
<img src="https://skillicons.dev/icons?i=docker,git,github,githubactions,vercel" alt="DevOps"/>

<br/>

**AI, Agentic Systems & Security**  
![LangGraph](https://img.shields.io/badge/LangGraph-111827?style=flat-square&logo=langchain&logoColor=34d399)
![LangChain](https://img.shields.io/badge/LangChain-111827?style=flat-square&logo=langchain&logoColor=white)
![Corrective-RAG](https://img.shields.io/badge/Corrective--RAG-065f46?style=flat-square)
![Qdrant](https://img.shields.io/badge/Qdrant-dc244c?style=flat-square)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-f7931e?style=flat-square&logo=scikit-learn&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost_%2F_LightGBM_%2F_CatBoost-0f172a?style=flat-square)
![TensorFlow](https://img.shields.io/badge/TensorFlow-ff6f00?style=flat-square&logo=tensorflow&logoColor=white)
![Sigstore](https://img.shields.io/badge/Sigstore_%26_AppSec-1f2937?style=flat-square&logo=shield&logoColor=34d399)

</div>

<br/>

## 🏆 Snapshot & Recognition

<table>
  <tr>
    <td width="50%" valign="top">
      <strong>🏅 Achievements</strong>
      <ul>
        <li>🥇 <strong>1st Place</strong> — Technoverse 5.0 Web-e-Thon (Examify)</li>
        <li>🥇 <strong>1st Place</strong> — HireOnRank Hackathon</li>
        <li>🥇 <strong>1st Place</strong> — LoopLab Hackathon</li>
        <li>🥉 <strong>3rd Place</strong> — App Dev Competition, SOFTEC '26</li>
        <li>🎖️ <strong>Bronze Fellow</strong> — Dev Weekend MERN Fellowship (800+ applicants)</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <strong>🎯 Education & Leadership</strong>
      <ul>
        <li>🎓 <strong>B.Sc. Computer Science</strong> · COMSATS University (2024 – 2028)</li>
        <li>📈 <strong>CGPA:</strong> 3.92 / 4.0</li>
        <li>👨‍💻 <strong>Technical Lead</strong> — GDGoC (2025 – Present)</li>
        <li>🤝 <strong>Mentored 50+ students</strong> in PF & OOP; shipped automated certificate workflows</li>
        <li>🔭 <strong>Currently exploring:</strong> MLOps, LLM evaluation & supply-chain security</li>
      </ul>
    </td>
  </tr>
</table>

<br/>

## 📊 GitHub Analytics

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api?username=Haseebx162006&show_icons=true&count_private=true&hide_border=true&bg_color=0d1117&title_color=34d399&icon_color=10b981&text_color=c9d1d9" />
  <source media="(prefers-color-scheme: light)" srcset="https://github-readme-stats.vercel.app/api?username=Haseebx162006&show_icons=true&count_private=true&hide_border=true&bg_color=ffffff&title_color=047857&icon_color=10b981&text_color=1f2937" />
  <img width="49%" alt="Haseeb's GitHub Stats" src="https://github-readme-stats.vercel.app/api?username=Haseebx162006&show_icons=true&count_private=true&hide_border=true&bg_color=0d1117&title_color=34d399&icon_color=10b981&text_color=c9d1d9" />
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=Haseebx162006&layout=compact&hide_border=true&bg_color=0d1117&title_color=34d399&text_color=c9d1d9" />
  <source media="(prefers-color-scheme: light)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=Haseebx162006&layout=compact&hide_border=true&bg_color=ffffff&title_color=047857&text_color=1f2937" />
  <img width="46%" alt="Top Languages" src="https://github-readme-stats.vercel.app/api/top-langs/?username=Haseebx162006&layout=compact&hide_border=true&bg_color=0d1117&title_color=34d399&text_color=c9d1d9" />
</picture>

<br/><br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com/?user=Haseebx162006&hide_border=true&background=0d1117&ring=10b981&fire=34d399&currStreakLabel=34d399&sideLabels=c9d1d9&dates=8b949e&currStreakNum=f0fdf4&sideNums=f0fdf4&cache_seconds=1800" />
  <source media="(prefers-color-scheme: light)" srcset="https://streak-stats.demolab.com/?user=Haseebx162006&hide_border=true&background=ffffff&ring=059669&fire=10b981&currStreakLabel=047857&sideLabels=374151&dates=6b7280&currStreakNum=111827&sideNums=111827&cache_seconds=1800" />
  <img width="68%" alt="GitHub Streak" src="https://streak-stats.demolab.com/?user=Haseebx162006&hide_border=true&background=0d1117&ring=10b981&fire=34d399&currStreakLabel=34d399&sideLabels=c9d1d9&dates=8b949e&currStreakNum=f0fdf4&sideNums=f0fdf4&cache_seconds=1800" />
</picture>

</div>

<br/>

<div align="center">

**Open to AI/ML Engineering roles, Software Engineering roles & high-impact Open Source collaboration.**

[`Portfolio`](https://portfolio-x-zeta-lilac.vercel.app) · [`Open Source PoW`](https://github.com/Haseebx162006/Open_Source) · [`LinkedIn`](https://linkedin.com/in/haseeb-ahmad-6b506a355) · [`haseebahmad0160@gmail.com`](mailto:haseebahmad0160@gmail.com)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://capsule-render.vercel.app/api?type=waving&color=0:10b981,50:0c2d23,100:0d1117&height=90&section=footer" />
  <source media="(prefers-color-scheme: light)" srcset="https://capsule-render.vercel.app/api?type=waving&color=0:10b981,55:047857,100:064e3b&height=90&section=footer" />
  <img alt="Footer" src="https://capsule-render.vercel.app/api?type=waving&color=0:10b981,50:0c2d23,100:0d1117&height=90&section=footer" width="100%" />
</picture>

</div>

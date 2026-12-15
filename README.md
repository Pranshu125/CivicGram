<div align="center">

<a href="https://civicgram-pranshu125.vercel.app">
  <img src="https://img.shields.io/badge/LIVE_PLATFORM-civicgram--pranshu125.vercel.app-0b151e?style=for-the-badge&logo=vercel&logoColor=10b981&labelColor=070e14" alt="Live CivicGram" />
</a>
<a href="https://demiurge-opus-pranshu125.vercel.app/projects/civicgram">
  <img src="https://img.shields.io/badge/SHOWCASE-Demiurge.Opus-0b151e?style=for-the-badge&labelColor=070e14&color=0ea5e9" alt="Inspect on Demiurge.Opus" />
</a>
<a href="LICENSE">
  <img src="https://img.shields.io/badge/License-MIT-0b151e?style=for-the-badge&labelColor=070e14&color=10b981" alt="MIT License" />
</a>

</div>

# CivicGram — Turn Social Attention Into Tracked Local Action

<p align="center">
  <img src="Prototype%201/frontend/logo.svg" alt="CivicGram vision mark: Social signal, municipal governance, contractor repair closing around a verified city pin" width="128">
</p>

<p align="center">
  <strong>Live Deployment:</strong> <a href="https://civicgram-pranshu125.vercel.app">https://civicgram-pranshu125.vercel.app</a> ·
  <strong>Research Report:</strong> <a href="./Reports%20%26%20Slides/RESEARCH_REPORT.md">RESEARCH_REPORT.md</a> ·
  <strong>PDF Paper:</strong> <a href="./Reports%20%26%20Slides/CivicGram_Research_Report.pdf">CivicGram_Research_Report.pdf</a>
</p>

**CivicGram** converts scattered civic complaints from social media posts (Instagram Reels, X, Reddit, WhatsApp) and direct neighborhood GPS/camera uploads into deduplicated, geo-verified **Master Issues**, routes dual-track institutional and community **Action Plans**, assigns empaneled contractors via **Open311 GeoReport v2**, tracks **daily repair progress logs**, and closes issues **only after citizen verification** (`1–5` star rating, feedback suggestions, and final solved photo).

---

## Interface & Role Portal Gallery

| Light Sign-In (`/login`) | Dark Sign-In (`/login`) |
| :---: | :---: |
| ![CivicGram Light Sign-In](Prototype%201/docs/screenshots/login-light.png) | ![CivicGram Dark Sign-In](Prototype%201/docs/screenshots/login-dark.png) |

| Public Citizen Portal (`/citizen`) | Municipal Corporator Desk (`/corporator`) | Field Contractor Workbench (`/contractor`) |
| :---: | :---: | :---: |
| ![Citizen Portal](Prototype%201/docs/screenshots/citizen-portal.png) | ![Municipal Corporator Desk](Prototype%201/docs/screenshots/corporator-desk.png) | ![Contractor Workbench](Prototype%201/docs/screenshots/contractor-workbench.png) |

---

## Main Features

### 1. Three Dedicated, Role-Separated Workspaces
- **Public Citizen (`/citizen`):**
  - Interactive **3D Spatial Map** (MapLibre GL JS + OpenStreetMap street/satellite layers + extruded 3D buildings, full-screen toggle, click-to-drop-pin, and double-click issue context actions).
  - **Add Complaint** with live browser GPS reverse-geocoding (`/api/geo/reverse`), OpenStreetMap address search (`/api/geo/search`), duplicate cluster preview, and automatic **EXIF GPS stripping + PII blurring**.
  - **Link Social Media** (`/api/reports/fetch-link-meta` with SSRF public-host validation) to turn public Instagram, X, Reddit, or WhatsApp URLs into structured municipal work orders.
  - **My Complaints & Citizen Write-Off:** View contractor daily repair progress logs and perform mandatory proof-of-fix closure (`1–5` star rating + suggestion + after-fix photo).
  - **Profile & Settings:** Manage contact info, home ward, public anonymity shield (`Anonymous Resident #...`), Light/Dark monochrome preference, and local Ollama AI settings persisted in SQLite `user_profiles`.
- **Municipal Corporator (`/corporator`):**
  - **Ward Command Desk & Map:** Area-filtered KPI counts (*Complaints Arrived*, *Needs Contractor*, *Active On-Site*, *Escalated / SLA Risk*, *Awaiting Citizen Write-Off*, *Verified Closed*), 1-click Open311 dispatch, and contractor assignment.
  - **Contractors & Work Allocation Matrix:** Register field contractor firms into SQLite `contractors` (`POST /api/contractors`) and track live issue allocation per firm (`GET /api/contractors`).
  - **Insights & AI Copilot:** Live consolidation, equity calibration metrics, and SLA escalation watchdog (`/api/system/check-sla`).
- **Field Contractor (`/contractor`):**
  - **Scoped Work Orders:** Displays contracts assigned specifically to the signed-in contractor firm (with optional toggle to inspect open queue), map directions, and site mobilization transitions (`Dispatched` → `Acknowledged` → `InProgress`).
  - **Daily Progress & Solved Proof:** Publish daily completion percentages (`%`), work summaries, next-day plans, blockers, and site photos (`POST /api/issues/{id}/daily-progress`), then hand finished work over to `PendingVerification` for citizen write-off.

### 2. Real Credential Model & Governance Safeguards
- **Self-Registration for Citizens & Contractors:** Public Citizens and Field Contractors can both sign in and create new accounts directly at `/login` (`POST /api/auth/register` with salted PBKDF2-HMAC-SHA256 password hashing in SQLite `accounts`).
- **Head-Office Gated Corporators:** Municipal Corporator accounts cannot be self-registered (`HTTP 403` from public signup); they are provisioned exclusively by Municipal Head Office (`POST /api/head-office/corporators` with `X-Head-Office-Key`).
- **Zero-API-Key Local AI Copilot:** Integrates seamlessly with local **Ollama** (`http://127.0.0.1:11434`, supporting `qwen2.5:3b`/`7b`) using Geo-Knowledge prompting, with instant deterministic fallback on serverless/offline hosts.

---

## How CivicGram Differs & Superiority Over Existing Platforms

Existing platforms—such as municipal **311 call/web portals**, **FixMyStreet**, **SeeClickFix**, **Swachhata App**, or informal **social media tagging**—each solve one piece of the puzzle while leaving accountability gaps. CivicGram bridges those gaps in one closed loop:

| Dimension | Existing Civic Apps / 311 Portals | Unrouted Social Media Posts | **CivicGram Architecture & Advantage** |
| :--- | :--- | :--- | :--- |
| **Intake Friction & Privacy** | Users must leave social apps and manually re-enter forms; photos often expose camera EXIF/faces. | Fast to post, zero privacy scrubbing, impossible to route structurally. | **Post-API share/URL intake + live GPS/OSM search** with automatic **EXIF strip + PII face/plate blur** and an optional **Anonymous Citizen Identity Shield**. |
| **Duplicate Flood Handling** | 50 complaints about one pothole often spawn 50 separate disconnected tickets. | Viral posts fracture across Reels, X threads, and comments with no canonical tracking. | **Lifecycle-Aware Spatiotemporal Deduplication** (`<=180m` Haversine + 360h lifecycle gate + weighted text/visual cosine `tau=0.52`) merges duplicates into one canonical **Master Issue** while increasing priority weight. |
| **Neighborhood Equity** | High-income areas file more tickets and monopolize crew dispatch queues. | Algorithmic social virality favors affluent / influencer neighborhoods. | **Socio-Spatial Equity Calibration** weights hazard severity with underserved-ward equity multipliers and proximity to schools/clinics/transit hubs. |
| **Fake Closures / Black-Box Status** | Departments can mark tickets `"Resolved"` internally without resident proof. | Zero SLA tracking; posts vanish from feeds within 48 hours. | **Daily Contractor Progress Transparency + Mandatory Citizen Write-Off**: Corporators and Contractors are RBAC-blocked (`403`) from closing tickets—final closure requires a citizen's `1–5` star rating, suggestion, and solved photo. |
| **Portal Role Integrity** | Single shared dashboards mix public reporting and internal officer tools, or allow fake admin signups. | Zero verified role separation. | **Strict 3-Portal Separation (`/citizen`, `/corporator`, `/contractor`)** with **Head-Office-only MC provisioning**. |

---

## Research Foundation & Research Paper

CivicGram was engineered directly from a **52-paper cross-disciplinary literature synthesis**, documented in full in:
- **Markdown Synthesis:** [Reports & Slides/RESEARCH_REPORT.md](./Reports%20%26%20Slides/RESEARCH_REPORT.md)
- **Full Research Paper (PDF):** [Reports & Slides/CivicGram_Research_Report.pdf](./Reports%20%26%20Slides/CivicGram_Research_Report.pdf)
- **Project Presentation (PPTX):** [Reports & Slides/CivicGram_Presentation.pptx](./Reports%20%26%20Slides/CivicGram_Presentation.pptx)

| Research Domain | Key Cited Studies | Applied Mechanism & Reported Research Benchmark |
| :--- | :--- | :--- |
| **Post-API Data Donation & Privacy** | Zuckerman (2015); Freelon (2018); Verma et al. | Citizen URL/share-target donation instead of brittle scrapers; client privacy shield + EXIF stripping + OpenCV Haar PII blurring. |
| **Crisis Classification & Geo-LLM** | Munia et al. (*CVPRW 2025*); Hu et al. (*IJGIS 2023*); Arya et al. (*RDD2022*); Proença & Simões (*TACO*) | Relevance gate + civic category taxonomy grounded in gazetteer knowledge (`93.94%` CrisisMMD informativeness accuracy; `>76%` geo-knowledge extraction uplift over unguided prompting). |
| **Spatiotemporal Clustering** | Birant & Kut (*DKE 2007*); Reimers & Gurevych (*EMNLP 2019*); Pattnayak et al. (`arXiv:2601.04388`) | Haversine + lifecycle window + cosine fusion eliminating redundant work orders (`>100%` Silhouette uplift & `65.6%` lower Davies-Bouldin Index in benchmark evaluation). |
| **Fairness & Institutional Routing** | Patel et al. (*IEEE ISC2 2024*); Kontokosta & Hong (2021); Boxer et al. (*Ann. Appl. Stat. 2025*); Pak et al. (2017) | GIS ward boundary intersection + Open311 GeoReport v2 payload generation + equity calibration counteracting 311 under-reporting bias. |
| **Closed-Loop Feedback & Trust Work** | Sjoberg, Mellon, & Peixoto (*PAR 2017*, $n=399,364$); Corbett & Le Dantec (*CHI '18*); Harding et al. (*CHI '15*); Young (*PMR 2021/2022*) | Visible constraint disclosures, contractor daily progress logs, SLA escalation watchdog, and verified loop closure (`+57%` increase in repeat civic participation when response loops close). |

---

## Future Plans (Roadmap)

1. **Automated Social Mention Bot (`Stage 2 — Scaffolded`):**
   - Listen to signed Instagram webhooks and X mentions tagged with `@CivicGram` in structured format (`issue: ... | location: ...`), validate format, auto-create claimable Citizen accounts linked to the social handle, post the ticket code (`#CL-XXXX`) publicly in comments, and deliver opt-in Contractor daily progress updates via DM (scaffold in `Prototype 1/backend/services/social_intake.py`, `claim-social.html`, and `social-integrations.html`).
2. **Persistent Cloud Database & Media Object Storage:**
   - Migrate serverless Vercel SQLite (`/tmp`) + local upload storage to **Neon Postgres + Vercel Blob** for permanent multi-region cloud persistence across serverless cold starts.
3. **Live Municipal Agency & Messaging Connectors:**
   - Wire production **Meta Graph API** (`instagram_manage_comments`, `instagram_manage_messages`), **WhatsApp Business** status alerts, and live city **Open311 GeoReport v2** endpoints.
4. **Multilingual Voice & Regional Dialect Geoparsing:**
   - Add voice-note transcription and Hindi/Hinglish/regional landmark extraction for broader accessibility across underserved wards.
5. **Empirical Field Pilot:**
   - Measure acknowledgement latency, resolution time, duplicate-ticket reduction, and neighborhood reporting equity during a municipal ward pilot study.

---

## Repository Structure

```text
Project Exhibition 2/
├── README.md                          # Platform overview, comparison, research & roadmap
├── .gitignore                         # Ignores Python venvs, caches, local SQLite & uploads
├── upload_to_github.ps1 / .cmd        # GitHub CLI setup & repository sync scripts
├── Prototype 1/                       # FastAPI + MapLibre 3D + Local Ollama application
│   ├── main.py                        # Vercel Serverless FastAPI entrypoint
│   ├── run.py                         # Local Uvicorn launcher (http://127.0.0.1:8000)
│   ├── requirements.txt               # Lean serverless production dependencies
│   ├── requirements-dev.txt           # Local testing & OpenCV dependencies
│   ├── backend/
│   │   ├── main.py                    # REST API, RBAC, Head-Office provisioning, /api/geo/*
│   │   ├── database.py                # SQLite schema (issues, accounts, profiles, contractors, logs)
│   │   ├── geo_data.py                # GIS ward polygons, sensitive POIs & landmark gazetteer
│   │   ├── models.py                  # Pydantic v2 request & response contracts
│   │   └── services/                  # AI Copilot, clustering, geoparsing, Open311, PII, auth, ledger
│   ├── frontend/
│   │   ├── login.html                 # Two-half split sign-in & Citizen/Contractor signup
│   │   ├── citizen.html               # Dedicated Public Citizen portal (/citizen)
│   │   ├── corporator.html            # Dedicated Municipal Corporator ward desk (/corporator)
│   │   ├── contractor.html            # Dedicated Field Contractor workbench (/contractor)
│   │   ├── logo.svg                   # Semantic 3-pillar closed accountability emblem
│   │   ├── css/civicgram.css          # Monochrome Light & Dark translucent spatial UI
│   │   └── js/                        # api_client.js, map_spatial.js, role controllers
│   ├── docs/screenshots/              # Captured Light/Dark & role portal UI screenshots
│   └── tests/
│       └── test_civicgram.py          # 13-test integration, RBAC, AI & clean-slate suite
├── Reports & Slides/
│   ├── CivicGram_Research_Report.pdf
│   ├── CivicGram_Presentation.pptx
│   └── RESEARCH_REPORT.md
└── Material/
    └── Report.pdf
```

---

## Quick Start & Testing

```powershell
cd "Prototype 1"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
python run.py
```

Run all automated tests:
```powershell
cd "Prototype 1"
.\.venv\Scripts\pytest.exe -v
```

### Portal Access Model
- **Public Citizen & Contractor:** Register directly on `/login` (`Create Account` tab).
- **Municipal Corporator (Head-Office Provisioned):** Sign in with Head-Office credentials (`mc.ward14` / `Ward14@HO2026` or `mc.central` / `Central@HO2026`), or provision new ward officers via `POST /api/head-office/corporators` with header `X-Head-Office-Key`.

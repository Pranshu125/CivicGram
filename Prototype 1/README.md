# CivicGram — Web Platform & Spatial Governance Workbench

**CivicGram** turns social media complaints and GPS/camera submissions into **grouped, ward-routed, contractor-tracked, and crowd-verified municipal repairs**.

## Core Architecture
- **Three Separate Role Portals:**
  - `/citizen` — 3D spatial map, Add Complaint (browser GPS + OpenStreetMap search + EXIF/PII scrubbing), Link Social Media URL intake, Daily Progress tracker, Citizen Write-Off (`1–5` star rating + suggestion + solved photo), Profile & Settings.
  - `/corporator` — Ward complaint queue & KPI counters, Open311 GeoReport v2 dispatch, contractor registration & work allocation tracking, SLA escalation watchdog, and research metrics.
  - `/contractor` — Scoped assigned work orders, site mobilization (`Dispatched` → `Acknowledged` → `InProgress`), daily progress photo logging, and completion handover (`PendingVerification`).
- **Real Credential Model:** Self-signup for Citizen and Contractor (`POST /api/auth/register`); Head-Office-only provisioning for Municipal Corporator (`POST /api/head-office/corporators` / `mc.ward14`, `mc.central`).
- **Zero-Key AI Copilot:** Auto-probes local Ollama (`http://127.0.0.1:11434`) and falls back to the deterministic civic triage engine when offline or deployed serverlessly.

## Local Run & Tests

```powershell
cd "c:\Users\HP\Desktop\Antigravity Projects\Project Exhibition 2\Prototype 1"
.\.venv\Scripts\python.exe run.py
```

```powershell
cd "c:\Users\HP\Desktop\Antigravity Projects\Project Exhibition 2\Prototype 1"
.\.venv\Scripts\pytest.exe -v
```

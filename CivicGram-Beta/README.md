# CivicGram-Beta — Testing & Staging Workspace

**CivicGram-Beta** is the isolated **Beta / Testing Phase** copy of the CivicGram web platform (`Prototype 1`), hosted on the `beta` branch on GitHub (`Pranshu125/CivicGram`).

Use this folder to test new features, staging changes, and Stage 2 integrations without affecting the stable `Prototype 1` release on `main`.

## Syncing Updates from `Prototype 1`

Whenever updates land in `Prototype 1`, run the sync script from the repository root to pull them into `CivicGram-Beta` without overwriting local Beta `.venv`, `data/`, or test `uploads/`:

```powershell
cd "c:\Users\HP\Desktop\Antigravity Projects\Project Exhibition 2"
.\sync_beta_from_prototype1.ps1
```

## Core Architecture
- **Three Separate Role Portals:**
  - `/citizen` — 3D spatial map, Add Complaint (browser GPS + OpenStreetMap search + EXIF/PII scrubbing), Link Social Media URL intake, Daily Progress tracker, Citizen Write-Off (`1–5` star rating + suggestion + solved photo), Profile & Settings.
  - `/corporator` — Ward complaint queue & KPI counters, Open311 GeoReport v2 dispatch, contractor registration & work allocation tracking, SLA escalation watchdog, and research metrics.
  - `/contractor` — Scoped assigned work orders, site mobilization (`Dispatched` → `Acknowledged` → `InProgress`), daily progress photo logging, and completion handover (`PendingVerification`).
- **Real Credential Model:** Self-signup for Citizen and Contractor (`POST /api/auth/register`); Head-Office-only provisioning for Municipal Corporator (`POST /api/head-office/corporators` / `mc.ward14`, `mc.central`).
- **Zero-Key AI Copilot:** Auto-probes local Ollama (`http://127.0.0.1:11434`) and falls back to the deterministic civic triage engine when offline or deployed serverlessly.

## Local Run & Tests

```powershell
cd "c:\Users\HP\Desktop\Antigravity Projects\Project Exhibition 2\CivicGram-Beta"
..\Prototype 1\.venv\Scripts\python.exe run.py
```

```powershell
cd "c:\Users\HP\Desktop\Antigravity Projects\Project Exhibition 2\CivicGram-Beta"
..\Prototype 1\.venv\Scripts\pytest.exe -v
```

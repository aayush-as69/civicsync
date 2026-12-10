<div align="center">

# 🏙️ CivicSync

### Intelligence for Better Cities

An AI-assisted municipal operations platform that takes a civic complaint all the way from a citizen's report to a verified repair.

[![Live Demo](https://img.shields.io/badge/demo-live-2ea44f?style=for-the-badge&logo=render&logoColor=white)](https://civicsync-cdrs.onrender.com)
[![CI](https://img.shields.io/github/actions/workflow/status/aayush-as69/civicsync/ci.yml?branch=main&style=for-the-badge&label=CI)](https://github.com/aayush-as69/civicsync/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue?style=for-the-badge)](LICENSE)

![Python](https://img.shields.io/badge/Python_3.12-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL_8_/_TiDB-4479A1?logo=mysql&logoColor=white)
![Gemini](https://img.shields.io/badge/Google_Gemini-8E75B2?logo=googlegemini&logoColor=white)
![Leaflet](https://img.shields.io/badge/Leaflet-199900?logo=leaflet&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)

[**Live Demo**](https://civicsync-cdrs.onrender.com) · [Docs](docs/README.md) · [API Reference](docs/API_REFERENCE.md) · [Report a Bug](https://github.com/aayush-as69/civicsync/issues)

<img src="docs/screenshots/01-landing.png" alt="CivicSync landing page" width="90%">

</div>

---

## Table of Contents

- [About](#about)
- [Try It](#try-it)
- [Features](#features)
- [Screenshots](#screenshots)
- [Architecture](#architecture)
- [Getting Started](#getting-started)
- [Configuration](#configuration)
- [Deployment](#deployment)
- [Testing](#testing)
- [Documentation](#documentation)
- [Known Limitations](#known-limitations)
- [Contributing](#contributing)
- [License](#license)

---

## About

Most civic complaint portals stop at "complaint submitted." CivicSync covers the whole lifecycle, connecting citizens, municipal administrators, department supervisors, field crews, contractors and auditors in one system:

```
Report → Validate → Classify → Locate → Prioritize → Route → Assign → Resolve → Verify → Analyze → Prevent
```

Gemini triages incoming reports, but every AI decision is logged, explainable and overridable by a human. If Gemini is unavailable, a deterministic fallback takes over so the app keeps working.

---

## Try It

The demo runs on isolated sample data at **[civicsync-cdrs.onrender.com](https://civicsync-cdrs.onrender.com)**.

| Role | Login | Password |
|---|---|---|
| Municipal admin | `DEMO-ADMIN` | `password123` |
| Supervisor | `DEMO-SUP` | `password123` |
| Field worker | `DEMO-WORK` | `password123` |
| Citizen | `demo.citizen@civicsync.demo` | `password123` |

> [!NOTE]
> The demo is on Render's free plan, so the first load after it has been idle can take up to a minute. You can also use the **Switch Demo Role** menu in the top bar instead of logging in.

---

## Features

| | Workspace | What it does |
|---|---|---|
| 🧑‍🤝‍🧑 | **Citizen Portal** `/citizen` | Multi-photo and voice reporting (English and Hindi), map pin confirmation, AI classification and duplicate check before submitting, ward detected from location, saved drafts, following and corroborating issues, verifying or reopening repairs |
| 🛰️ | **Command Center** `/command` | Split-panel operations workspace, drill-down from City → Zone → Ward → Department → Issue → Work Order, a validated 13-state work-order state machine, worker assignment suggestions, audited SLA pause/extend, `Ctrl/Cmd + K` command palette |
| 🗺️ | **Geospatial Intelligence** | Leaflet maps with marker clustering and heatmaps, ward boundaries, infrastructure asset layers, hotspot analytics and 8 intelligence modes |
| 👷 | **Field Workspace** `/field` | Mobile-first task list for crews, navigation links, blocker and resource reports, repair photo upload, and offline caching with conflict-aware sync |
| 🤖 | **AI Trust Center & Copilot** | Server-validated Gemini triage, a persistent `ai_decisions` log, human override tracking, and a role-scoped Copilot that answers only through parameterized SQL |
| 🏗️ | **Infrastructure Lifecycle** | Asset registry with QR tokens, preventive maintenance planner, a City Pulse health index, recurrence risk indicators |
| 🔍 | **Transparency Portal** `/transparency` | Public, PII-anonymized view of incidents, ward SLA performance and department throughput |

**Security built in:** CSRF protection, security headers, role-based access control, rate limiting, request IDs, upload magic-byte validation, and an append-only audit log. See [SECURITY.md](docs/SECURITY.md).

---

## Screenshots

<table>
  <tr>
    <td width="50%"><img src="docs/screenshots/04-command-overview.png" alt="Command center overview"><p align="center"><b>Command Center</b></p></td>
    <td width="50%"><img src="docs/screenshots/05-operations-workspace.png" alt="Operations workspace"><p align="center"><b>Operations Workspace</b></p></td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/06-geospatial-intelligence.png" alt="Geospatial intelligence"><p align="center"><b>Geospatial Intelligence</b></p></td>
    <td><img src="docs/screenshots/07-ai-trust-center.png" alt="AI trust center"><p align="center"><b>AI Trust Center</b></p></td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/03-citizen-portal.png" alt="Citizen portal"><p align="center"><b>Citizen Portal</b></p></td>
    <td><img src="docs/screenshots/02-transparency.png" alt="Public transparency portal"><p align="center"><b>Transparency Portal</b></p></td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/08-city-pulse.png" alt="City pulse"><p align="center"><b>City Pulse</b></p></td>
    <td><img src="docs/screenshots/09-command-palette.png" alt="Command palette"><p align="center"><b>Command Palette</b></p></td>
  </tr>
</table>

<p align="center">
  <img src="docs/screenshots/10-field-worker-mobile.png" alt="Field worker mobile view" width="280"><br>
  <b>Field Workspace (mobile)</b>
</p>

---

## Architecture

```mermaid
flowchart TD
    UI["Browser workspaces<br/>/ · /citizen · /command · /field · /transparency"]
    APP["Flask app factory (civicsync/)<br/>CSRF · security headers · RBAC · rate limits · request IDs"]
    BP["Blueprints<br/>auth · citizen · operations · geospatial · assets · intelligence"]
    AI["Google Gemini<br/>advisory triage, deterministic fallback"]
    DB[("MySQL 8 / TiDB<br/>work orders · SLA · assets · audit log")]
    NOTIFY["Notifications<br/>in-app + SMS (console / Twilio)"]
    S3[("S3-compatible storage<br/>evidence photos")]

    UI --> APP --> BP
    BP --> AI
    BP --> DB
    BP --> NOTIFY
    BP --> S3
```

| Layer | Tech |
|---|---|
| Backend | Python 3.12, Flask 3, Gunicorn |
| Database | MySQL 8.0, or TiDB Cloud (MySQL-compatible), via PyMySQL |
| AI | Google Gemini (`google-genai`) with a deterministic fallback |
| Frontend | HTML, CSS, vanilla JavaScript, Leaflet (MarkerCluster, Leaflet.heat) |
| Storage | Local disk in development, S3-compatible (AWS S3 / Cloudflare R2) in production |
| Ops | Docker, Docker Compose, Caddy (HTTPS), GitHub Actions, Render |

More detail in [ARCHITECTURE.md](docs/ARCHITECTURE.md) and [AI_ARCHITECTURE.md](docs/AI_ARCHITECTURE.md).

---

## Getting Started

### Prerequisites

- Python **3.12+**
- MySQL **8.0+**, or Docker
- Optional: a [Gemini API key](https://aistudio.google.com/apikey) and a Twilio account

### Option 1: Docker (recommended)

```bash
git clone https://github.com/aayush-as69/civicsync.git
cd civicsync
cp env.example .env          # set SECRET_KEY and DB_PASSWORD
docker compose up -d --build
docker compose run --rm web python seed_data.py --reset   # demo data
```

Open **http://localhost:8000**.

### Option 2: Local

```bash
git clone https://github.com/aayush-as69/civicsync.git
cd civicsync
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp env.example .env

mysql -u root -p < schema.sql
mysql -u root -p terrasync < migrations/005_civicsync_core.sql
python seed_data.py --reset

flask --app app run --debug
```

Open **http://127.0.0.1:5000**.

> [!TIP]
> Upgrading an existing TerraSync database? Run only `migrations/005_civicsync_core.sql`. It adds the CivicSync tables and columns without touching existing data.

---

## Configuration

Copy `env.example` to `.env`. The main variables:

| Variable | Required | Description |
|---|:---:|---|
| `SECRET_KEY` | ✅ | Long random string used to sign sessions |
| `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME` | ✅ | MySQL connection (`DB_NAME` defaults to `terrasync`) |
| `DB_SSL` | | `true` for hosted databases that require TLS, such as TiDB Cloud |
| `DB_SSL_CA` | | Custom CA bundle path; defaults to the system bundle |
| `BOOTSTRAP_DB` | | `true` (Docker only) creates the schema and demo data on an empty database at startup |
| `FLASK_ENV`, `FLASK_DEBUG` | | Use `production` and `0` when deployed |
| `COOKIE_SECURE` | | `true` behind HTTPS |
| `CIVICSYNC_DEMO_MODE` | | `true` enables the demo role switcher; set `false` for real users |
| `GEMINI_API_KEY` | | Enables live AI triage; without it the fallback is used |
| `SMS_PROVIDER` + `TWILIO_*` | | `console` only logs OTPs; use `twilio` for real SMS |
| `S3_*` | | Durable photo storage; needed on hosts with ephemeral disks |

The full list is in [`env.example`](env.example).

---

## Deployment

### Render + TiDB Cloud (free)

This is how the live demo runs.

1. Create a free **TiDB Cloud Starter** instance (MySQL-compatible) and generate its password.
2. On **Render**, create a **Web Service** from this repo using the **Docker** runtime.
3. Set these environment variables: `SECRET_KEY`, `DB_HOST`, `DB_PORT=4000`, `DB_USER`, `DB_PASSWORD`, `DB_NAME=terrasync`, `DB_SSL=true`, `BOOTSTRAP_DB=true`, `FLASK_ENV=production`, `COOKIE_SECURE=true`.
4. Deploy. On first start, [`scripts/bootstrap_db.py`](scripts/bootstrap_db.py) loads [`schema_tidb.sql`](schema_tidb.sql) and the demo data. On every later start it does nothing.
5. Check that `GET /healthz` returns `{"status":"ok","database":"connected"}`.

### Your own server

Use `docker compose --profile https up -d --build` with `DOMAIN` set in `.env`. Caddy handles HTTPS automatically, which browsers require for the microphone and GPS.

Backups, Vercel notes and the production checklist are in [DEPLOYMENT.md](docs/DEPLOYMENT.md) and [OPERATIONS.md](docs/OPERATIONS.md).

---

## Testing

```bash
python -m pytest tests -v          # AI trust layer, AI eval dataset, MySQL integration tests
python tests/test_e2e_browser.py   # Playwright end-to-end tests (needs a running server)
```

CI runs the suite against MySQL 8 on every push and pull request. See [TESTING.md](docs/TESTING.md).

---

## Documentation

| Doc | Covers |
|---|---|
| [Architecture](docs/ARCHITECTURE.md) | System design and module boundaries |
| [Database](docs/DATABASE.md) | Schema and migrations |
| [API Reference](docs/API_REFERENCE.md) | Every endpoint |
| [AI Architecture](docs/AI_ARCHITECTURE.md) | Gemini triage, the trust layer and the fallback |
| [Security](docs/SECURITY.md) | Security model and privacy |
| [Deployment](docs/DEPLOYMENT.md) · [Operations](docs/OPERATIONS.md) | Running it in production |
| [Testing](docs/TESTING.md) | Test strategy and QA |
| [Demo Guide](docs/DEMO_GUIDE.md) | A walkthrough for presenting it |
| [Product Audit](docs/PRODUCT_AUDIT.md) · [Roadmap](docs/PRODUCT_ROADMAP.md) | Where it is and where it's going |

---

## Known Limitations

- **Ward boundaries:** The included Noida and Greater Noida ward polygons are synthetic demonstration data (`is_synthetic_boundary=TRUE`). Replace them with official municipal GIS data before real use.
- **AI and SMS:** Live triage needs `GEMINI_API_KEY` and real SMS needs `TWILIO_*`. Without them the app falls back to deterministic triage and console logging.
- **Photo storage:** Uploads go to local disk by default. On Render, Vercel and similar hosts, configure `S3_*` or photos are lost on restart.
- **Audit log:** The app never updates or deletes `audit_events`. In production, also revoke `UPDATE` and `DELETE` on that table for the app's database user.

---

## Contributing

Contributions are welcome.

1. Fork the repo and create a branch: `git checkout -b feat/your-feature`
2. Make your changes and run `python -m pytest tests`
3. Open a pull request describing what changed and why

For larger changes, open an issue first so we can discuss the approach.

---

## License

Released under the [MIT License](LICENSE).

<div align="center">

Built by [Aayush Singh](https://github.com/aayush-as69) · ⭐ Star the repo if you find it useful

</div>

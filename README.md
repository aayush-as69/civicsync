<div align="center">

# CivicSync

### Intelligence for Better Cities

An AI-assisted municipal operations platform that takes a civic complaint all the way from a citizen's report to a verified repair.

[![Live Demo](https://img.shields.io/badge/demo-live-2ea44f?style=for-the-badge&logo=render&logoColor=white)](https://civicsync-cdrs.onrender.com)
[![CI](https://img.shields.io/github/actions/workflow/status/aayush-as69/civicsync/ci.yml?branch=main&style=for-the-badge&label=CI)](https://github.com/aayush-as69/civicsync/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue?style=for-the-badge)](LICENSE)

![Python](https://img.shields.io/badge/Python_3.12-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask_3.0-000000?logo=flask&logoColor=white)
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
- [Tech Stack](#tech-stack)
- [Architecture](#architecture)
- [Getting Started](#getting-started)
- [Configuration](#configuration)
- [Usage](#usage)
- [Testing](#testing)
- [Deployment](#deployment)
- [Project Structure](#project-structure)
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

CivicSync grew out of the earlier TerraSync prototype. It keeps TerraSync's database name (`terrasync`) and redirects the old `terrasync-*.html` page URLs to the new workspaces.

---

## Try It

The demo runs on isolated sample data at **[civicsync-cdrs.onrender.com](https://civicsync-cdrs.onrender.com)**.

| Role | Login |
|---|---|
| Municipal admin | `DEMO-ADMIN` |
| Supervisor | `DEMO-SUP` |
| Field worker | `DEMO-WORK` |
| Citizen | `demo.citizen@civicsync.demo` |

All demo accounts share one demo password, which is shown on the citizen sign-in page and printed by `python seed_data.py` when it seeds a database. More demo identities are listed in the [Demo Guide](docs/DEMO_GUIDE.md).

> [!NOTE]
> The demo is on Render's free plan, so the first load after it has been idle can take up to a minute. When demo mode is on you can also use the **Switch Demo Role** menu in the top bar instead of logging in.

---

## Features

| Workspace | What it does |
|---|---|
| **Citizen Portal** `/citizen` | Multi-photo and voice reporting (English and Hindi), map pin confirmation, AI classification and duplicate check before submitting, ward detected from location, saved drafts, following and corroborating issues, verifying or reopening repairs |
| **Command Center** `/command` | Split-panel operations workspace, drill-down from City → Zone → Ward → Department → Issue → Work Order, a validated 13-state work-order state machine, worker assignment suggestions, audited SLA pause/resume/extend, duplicate merging, broadcasts, `Ctrl/Cmd + K` command palette |
| **Geospatial Intelligence** | Leaflet maps with marker clustering and heatmaps, ward boundaries, infrastructure asset layers and hotspot analytics |
| **Field Workspace** `/field` | Mobile-first task list for crews, accept/start/progress/complete actions, repair photo upload, and offline caching with conflict-aware batch sync |
| **AI Trust Center & Copilot** | Server-validated Gemini triage, a persistent `ai_decisions` log, human override tracking, and a role-scoped Copilot that answers only through parameterized SQL and asks for confirmation before acting |
| **Infrastructure Lifecycle** | Asset registry with QR tokens, preventive maintenance planner, resource tracking, a City Pulse health index and predictive risk indicators |
| **Transparency Portal** `/transparency` | Public, PII-anonymized view of incidents, ward SLA performance and department throughput |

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

## Tech Stack

| Layer | Tech |
|---|---|
| Backend | Python 3.12, Flask 3.0, Gunicorn |
| Database | MySQL 8.0, or TiDB Cloud (MySQL-compatible), via PyMySQL 1.1 |
| AI | Google Gemini (`google-genai`; `gemini-2.5-flash` with `gemini-2.5-flash-lite` fallback by default) plus a deterministic fallback |
| Auth | bcrypt, server-side sessions in MySQL, SMS OTP (console or Twilio) |
| Frontend | HTML, CSS, vanilla JavaScript, Leaflet (MarkerCluster, Leaflet.heat) |
| Storage | Local disk (`public/uploads/issues`); S3-compatible storage (AWS S3 / Cloudflare R2) via boto3 on Vercel |
| Ops | Docker, Docker Compose, Caddy (HTTPS), GitHub Actions, Render |

---

## Architecture

```mermaid
flowchart TD
    UI["Browser workspaces<br/>/ · /citizen · /command · /field · /transparency"]
    APP["Flask app factory (civicsync/)<br/>CSRF · security headers · RBAC · rate limits · request IDs"]
    BP["Blueprints<br/>auth · citizen · operations · geospatial · assets · intelligence"]
    SVC["Services<br/>workflow · SLA · audit · notifications · intelligence"]
    AI["Google Gemini (gemini_service.py)<br/>advisory triage, deterministic fallback"]
    DB[("MySQL 8 / TiDB<br/>issues · work orders · SLA · assets · audit log")]
    NOTIFY["Notifications<br/>in-app + SMS (console / Twilio)"]
    S3[("Evidence photos<br/>local disk, or S3 on Vercel")]

    UI --> APP --> BP --> SVC
    BP --> AI
    SVC --> DB
    SVC --> NOTIFY
    BP --> S3
```

Citizen `issues` (public intake, corroboration, verification) are kept separate from municipal `work_orders` (routing, assignment, SLA, resources). The ward is derived from the report's GPS location, not the citizen's home ward. More detail in [ARCHITECTURE.md](docs/ARCHITECTURE.md) and [AI_ARCHITECTURE.md](docs/AI_ARCHITECTURE.md).

---

## Getting Started

### Prerequisites

- Python **3.12+**
- MySQL **8.0+**, or Docker with Compose
- Optional: a [Gemini API key](https://aistudio.google.com/apikey), a Twilio account, and an S3-compatible bucket for Vercel deployments

### Option 1: Docker (recommended)

```bash
git clone https://github.com/aayush-as69/civicsync.git
cd civicsync
cp env.example .env          # set SECRET_KEY, DB_PASSWORD and DB_ROOT_PASSWORD
docker compose up -d --build
docker compose run --rm web python seed_data.py --reset   # demo data
```

On first start the MySQL container loads `schema.sql` and `migrations/005_civicsync_core.sql` into a fresh volume. Open **http://localhost:8000**.

### Option 2: Local

```bash
git clone https://github.com/aayush-as69/civicsync.git
cd civicsync
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp env.example .env          # set SECRET_KEY and the DB_* values for your MySQL user

mysql -u root -p < schema.sql                                   # creates the `terrasync` database
mysql -u root -p terrasync < migrations/005_civicsync_core.sql  # CivicSync tables and columns
python seed_data.py --reset                                     # demo data

flask --app app run --debug
```

Open **http://127.0.0.1:5000**. `env.example` uses a `terrasync_app` database user; create it and grant it access to `terrasync`, or point `DB_USER`/`DB_PASSWORD` at an existing user.

> [!TIP]
> Upgrading an existing TerraSync database? Run only `migrations/005_civicsync_core.sql`. It adds the CivicSync tables and columns without touching existing data. See [DATABASE.md](docs/DATABASE.md).

---

## Configuration

Copy [`env.example`](env.example) to `.env`. Settings are read in `civicsync/config.py`, `gemini_service.py` and `gunicorn.conf.py`.

| Variable | Required | Default | Description |
|---|:---:|---|---|
| `SECRET_KEY` | ✅ outside dev | dev placeholder | Long random string used to sign sessions and hash OTPs. The app refuses to start without it outside development |
| `FLASK_ENV`, `FLASK_DEBUG` | | – | `development` / `1` turns on dev mode; use `production` / `0` when deployed |
| `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME` | ✅ | `localhost`, `3306`, `terrasync_app`, –, `terrasync` | MySQL connection |
| `DB_SSL`, `DB_SSL_CA` | | `false`, system bundle | TLS for hosted databases such as TiDB Cloud |
| `COOKIE_SECURE` | | on outside dev | `true` behind HTTPS |
| `CIVICSYNC_DEMO_MODE` | | on in dev, off otherwise | Enables the isolated demo role switcher. Set `false` for real users |
| `GEMINI_API_KEY` | | – | Enables live AI triage (`GOOGLE_API_KEY` also works). Without it the fallback is used |
| `GEMINI_ENABLED` | | `true` | Turn Gemini off without removing the key |
| `GEMINI_MODEL`, `GEMINI_FALLBACK_MODEL` | | `gemini-2.5-flash`, `gemini-2.5-flash-lite` | Primary and fallback models |
| `GEMINI_TIMEOUT_SECONDS`, `GEMINI_THINKING_LEVEL` | | `25`, – | Request timeout and optional thinking level |
| `AI_AUTO_ASSIGN` | | `true` | Allow confident, civic, non-duplicate reports to be auto-routed |
| `AI_MAX_PER_CITIZEN_PER_HOUR` | | `15` | Per-citizen AI cost guard |
| `DUPLICATE_RADIUS_METERS` | | `350` | Radius for nearby duplicate candidates |
| `SMS_PROVIDER` | | `console` in dev | `console` prints OTPs to the log; `twilio` sends real SMS |
| `SMS_NOTIFICATIONS_ENABLED` | | `true` | Complaint status SMS |
| `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_FROM` / `TWILIO_MESSAGING_SERVICE_SID` | | – | Twilio credentials and sender |
| `S3_BUCKET`, `S3_REGION`, `S3_ENDPOINT_URL`, `S3_ACCESS_KEY_ID`, `S3_SECRET_ACCESS_KEY`, `S3_PUBLIC_BASE_URL` | | – (`S3_REGION=auto`) | Object storage for photos. Used only when running on Vercel (`VERCEL=1`), where it is required for uploads |
| `BOOTSTRAP_DB` | | `false` | Docker image only: create the schema and demo data on an empty database at startup |
| `BOOTSTRAP_SCHEMA_FILE`, `BOOTSTRAP_SEED` | | `schema_tidb.sql`, `true` | Schema file and seeding used by `scripts/bootstrap_db.py` |
| `PORT`, `WEB_CONCURRENCY`, `GUNICORN_THREADS`, `GUNICORN_TIMEOUT`, `FORWARDED_ALLOW_IPS` | | `8000`, `2`, `4`, `90`, `*` | Gunicorn settings |
| `DB_ROOT_PASSWORD`, `DOMAIN`, `WEB_BIND` | | –, –, `0.0.0.0` | `docker-compose.yml` only: MySQL root password, Caddy HTTPS domain and the web port bind address |

---

## Usage

| URL | Who it is for |
|---|---|
| `/` | Landing page |
| `/citizen/login`, `/citizen` | Citizen sign-in and portal |
| `/staff/login`, `/command` | Staff sign-in and Command Center (`/admin/login` and `/admin` are aliases) |
| `/field` | Field crew workspace |
| `/transparency` | Public transparency portal |
| `/healthz` | Health check: `200` with `"database":"connected"`, or `503` when the database is unreachable |

The JSON API lives under `/api/*` and is documented in [API_REFERENCE.md](docs/API_REFERENCE.md).

Maintenance commands (run with the same `.env`):

```bash
flask --app app cleanup-otps     # delete expired OTP codes
flask --app app run-sla-sweep    # record SLA escalations for overdue work orders
flask --app app db-status        # list applied migrations
```

---

## Testing

```bash
pip install pytest playwright
python -m pytest tests -v          # AI trust layer, AI eval dataset, MySQL integration tests
```

The MySQL integration tests use the `DB_*` settings and skip themselves when the database is unreachable, so seed a database first (`python seed_data.py --reset`) to run them.

The Playwright end-to-end suite needs a running, seeded server (it targets `CIVICSYNC_E2E_URL`, default `http://127.0.0.1:5055`):

```bash
playwright install chromium
python -c "import app; app.app.run(host='127.0.0.1', port=5055)" &
python tests/test_e2e_browser.py
```

[GitHub Actions](.github/workflows/ci.yml) runs on every push to `main` and every pull request: it loads `schema.sql` and migration 005 into a MySQL 8 service, seeds demo data, runs pytest and then the Playwright suite. See [TESTING.md](docs/TESTING.md).

---

## Deployment

The repository has a `Dockerfile` but no `render.yaml` or `vercel.json`; hosting services are configured in their dashboards.

### Render + TiDB Cloud (free)

This is how the live demo runs.

1. Create a free **TiDB Cloud Starter** instance (MySQL-compatible) and generate its password.
2. On **Render**, create a **Web Service** from this repo using the **Docker** runtime.
3. Set these environment variables: `SECRET_KEY`, `DB_HOST`, `DB_PORT=4000`, `DB_USER`, `DB_PASSWORD`, `DB_NAME=terrasync`, `DB_SSL=true`, `BOOTSTRAP_DB=true`, `FLASK_ENV=production`, `COOKIE_SECURE=true`. For a public demo with the role switcher, also set `CIVICSYNC_DEMO_MODE=true` (it is off by default in production).
4. Deploy. On first start, [`scripts/bootstrap_db.py`](scripts/bootstrap_db.py) loads [`schema_tidb.sql`](schema_tidb.sql) and the demo data. On every later start it does nothing.
5. Check that `GET /healthz` returns `{"status":"ok","database":"connected"}`.

### Your own server

Use `docker compose --profile https up -d --build` with `DOMAIN` set in `.env` (and `WEB_BIND=127.0.0.1` so port 8000 is only reachable through Caddy). Caddy handles HTTPS automatically, which browsers require for the microphone and GPS.

Backups, Vercel notes and the production checklist are in [DEPLOYMENT.md](docs/DEPLOYMENT.md), [VERCEL_DEPLOYMENT.md](VERCEL_DEPLOYMENT.md) and [OPERATIONS.md](docs/OPERATIONS.md).

---

## Project Structure

```
civicsync/
├── app.py                    # WSGI entry point (app:app)
├── civicsync/
│   ├── __init__.py           # app factory, page routes, health check, CLI commands
│   ├── config.py             # settings and domain constants
│   ├── db.py                 # MySQL connections and transactions
│   ├── security.py           # sessions, CSRF, RBAC, rate limits, uploads
│   ├── routes/               # auth, citizen, operations, geospatial, assets, intelligence
│   └── services/             # workflow, sla, audit, notifications, intelligence
├── gemini_service.py         # Gemini triage, validation and fallback
├── public/                   # HTML workspaces, CSS and JavaScript
├── migrations/               # 001–005 SQL migrations
├── schema.sql                # base MySQL schema (includes 001–004)
├── schema_tidb.sql           # full fresh-install schema for TiDB Cloud
├── seed_data.py              # demo data
├── scripts/bootstrap_db.py   # first-start schema + seed for hosted databases
├── tests/                    # unit, AI eval, MySQL integration and Playwright tests
├── docs/                     # documentation and screenshots
├── Dockerfile · docker-compose.yml · Caddyfile · gunicorn.conf.py
└── .github/workflows/ci.yml
```

---

## Documentation

| Doc | Covers |
|---|---|
| [Docs index](docs/README.md) | Map of all documentation |
| [Setup](docs/SETUP.md) | Local and Docker setup |
| [Architecture](docs/ARCHITECTURE.md) | System design and module boundaries |
| [Database](docs/DATABASE.md) | Schema and migrations |
| [API Reference](docs/API_REFERENCE.md) · [API overview](docs/API.md) | Every endpoint, plus auth and access rules |
| [AI Architecture](docs/AI_ARCHITECTURE.md) · [AI](docs/AI.md) · [Gemini setup](GEMINI_SETUP.md) | Gemini triage, the trust layer and the fallback |
| [Security](docs/SECURITY.md) | Security model and privacy |
| [Deployment](docs/DEPLOYMENT.md) · [Vercel](VERCEL_DEPLOYMENT.md) · [Operations](docs/OPERATIONS.md) | Running it in production |
| [Testing](docs/TESTING.md) | Test strategy and QA |
| [Demo Guide](docs/DEMO_GUIDE.md) | A walkthrough for presenting it |
| [Product Audit](docs/PRODUCT_AUDIT.md) · [Roadmap](docs/PRODUCT_ROADMAP.md) | Where it is and where it's going |

---

## Known Limitations

- **Ward boundaries:** The included Noida and Greater Noida ward polygons are synthetic demonstration data (`is_synthetic_boundary=TRUE`). Replace them with official municipal GIS data before real use.
- **AI and SMS:** Live triage needs `GEMINI_API_KEY` and real SMS needs `TWILIO_*`. Without them the app falls back to deterministic triage and console logging.
- **Photo storage:** Outside Vercel, uploads always go to local disk (`public/uploads/issues`; a named volume under Docker Compose). The `S3_*` settings are only used when `VERCEL=1`, so on hosts with ephemeral disks such as Render's free plan, uploaded photos are lost when the service restarts.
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

Built by [Aayush Singh](https://github.com/aayush-as69) · Star the repo if you find it useful

</div>

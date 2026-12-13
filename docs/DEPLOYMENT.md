# CivicSync — Deployment Guide

## Prerequisites
- Python 3.12+
- MySQL 8.0+ or TiDB Cloud (MySQL-compatible)
- Optional: Docker & Docker Compose, Google Gemini API key, Twilio account, S3-compatible object storage (Vercel only)

The repository ships a `Dockerfile`, `docker-compose.yml`, `Caddyfile` and `gunicorn.conf.py`. There is no `render.yaml` or `vercel.json`; hosted services are configured in their dashboards.

## Local Installation
```bash
cp env.example .env
# Edit .env with SECRET_KEY, DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME
pip install -r requirements.txt
mysql -u root -p < schema.sql
mysql -u root -p terrasync < migrations/005_civicsync_core.sql
# Upgrading an existing TerraSync database? Run only migrations/005_civicsync_core.sql.
python seed_data.py --reset
flask --app app run --debug
```

## Production Configuration
1. Set `FLASK_ENV=production`, `FLASK_DEBUG=0`, a strong random `SECRET_KEY`, and `COOKIE_SECURE=true` behind HTTPS. The app refuses to start outside development without a real `SECRET_KEY`.
2. Leave `CIVICSYNC_DEMO_MODE` unset or `false` for real users (it defaults to off outside development). Enable it only for an isolated public demo.
3. Plan photo storage. Outside Vercel, evidence photos are always written to `public/uploads/issues` on local disk, so mount persistent storage there (Docker Compose uses the `uploads` volume). The `S3_*` settings (`S3_BUCKET`, `S3_ACCESS_KEY_ID`, `S3_SECRET_ACCESS_KEY`, `S3_PUBLIC_BASE_URL`, `S3_REGION`, `S3_ENDPOINT_URL`) are used only when `VERCEL=1`.
4. For real OTPs set `SMS_PROVIDER=twilio` with `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN` and `TWILIO_FROM` or `TWILIO_MESSAGING_SERVICE_SID`. Outside development there is no default SMS provider.
5. Hosted databases that require TLS: set `DB_SSL=true` (and `DB_SSL_CA` if the system CA bundle is not suitable).

## Docker (single server)
```bash
docker compose up -d --build
docker compose run --rm web python seed_data.py --reset   # optional demo data
```
The web container runs Gunicorn (`gunicorn -c gunicorn.conf.py app:app`) on port 8000 as a non-root user, with uploads on a named volume. Gunicorn reads `PORT`, `WEB_CONCURRENCY` (default 2), `GUNICORN_THREADS` (4), `GUNICORN_TIMEOUT` (90 s) and `FORWARDED_ALLOW_IPS` (`*`).

For public HTTPS, point a domain at the server, set `DOMAIN` and `WEB_BIND=127.0.0.1` in `.env`, and run:
```bash
docker compose --profile https up -d --build
```
Caddy obtains certificates automatically. Browsers require HTTPS for microphone and GPS access.

## Render + TiDB Cloud
1. Create a TiDB Cloud Starter instance and generate its password.
2. Create a Render **Web Service** from this repository with the **Docker** runtime.
3. Set `SECRET_KEY`, `DB_HOST`, `DB_PORT=4000`, `DB_USER`, `DB_PASSWORD`, `DB_NAME=terrasync`, `DB_SSL=true`, `BOOTSTRAP_DB=true`, `FLASK_ENV=production` and `COOKIE_SECURE=true` (plus `CIVICSYNC_DEMO_MODE=true` for a public demo).
4. On start, the container runs `scripts/bootstrap_db.py` when `BOOTSTRAP_DB=true`: if the `work_orders` table is missing it applies `schema_tidb.sql` (override with `BOOTSTRAP_SCHEMA_FILE`) and seeds demo data (skip with `BOOTSTRAP_SEED=false`). Once the schema exists it does nothing. A bootstrap failure is logged and the app starts anyway.
5. Render's disk is ephemeral and the app only uses S3 on Vercel, so uploaded photos do not survive a restart of a free Render service (attach a persistent disk at `/app/public/uploads` on a paid plan if they must).

## Vercel
See [VERCEL_DEPLOYMENT.md](../VERCEL_DEPLOYMENT.md). On Vercel (`VERCEL=1`) photo uploads require the `S3_*` settings.

## Verification
- `GET /healthz` returns `200` with `{"status":"ok","service":"civicsync","database":"connected",...}`, or `503` with `"database":"unreachable"`.
- Sign in as a citizen and as staff, submit a report with a photo, and confirm the photo URL loads.
- `flask --app app db-status` lists the applied migrations.

## Backup & Restoration
- Back up MySQL nightly, e.g. `mysqldump --single-transaction --routines terrasync > backup.sql` (use your `DB_NAME`).
- Back up the uploaded evidence directory (`public/uploads/`, or the `uploads` Docker volume) or enable S3 bucket versioning.
- Test restoration into a staging database and verify `flask --app app db-status`.
- Revoke `UPDATE` and `DELETE` on `audit_events` for the application's database user.

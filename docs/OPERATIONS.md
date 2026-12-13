# CivicSync Operations

## Database

Fresh installations use `schema.sql` followed by `migrations/005_civicsync_core.sql` (or `schema_tidb.sql` on TiDB Cloud). Existing databases apply the numbered migration files in order. Keep `schema.sql`, `schema_tidb.sql` and the migrations synchronized when adding new workflow or AI fields. Every connection runs in UTC (`SET time_zone = '+00:00'`).

## Maintenance commands

Run these with the production `.env` loaded (for Docker: `docker compose run --rm web flask --app app <command>`):

| Command | What it does |
|---|---|
| `flask --app app cleanup-otps` | Deletes expired citizen and staff OTP codes |
| `flask --app app run-sla-sweep` | Runs the SLA escalation sweep and records escalations for overdue work orders |
| `flask --app app db-status` | Lists applied migrations from `schema_migrations` and the migration files present |

Schedule `cleanup-otps` and `run-sla-sweep` (for example with cron) if you need them to run regularly; the app does not schedule them itself.

## Monitoring

- `GET /healthz` reports database connectivity (`503` when unreachable) and whether Gemini is configured. Point uptime checks at it.
- Every response carries an `X-Request-ID` header (taken from the request when supplied), and each `/api/*` call is logged with its status, duration and request ID. Gunicorn writes access and error logs to stdout/stderr.

## AI operations

Monitor AI success/failure status, review rate, fallback usage, duplicate signals and per-citizen AI usage; the AI Trust Center (`/api/ai/trust-center`) summarizes the `ai_decisions` log. A sudden increase in fallback or failed analyses can indicate provider, quota, configuration or prompt/schema problems.

## SMS operations

Development uses the console provider by default (OTPs are printed to the log). Outside development `SMS_PROVIDER` must be set explicitly. Live Twilio operation requires credentials and the applicable India sender/template registration. SMS is best-effort and should not roll back complaint creation or status transitions; the `sms_log` table records each attempt.

## Seed data

Seeded data is for demos. Use `python seed_data.py --reset` for a clean repeatable demo state. Never use demo passwords or seeded accounts in a production database.

## Incident response

If an API key or credential is exposed, rotate it immediately, remove it from tracked files/logs, review recent access, replace the affected environment configuration and rerun relevant tests.

If Gemini behaves unexpectedly, set `GEMINI_ENABLED=false` or `AI_AUTO_ASSIGN=false` while investigating; complaints continue through the human-review path.

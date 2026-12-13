# CivicSync Setup

## Requirements

- Python 3.12+
- MySQL 8.0+ (or Docker with Compose)
- Optional: Gemini API key, Twilio account for live SMS, S3-compatible bucket for durable photos

## Local setup

macOS / Linux:

~~~bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp env.example .env
mysql -u root -p < schema.sql
mysql -u root -p terrasync < migrations/005_civicsync_core.sql
python seed_data.py --reset
flask --app app run --debug
~~~

Windows Command Prompt:

~~~cmd
python -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
copy env.example .env
mysql -u root -p < schema.sql
mysql -u root -p terrasync < migrations\005_civicsync_core.sql
python seed_data.py --reset
flask --app app run --debug
~~~

Open http://127.0.0.1:5000.

## Environment

Edit `.env` (copied from `env.example`):

- `SECRET_KEY`: any value works in development; a long random value is required outside development.
- `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`: `env.example` expects a `terrasync_app` user on the `terrasync` database. Create that user, or use an existing MySQL user.
- `GEMINI_API_KEY`: enables live Gemini analysis. Without it the deterministic fallback is used.
- `SMS_PROVIDER=console`: OTPs are printed to the Flask console in development.
- `CIVICSYNC_DEMO_MODE=true`: shows the demo role switcher (on by default in development).

The full variable list is in the [README](../README.md#configuration).

## Database

- **Fresh install:** `schema.sql` (base tables, already including migrations 001–004) followed by `migrations/005_civicsync_core.sql`.
- **Existing TerraSync database:** apply any missing numbered migrations in order; `005` is idempotent and backfills existing issues into work orders.
- **TiDB Cloud / hosted MySQL without stored procedures:** use `schema_tidb.sql`, which combines `schema.sql` and migration 005. `scripts/bootstrap_db.py` applies it automatically when `BOOTSTRAP_DB=true` in the Docker image.

Check applied migrations with `flask --app app db-status`. See [DATABASE.md](DATABASE.md).

## Seed data

~~~bash
python seed_data.py          # add demo data
python seed_data.py --reset  # wipe and re-create demo data
~~~

The script prints the demo staff codes, the demo citizen and the shared demo password when it finishes. Seeded credentials are for local demonstration only.

## Docker

~~~bash
cp env.example .env          # set SECRET_KEY, DB_PASSWORD and DB_ROOT_PASSWORD
docker compose up -d --build
docker compose run --rm web python seed_data.py --reset
~~~

The MySQL container loads `schema.sql` and migration 005 the first time its volume is created. The app is served by Gunicorn on http://localhost:8000. For public HTTPS (needed for microphone and GPS access), set `DOMAIN` and `WEB_BIND=127.0.0.1` in `.env` and run `docker compose --profile https up -d --build`.

A successful Docker build does not prove cloud deployment readiness.

# CivicSync — Database Schema & Migrations

## Engine & Timezone
- **Database:** MySQL 8.0 (`PyMySQL`, `DictCursor`)
- **Timezone:** Every connection forces `SET time_zone = '+00:00'` so timestamps, OTP expirations, and SLA windows are evaluated consistently in UTC.

## Core Entities
- **Geography & Org:** `zones`, `wards` (including `center_lat`, `center_lng`, `boundary_geojson`, `is_synthetic_boundary`), `departments`, `issue_categories`.
- **Actors & Auth:** `citizens`, `citizen_notification_prefs`, `staff` (`field_worker`, `supervisor`, `dept_head`, `municipal_admin`, `auditor`, `contractor`, `urban_planner`), `sessions`, `citizen_otp_codes`, `staff_otp_codes`, `auth_rate_limits`.
- **Civic Intake & Community:** `issues`, `issue_evidence`, `issue_status_history`, `issue_votes`, `issue_followers`, `issue_comments`, `issue_reopenings`, `citizen_drafts`.
- **Work Order Execution:** `work_orders`, `work_order_issues`, `work_order_history`, `work_order_resources`, `saved_filters`.
- **Infrastructure & SLA:** `infrastructure_assets` (with `qr_token`), `maintenance_schedules`, `sla_policies`, `escalations`, `resources`, `contractors`.
- **AI, Audit & Comms:** `ai_decisions`, `audit_events`, `notifications`, `broadcasts`, `sms_log`, `schema_migrations`.

## Schema files
| File | Use |
|---|---|
| `schema.sql` | Base TerraSync schema (creates the `terrasync` database; already includes migrations 001–004) |
| `migrations/005_civicsync_core.sql` | CivicSync tables and columns; run after `schema.sql` on a fresh install |
| `schema_tidb.sql` | Single fresh-install file for TiDB Cloud, generated from `schema.sql` + migration 005; used by `scripts/bootstrap_db.py` |

## Migrations
| Migration | Adds |
|---|---|
| `001_gemini_ai.sql` | Gemini analysis columns on `issues` |
| `002_verified_status.sql` | `Verified` status in the KPI views |
| `003_sms_log.sql` | `sms_log` table |
| `004_ai_review_guard.sql` | `ai_status`, `ai_needs_review`, `ai_duplicate_confidence` |
| `005_civicsync_core.sql` | Zones, ward geometry, work orders, evidence, community tables, assets, SLA, AI decisions, audit, notifications, `schema_migrations` |

Fresh databases: `schema.sql` then `005_civicsync_core.sql` (Docker Compose and CI do exactly this). Existing TerraSync databases: apply any missing migrations in order. Migration `005` is idempotent and backfills existing issues into `work_orders`, `work_order_issues`, and `issue_evidence`. `flask --app app db-status` lists applied migrations.

# CivicSync API Overview

This page covers the conventions every endpoint shares. The full endpoint list is in [API_REFERENCE.md](API_REFERENCE.md); request and response shapes are defined by the route handlers in `civicsync/routes/` and the frontend calls in `public/`.

## API boundary

The browser talks to Flask over HTTP with JSON (and multipart for photo uploads). All JSON endpoints live under `/api/*`; HTML workspaces are served from `/`, `/citizen`, `/command`, `/field` and `/transparency`. Authentication, authorization and workflow validation happen server-side.

## Blueprints

| Blueprint | File | Areas |
|---|---|---|
| `auth` | `civicsync/routes/auth.py` | Citizen OTP / email auth, staff login + OTP, demo role switching |
| `citizen` | `civicsync/routes/citizen.py` | Reference data, report preview and submission, community feed, votes, follows, comments, verify / reopen, drafts, public stats |
| `operations` | `civicsync/routes/operations.py` | Command Center KPIs, work orders, SLA, merges, staff settings, broadcasts, saved filters, search, field tasks and offline sync |
| `geospatial` | `civicsync/routes/geospatial.py` | Ward boundaries, map issues, nearby issues, hotspot analytics, location correction |
| `assets` | `civicsync/routes/assets.py` | Infrastructure assets, QR lookup, inspections, maintenance schedules, resources |
| `intelligence` | `civicsync/routes/intelligence.py` | AI Trust Center and overrides, City Pulse, predictive risk, Copilot, audit events, notifications |

## Authentication

- **Citizens** sign in with an SMS OTP (`/api/citizen/send-otp`, `/api/citizen/verify-otp`) or email + password (`/api/citizen/register`, `/api/citizen/login-email`). The session cookie is `HttpOnly`, `SameSite=Lax` and lasts 30 days.
- **Staff** sign in with employee code + password (`/api/staff/login`), always followed by an SMS OTP step (`/api/staff/verify-otp`; in development the code is also returned as `dev_otp`). The session cookie is `HttpOnly`, `SameSite=Strict` and lasts 12 hours.
- Sessions are stored server-side in the `sessions` table. `Secure` cookies are on outside development (or with `COOKIE_SECURE=true`).
- `GET /api/demo/roles` and `POST /api/demo/switch` exist only while `CIVICSYNC_DEMO_MODE` is on.

## CSRF

Mutating `/api/*` requests that carry a session cookie must either send an `X-CSRF-Token` header that matches the `civicsync_csrf` cookie, or come from the same origin (`Origin` / `Referer` host equals the request host). Requests with neither header are refused if they use a form or `text/plain` content type. Failures return `403`.

## Roles

Canonical staff roles: `field_worker`, `supervisor`, `dept_head`, `municipal_admin`, `auditor`, `contractor`, `urban_planner` (legacy aliases `field_officer` and `super_admin` are still accepted). Field workers and contractors only see their assigned work orders; department heads are scoped to their department; citizens can only verify or reopen their own reports.

## Errors

Errors are JSON objects with an `error` message, for example `401 {"error": "Authentication required"}` or `403 {"error": "Insufficient permissions for this action"}`. Rate-limited auth endpoints return `429`.

## Work-order states

Citizen reports (`issues`) are linked to municipal `work_orders`, which follow a validated state machine (`civicsync/services/workflow.py`):

```text
Reported → Under Review → Accepted → Assigned → In Progress → Awaiting Verification → Resolved
plus: Blocked, Escalated, Reopened, Duplicate, Rejected, Cancelled
```

Invalid jumps are rejected. Citizens see a simplified status derived from the work order: `Reported`, `Under Review`, `Acknowledged`, `InProgress`, `Resolved` (awaiting their verification), `Verified`, `Reopened`, `Duplicate` or `Rejected`.

## Health

`GET /healthz` returns `{"status": "ok", "service": "civicsync", "database": "connected", "ai_configured": true|false}` with `200`, or `"status": "degraded"` / `"database": "unreachable"` with `503`.

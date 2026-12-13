# CivicSync Documentation

Technical documentation for CivicSync (formerly TerraSync), the Gemini-assisted municipal operations platform. Start with the [project README](../README.md) for a quick start.

## Documentation map

| Document | Purpose |
|---|---|
| [SETUP.md](SETUP.md) | Local, Docker and environment setup |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Application structure, work-order model and design principles |
| [DATABASE.md](DATABASE.md) | Schema files, entities and migrations |
| [API_REFERENCE.md](API_REFERENCE.md) | Every HTTP endpoint, grouped by area |
| [API.md](API.md) | API conventions: sessions, CSRF, roles and work-order states |
| [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md) | Gemini sandbox, AI capabilities and the Trust Center |
| [AI.md](AI.md) | Gemini validation, confidence gating and fallback behaviour |
| [../GEMINI_SETUP.md](../GEMINI_SETUP.md) | Turning Gemini on and confirming it is running |
| [SECURITY.md](SECURITY.md) | Authentication, CSRF, uploads, RBAC and privacy |
| [TESTING.md](TESTING.md) | Unit, AI eval, MySQL integration and Playwright tests |
| [DEPLOYMENT.md](DEPLOYMENT.md) | Docker, Render + TiDB Cloud, production checklist and backups |
| [../VERCEL_DEPLOYMENT.md](../VERCEL_DEPLOYMENT.md) | Deploying the Flask app on Vercel |
| [OPERATIONS.md](OPERATIONS.md) | Database, maintenance commands, AI, SMS and incident procedures |
| [DEMO_GUIDE.md](DEMO_GUIDE.md) | Demo accounts and the flagship end-to-end walkthrough |
| [PRODUCT_AUDIT.md](PRODUCT_AUDIT.md) | Phase 0 audit of the TerraSync baseline (historical record) |
| [PRODUCT_ROADMAP.md](PRODUCT_ROADMAP.md) | Product and engineering roadmap |
| [screenshots/](screenshots/) | Screenshots used in the README |

## Core design principle

Gemini is an advisory analysis layer. It never receives a database write capability. Flask validates the model response, applies confidence and duplicate gates, and decides whether the ticket can be auto-routed or must go to a human queue.

## Source-of-truth rule

The implementation and tests are authoritative. Documentation must not claim live Twilio, cloud deployment, Hinglish recognition, distributed agents or production authentication unless those paths have been verified in the current environment.

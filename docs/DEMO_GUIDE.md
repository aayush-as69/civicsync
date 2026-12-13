# CivicSync — Interactive Demo Guide

## Isolated Demo Sandbox
When `CIVICSYNC_DEMO_MODE=true` (enabled in local development), CivicSync provides an isolated Demo Role Switcher bar across all workspaces. Demo accounts use `DEMO-*` employee codes and `demo.citizen@civicsync.demo`.

### Available Demo Accounts

All demo accounts share one demo password. `python seed_data.py --reset` prints it when it finishes, and the citizen sign-in page also shows it. Staff sign-in is followed by an OTP step; in development the code is printed to the console.

| Role | Identifier | Default Workspace |
|---|---|---|
| Citizen | `demo.citizen@civicsync.demo` | `/citizen` |
| Municipal Admin | `DEMO-ADMIN` | `/command` |
| Department Supervisor | `DEMO-SUP` | `/command` |
| Department Head | `DEMO-HEAD` | `/command` |
| Field Worker (Electrical) | `DEMO-WORK` | `/field` |
| Field Worker (Roads) | `DEMO-WORK2` | `/field` |
| Auditor | `DEMO-AUDIT` | `/command` |
| Contractor | `DEMO-CONTR` | `/command` |

## Flagship End-to-End Walkthrough
1. Open `/` and click **Launch Interactive Demo** → **Citizen Portal** (home ward: Sector 18, Noida).
2. In `/citizen`, click the map inside **Sector 62, Noida**, enter `"Damaged streetlight pole"`, attach a photo, and click **Analyze & Check Duplicates**. Observe jurisdiction resolves to **Sector 62, Noida** (not Sector 18) and nearby duplicates are checked.
3. Click **Confirm & Submit Report** to generate `TS-*` and `WO-*`.
4. Switch role via the Demo Switcher to **DEMO-ADMIN** (`/command`). Open **Operations Workspace**, select the new work order, review the **AI Decision Inspector** and **Recommended Workers**, and assign **Rohan Tiwari (DEMO-WORK)**.
5. Switch role to **DEMO-WORK** (`/field`). Click **Accept Task**, **Start Work**, enter completion notes + repair photo, and click **Submit Repair Evidence**.
6. Switch back to **Citizen Portal**, open **My Reports**, compare **Before / After** photos, and click **Confirm Resolution** (or **Reopen Complaint**).
7. Verify updates in **Command Overview**, **Geospatial Intelligence**, **AI Trust Center**, **City Pulse**, and **Audit Log**.

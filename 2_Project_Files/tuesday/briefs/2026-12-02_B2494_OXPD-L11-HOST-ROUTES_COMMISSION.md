# COMMISSION B2494 (Tuesday s365, 2026-12-02): draft the kit for build seat X201, OXPd lane L11: the server's host routes for the landed v2 app pages and the per-device profile choice

**You are a read-only drafter.** Read `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` whole first; it binds you. Write ONLY: the kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2494_SEAT-X201_oxpd2-l11-host-routes.md`, its REQUIRED `.measured` sidecar (`python3 -I /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>`, filled, exit 0), your report `..._B2494_DRAFTER-REPORT.md` (first line `STARTABLE: YES` or `STARTABLE: NO <why>`), scratch under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s365/d2494/`. `<OXPd_2>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<T>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`. Model: Opus. Time box about 90 minutes.

## Scope (pointers from Tuesday's handover; re-read each at source)
- The panel plan `<T>/2026-12-02_B2474_PANEL-PAGES-PLAN.md` (read whole) names lane L11: host routes so the server serves the v2 pages that landed tonight (PRs 133-137 on `origin/main` 068c15e87e9a376eaae860899b9b2bfa846cebe4: States, Mailflow, OneDrive round 1, Teams, SharePoint) and the per-device profile choice (Compact/Standard/Large). Tuesday's handover says the Jira ticket is OXPD2-92 (a pointer: confirm by GET with the project's own `.env`, read-only; if another ticket holds L11, name it).
- Tuesday's 21:11 board line told Kam the server "still serves the current pages until L11". Read the server's route table at main to confirm what it serves today, with file:line.
- Gate findings that touch routing: B2486 M-1 (the `/panel/..` link rule) is being fixed in lane B2493/X200; do NOT fix it here, but name whether your routes depend on it.

## What the kit must carry
The route table to add (path, page, profile source), how the profile is chosen per device (from what the printer reports or a config; source it; a Q-slot with a default if the design 02/03 does not say), cells for each route including refusal of unknown paths and of paths escaping `/panel/`, a by-program census of landed cells pinning the OLD route answers (grep the landed tests for every route literal you change), mutants, hosted3 PASS step, `-p:NuGetAudit=false` on every restore/build, heavy-runner lines as the newest OXPd kits (form: `<T>/2026-12-02_B2481D_SEAT-X198_oxpd2-panel-states-v2.md`). No device run (the M577 is not in this lane).

## Partition
Files: the server project's host/route files and their tests (name them exactly). Lanes beside: B2492/X199 (Lab PrintTests, Server CompositionCellTests only), B2493/X200 (`src/Datasec.Suite.Panel/**` shell, style, States). If your set overlaps either, STOP and say which file in the report.

## Binding lines
No `cd`; quote every path. Every recursive search under `<OXPd_2>` carries `--exclude-dir=Source_Documents --exclude-dir=3_Access_Keys --exclude-dir=4_Credentials`. Never type a clock. GETs only on GitHub and Jira at drafting. No Chrome. Pane `Datasec/OXPd2-X201`. Q-slots each with a default.

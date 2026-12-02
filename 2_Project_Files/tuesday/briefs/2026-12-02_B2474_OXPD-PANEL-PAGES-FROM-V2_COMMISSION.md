# COMMISSION B2474 (Tuesday s363, 2026-12-02): plan the OXPd panel-page build from the approved v2 screens, and draft the first kit

**You are a read-only planner and drafter.** Read `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` whole first; it binds you. Write ONLY: the plan `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2474_PANEL-PAGES-PLAN.md`, the first kit `..._B2474_SEAT-X192_<short-name>.md` with its REQUIRED `.measured` sidecar (`python3 -I /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>`, filled, exit 0) IF a lane is startable today, your report `..._B2474_DRAFTER-REPORT.md` (first line `STARTABLE: YES` or `STARTABLE: NO <why>`), scratch under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s363/d2474/`. `<OXPd_2>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`. Model: Opus (the project's `CLAUDE.md:7`). Time box about 75 minutes.

## The authority (live board, verbatim)
Kam, 2026-12-02 15:53:03, card `datasec-oxpd-v2-screens-gate-b-1202`: "a — Approve the v2 screens for build". Option a's detail: "Build starts from these pages, phase-2 screens included in the design but not built first; sizes stay provisional until the M577 is measured." Standing: OXPd first until Christmas, as many agents as the code partition allows (`/Volumes/Datasec_DEV/TUESDAY/0_Brain/tasks/EXPIRING-GRANTS.md` line 18).

## Read first (at source; cite lines)
- The approved screens: `<OXPd_2>/1_Project_Definition/Panel_Screens_v2/` (`01_Panel_Screens_v2.md` whole, `FOR-KAM.md`, `screens.tsv` (NOTE gate B2469 F1: its `target_min_px` and `text_min_px` columns are SWAPPED in all rows; never take a size from it), `prototype/` as the page source). Gate `tuesday/briefs/2026-12-02_B2469_verify/VERDICT.md`.
- The plans: `tuesday/briefs/2026-11-27_B2154_OXPD-WORKING-COPY-PLAN.md` and `2026-11-27_B2156_OXPD-ALL-APPS-BY-CHRISTMAS.md` (panel pages were planned from Thu 10 Dec, after the host and the panel shell; per-app panel test projects `tests/Datasec.Suite.Panel.<App>.Tests`, line 122).
- What main holds NOW (GitHub GET only, main `43e854cbb0e735aea5a50206a75c16209e7bf681` or later): the panel project(s), the host, any page or shell code, the test projects, `ci.yml`'s FLOOR and lock rules; the project's `CLAUDE.md`, `BACKLOG.md` owed lines 137/138 (the scaffold and wave lock), the newest OXPd records (C-entries through the newest).
- The newest landed OXPd kit for the form: `tuesday/briefs/2026-12-02_B2435E_SEAT-X184_oxpd2-ol12-c1-print-reconcile.md` (HEAVY, MUTANTS, COMPILE FIRST, G2 gate, PRIOR-WORK CHECK).

## What the plan answers
1. Which screens are first release (not P2: T4, M4, M5, C7) and which app each belongs to; which of them can be built NOW on main as it stands (what the panel shell and host provide today, MEASURED), and which wait on infrastructure (name the missing piece and its ticket).
2. Disjoint lanes by DIRECTORY (one app per lane where possible), each with its owned paths, test project, the lock it needs, and a size; the foreseeable breach between lanes named from both sides.
3. How a page is checked against its approved screen without Chrome (Kam's Chrome is bounded today: one command, `timeout 60`, own profile, never a relaunch loop; prefer static checks: structure, tokens, text, sizes in px against the mm table of the document).
4. Which Jira OXPD2 tickets hold this work (search first; propose new tickets only as a records-kit item, never filed by you).
5. If at least one lane is startable today: draft its kit (seat X192) in the B2435E form; else say exactly what blocks it and the smallest lane that removes the block.

## Binding lines
No `cd`; quote every path. Every recursive search under `<OXPd_2>` carries `--exclude-dir=Source_Documents --exclude-dir=3_Access_Keys --exclude-dir=4_Credentials`. Never type a clock. GETs only on GitHub and Jira. No Chrome, no device, no Azure. Live OXPd work at commissioning: PR 129 (SharePoint) and PR 130 (Jobs print reconcile) waiting to land; drafters B2472 (M577 CA certificate, device only) and B2473 (records) in session; no OXPd cockpit pane. Name your lanes' partition against those.

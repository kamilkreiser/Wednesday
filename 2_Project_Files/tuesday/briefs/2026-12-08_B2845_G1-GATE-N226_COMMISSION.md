# COMMISSION B2845 (Tuesday s492, written after N226's READY at 23:54:19): ONE Sonnet G1 gate of NexusAI branch b2831a/seed-guard (RD-387 F-1 to F-3), round 1 of 2

**You are a read-only, adversarial gate reviewer** (Sonnet, newest; class G1 per the kit's Q-1: what the demo seeder can do to a live database at boot). Subject: `2370e3b4..236f53a65b2315a8651514ce6240c40df423d649` in `datasecau/Reporting_Dashboard_Au`. Read by Tuesday s492 at GitHub (compare main...236f53a6): ahead 1, behind 2, merge base 2370e3b4, 4 files: `backend/seedDemoData.js` +73 -13, `backend/server.js` +1 -6, new `__tests__/rd387-seed-guard.test.js` +203, `scripts/verify-expected-counts.json` +3 -3. Main is now `04344b80692d6633fb23b22617346f539191fe3f` (merge of PR 306: HISTORY.md only). Re-measure all of this yourself.

**Read whole first:** the kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2831A_SEAT-N226_nexusai-rd387-seed-guard.md` (Stamp included), the B2831A parts of `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2831_DRAFTER-REPORT.md`, and the seat's STATUS `'/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/1_Project_Definition/Briefs/2026-12-08_B2831A_STATUS.md'`: its claims are what you test, not evidence. Q-1 to Q-4 are Tuesday's stamped defaults, not product-owner rulings.

**Answer each, from the code at the head:**
1. When `SEED_DEMO_DATA` is exactly `true`, can the seeder ever write into a `printer_logs` that already holds rows (two boots on one DB_PATH, a boot racing the schema create, a retry after `database busy`)? When it is anything else (`TRUE`, ` true`, `1`, unset), is it a guaranteed no-op?
2. The seat's C-1: the busy wait measures about 61 s where Q-3 reads as about 5 s (1 try + 50 retries at 100 ms). Find the cause in the code (each try costing about 1 s?), say whether a 61 s block at boot can delay `app.listen` (server.js) and fail a container start probe, and grade it.
3. C-2 and C-3: can any scheduler started before `initDataSource()` resolves write inside the seeder's transaction, so a rollback loses its write? Is the `database busy` vs `table not empty` change in what is logged a behaviour anyone reads (a log alert, a test, a script)?
4. Can each new test fail? Read the raw lane log for every judge line and each mutant: which assertion failed? A time-out or a load error is not a kill.
5. Are the counts in the counts file the ones in the raw verify logs, with both VERDICT lines? Is any existing test changed, skipped, or made unable to reach its check?
6. Anything in the diff the kit did not order is attacked first (server.js -6 lines above all: what did those lines do?).
7. PRIOR WORK: is the STATUS section true? Its NOT TESTED list: close what reading code can close.

**Limits.** Git read verbs only in the project's checkout (no fetch, checkout, worktree, merge-tree or commit); GitHub by GET with `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/4_Credentials/.gh-config'`. The seat's worktrees (STATUS "Where things are") stay for you: read, change nothing. No whole-suite run (write NOT RUN). No call to any hosted site, no Jira, no mail, no board, no message to anyone. Open no file under `4_Credentials` or `3_Access_Keys`. No `cd`; absolute single-quoted paths; one plain command per call; scripts in files. A zero needs a control that fires.

**Where you may write:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2845_verify/` (create it; STOP if it already holds anything): `VERDICT-N226.md` plus evidence. Scratch: new folder `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/g2845/`.

**How to report.** Verdict in two sentences first; each finding with severity (Blocker, Major, Minor, Info), file and line, who it hurts, how you know; then the answers; then FOUND, TESTED (and not tested), HOW. LAST line exactly `GATE B2845-N226: <GO|GO WITH FINDINGS|NO GO>`. Blocker or Major = NO GO. Reply under 120 words.

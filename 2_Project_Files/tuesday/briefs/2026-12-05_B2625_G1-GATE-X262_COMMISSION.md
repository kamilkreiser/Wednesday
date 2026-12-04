# COMMISSION B2625 (Tuesday s405, 2026-12-05, after X262's READY `638b1acbf5d755fb9e53bee01ad31bf605a8953a` and PR 185's opening by s404): G1 gate of OXPd seat X262 (plain-jobs check, owed 325, cell K27, floor 160; kit B2620B), round 1 of 2

**Read-only reviewer** on Opus 5.5 (the project's model line, `<project>/CLAUDE.md:7`). Row G1 (a release guard: whether an upload or packaging step can be read as guarded through a line outside `jobs:`). The verdict form is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2599_verify/VERDICT.md` (form only).

**Limits:** commission B2603's section Limits (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2603_G2-GATE-X249_COMMISSION.md`), token for token, with these changes: your copy folder is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s405/d2625/`; the tarballs are of the head `638b1acbf5d755fb9e53bee01ad31bf605a8953a` and its parent main `4baca52d2e043945deb6aec6497f4882d9077dd0` (GitHub reads with `GH_CONFIG_DIR=/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config`, `gh api -X GET` only); the seat's lane folder `<project>/.tools/b2620b-x262/` is READ-ONLY to you. No dotnet. Never `cd` in Bash (a hook refuses it). You may run the project's python checks (`python3 -I`) on YOUR extracted copy only.

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2625_verify/` (create it; STOP if it already holds anything): `VERDICT.md`, whose LAST line is exactly `GATE B2625-X262: <GO|GO WITH FINDINGS|NO GO>`. PR 185 exists (opened by Tuesday s404). GET `pulls/185`: grade any title or body claim the diff does not make true (the title must not say an item is closed).

## Read whole
- The kit, stamped: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2620B_SEAT-X262_oxpd2-plain-jobs-trigger-named-job-325.md` (its FACTS, THE OWNED PATHS, THE NEW CELL, THE MUTANTS, HOLDS, FOR TUESDAY's G1 brief, the Stamp's answers).
- STATUS `<project>/1_Project_Definition/Briefs/2026-12-05_B2620B_X262_STATUS.md` (RED FIRST, GREEN, THE MUTANTS, CHECKS, HOSTED RUN, DEVIATIONS, NOT RUN, FOR TUESDAY).
- ANSWER `<project>/1_Project_Definition/Briefs/2026-12-05_B2620B_X262_ANSWER-1.md` (the stated LIMIT).
- The diff `4baca52d..638b1acb` whole (3 files per the STATUS; count them yourself).
- The seat's mutant logs (`<project>/.tools/b2620b-x262/logs/mutants.out`, `logs/mut/`).
- The project's BACKLOG item 325 whole (READ ONLY; `awk '/^325\. - \[/,/^326\. - \[/'`).

## The ask (the kit's FOR TUESDAY G1 brief, verbatim in substance)
1. Can an upload or a packaging step be read as guarded through any line outside `jobs:` that `jobs()` reads into a job (a trigger under `on:`, a top-level key's child, a line before the first column-0 key)? Construct the shapes and run them through `plain_jobs` on your copy.
2. Does any spelling of a trigger key that `jobs()` reads as a job key escape `outside` (every `JOB_KEY` line outside `jobs:` is meant to be collected)? Try quoting, indentation and comment variants.
3. Does the empty set ever pass where the old code found a finding (the claim: `judged` only shrinks)? Show it from the code, then with one fixture at BASE vs head.
4. Is `release_guard.py` byte-equal to BASE? Does `REVIEWED_WORKFLOW` hold the committed file, with FLOOR 160?
5. **The stated LIMIT (ANSWER-1):** a WORKFLOW_KEYS key written AFTER `jobs:` with step-shaped child lines is read by `jobs()` into the last job and not collected by `outside`, so a guard plus an upload both there read as guarded. Is the limit stated truly (reproduce it), is it pre-existing at BASE (not made worse by this diff), does every re-entry fail closed as claimed, and is it named in a place a later reader will find it (the cell, the summary, or a backlog item)? A limit that is real, pre-existing and recorded is a finding (Minor or Info), not a NO GO; a limit that this diff opens or widens is a Major.
6. Are the 4 mutants' red sets as the kit predicted, and would each be red for the reason its cell names?
7. The hosted run (STATUS HOSTED RUN) and PR 185's checks and CodeQL (GET; if still running, say so and give what you have).

Grade each finding Blocker / Major / Minor / Info with its evidence line. A NO GO says exactly what a fix round must change.

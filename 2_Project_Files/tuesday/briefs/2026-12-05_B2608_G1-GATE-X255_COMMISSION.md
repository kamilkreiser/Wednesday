# COMMISSION B2608 (Tuesday s394, 2026-12-05, written after X255's READY `d09dc8465f83b3cb94a05b236d16c0f87cb1cf27` at 03:40:44 and PR 178's opening by s394): G1 gate of OXPd seat X255 (release checks: owed 296 and 315; kit B2605C), round 1 of 2

**Read-only reviewer** on Opus 5.5 (the project's model line, `<project>/CLAUDE.md:7`). Row G1 (`fleet/specs/model-routing.md`, security surfaces: these are the release guards that decide what ships). The verdict form is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2599_verify/VERDICT.md` (read it for the form only).

**Limits:** commission B2603's section Limits (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2603_G2-GATE-X249_COMMISSION.md`), token for token, with these changes: your copy folder is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s394/d2608/`; the tarballs are of the head `d09dc8465f83b3cb94a05b236d16c0f87cb1cf27` and its parent main `e5faf6b545c7094df66a2e5995013003da4c9124`; the seat's lane `<project>/.tools/b2605c-x255/` is READ-ONLY to you. You MAY run the repository's python tests (`python3 -I -m unittest` over `build/tests` in YOUR unpacked copy) and planted-shape probes in your folder.

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2608_verify/` (create it; STOP if it already holds anything): `VERDICT.md`, whose LAST line is exactly `GATE B2608-X255: <GO|GO WITH FINDINGS|NO GO>`. The pull request exists (#178, opened by Tuesday s394; title and body written by Tuesday from the seat's commit message, its STATUS and a GitHub compare). GET `pulls/178`: if its title or body states something the diff does not do, grade it as a finding.

## Read whole
- The kit, stamped: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2605C_SEAT-X255_oxpd2-release-checks-binding-and-zlib-pins.md`.
- STATUS: `<project>/1_Project_Definition/Briefs/2026-12-05_B2605C_X255_STATUS.md` (READY; HOSTED RUN; DEVIATIONS; NOT RUN; FOR RECORDS; FOR TUESDAY, including its MEASURED outside-the-frame probes).
- The diff `e5faf6b5..d09dc846` (3 files, 171+/11-), read whole.
- The lane's logs `<project>/.tools/b2605c-x255/logs/` (the 17 MUTANT lines' logs under `logs/mut/`, RED FIRST, the CHECKS line, `hosted3.out`).

## The ask (the kit's G1 brief, verbatim in substance)
1. Can an upload or a packaging step in a job with any key outside the closed list, or under a workflow-level `defaults:`, be read as guarded?
2. Does `plain_jobs` read a job key `  push:` of the `on:` block as a job (such a key has no `    steps:` line, so it never enters the set): does that hold for every trigger spelling?
3. Does the tag class admit any shell metacharacter?
4. Is a Dockerfile directive before the first keyword line ever read?
5. Does K23 accept a swallow that ends clean?
6. Is `release_guard.py` byte-equal to BASE?
7. Does `REVIEWED_WORKFLOW` hold the committed `ci.yml`, with FLOOR 159 (the one-line ci.yml change)?
8. The seat's MEASURED fail-open (a LATER job whose own key line carries a trailing comment folds into the job before it, so a packaging step can be judged by the wrong job's guard; present at BASE too): confirm or refute on your copy at BASE and at head. Grade it as pre-existing if it is; say whether this lane makes it worse, and whether it must be fixed before landing or ticketed.
9. The hosted run (run 47377129829 per STATUS: GET it) and the pull request's CodeQL / check-runs on the PR head (GET; if still running, say so and give what you have).

Grade each finding Blocker / Major / Minor / Info with its evidence line. A NO GO means a fix round: say exactly what the round must change.

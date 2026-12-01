STARTABLE: YES (after Tuesday fills the 11 slot lines; no slot is a precondition of the content)

# B2388 lane C drafter report (OXPd records kit, seat R370, pull request 106)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2388C_SEAT-R370_oxpd2-records-106.md` (54 KB; 8 frozen texts, 10821 characters). Sidecar `...R370_oxpd2-records-106.md.measured`: `stamp_check.py <kit>` last line `80 claims, 80 measured, 0 not measured` (used `<kit> --init`, then `<kit>`; `--help` not used). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s354/d2388C/` (texts.py, build.py, dry.py, meas.py, saved `gh/` and `src/`). Seat id R370 and pane `Datasec/OXPd2-R370`: no kit holds it besides the commission; `tmux` pane list 0 hits; `.tools/*r37*` none.

## BLUF
One C-entry (C-173), one evidence line under owed item 247, one new owed item 248, one history entry, no tick, no Jira. F3's wording is in C-L106, BL-EV-247, BL-L106 point 3 and H-LAND: the stall is NOT fixed; the console-logger leak is shown gone; the watcher and inotify counts proved nothing; the 26 hosted watcher threads are unexplained; no record may say the watcher precondition is removed or explained. F1, F2, F5, F6 (and F4, F7, F8, the temp folder, the three other rigs) are numbered points 1 to 9 of item 248.

## Recorded through (MEASURED from the files, 18:07 to 18:14 AEDT)
Recorded through PR 105 (main 7c4dede5): CLARIFICATIONS last heading C-172 (line 2290, 2294 lf); BACKLOG owed 1..247 (item 247 block lines 1849-1855, empty 1856, anchor 1857; 1872 lf); history line 3 = R368's 05:11 entry; R368 STATUS last line `READY B2383C: de84627d... | C-169 to C-172 | ... new owed 244 to 247`; its manifest's first 40 hex equals it; live sha256 `cbd86144...`, `462d33a4...`, `e42ccdba...` equal the manifest. `pull request 106` and 21764321, bfeb92f1, 43866d18, x161, HostCensus, b2383/ read 0 in all three files (control `pull requests? 10[2-5]` reads 8, 27, 4).

## BASE-dependent facts (the stamp re-measures)
Origin main 21764321695af27d50539d0b32dceed20dce7e28 (`compare` identical, 0 open PRs, 0 open code-scanning alerts). PR 106: merged_at 2026-12-01T07:03:24Z (18:03:24 AEDT; the commission note says 18:03:26, the texts say 18:03), one commit bfeb92f1, parent 7c4dede5 only, tree 43866d18, 9 files (8 modified, 1 added `HostCensusTests.cs`), +710 -13, ServerHost.cs +11 -1. Check-runs at the squash: 7 runs, at 18:07 `windows` in progress, at 18:14 7 of 7 completed success (the fill rule waits and re-reads); at the head bfeb92f1: 12 runs all success, CodeQL success. Push run 46493487965: push, attempt 1, success; linux job 142112021927 log counts `Running tests from` 30, `CELL-WATCH` 0, `HOST-CENSUS: ` 0, `failed (canceled)` 0, `total: 3767` 2, `failed: 0` 1, Server.Tests `passed (51s` 2; control job 142034191539 holds `CELL-WATCH:` once. Pointers at ref 21764321 (P-C): ServerHost.cs 101 `catch` and 105 `Dispose`; HostRig.cs 88 temp folder, 153 `catch`, 158 the stop; CellWatch.cs 92 `LineOf`, 111 `Threads`, 249 `Read`, 345 `Waits`, 436 `InotifyFds`.

## Frozen sentence sources
PR facts: pulls/106, files, commits, commit, check-runs (MEASURED). RELAYED: findings 1 to 8 and the for-records paragraph (gate VERDICT, sha `6a4bd3d9...`), the 25 -> 37 and 0 -> 0 figures, 21 cases and the cell names (PR description in `landing.txt`), the arm64 container finding (builder's STATUS, FOR TUESDAY and PART H). The seat does not need the hosted main check (`hosted3.out`): it is informational slot HOSTED-MAIN and written into no record.

## Landed cells pinning the frozen text
None: records only, no code. Every code token in the texts (file names, cell names, shas) occurs in no record file (0).

## Ran and NOT run
RAN: gh GETs (pulls, files, commits, commit, check-runs at the squash and the head, compare, code-scanning, actions run and two job logs, contents at ref 21764321 for five files, open pulls); the project scanner copy via `cat` (sha `5e766b28...` equal): `scan_record` 0 problems per line over all 8 filled texts, GUID/ban/word-boundary hits 0 with controls; frozen table re-parsed from the written kit 8 of 8; a dry build of all three files in scratch (CLARIFICATIONS +10 lines, headings 1..173; BACKLOG +8 lines inserted at 1856, owed 1..248, position proof equal; history +6, heading once). NOT RUN: any write to the project, Jira, board, decision store, Azure, build or test; the builder's STATUS read only at its container finding and hosted reading; the launch line (UNMEASURED beyond reading `brief_seat.sh` levels `opus|sonnet|fable`).

## Questions for Tuesday (defaults in the kit)
Q4: git log shows three 06:33 taps ruled today, one on lab-key copies; R368's stamp read that card as unruled; if it is now an OXPd ruling it needs its own C-entry (not in this kit). Q5 one item for all findings (alternative: one item per guard). Q7 level: commission says Sonnet, project CLAUDE.md line 7 says newest Opus; launch line carries `sonnet`. No launcher preflight warnings were printed to me. Outside-the-fences: none; I read `gh` logs only for counts, never printed whole.

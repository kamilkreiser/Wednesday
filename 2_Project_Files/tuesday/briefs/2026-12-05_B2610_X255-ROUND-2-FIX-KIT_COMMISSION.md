# COMMISSION B2610 (Tuesday s395, Sat 2026-12-05, written after s394's rotation at 03:51): the ROUND-2 FIX KIT for seat X255 (OXR, PR 178), after gate B2608 = NO GO round 1 of 2. ONE drafter, one kit. The kit is STAGED: Tuesday stamps and launches it.

Commissioned under OXPd FIRST (Kam 2026-11-27, verbatim: "please keep prioritising OXPd as I would like a working copy before chistmas") and his standing order of 2026-10-24 (verbatim: "check tickets that can be actioned and if there are any, always start the process of working through it.  You dont need to wait on me to request").

**You are a read-only drafter** (Opus). Read `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` whole first; it binds you. Write ONLY:
- the kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2610_SEAT-X257_oxpd2-x255-round2-plain-jobs-fix.md`;
- its REQUIRED `.measured` sidecar (`python3 -I -B /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>`, then filled, exit 0);
- your report `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2610_DRAFTER-REPORT.md`, first line `STARTABLE: ...`;
- scratch under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s395/d2610/`.
Nothing in any project folder, no Jira write, no GitHub write, no mail, no board post. Git in the OXPd_2 checkout: read verbs only; any clone goes in your scratch. **Never write to `/tmp`. Never `cd` in Bash (a hook refuses it): absolute paths.** GitHub reads: `GH_CONFIG_DIR=/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config`.

**THE SOURCES (read whole):**
1. The round-1 kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2605C_SEAT-X255_oxpd2-release-checks-binding-and-zlib-pins.md` (and its `.measured`). Copy its SHAPE; this kit is a narrow successor of it.
2. The gate verdict: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2608_verify/VERDICT.md` and its probes in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s394/d2608/`.
3. The seat's STATUS: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-05_B2605C_X255_STATUS.md`.
4. PR 178 at GitHub (head `d09dc8465f83b3cb94a05b236d16c0f87cb1cf27`, branch `b2605c/x255-release-checks-binding-and-zlib-pins`, parent main `e5faf6b545c7094df66a2e5995013003da4c9124`). GET `commits/main` yourself: if main moved (PR 179 may land first), the kit says how the seat rebases or merges main and re-runs.

**THE ROUND-2 CHANGES (Tuesday's reading of the verdict; the verdict wins where they differ, and you say so):**
1. M1 (Major): `plain_jobs` in `build/tests/test_oxpd1_edition.py` (about :121-139) stops reading a job at `steps:`, so a job-level key written AFTER the steps (continue-on-error, if, env, container, matrix/strategy) is unseen. Fix: keep reading a job after its steps; any job-level key there takes the job out of the plain set.
2. M2 (Minor, pre-existing, fixed in the same round): a commented or QUOTED later job key folds into the prior job. Fix: any two-space-indented line under `jobs:` that is not read as a job key empties the plain set (fail closed).
3. K25 rows for both shapes (key after steps; commented/quoted job key), each with its own mutant that turns it red.
4. Optional, the drafter decides and says why: m3, K23 plants ValueError and OSError besides RuntimeError.
5. Commit and PR text: the closed-list sentence stays only once 1 and 2 land; the kit says the PR body is Tuesday's to edit after READY (the seat does not edit PR 178's body).
Same branch, ONE new commit on top of d09dc846, the same 3 files as round 1 unless you prove a fourth is needed (name it). FLOOR stays 159 (the test count may rise; it may not fall). No lock (python only, no dotnet). The gate after it is ONE G1 round-2 gate, the LAST round: say so in FOR TUESDAY.

**Measure, do not relay:** every line number, sha and count in the kit is read by you at source (the sidecar carries each). Prototype the fix in your scratch clone and run the python suite there: report Ran N OK and each new mutant red. Put the gate's questions for round 2 in FOR TUESDAY.

Report: STARTABLE yes/no, the kit path and bytes, the prototype result, anything in the verdict you disagree with.

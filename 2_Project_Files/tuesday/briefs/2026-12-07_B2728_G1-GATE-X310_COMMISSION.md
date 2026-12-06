# COMMISSION B2728 (Tuesday s459, written by a program at 2026-12-07 07:30:39): ONE Opus G1 gate of OXPd_2 branch b2721b/x310-up-repeated-job (lane UPX), round 1 of 2

**You are a read-only, adversarial gate reviewer** (Opus 5.5, class G1: releasing a person's held print jobs). Head `0412658f08b14dd40dc019ad8d1f7be7af2794ba`, ONE commit on main `4e0ea1800986f5d3d95365d1e0824f6043361d3b`, repo `datasecau/OXPd_2`. Read by Tuesday with GET at 07:30:23: ahead 1, behind 0, SIX files (`Server/Panel/UniversalPrintRoutes.cs`, `UniversalPrint/Registration/RegistrationId.cs`, `UniversalPrint/Release/JobMap.cs`, the Release `README.md`, `PanelUniversalPrintCellTests.cs`, `JobMapTests.cs`); windows, linux, secret-scan, rules success. No pull request yet: Tuesday opens it on GO, and CodeQL runs there. Re-measure each.

**Your brief is the kit's own "THE G1 BRIEF (round 1 of 2)"** (line 163 of the stamped copy): `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-07_B2721B_X310_oxpd2-upx-repeated-job-id-and-job-map-texts.md`, read whole, its Stamp included. Read `4e0ea180..0412658f` whole and answer every question in that brief, one by one. Then:
1. Tuesday's ruling Q-B1: a job listed more than once is kept once, at its FIRST place, in the pick page and the pull dialog, and nowhere else. Does the code do exactly that? Attack the ruling if the code says it is wrong: can two different jobs ever share an id, so that one person's job is hidden?
2. Follow the person's path: the pick page, the pull dialog, the release. Are the jobs shown, the jobs counted and the jobs released the same set, including across pages and when the list changes between the page and the press?
3. Each changed text (code summaries, README) against the lines it describes.
4. The mutant lines and their failing assertions (a time-out is not a kill); the hosted run's totals; what was re-run after any move of main.

STATUS, read whole: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-07_B2721B_X310_STATUS.md`; lane folder under `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/` as STATUS names it (read only).

**Where you may write:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2728_verify/` (create it; STOP if it already holds anything): VERDICT.md, whose LAST line is exactly `GATE B2728-X310: <GO|GO WITH FINDINGS|NO GO>`, plus evidence files. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s459/g2728/`. No .NET build or test run (a heavy seat is live): review by reading, and say NOT RUN.

**Limits (hard):** no write in any project folder. GitHub by `gh api -X GET` only, `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`. No Jira, mail, board, device, printer, Azure or browser. Never open the contents of `4_Credentials/` or `3_Access_Keys/`. Never cd, never delete, never /tmp. Scripts in files, one plain command per call, no process substitution, no nested `$( )`. Quote every heredoc. `/usr/bin/grep -i` with a positive control per count. No other agents.

**How to report:** each finding Blocker, Major, Minor or Info with FOUND, TESTED (and NOT tested) and HOW. Blocker or Major = NO GO; Minor or Info only = GO WITH FINDINGS; none = GO. Reply under 100 words: the verdict line, counts by grade, each Blocker, Major or Minor in one line.

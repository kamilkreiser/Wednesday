# COMMISSION B2709 (Tuesday s448, written by a program whose clock printed 2026-12-06 10:48:48, after seat X301 wrote READY B2706A-X301): ONE Opus G2 gate of the branch `b2706a/x301-k25-job-key-quote-row` (seat X301, kit B2706A, lane OXR5, owed 377; round 1 of 2)

**You are a read-only gate reviewer** (Opus). Decide whether the change at head `7635661bc859882f44735e9edea9e2140d0c9cd5` (branch `b2706a/x301-k25-job-key-quote-row`, ONE commit on main `5ba45756fabadd0c7a90c87860b88cab49102cb2`, repo `datasecau/OXPd_2`; no pull request yet: Tuesday opens it on GO) is correct and described truthfully. Tuesday measured by `gh api -X GET` at about 10:49: main unmoved at 5ba45756; compare ahead 1 behind 0, ONE file `build/tests/test_release_followups.py` +6 -2; the branch ref = 7635661b; the head's four push checks windows, linux, secret-scan, rules all success. Re-measure. Round count: NO GO 0 of 2 on the class "no landed row pins the job key pattern's own narrowness" (the review of pull request 208, B2690, closed GO WITH FINDINGS; its F2 and F3 are this item); this is round 1.

**Where you may write:**
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2709_verify/`: create it, and STOP if it already holds anything. Write VERDICT.md, whose LAST line is exactly `GATE B2709-X301: <GO|GO WITH FINDINGS|NO GO>`, plus your evidence files. If the harness refuses your write of VERDICT.md, put the WHOLE verdict in your reply.
- Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s448/g2709/` (a GET tarball of the head and of BASE goes here; key paths `certificates`, `.key`, `.pem` excluded; your own runs of the test suite and mutants go on copies here).

**Limits (hard):** No write in any project folder (`/Volumes/Datasec_DEV/!CODING/...` is read-only to you, the seat's clone included). GitHub: `gh api -X GET` only, with `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`. No Jira, mail, board post, device, Azure or browser. Never open `4_Credentials/` or `3_Access_Keys/` contents. Never cd. Never delete. Never write to /tmp (set TMPDIR to your scratch). Quote every heredoc (`<<'EOF'`; the shell is zsh). `/usr/bin/grep -i` with a positive control per count.

**Sources:**
1. The kit, STAMPED, WHOLE (Read tool): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2706A_SEAT-X301_oxpd2-k25-job-key-quote-row-and-docstring.md` (its FOR TUESDAY section is your brief; the Stamp answers are Tuesday's as coordinator).
2. The seat's STATUS WHOLE: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-06_B2706A_X301_STATUS.md` (about 17 KB), and the logs it names under `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2706a-x301/logs/` (read only).
3. The review of pull request 208: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2690_verify/VERDICT.md` (F2, F3) and its evidence (`q234.sh`, `mut_q234.out`, `reach.py`).
4. The diff `5ba45756..7635661b` WHOLE (by GET), `build/tests/test_oxpd1_edition.py` (JOB_KEY at about :44, the job reader about :139-:200) and `build/repo_rules.py` (R6, `check_spellings`, `check_plain`) at the head.

**Questions (the kit's FOR TUESDAY):**
1. Does the new row reach its count through the job reader's own key rule (not R6, not the text refusal)? Re-run the reach probe yourself on a GET copy of the head.
2. Does it turn mutant 1 (`mK25QuotedJobKey`) red at that row alone, and survive at BASE? Run both yourself on copies. What of a STRICTER `JOB_KEY` mutant, e.g. one that takes a trailing quote only (single or double)? Run at least two such variants and say which the new row kills and which survive; a survivor is a finding (grade it by whether it is a realistic regression).
3. Is every sentence of the reworded docstring true of the four cells it names (the tab row, the two quoted-key rows, the new row)?
4. Are `test_oxpd1_edition.py` and `.github/workflows/ci.yml` byte-equal to BASE; is the cell count 162 = FLOOR unchanged; is no landed row's label, text or count changed?
5. The hosted run: do the head's job logs say what STATUS says (totals 5196, skipped 4/21, rules 1132, Ran 162, floor 162, guards 48/49 and edition guards 46/47)? CodeQL has not run (no pull request yet): say so as NOT TESTED.
6. Does the STATUS truthfully report what was done (PRIOR WORK present; every claim reproducible)? Is the commit message free of seat ids, B-numbers, names and decided-by wording?

**How to report:** grade each finding Blocker, Major, Minor or Info, each with FOUND, TESTED (and what was NOT tested) and HOW (the command, with a positive and a negative control where a count or absence is claimed). A Blocker or Major means NO GO for this round; Minor or Info only means GO WITH FINDINGS; none means GO. Finish with a reply under 120 words: the VERDICT's last line, the count of findings by grade, and each Blocker or Major in one line.

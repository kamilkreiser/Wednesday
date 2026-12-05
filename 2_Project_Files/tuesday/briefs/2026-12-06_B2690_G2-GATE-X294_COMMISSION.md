# COMMISSION B2690 (Tuesday s441, 2026-12-06, written after OXPd pull request 208 opened, per the gh output in the same session): ONE Opus G2 gate of pull request 208 (seat X294, kit B2687C, lane OXR4, owed 354; round 1 of 2), per the kit's Q-C7 ("one G2 gate")

**You are a read-only gate reviewer** (Opus). Decide whether the change at head `4a2cfcac2fc2a46d2c7c9634cb50e8bcfb8b9edb` (branch `b2687c/x294-release-cells-reach-their-own-rule`, one commit on `cdd365488c9830c0f87d676967a0e047b38e6d12`, repo `datasecau/OXPd_2`, pull request 208) is correct and described truthfully. Main moved after the branch was cut: it is now `11a39c026ac164f56d3b1ffc1fcde4537a7e8a06` (pull request 206, Mailflow only). Pull request 207 (README text only, three files under `src/`) is open beside it and may land first. Say whether either touches any path or line this change relies on. Pull request 208's body is part of the change: check each of its sentences. Round count: NO GO 0 of 2 on this lane; this is round 1.

**Where you may write:**
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2690_verify/`: create it, and STOP if it already holds anything. Write VERDICT.md, whose LAST line is exactly `GATE B2690-X294: <GO|GO WITH FINDINGS|NO GO>`, plus your evidence files.
- Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s441/g2690/`.

**Limits (hard):**
- No write in any project folder (`/Volumes/Datasec_DEV/!CODING/...` is read-only to you). In the seat's clone `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2687c-x294/clone` use git READ verbs only, each with `git --no-optional-locks` (diff, show, log, rev-parse, cat-file, grep). No fetch, checkout, build, test or commit there.
- GitHub: `gh api -X GET` only, with `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`. No PR comment, review, merge or any other write. No Jira, mail, board post, device, Azure or browser.
- Running the Python unit tests is allowed ONLY on a copy in your scratch: `git --no-optional-locks -C <clone> archive 4a2cfcac | tar -x -C <scratch>/tree`, then `python3 -I -m unittest` from `<scratch>/tree` with `TMPDIR` set inside your scratch. Mutants you try go on that copy only. No .NET run.
- Never open `4_Credentials/` or `3_Access_Keys/` contents. Never cd outside your scratch. Never delete.

**Sources (read each WHOLE with the Read tool, never through `cut -c` or `head`):**
1. The diff `cdd36548..4a2cfcac` (1 file, +12 -6) from the clone, checked once against `gh api -X GET repos/datasecau/OXPd_2/compare/cdd36548...4a2cfcac`: say whether they agree.
2. `build/tests/test_release_followups.py` at the head (the four cells K08, K14, K24, K25 whole, plus K07, K19, K29 and the module docstring), and `build/repo_rules.py` (R6: `check_spellings`, `R6_QUOTED_KEY` near :118, `PACKAGE_RUN`, and whatever the job reader uses: find `uploads_without_release_guard` and `packaging_without_guard` and read them whole).
3. The seat's STATUS: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-06_B2687C_X294_STATUS.md` (136 lines), its `scratch/reading.md`, and the mutant logs under `.tools/b2687c-x294/logs/` (`mut/` and the `mu-*.log` files).
4. The kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2687C_SEAT-X294_oxpd2-release-cells-reach-their-own-rule.md` (the stamp S1 to S7 are Tuesday's rulings as coordinator, not the product owner's). Owed item 354 in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/BACKLOG.md` (`/usr/bin/grep -n -i -E '^354\. '`, controls `^353\. ` and `^355\. `).

**Questions:**
1. Does each re-planted row now reach the rule its label names (not R6's refusal, not a different guard), with its expected count still correct? Prove at least one row per cell yourself on your scratch copy (e.g. revert that rule's check and watch the row go red).
2. Are the new assertions sound: does `check_spellings(...) == []` hold for every non-pinned row, and is `bool(check_spellings(...)) == (label in pinned_by_r6)` a two-sided pin that would fail if a quoted-key row started being accepted or another row started being refused?
3. Is the seat's claim "no quoted-key spelling R6 accepts exists" true by R6's code? Is the sixth review mutant (`JOB_KEY` takes a quoted name) really equivalent while R6 refuses quoted keys?
4. Any other row in `test_release_followups.py` (or `test_oxpd1_edition.py`, which the seat did not probe) that reaches its finding through R6 instead of its own rule? Name it with its evidence.
5. Does item 354's text ask for exactly this? Does the docstring change say only what the cells now do?
6. The pull request's check-runs on the head by GET: list each check's name, status and conclusion at the time you read (CodeQL may still be running: say so, do not wait).

**How to report:**
- Grade each finding Blocker, Major, Minor or Info, each with FOUND, TESTED (and what was NOT tested) and HOW (the command, with a positive and a negative control where a count or absence is claimed).
- A Blocker or Major means NO GO for this round; Minor or Info only means GO WITH FINDINGS; none means GO.
- Finish with a short reply under 120 words: the VERDICT's last line, the count of findings by grade, and each Blocker or Major in one line.

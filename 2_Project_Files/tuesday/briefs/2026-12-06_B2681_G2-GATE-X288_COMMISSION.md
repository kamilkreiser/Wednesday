# COMMISSION B2681 (Tuesday s438, 2026-12-06, written after OXPd pull request 204 opened, per the gh output in the same session): ONE Opus G2 gate of pull request 204 (seat X288, kit B2680A, lane OXP2, owed 350; round 1 of 2), per the kit's FOR TUESDAY and Q-U3 ("ONE G2 gate")

**You are a read-only gate reviewer** (Opus). Decide whether the change at head `1c35c8b9748850a082252f0c71f76016302931d9` (branch `b2680a/x288-up-release-reader-case-row`, one commit on `f00bb7f2a674b3c7d90910c55e690ce0af5fe84a`, repo `datasecau/OXPd_2`, pull request 204) is correct and described truthfully. A sibling seat X289 (lane OXM, branch `b2680b/x289-mailflow-reconcile-wording-320-275`, two doc files under `src/Datasec.Suite.Mailflow/`) is running beside it and may open a pull request: it is disjoint by path; if main has moved when you read it, say what moved and whether it touches this change's file or `src/Datasec.Suite.Panel/Apps/UniversalPrint/**`. Round count: NO GO 0 of 2 on this lane; this is round 1.

**Where you may write:**
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2681_verify/`: create it, and STOP if it already holds anything. Write VERDICT.md, whose LAST line is exactly `GATE B2681-X288: <GO|GO WITH FINDINGS|NO GO>`, plus your evidence files.
- Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s438/g2681/`.

**Limits (hard):**
- No write in any project folder (`/Volumes/Datasec_DEV/!CODING/...` is read-only to you). In the seat's clone `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2680a-x288/clone` use git READ verbs only, each with `git --no-optional-locks` (diff, show, log, rev-parse, cat-file, grep). No fetch, checkout, build, test or commit there. Never touch `.tools/b2680b-x289/` (another live seat's).
- GitHub: `gh api -X GET` only, with `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`. No PR comment, review, merge or any other write. No Jira, mail, board post, device, Azure or browser.
- Compiling or running tests is optional and not expected; if you do, copy the tree into your scratch (`git --no-optional-locks archive 1c35c8b9 | tar -x -C <scratch>/tree`), run with `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/dotnet/dotnet` and `DOTNET_CLI_HOME` in your scratch, keep any run to one test project, and say what you ran.
- Never open `4_Credentials/` or `3_Access_Keys/` contents. Never cd. Never delete.

**Sources (read each WHOLE with the Read tool, never through `cut -c` or `head`):**
1. The diff `f00bb7f2..1c35c8b9` (1 file, +5 -1) from the clone, checked once against `gh api -X GET repos/datasecau/OXPd_2/compare/f00bb7f2...1c35c8b9`: say whether they agree.
2. The changed file whole at the head (`tests/Datasec.Suite.Panel.UniversalPrint.Tests/UniversalPrintPageTests.cs`), and, read only, `src/Datasec.Suite.Panel/Apps/UniversalPrint/HeldJobsPage.cs` whole and `src/Datasec.Suite.Panel/PanelHtml.cs` around line 116 (what a handle may be).
3. The seat's STATUS: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-06_B2680A_X288_STATUS.md` (21022 B, 170 lines).
4. The kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2680A_SEAT-X288_oxpd2-up-release-reader-case-row-350.md` (THE AUTHORITY, THE DECISIONS, THE TEXT, THE CELLS, THE MUTANT, THE REQUIRED SECTION, the stamp S1 to S7: Tuesday's rulings as coordinator, not the product owner's). Owed item 350 in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/BACKLOG.md` (find it with `/usr/bin/grep -n -i '^350\. '`, control `^349\. `).
5. Evidence in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2680a-x288/logs/`: `s5-mutants.out`, `mt-mFoldTicks.log`, the `s4-rpu-*` logs (the red proof), the compile-pass build logs, and `s8-hosted3.out`; and the mutant program in `.tools/b2680a-x288/gate/` (what `mFoldTicks` changes, bytes before and after).

**Questions (the kit's FOR TUESDAY, in substance):**
1. Does the new U37 row and the rewritten U37 summary say what `HeldJobsPage.cs` builds (the reader's ordinal `HashSet` at `:100` and its `seen.Add(pick)` at `:104`)? Does the summary claim anything the code or the cell does not show?
2. Is the row non-vacuous: does `mFoldTicks` (a case-insensitive comparer) turn it red at its assertion and nothing else red, and does the red proof show BASE's cells green under the same mutant (read the log lines)? Is `j1` a valid handle per `PanelHtml.cs` (so the row is not refused for another reason)?
3. Does item 350's own text ask for exactly this, or for more (a product change, a second shape such as a mixed-case repeat in U38)? Name any part of 350 this change does not cover.
4. The hosted push run 47552374040 and the pull request's check-runs on the head by GET: list each check's name, status and conclusion at the time you read (CodeQL may still be running: say so, do not wait).

**How to report:**
- Grade each finding Blocker, Major, Minor or Info, each with FOUND, TESTED (and what was NOT tested) and HOW (the command, with a positive and a negative control where a count or absence is claimed).
- A Blocker or Major means NO GO for this round; Minor or Info only means GO WITH FINDINGS; none means GO.
- Finish with a short reply under 120 words: the VERDICT's last line, the count of findings by grade, and each Blocker or Major in one line.

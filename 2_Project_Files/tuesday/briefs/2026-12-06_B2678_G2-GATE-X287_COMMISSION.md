# COMMISSION B2678 (Tuesday s436, 2026-12-06, written after OXPd pull request 203 opened, per the gh output in the same session): ONE Opus G2 gate of pull request 203 (seat X287, kit B2676B, lane OXA, owed 333, 331, 297 app part, 287 app part and the app READMEs' host sentences; round 1 of 2), per the kit's FOR TUESDAY and Q-A7 ("ONE G2 gate")

**You are a read-only gate reviewer** (Opus). Decide whether the change at head `10b20ba6eb29c52107ce197e1eb0003803122465` (branch `b2676b/x287-app-pages-333-331-297-287`, one commit on `dea675b3eda8fbaae54614f359712d52f5542dc1`, repo `datasecau/OXPd_2`, pull request 203) is correct and described truthfully. Pull request 202 (lane PK, branch `b2676a/x286-panel-hub-readmes-and-h07`, 4 files: `src/Datasec.Suite.Panel/Hub/HubPaths.cs`, `Hub/README.md`, `src/Datasec.Suite.Panel/README.md`, `tests/Datasec.Suite.Panel.Hub.Tests/HubPageTests.cs`) is open beside it and may land first: say whether it touches any path or line this change relies on (the kit says a PK change to `PN/PanelStyle.cs` lines read by OV14 would stop this lane; PR 202 does not list that file, check it). If main has moved when you read it, say what moved. Round count: NO GO 0 of 2 on this lane; this is round 1.

**Where you may write:**
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2678_verify/`: create it, and STOP if it already holds anything. Write VERDICT.md, whose LAST line is exactly `GATE B2678-X287: <GO|GO WITH FINDINGS|NO GO>`, plus your evidence files.
- Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s436/g2678/`.

**Limits (hard):**
- No write in any project folder (`/Volumes/Datasec_DEV/!CODING/...` is read-only to you). In the seat's clone `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2676b-x287/clone` use git READ verbs only, each with `git --no-optional-locks` (diff, show, log, rev-parse, cat-file, grep). No fetch, checkout, build, test or commit there.
- GitHub: `gh api -X GET` only, with `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`. No PR comment, review, merge or any other write. No Jira, mail, board post, device, Azure or browser.
- Compiling or running tests is optional and not expected; if you do, copy the tree into your scratch (`git --no-optional-locks archive 10b20ba6 | tar -x -C <scratch>/tree`), run with `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/dotnet/dotnet` and `DOTNET_CLI_HOME` in your scratch, keep any run to one test project, and say what you ran.
- Never open `4_Credentials/` or `3_Access_Keys/` contents. Never cd. Never delete.

**Sources (read each WHOLE with the Read tool, never through `cut -c` or `head`):**
1. The diff `dea675b3..10b20ba6` (9 files, +54 -25) from the clone, checked once against `gh api -X GET repos/datasecau/OXPd_2/compare/dea675b3...10b20ba6`: say whether they agree.
2. The nine changed files whole at the head (`git --no-optional-locks show 10b20ba6:<path>`; list them from the diff). Plus, read only, the code lines each README sentence describes: `src/Datasec.Suite.Server/ServerHost.cs` lines 195 to 221, `src/Datasec.Suite.Server/Panel/SharePointRoutes.cs` lines 440 to 535 (the kit's E04 source is :454 to :530), `TeamsRoutes.cs` and `MailflowRoutes.cs` around the lines the STATUS's THE READING cites, `src/Datasec.Suite.Panel/PanelStyle.cs` lines 170 to 210 and 290 to 305 (OV14's control).
3. The seat's STATUS: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-06_B2676B_X287_STATUS.md` (21006 B, 157 lines).
4. The kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2676B_SEAT-X287_oxpd2-app-pages-333-331-297-287.md` (THE AUTHORITY, THE DECISIONS, THE TEXT, THE CELLS, THE MUTANTS, THE REQUIRED SECTION, the stamp S1 to S7: Tuesday's rulings as coordinator, not the product owner's).
5. Evidence in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2676b-x287/logs/`: the `mt-*.log` files, the `s4-rpa-*` logs (the red proof), the compile-pass build logs, and `s8-hosted3.out`.

**Questions (the kit's FOR TUESDAY, in substance):**
1. Does each changed sentence say what its source builds (THE TEXT; E04 against `SharePointRoutes.cs` :454 to :530)? Is any sentence of the five READMEs still stale against `ServerHost.cs` :195 to :221?
2. Is OV14's probe non-vacuous (does it fail on a list without the full-width class at every profile, with and without rows), and does its control read values that make the probe meaningful?
3. Can an unshown SharePoint text return without SP11 turning red (is a count of 14 keys a guard against a key that is added AND shown, versus one added and not shown)?
4. Do both mutants red at their probes, not their controls (read the `mt-*.log` lines), and does the red proof show BASE's code failing the same cells?
5. The hosted push run 47544993584 and the pull request's check-runs on the head by GET: list each check's name, status and conclusion at the time you read (CodeQL may still be running: say so, do not wait).

**How to report:**
- Grade each finding Blocker, Major, Minor or Info, each with FOUND, TESTED (and what was NOT tested) and HOW (the command, with a positive and a negative control where a count or absence is claimed).
- A Blocker or Major means NO GO for this round; Minor or Info only means GO WITH FINDINGS; none means GO.
- Finish with a short reply under 120 words: the VERDICT's last line, the count of findings by grade, and each Blocker or Major in one line.

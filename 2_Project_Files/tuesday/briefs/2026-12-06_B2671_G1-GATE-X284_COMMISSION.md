# COMMISSION B2671 (Tuesday s433, 2026-12-06, written after a `date` that printed 01:46:46): ONE Opus G1 gate of OXPd pull request 199 (seat X284, kit B2668A, lane SRVR, owed 340, 341, 342; round 1 of 2), per the kit's FOR TUESDAY and Q-D6 ("ONE G1 gate", model-routing.md:108: the sign-in agent's request bytes in a pooled array)

**You are a read-only gate reviewer** (Opus). Decide whether the change at head `2f17e6ea88849a6ab0fc6890c71b2b554208a8fb` (branch `b2668a/x284-oxpd1-agent-span-signin-server-readme`, one commit on main `43bbc0bd5d0bd7007b1c728f35d12c25bfab905e`, repo `datasecau/OXPd_2`) is correct, safe and described truthfully. Round count: NO GO 0 of 2 on this lane; this is round 1.

**Where you may write:**
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2671_verify/`: create it, and STOP if it already holds anything. Write VERDICT.md, whose LAST line is exactly `GATE B2671-X284: <GO|GO WITH FINDINGS|NO GO>`, plus your evidence files.
- Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s433/g2671/`.

**Limits (hard):**
- No write in any project folder (`/Volumes/Datasec_DEV/!CODING/...` is read-only to you). In the seat's clone `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2668a-x284/clone` use git READ verbs only, each with `git --no-optional-locks` (diff, show, log, rev-parse, cat-file, grep). No fetch, checkout, build, test or commit there.
- GitHub: `gh api -X GET` only, with `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`. No PR comment, review, merge or any other write. No Jira, mail, board post, device, Azure or browser.
- If you want to compile or run tests: copy the needed tree into your scratch (`git --no-optional-locks archive 2f17e6ea | tar -x -C <scratch>/tree`) and run there with the project's dotnet `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/dotnet/dotnet` and `DOTNET_CLI_HOME` in your scratch; one run at a time; say what you ran. This is optional; the seat's runs are evidence to weigh, not to repeat by default.
- Never open `4_Credentials/` or `3_Access_Keys/` contents. Never cd. Never delete.

**Sources (read each WHOLE with the Read tool, never through `cut -c` or `head`):**
1. The diff `43bbc0bd..2f17e6ea` (5 files, +145 -36), read from the clone (`git --no-optional-locks diff 43bbc0bd 2f17e6ea`) and checked once against the GitHub compare (`gh api -X GET repos/datasecau/OXPd_2/compare/43bbc0bd...2f17e6ea`): say whether they agree.
2. The changed files whole at the head (`git --no-optional-locks show 2f17e6ea:<path>`): `src/Datasec.Suite.Server/Oxpd1/AgentRoute.cs`, `src/Datasec.Suite.Server/Oxpd1/AgentFrameRecorder.cs`, `src/Datasec.Suite.Server/Oxpd1/SignInRoutes.cs`, `tests/Datasec.Suite.Server.Tests/AgentFrameRecorderCellTests.cs`, and the changed regions of `src/Datasec.Suite.Server/README.md` with enough context to judge each sentence (plus `ServerHost.cs` at the head for the route order).
3. The seat's STATUS: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-06_B2668A_X284_STATUS.md` (27637 B, 210 lines).
4. The kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2668A_SEAT-X284_oxpd2-agent-span-signin-server-readme-340-342.md` (its S1 to S8 stamp slots and Q answers are Tuesday's rulings, not the product owner's).
5. The compile pass and mutant evidence in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2668a-x284/logs/`: `s3-build.log`, `s3-cb-mMarkSpanThrough.log`, `s3-cb-mMarkSpanDropsBytes.log`, `mt-mMarkSpanThrough.log`, `mt-mMarkSpanDropsBytes.log`, and `s8-hosted3.out`.

**Questions (the kit's FOR TUESDAY, verbatim in substance):**
1. Does any read path of `ReadMark` still go through a pooled array? Check each of `Stream`'s virtual members: the span read, `CopyTo`, `CopyToAsync`, `ReadByte`, `ReadAtLeast`, `BeginRead` (and anything else that, at base `Stream`, rents from `ArrayPool<byte>.Shared`). Mark general .NET knowledge as such and cite the code line for every claim about this code.
2. Is FR11 row `nospan`'s probe non-vacuous (its second control, the `Assert.True(PoolHolds(...))`, proves the stream below would pool) and deterministic (a synchronous read on the test's thread; can another test's pool use make it pass or fail by chance)?
3. Do the two mutants red the cell at the assertion the STATUS names (`AgentFrameRecorderCellTests.cs` 357 and 358), not at a control? Read the logs.
4. Does any summary comment or README sentence say more than its code line does? Check each changed sentence against its source line at the head, including the seat's open observation O-2 (the "writes ONE line" sentence vs `SignInRoutes.cs` around line 184) and O-1 (the receiver paragraph still naming only My Drive): grade each.
5. Is each README route paragraph's order the code's order (`ServerHost.cs` mapping order)?
6. Does any added line write, keep or relay a value (a request byte, a setting value, a key) anywhere it was not before (logs included)?
7. The hosted run (push run 47531476963, `s8-hosted3.out`) and the pull request's check-runs on the head by GET: list each check's name, status and conclusion at the time you read (CodeQL may still be running: say so, do not wait for it).

**How to report:**
- Grade each finding Blocker, Major, Minor or Info, each with FOUND, TESTED (and what was NOT tested) and HOW (the command, with a positive and a negative control where a count or absence is claimed).
- A Blocker or Major means NO GO for this round; Minor or Info only means GO WITH FINDINGS; none means GO.
- Finish with a short reply under 120 words: the VERDICT's last line, the count of findings by grade, and each Blocker or Major in one line.

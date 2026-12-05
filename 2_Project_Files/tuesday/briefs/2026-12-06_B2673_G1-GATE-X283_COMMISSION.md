# COMMISSION B2673 (Tuesday s434, 2026-12-06, written after a `date` that printed 02:45:18): ONE Opus G1 gate of OXPd pull request 200 (seat X283, kits B2667A/B/C, lane SRVSP, OXPD2-92 SharePoint scan + owed 345, 346; round 1 of 2), per kit B2667A's FOR TUESDAY (`:194`-`:195`) and its Q answer of ONE G1 gate

**You are a read-only gate reviewer** (Opus). Decide whether the change at head `18d80b4c620ab4f8f125f36051f70eedc32d18bc` (branch `b2667a/x283-oxpd2-sharepoint-scan-345-346`, one commit on main `62c801ef2a2c64dceae667be1ba54e4135f9824f`, repo `datasecau/OXPd_2`) is correct, safe and described truthfully. Round count: NO GO 0 of 2 on this lane; this is round 1.

**Where you may write:**
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2673_verify/`: create it, and STOP if it already holds anything. Write VERDICT.md, whose LAST line is exactly `GATE B2673-X283: <GO|GO WITH FINDINGS|NO GO>`, plus your evidence files.
- Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s434/g2673/`.

**Limits (hard):**
- No write in any project folder (`/Volumes/Datasec_DEV/!CODING/...` is read-only to you). In the seat's clone `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2667a-x283/clone` use git READ verbs only, each with `git --no-optional-locks` (diff, show, log, rev-parse, cat-file, grep). No fetch, checkout, build, test or commit there.
- GitHub: `gh api -X GET` only, with `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`. No PR comment, review, merge or any other write. No Jira, mail, board post, device, Azure or browser.
- Compiling or running tests is optional and NOT expected: another OXPd seat (X285) is using the shared heavy slots. If you must, copy the tree into your scratch (`git --no-optional-locks archive 18d80b4c | tar -x -C <scratch>/tree`) and run there with `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/dotnet/dotnet` and `DOTNET_CLI_HOME` in your scratch; say what you ran. The seat's runs are evidence to weigh, not to repeat by default.
- Never open `4_Credentials/` or `3_Access_Keys/` contents. Never cd. Never delete.

**Sources (read each WHOLE with the Read tool, never through `cut -c` or `head`; the diff is large, read it in pages):**
1. The diff `62c801ef..18d80b4c` (7 files, +1212 -14), from the clone (`git --no-optional-locks diff 62c801ef 18d80b4c`), checked once against `gh api -X GET repos/datasecau/OXPd_2/compare/62c801ef...18d80b4c` (file list and counts): say whether they agree.
2. The changed product files whole at the head (`git --no-optional-locks show 18d80b4c:<path>`): `src/Datasec.Suite.Server/Panel/SharePointRoutes.cs`, `src/Datasec.Suite.Server/Panel/ScanRoutes.cs`, `src/Datasec.Suite.Server/Panel/PanelSessions.cs`, `src/Datasec.Suite.Server/Panel/TeamsRoutes.cs` (the summary), `src/Datasec.Suite.Server/ServerHost.cs` (route order). The two test files: `tests/Datasec.Suite.Server.Tests/PanelSharePointScanCellTests.cs` (new, 673 lines) whole and the changed regions of `tests/Datasec.Suite.Server.Tests/PanelMailComposeCellTests.cs` with their context. Read the SharePoint module source each new route calls only where a question needs it (`src/Datasec.Suite.SharePoint/**`, e.g. `SharePointFiles.cs` `UploadAsync` and `SetColumnValuesAsync`), citing lines.
3. The seat's STATUS: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-06_B2667C_X283_STATUS.md` (39885 B, 272 lines); its two earlier HANDOVERs in the same folder (`..._B2667A_X283_HANDOVER.md`, `..._B2667B_X283_HANDOVER.md`) for the decisions carried.
4. The kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2667A_SEAT-X283_oxpd2-sharepoint-scan-345-346.md` (THE DECISIONS D1 to D7, THE REQUIRED SECTION B1 to B6, OUTSIDE THE FRAME, its stamp's Q answers: those are Tuesday's rulings as coordinator, not the product owner's).
5. Evidence in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2667a-x283/logs/`: `s4-compile-pass.txt`, the thirteen `mt-*.log` (at least `mt-mSpNoKeyCheck.log`, `mt-mSpTargetAsOneDrive.log`, `mt-mSpColumnFailureIgnored.log`, `mt-mCreateCatchNarrowed.log` whole; the rest by their `[FAIL]` and assertion lines), and `s8-hosted3.out`.

**Questions (kit B2667A's FOR TUESDAY, in substance):**
1. Can a request make the host write into a library without the session's key, while SharePoint is off, into a library or folder the session did not list, or with a column of another library (D3, D4)? Walk the page route and the POST route line by line; say for each check whether it runs BEFORE any Graph call.
2. Can a scan replace an existing file (D5; SP06 `session409`)? Name the conflict behaviour the upload uses, with its source line.
3. Is a scan whose columns were not written ever answered 200 (B3)? Trace every failure branch of the receiver's SharePoint arm to its status code.
4. Can any value, id, column name or file name reach a log, a page or an exception text (B4)? List each new log/exception/page write and what it carries.
5. Are OneDrive and Teams scans unchanged: is any landed P, TS or MC01-MC07 cell edited (diff of those test regions must be empty), and does the receiver's new SharePoint branch placed before the Teams branch change which branch a Teams or OneDrive target takes?
6. Is MC08 a true proof of the catch (D7): do its two rows reach the create's catch arms, and does `mCreateCatchNarrowed` red them at a probe, not at a control? Same probe-vs-control question for SP04's rows under its four mutants and SP01 under its two.
7. The number pattern `^-?[0-9]{1,15}(\.[0-9]{1,15})?\z` and the date write (D4 writes 00:00 UTC): any input that passes the checks but writes a value the column would refuse or misread? Grade as limit or defect.
8. Does any summary comment say more than its code line (D6 sentences in `SharePointRoutes.cs:15`-ish and `TeamsRoutes.cs:16`, `ScanTarget`'s summary per the STATUS DEVIATIONS 3)?
9. The hosted run (push run 47537312574) and the pull request's check-runs on the head by GET: list each check's name, status and conclusion at the time you read (CodeQL may still be running: say so, do not wait for it).

**How to report:**
- Grade each finding Blocker, Major, Minor or Info, each with FOUND, TESTED (and what was NOT tested) and HOW (the command, with a positive and a negative control where a count or absence is claimed).
- A Blocker or Major means NO GO for this round; Minor or Info only means GO WITH FINDINGS; none means GO.
- Finish with a short reply under 120 words: the VERDICT's last line, the count of findings by grade, and each Blocker or Major in one line.

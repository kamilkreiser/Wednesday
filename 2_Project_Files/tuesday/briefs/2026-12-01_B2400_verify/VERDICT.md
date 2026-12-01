GATE B2400: GO @ b327c54 on main c1c6598

Tier G2, round 1 of 2, read-only. Judged from the diff, the proof logs, the source at the head and the hosted job logs read directly.

## Answers
1. **Condition read.** The added wait is `!scans.TryFind(scanId, out _)`. `PanelScans.TryOpen` returns `Busy` from `_scans` (table full, or an entry for the same session) under the table's lock, and `TryFind` reads the same `_scans` under the same lock. The route's `finally` forgets the scan first in its own order (`scans.Remove`, then `CloseScan`, then `WipeJob`), while the receiver's `Fail` wipes the folder before it rethrows. So the folder wait (`SpoolFolders == 0`) can end while the scan is still held, and the new wait closes that gap. TESTED: row mFinallyLate (forget delayed 3 s): PASS, Total 1, Failed 0, 4 s.
2. **Bounded, not vacuous.** It uses the cell's own `WithinAsync` (20 s). Row mNeverForgets (the forget removed): FAIL in 20.7 s with "the aborted scan is forgotten: not within 20 s", well under the cell's 120 s timeout. The control `Assert.True(scans.TryFind(scanId, out _), ...)` runs after the stalled upload is being read and before the abort, so the wait cannot pass for want of a scan or a wrong id. Green runs pass it.
3. **Same failure as hosted.** pt-mFinallyLateOldWait.log: `Expected: SeeOther` / `Actual:   Conflict` at the second POST's `Assert.Equal` (line 748 in that tree). Hosted main and pull request 112 failed at line 745 with the same two lines. The 3-line offset is the added control and wait, so it is the same assertion. Both proof runs (proof.out, proof-r.out): `PROOF: 3 of 3 MATCH, 3 of 3 undone equal`.
4. **Footprint.** GitHub compare c1c65984...b327c546: ahead 1, behind 0, one commit with one parent c1c65984, one file (`PanelCellTests.cs`, +6 -0). The patch holds no src, csproj, lock or other cell. The added lines hold no sleep, retry or repeated assertion.
5. **Hosted, run 46644890765, attempt 1.** Four checks success. linux: total 3900 (equal to main's), failed 0, succeeded 3896, skipped 4, 0 warnings, 0 errors, GUARD 40. windows: total 3900, failed 0, succeeded 3879, skipped 21, GUARD 41. rules: Ran 121 (floor 121), RULES clean (969 files). secret-scan: both planted controls found, no leaks found. CELL-WATCH count 0 in both test jobs. No failed-cell line (the pattern fired once in the earlier failing log, so the zero here is real). CodeQL ran on the branch (csharp, python, actions: success).

## Findings (ranked)
1. NOTE, no action. FOUND: the product still wipes before it forgets, so a device that retries at once meets the same 409 window. TESTED: not tested, and out of scope (a product question, test-only lane). HOW: reading `ScanRoutes.cs` and `ScanReceiver.cs` (`Fail`).
2. NOTE. FOUND: the race itself is never forced at the unmutated tree; the forced forget delay is the proof, as the kit says. HOW: proof rows plus the source order.
3. NOTE. FOUND: the seat did not read the two other panel test files for the same wipe-before-forget order (its OUTSIDE (i), unmeasured there). HOW: STATUS. Not a blocker for this change.

No pull request exists yet for this branch; its own CodeQL and four checks must read success before landing.

## FOR RECORDS
Server cells: the test that aborts an upload now waits until the host has forgotten the aborted scan, not only until its spool folder is gone, before it opens the second scan. The earlier wait could let the second scan meet the still-held one and get a 409, which hosted linux showed twice. A forced 3 s delay of the forget made the earlier wait fail every time and the new wait pass. Test-only, one file, 6 lines; hosted totals 3900 on both legs, no failures. Still open: whether the route should forget before it wipes; the hosted start stall; the long-hang class of the Server test executable.

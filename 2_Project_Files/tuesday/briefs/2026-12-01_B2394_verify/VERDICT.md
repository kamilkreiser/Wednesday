GATE B2394: GO WITH FINDINGS @ c9df7f3 on main 2e0041d

# Gate B2394 (G1, round 1, read-only): head c9df7f3ca2bb164be408d1bf2772ec178b639675 on BASE 21764321, main 2e0041d5

Written 2026-12-01 21:59 AEDT. No build, no test, no lock, no device, printer or tenant; GitHub reads by `gh api -X GET` only. Nothing written outside this folder (working copies of the diffs in the session scratchpad).

## What was read (MEASURED unless marked)
- The commission, the kit (373 lines, stamped), ANSWER-1, gate verdicts B2386 and B2382, the STATUS (259 lines, last line `READY B2388-X162: c9df7f3c...`).
- GitHub at 21:54: `commits/main` = `2e0041d5d667ad19079e54f9bdc47b8d87f2a772`; `matching-refs/heads/b2388/x162` = `c9df7f3c...`; `compare/21764321...c9df7f3c` ahead 1, behind 0, 23 files; no pull request from the branch (state=all, 0 rows).
- The diff `21764321..c9df7f3c` whole (2156 lines, 23 files, all under `src/Datasec.Suite.Server/` and `tests/Datasec.Suite.Server.Tests/`).
- At the head (lane clone, `rev-parse HEAD` = c9df7f3c, read by `git show` only): `ISecretStore`, `SecretValue`, `Oxpd1ClientOptions`, `Oxpd1Client` (constructor, setting reads, `SendAsync` head), `HttpIppTransport(Options)`, `PrintJobSender` (members, copy buffer, state accept), `MyDriveFiles.DownloadAsync/FetchAsync/ReadBoundedAsync`, `SessionGraphTokens`, `TokenBrokerException`, `ScanReceiver` (failure wipe), `PanelSessions` (Find, Drop, IsLive, Sweep), `ScanRoutes.ReceiveAsync` and `PanelScans`, P24.
- `compare/c9df7f3c...2e0041d5` (ahead 3, behind 1, 18 files) and the diff `21764321..2e0041d5` (2009 lines).
- Lane logs: `hosted/job-linux.clean.log`, `job-windows.log`, `job-rules.log`, `job-secret-scan.log`, `hosted.out`, `mutants.out` (via STATUS), `mt-mPrintAnyFile.log`, the rows file head. Check runs on c9df7f3c: linux, windows, rules, secret-scan, all `completed success` (ids 142580608854, ...765, ...711, ...228); no CodeQL (a branch push starts none).

## Answers to THE QUESTIONS
1. **The device admin credential.** Held by NAME only: `PanelDevice.AdminPasswordSecret` (`PanelDevices.cs:14`), read from `Suite:Devices:<i>:AdminPasswordSecret` and judged by the store's name rule (`PanelDevices.cs:112-116`, `:137-157`). The value is read per call by `Oxpd1PanelScanStarter.ReadSetting` (`Oxpd1PanelScanStarter.cs:78-89`) when the adapter asks (`Oxpd1Client` reads the setting at each of the three calls), and the store's `SecretValue` is disposed at once by `using (value)` (`:85`; `SecretValue.Dispose` zeroes its array). Residue by reading, named in README Limits: the value lives on as a .NET string, and the adapter builds the Basic header string from it (`Oxpd1Client.SendAsync`). No `recordFile` is passed, so the adapter writes no record. **Reach:** every failure of the three calls becomes `PanelScanStartException` with the fixed text "The scan was not started." (`Oxpd1PanelScanStarter.cs:66-74`), and the print failures become `PanelPrintException` "The document was not printed." (`PanelPrinter.cs:64-68`). `PanelDevice.ToString` (`PanelDevices.cs:17`), `PanelScanStart.ToString`, `HttpIppTransportOptions.ToString` and `SecretValue.ToString` are fixed texts. No `ILogger` is used in added `S/` code. Pages render handles, names and the form key only; the print redirect carries the parent HANDLE (`PanelRoutes.cs`, `item.Parent`; N08 asserts it). N10 searches every captured log line for the admin value, the pin, the item id and the file marker, with a fired control. Answer: **no path by reading**. **`PanelDevices.Read`** refuses a non-integer index, serial, host, port, pin, printer address (scheme, user information, query, fragment, host equal to `Host`), secret name and a duplicate serial. Every refusal is `SuiteHostException(InvalidOptions, <entry path>:<key>)`, so it names the key, never the value (N04, six refusal rows). **One gap: F2** (a printer address the transport always refuses passes the build).
2. **Print.** The order in `PrintAsync` (`PanelRoutes.cs:402-476`): HTTPS; live session (403); form (413); key (`:423`, 403 NotAllowed); `PrintFileAsync` (`:645-666`: one `file`, held, `EntryKind.File` at `:653`, `IsPrintable` at `:659`); device record (`:436`, 503 with nothing downloaded); then the download (`:446`); then the printer. The GET page (`:374`) downloads nothing. Answer: **no download or print without the key, a record, or a held printable File.** **Zeroing:** the array the Server holds is zeroed in a `finally` around the print (`:470`) on every path after the download returns. Before that, no bytes are held. Library residues (F6): `MyDriveFiles.ReadBoundedAsync`'s `MemoryStream` growth and chunk buffer, the array dropped by its `DownloadLength` refusal, and `PrintJobSender`'s 80 KB copy buffer are not zeroed.
3. **Scan and sessions (gate B2382 F1/F2).** `EndSession` runs `Drop` first (`PanelRoutes.cs:625`), then `RemoveSession`/`CloseScan`, then `WipeSession`. `TryOpen` asks `isLive` under the `PanelScans` lock before anything else (`ScanRoutes.cs:316-344`, `:323`); `Ended` is 403 SignInAgain (`PanelRoutes.cs:323`). After the start, `TryFind` re-checks (`:357`). Tidy runs first in `LiveSessionAsync` (`:596`), in `SignOutAsync` (`:508`) and in `ReceiveAsync` (`ScanRoutes.cs:49`). The prune in `ScanAsync` is gone. An ended session can open no scan (any `Drop` before `TryOpen`'s lock is seen; any `Drop` after it is followed by `RemoveSession`, which waits for that lock) and can keep none past the next page or receiver request. **Lock order (D-F1 d) holds everywhere by reading:**
   - `TryOpen` and `Prune` call `PanelSessions.IsLive` under the `PanelScans` lock.
   - No `PanelSessions` member calls out under its `_sync` (`Find`, `Open`, `Drop`, `IsLive`, `Count`, `Sweep` touch only their own dictionary).
   - `EndSession` takes each lock alone. `Tidy` closes and wipes outside the lock (`ScanRoutes.cs:370-380`).
   - `CloseScan` and `WipeJob` take only their own library locks (STATUS reading, re-read for `CloseScan`).

   **The opposite side: F1.**
4. **P24.** I agree with the seat that the change **KEEPS** the window, neither removing nor widening it. The mechanism, more exactly than the STATUS gives it:
   - The library's failure path wipes the job itself (`ScanReceiver.cs:274-284`, the wipe at `:284`) inside `receiver.ReceiveAsync`, BEFORE the route's `finally` forgets the scan (`ScanRoutes.cs:112`).
   - P24 waits only for the folder to go (`PanelCellTests.cs:743`). That condition can be true while the scan is still held, so the next POST meets `Busy` and gets 409.
   - This change does not move that `finally`. Its tidy forgets only scans past the window or of a session that is not live, and P24's session is live and its scan young.

   **A follow-up owed item is needed (test only):** P24 should wait until `PanelScans.TryFind(<the first scan id>)` is false (or until the stalled request's server side has ended) before its second POST. No product change is needed. The cell is landed, so this is outside this lane. A P24 red on this PR's merge-ref run reads as that known race, not as this change.
5. **Gate B2386 F1/F2/F5/F6.** The failed start wraps its stop in `try`/`catch (Exception)` and then `throw;` (`HostRig.cs:158-168`; the stop at `:160`). The refused build wraps its dispose in `try`/`catch (Exception)` and then `throw;` (`ServerHost.cs:107-117`; the dispose at `:109`). Each `throw;` rethrows the outer catch's exception (the start's, or the `SuiteHostException`). The wait line prints `none (wait)` (`CellWatch.cs:104`). All four listings go through `ListOrNull` (`CellWatch.cs:485`; used in `Threads`, `Read`, `Waits` and `InotifyFds`, which is now `int?`). The guard takes `IOException` (including `DirectoryNotFoundException`) and `UnauthorizedAccessException`. Red-first proved HT01 ×2, HT02 and K06 red at BASE with the predicted exception types (STATUS table). Mutants mStartStopUnguarded, mBuildDisposeUnguarded, mWaitNamesThread and mListUnguarded MATCH.
6. **Cells and hosted.**
   - The new panel cells drive the real host and routes through `PanelRig`. The device cells point at an `example.test` name or the rig's own loopback port.
   - Red-first: 229/10, every predicted row red with the predicted cause. Green: 253/0. Whole solution: 3801/0, twice (STATUS).
   - Mutants: 18 MATCH. The 19th, mPrintAnyFile, I read myself in `mt-mPrintAnyFile.log`: N07 `notpdf` is red as expected, and the one extra red is H13 at 120 s with the CELL-WATCH line `step start | sync | 45 s` (log line 78). H13's stack runs the sign-in route, not print. That matches Tuesday's 247-class ruling.
   - **Edits beyond the 19 that would stay green: F4.**
   - Hosted at c9df7f3c, read by me:
     - linux `total: 3801` twice, `failed: 0`, `succeeded: 3797`, `skipped: 4`, Server.Tests passed in 1m 01s, `GUARD: clean (38 files)`.
     - windows `total: 3801`, `failed: 0`, `succeeded: 3780`, `skipped: 21`, `GUARD: clean (39 files)`.
     - `RULES: clean (956 files)`.
     - secret-scan: control `leaks found: 1` on the plant and 25 in the neutral control; `no leaks found` on the repository.
     - `CELL-WATCH` 0 lines in both legs (control: `Running tests from` 30 each).
7. **Merge surface (`compare/c9df7f3c...2e0041d5`).**
   - 18 files, none under the two Server folders. No shared path, so no textual conflict.
   - `Datasec.Suite.Adapters.Oxpd1` gains only `Oxpd1Session.cs` and a README change; its csproj is unchanged, so the lock entries this branch adds (deps `Datasec.Suite.Logging`) stay valid. The new public types are `Oxpd1SessionKind`, `Oxpd1EndUserSessionCall`, `Oxpd1SessionResult` and `Oxpd1SessionCaller`. None collides with a name in `src/` or `tests/` at the head (whole-word `git grep -w`, 0 hits each; control `Oxpd1ScanCaller` found in 4 files). The internal types are invisible to the Server.
   - `Oxpd1CallbackCredentials.cs` changed only in a doc comment, so `IsDeviceKey` is unchanged.
   - Onboarding is not referenced by the Server (H12 list).
   - Answer: **nothing landed tonight changes what this branch compiles against, by reading.** The PR's merge-ref build is the proof (UNMEASURED by me).

## Findings (ranked; none blocks landing)
### F1 (LOW-MEDIUM; before a device run): an open scan is now tied to the panel session's 330 s idle sweep
- **FOUND:**
  - `Prune` forgets a scan whose session `IsLive` reports gone (`ScanRoutes.cs:358`), and `IsLive` sweeps sessions idle 330 s.
  - Only panel requests touch a session (`PanelSessions.Find`); an upload does not.
  - The receiver runs the tidy before its own `TryFind` (`ScanRoutes.cs:49`). So a device upload that starts more than 330 s after the user's last panel page meets 404, and the scan is lost.
  - If the session idles out while an upload is running, the next panel or receiver request on the host closes and wipes that job under the upload.
  - At BASE the only bound was the 30-minute scan window. This follows from the kit's D-F2 (a). README "Tidy first" (`README.md:186`) states the rule, but the Limits do not name the lost-scan consequence.
  - It fails closed (no data reaches a wrong place).
- **TESTED:** N03 `page` proves that the forget happens; no cell has an upload later than 330 s.
- **HOW:** name it in the records and the README Limits now. Measure real scan-to-upload times at the device run. If they can pass 330 s, either let the receiver path prune by the window only, or have an open scan keep its session's last use fresh.

### F2 (LOW): the device table accepts a printer address the transport always refuses
- **FOUND:**
  - `PanelDevices.Read` (`PanelDevices.cs:102-109`) does not require a port. `ipps://host/path` has `Uri.Port` -1 (`ipps` is not a scheme .NET knows).
  - `HttpIppTransport.Target` refuses `Port <= 0`; its own cell lists `ipps://127.0.0.1/ipp/print` as refused (`tests/Datasec.Suite.Jobs.Tests/HttpIppTransportTests.cs:117`).
  - So such a record builds and every print to it is 503. The cells' own `Remote()` records use this form (they never reach the transport).
  - INFO: an IPv6 `Host` is compared with the bracketed `IdnHost`, so it may never match.
- **TESTED:** reading plus the transport's landed cell. No N04 row.
- **HOW:** require `printer.Port > 0` (an explicit port for `ipps`), and add an N04 row.

### F3 (LOW): every panel page now needs the spool's settings
- **FOUND:**
  - `Tidy` resolves `ScanReceiver` and `JobSpool` on every panel page before the session check (`PanelRoutes.cs:635-639`, called at `:596`, `:508`).
  - A host without `Suite:Jobs:SpoolRoot` therefore answers 500 on the launcher, browse and sign-out, where BASE answered them. The refusal names only the key.
  - The seat named this (OUTSIDE ix); README `:186` states the need.
- **TESTED:** reading.
- **HOW:** resolve the two services only when `Prune` returns an entry. An entry can exist only after the spool opened a job, so this removes the regression without changing behaviour.

### F4 (LOW; test strength): product edits that stay green beyond the 19 mutants
- **FOUND, by reading the cells against the code:**
  - `IppPanelPrinter.Taken` returning true for every state (`PanelPrinter.cs:77-78`). No cell drives a printer answer: N08 and N10 use `FakePrinter`, and N09 `wrongpin` ends at TLS.
  - Dropping any `Outcome`, option-set or `ScanJobId` check, or `with { Execute = true }`, in the starter (`Oxpd1PanelScanStarter.cs:47-64`). No cell reaches an answered device call.
  - N06 `nosecret` does not discriminate: with a secret, the loopback host's non-OXPd answer is also 503.
  - Removing the zeroing (`PanelRoutes.cs:470`) or the `using (value)` (`Oxpd1PanelScanStarter.cs:85`).
  - The `PrinterUri` user-information, query and fragment tests, and the `SoapPort` range and entry-index tests (`PanelDevices.cs`).
  - The `Tidy` in `SignOutAsync` (`PanelRoutes.cs:508`).

  The disposal and zeroing are correct by reading; their absence would not be seen.
- **TESTED:** reading only.
- **HOW:** a follow-up lane with an OXPd stub device (the adapter's test project has one) and an IPP stub (`IppStub` in Jobs.Tests) for the success paths and the job states, plus N04 rows for the three address tests and the port.

### F5 (INFO): the after-start re-check cannot tell an ended session from a finished upload
- **FOUND:**
  - `TryFind` after the start (`PanelRoutes.cs:357`) also fails when the device's upload has already been stored and forgotten before the starter returned.
  - That answers 403 SignInAgain after a stored scan.
  - With a real device this is improbable, because the third call answers before the scan runs (UNMEASURED).
- **TESTED:** reading.
- **HOW:** none now; note it for the device run.

### F6 (INFO): residues, all by reading
- **FOUND:**
  - The print's download catch (`PanelRoutes.cs:448`) does not take a `TokenBrokerException`. If the broker session ends after the page's check, the result is an unhandled 500, logged with the broker's fixed reason text only. Browse has the same filter at BASE (`:190`).
  - The library copies of document bytes named in answer 2 are not zeroed.
- **TESTED:** reading.
- **HOW:** owed to a library lane if wanted.

### F7 (NOTE): the seat's two deviations are forced and correct
- P22's body line (`PanelCellTests.cs:677`, NotFound page) follows from the 404.
- `PanelFakes.cs:410` (the signature gaining `also`) is the only way to add the parameter.

## FOR-RECORDS
- **Test hosts:** a test host whose start fails, and a host build refused at its TLS certificate, now leave with their own exception even when the disposal after them throws or passes its bound. The watch line names no thread for a wait phase, and no /proc listing can throw out of the watch or the census.
- **Ended sessions:** an ended panel session (a sign-out or a broker refusal) opens no scan. A scan whose session ended while it started answers SignInAgain. Every panel page and the receiver first forget the open scans that are past the 30-minute window or whose session is no longer live. A panel session idle for 330 s counts as not live, so a scan whose upload begins after that idle time is forgotten (owed: measure real scan times on a device).
- **Device table:** the host now reads a device table from configuration: address, SOAP port, certificate pin, printer address, and the NAME of the secret holding the device's admin password. The password is read from the secret store at each device call and the store's copy is cleared at once.
- **Scan and print:** the scan start calls the device's OXPd 1.x scan operations. Print downloads the PDF from My Drive, sends it over IPP to the device's printer address pinned to its certificate, and clears the downloaded bytes afterwards. Both are proved against fakes and the host's own loopback address only; no device has been called.
- **Not exposed:** no admin password, pin, item id or file byte reaches a page, a log line or an exception text, by reading and by cell.
- **Owed:**
  - the device's EndUserSession at sign-out;
  - a device run of scan and print;
  - a port check on the printer address;
  - success-path cells against stub devices;
  - P24's wait for the scan to be forgotten (a known test race, unchanged here);
  - the hosted start stall (its cause still unmeasured);
  - the start-failure disposal of the agent, sign-in and panel rigs.

GATE B2373: GO WITH FINDINGS @ 56bfaef on main e5322eb

# Gate B2373 (G1, read-only): lane N7a, host panel routes and scan receiver, head 56bfaefbd029ec806725915f6d90897c5c6cbc06

Written 2026-12-01 01:24 AEDT (`date`).

## What was read and checked (MEASURED unless marked)
- The kit (B2365 r1, all 459 lines), ANSWER-1, -2 and -3, the STATUS (421 lines, last line `READY B2356-X152: 56bfaefb...`), and the lane's rows file, mutants.out, red-first log and hosted job logs.
- `gh api -X GET compare/e5322eb4...56bfaefb`: ahead 1, behind 0, 13 files. Each blob id matches `git ls-tree` in the lane clone at 56bfaefb (the clone is clean, HEAD = 56bfaefb). The tree was exported with `git archive` into `scratch/`, and the whole diff (2851 lines) is in `diff/full.diff`.
- Every added and changed source line was read in full: PanelSessions.cs, PanelRoutes.cs, ScanRoutes.cs, PanelScanStarter.cs, ServerHost.cs, LibraryWiring.cs, the csproj, the README, and both lock files. The tests were also read in full: PanelCellTests.cs, PanelFakes.cs and the H12 line. I checked them against the landed ScanReceiver.cs, JobSpool.cs (CreateJob, WipeSession, Sweep), JobSpoolOptions, ScanReceiverOptions, MyDriveFiles.cs (conflict rule) and TokenBroker.SignOut.
- Lock files: the Server lock adds only the `datasec.suite.panel` Project entry. The tests lock adds that entry plus one dependency line under `datasec.suite.server`. The Panel csproj has no package or project reference, so the entry has no dependencies. Nothing else changed.
- Hosted run. I fetched the four job logs myself with `gh api --allow-escape-sequences -X GET actions/jobs/<id>/logs` into `hosted/`. Their byte counts equal the lane's copies (69494, 66104, 38623, 40724). The check-runs for the head are 4, all completed/success, with the same job ids.
  - linux: `total: 3592`, `failed: 0`, `succeeded: 3588`, `skipped: 4`, `0 Warning(s)`, `0 Error(s)`, `GUARD: clean (34 files)`.
  - windows: `total: 3592`, `failed: 0`, `succeeded: 3571`, `skipped: 21` (the same skip count as BASE), `GUARD: clean (35 files)`.
  - rules: `Ran 121 tests`, `UNIT-TEST FLOOR: ran 121, floor 121`, `RULES: clean (911 files)`.
  - secret-scan: 3 `no leaks found` lines.
  - These match ANSWER-3 exactly: 3592, 911, guards 34/35.
- Mutants. The rows file sha256 is `03a4c1c8...c6991`, equal to STATUS. It has 17 rows and each OLD text is one edit. mutants.out ends `MUTANTS: 17 of 17 MATCH, 17 of 17 undone equal` (RELAYED from the lane's run; I did not re-run it).
- Red first: `s3-red-build.log` holds 18 `error CS` lines.
- Sibling lanes. Main is now `dc916df6`: 4 commits past BASE (PR 98 Teams, PR 99 SharePoint, Mailflow `80eed6cd`, and the W1 writer `dc916df6`).
  - The three page lanes only ADD files under `src/Datasec.Suite.Panel/Apps/{Teams,SharePoint,Mailflow}/` and inside the test projects that already exist. They change no csproj, no lock file, and no landed Panel file (LauncherPage, PanelPaths and PanelFrame are untouched).
  - W1 touches only `src/Datasec.Suite.Adapters.Oxpd1/**` and its tests. Its test writes exactly `token=$AUTHUSER_OPAQUEAUTHNTOKEN$&device=$DEVICE_SERIAL_NUM$`, which matches the entry's field names.
  - **None of these changes any answer below.** The squash will land on a tree this head's hosted run never built, so the pull request's own CI on the merge ref is the check for that (landing.txt).

## Answers to THE QUESTIONS
1. **Can a panel page answer without a broker-checked session?** Every `/panel/*` page except the two assets needs a panel session. Sessions are created only after `ITokenBroker.GetTokenAsync(handle, device)` succeeds at the entry (P03 and P04; mutants mEntryNoBrokerCheck and mNoSessionCheck MATCH).
   - Only browse re-asks the broker on each request. The launcher, scan page, sign-out ask, print and **the scan POST** do not.
   - A panel session is not tied to the broker session's life. Each use resets its idle timer. See F1.
2. **Can a cookie, token, form key, scan id, secret or item id reach a page, a log or `Location`?** No, as far as reading and the cells show.
   - Entry `Location` is the fixed `/panel/apps`. Scan `Location` holds only a session handle.
   - The form key is rendered only into the scan page and the sign-out ask, which is its intended place.
   - Item ids are never rendered (P07, P08; mItemIdRendered).
   - Exception texts are fixed and every `ToString` is fixed.
   - P17, at Trace, covers the success path. ANSWER-2's filters (hosting `None`, `DfaMatcher` at `Warning`) are in ServerHost.cs.
   - NOT measured: the log lines of an aborted or failed upload. By reading they carry no path, because the hosting scope is off and the exception messages are fixed.
3. **Does any POST act without the form key?** No, by reading: scan checks it at PanelRoutes.cs:289 and sign-out at :405. Print POST acts on nothing (D9). But **no cell sends sign-out without the key** (F3).
4. **Can a scan job outlive a refused start, an upload or sign-out?**
   - Refused start: `Abandon` (P13, mStartFailKeepsJob).
   - Upload done or failed: `finally` Remove, Close and Wipe (P14, P16, mJobKept).
   - Sign-out: `RemoveSession` plus `WipeSession` (P18).
   - What **can** outlive its job is the host's `PanelScans` entry. An empty job can also outlive an un-posted scan until restart (F2).
5. **Does the receiver read a body for a wrong secret? Is its limit the per-job cap?**
   - Unknown scan: `404` before any read (ScanRoutes.cs:45).
   - Wrong secret: the landed `Authenticate` throws `JobNotFound` before `CopyAsync` (ScanReceiver.cs:86 to 94). P15 confirms this with a host-side read count.
   - The limit is `JobSpoolOptions.MaxJobBytes` from the one registered options object (ScanRoutes.cs:60, LibraryWiring.cs:58 to 61), never null. **No cell would notice it being set to null** (F3).
6. **Can the upload write outside the chosen folder or overwrite?** No, by reading:
   - The folder item id comes only from the session's own handle table, and only for `Kind == Folder` (PanelRoutes.cs:479). A `remoteItem` maps to `Other` and cannot be chosen.
   - Uploads go under `me/drive` (MyDriveFiles.cs:14 to 15).
   - The name is built by the host from a UTC time, a number and a fixed extension.
   - `@microsoft.graph.conflictBehavior` is `fail` (MyDriveFiles.cs:35, the library's), so a collision is `502`, not an overwrite.
   - P14 asserts the folder id in the session call.
7. **Is `Files.ReadWrite` the narrowest scope that works?** UNMEASURED.
   - By Microsoft's published permission tables (general knowledge, not read here), listing children needs `Files.Read`, `createUploadSession` needs `Files.ReadWrite`, and `.All` is not needed for `me/drive`. So `Files.ReadWrite` looks like the narrowest single scope for both.
   - **What would measure it:** a consented test registration in the agent-controllable tenant calling the three routes with a token holding only `User.Read Files.ReadWrite` (expect success), and a control with `Files.Read` (expect `403` on `createUploadSession`). That is a tenant action and outside this gate.
8. **Does any fake assert device or Microsoft behaviour as fact?**
   - The fakes do not: FakeGraph, PanelRig and the cell summaries each say ASSUMPTION or UNMEASURED.
   - One source comment overstates (F4).
   - The README's .NET claims (the 30000000-byte default, the scope made at any level) were MEASURED by the seat (STATUS STOP 2) and accepted in ANSWER-2.
9. **Could a cell stay green with a property broken?** Yes, by reading (F3). The kit's 17 mutants all MATCH.
10. **The hosted run on both legs at the head:** PASS, with numbers equal to ANSWER-3 (above).
11. **Probes:** NOT RUN.
    - The scratch build needs a NuGet package folder. Copying the project's `.tools/nuget-packages` into my scratch was REFUSED twice by the workspace path guard, which reads the `cp`/`tar` source as a cross-tree write. I did not override it.
    - A restore from nuget.org is a Microsoft service call, which the fences forbid.
    - The probe file is still in scratch, unbuilt: `scratch/tests/Datasec.Suite.Server.Tests/GateProbeTests.cs` (ports 47781 to 47783). It probes:
      - a copied cookie used from a second client, before and after a broker sign-out;
      - a receiver POST after sign-out;
      - a second scan POST;
      - a declared over-cap length;
      - an aborted upload.
    - Results by reading are in F1, F2 and F5.
    - Receiver after sign-out: `404` before any read (RemoveSession, then TryFind misses at ScanRoutes.cs:45), and P18 measures the `404` on both hosted legs.

## Findings (ranked; none blocks N7a, because the host's starter refuses every start)

### F1 (MEDIUM, must be closed before N7b wires a real starter): the scan POST does not re-check the broker, and a panel session outlives its broker session
- **FOUND:**
  - `PanelRoutes.ScanAsync` (lines 267 to 351) goes from `SessionOf` to `OpenScan` and then `IPanelScanStarter.StartAsync`, with no `GetTokenAsync`. `BrowseAsync` does check (lines 176 to 185).
  - `PanelSessions.Find` resets `LastUse` on every lookup (line 96), and nothing drops a panel session when the broker session ends. HP deletes the device browser's cookies at logout (spec 332 to 342, RELAYED), but a copy of the cookie held elsewhere keeps working. The cookie is a bearer value, not bound to device, UI context or connection.
  - As a result, after the user's broker session ends, a copied cookie still gets `200` from the launcher, the scan page (folder names from the handle table, plus the form key) and the sign-out ask. Its scan POST reaches the starter with the device serial.
  - Today the starter refuses, and the receiver's upload re-asks the broker (ScanRoutes.cs:131), so nothing is written to a drive. With N7b's `Oxpd1ScanCaller` it would start a scan on the device.
  - The STATUS names the launcher and scan page as needing no broker call. It does not name the scan POST.
- **TESTED:** by reading only (probe G1 NOT RUN). Not tested: whether the device's browser can leak the cookie at all. It is HttpOnly, Secure, SameSite=Strict, and pages are `no-store`; how likely a leak is remains UNMEASURED.
- **HOW:** in N7b, or a round 2 of this lane:
  - make `ScanAsync` call `GetTokenAsync(session.Handle, session.Device)` before `OpenScan`, mirroring Browse, with a cell like P09 `brokerrefuses` for the scan POST;
  - consider dropping the panel session when the broker refuses (or on the broker's session-ended event);
  - name "a copied panel cookie works until idle or sign-out" in the README Limits.

### F2 (LOW-MEDIUM, latent until N7b): a `PanelScans` entry can outlive its job and lock that session out of scanning for up to 30 minutes
- **FOUND:**
  - `ScanRoutes.ReceiveAsync` catches only `JobServiceException` (line 67). A client abort makes the landed receiver wipe the job and rethrow `OperationCanceledException` (ScanReceiver.cs:219 to 222), so the entry is never removed.
  - `JobNotFound` from a wipe under upload also keeps the entry (line 70).
  - A started scan the device never posts keeps its entry too.
  - Each such entry makes that session's next scan POST `409 TryLater` until the 30-minute window or sign-out (ScanRoutes.cs:217).
  - Entries of sessions swept idle count against the 64-entry table bound, so 64 stale entries refuse every scan host-wide for up to 30 minutes.
  - The window prune forgets entries without `WipeJob` (line 213). `CreateJob` never sweeps and nothing calls `JobSpool.Sweep()`, so an un-posted scan's **empty** job folder (no scanned bytes) stays until restart. The README's "until the spool's lifetime is applied when touched" is effectively "until restart".
  - `PanelScans` reads `TimeProvider.System` and a fresh `new ScanReceiverOptions().ScanWindow` (line 197) rather than the host's clock and the receiver's options. Today they are equal because the wiring uses defaults, but they diverge if either is ever configured.
- **TESTED:** by reading (probe G3 NOT RUN). Unreachable today: the refused start removes the entry at PanelRoutes.cs:337.
- **HOW:**
  - in `ReceiveAsync`, remove the entry in a `finally` on every path except a wrong secret or `JobBusy`, or check `spool.Contains(job)` in `TryOpen`'s prune;
  - `WipeJob` when the prune forgets an entry;
  - take the host's `TimeProvider` and the receiver's options;
  - add a cell: abort an upload, then a second scan POST.

### F3 (LOW-MEDIUM, test gaps: mutants beyond the kit's list that would stay green, by reading, NOT RUN)
- (a) Sign-out without its key check (`form is null || !session.KeyMatches(...)` made false, PanelRoutes.cs:405). No cell posts sign-out without the key, so P3 for sign-out is unguarded. SameSite=Strict blunts cross-site use.
- (b) Receiver body limit set to `null` or a larger value instead of `MaxJobBytes` (ScanRoutes.cs:60). P16 `overbound` sends 100 MiB + 1, well under 1 GiB, so ANSWER-2's "never unbounded" has no cell.
- (c) The one-scan-per-session check removed (ScanRoutes.cs:217). No cell sends a second scan POST (D7 `409`).
- (d) `scans.RemoveSession` removed from sign-out. P18's upload is still `404` through the landed receiver's `Probe` after `WipeSession`. The behaviour stays safe, but the host's own line is unguarded.
- (e) An unknown `folder` handle on the scan POST taken as the root. No cell covers it, but the upload would still go only into the user's own drive.
- **HOW:** add cells for (a), (b) (assert the feature's limit, or a declared `Content-Length` of cap + 1 refused with no spool bytes) and (c) in the next round of this route lane.

### F4 (LOW, wording): one source comment states device behaviour as fact
- **FOUND:** PanelRoutes.cs:40, `UiContextHeader`: "The header the device's browser sends on its requests (HP's browser specification: the UI context)". HP's line 792 (RELAYED) covers the top-level button's request. Sending `OXPd.UIContextId` on a panel form POST is UNMEASURED, as the README Limits say.
- **TESTED:** reading.
- **HOW:** reword to "the header this host expects on a scan POST (HP's browser specification line 792 names the UI context on the top-level request; on a form POST UNMEASURED)".

### F5 (LOW): an over-cap declared length is answered `400`, not D8's `413`
- **FOUND:** with `MaxRequestBodySize` = `MaxJobBytes`, a `Content-Length` above it makes Kestrel's body read throw (.NET behaviour, UNMEASURED here) inside the landed receiver's `CopyAsync`. Its generic catch maps that to `ScanRefused` (ScanReceiver.cs:212 to 232), so the route answers `400` (ScanRoutes.cs:124) and wipes. It is still bounded and wiped; only the status is wrong. The `IsReadOnly` `413` branch (line 54) is reached by no cell (STATUS says so).
- **TESTED:** reading (probe G3 NOT RUN).
- **HOW:** check `context.Request.ContentLength > MaxJobBytes` before `ReceiveAsync` and answer `413`, with a cell.

## Lock-file and partition checks
- 13 paths, all under the two owned folders.
- One `ProjectReference` added.
- H12 gains only `Datasec.Suite.Panel`.
- No slnx, props, `.github`, `build`, `packaging` or library file changed (compare file list).

## FOR-RECORDS
Lane N7a lands the host's panel. The home-screen button posts the user's opaque token and the device serial to `POST /panel/entry`, which is checked against the token broker and produces a host-only `__Host-dspanel` session cookie. The landed launcher, OneDrive browse (by per-session handles, never item ids), scan page and sign-out are served with their CSP, `no-store` and `nosniff`. Every panel POST carries a per-session form key. A scan receiver at `POST /jobs/scan/{scan}/{secret}` spools the device's multipart upload and uploads each file into the chosen My Drive folder under the conflict rule `fail`, then wipes the job. Print and the device-side scan start are not built: the host's scan starter refuses every start. The sign-in now asks `Files.ReadWrite` beside `User.Read`, so the app registration must allow it before any real sign-in. The framework's hosting log category is now off, which also drops its own Warning and Error lines. Hosted CI passed on both legs (3592 tests, rules 911 files, release guard 34 and 35 files). Every device and Microsoft behaviour in the cells is an assumption run against fakes. Open before the device-side scan start is wired:
- the scan POST must re-check the broker session;
- a stale open-scan entry must not lock a session out;
- cells for the sign-out key and the receiver's body limit.

## Scratch
`scratch/` holds the `git archive` of 56bfaefb, an unbuilt probe file and an empty `_probe/` folder: 20M (`du -sh`). No build ran, no port was opened, and nothing was written outside this folder.

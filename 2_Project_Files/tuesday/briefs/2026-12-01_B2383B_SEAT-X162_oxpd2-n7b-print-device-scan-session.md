From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is lane X162: lane N7b of plan B2356.** Its parts, in order: **Part F** closes gate B2382's findings F1 and F2 (F3 by a README line). **Part N** wires print from OneDrive, the device table and the scan start on the device. Every file, folder and branch of yours carries `X162`, `x162` or `b2383`. Any `.tools/b*` folder, branch, STATUS or `owner.txt` without one of these is NOT yours: read it as a claim only, never write it, never break its lock.

Marks:
- **MEASURED**: the drafter printed it with the instrument named (sidecar `.measured` beside this kit).
- **DERIVED**: source reading or arithmetic, not run.
- **RELAYED**: read in another record.
- **UNMEASURED**: nobody has measured it.
- **PREDICTED**: a number or colour this kit expects your run to print; nobody has run it.
- **NEVER RUN**: a STOP-severity check that nobody has run on a real output of this lane. A failure you can trace to this kit's own wording is `STOPPED: NEEDS TUESDAY`, never yours to amend.

Drafted 2026-12-01 by a read-only drafter (Opus) for Tuesday s354 (commission B2383, lane B). The drafter's first `date` printed `Tue  1 Dec 2026 04:45:37 AEDT`; writing started at `Tue  1 Dec 2026 04:52:33 AEDT`. The scratch folder `<d>` is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s354/d2383B`.

**What the drafter RAN (MEASURED):**
- `gh api -X GET` reads: `commits/main`, `pulls?state=open`, `git/matching-refs/heads/b2383` and `heads/b2`, the repository's `private` and `permissions.push`.
- A scratch clone `<d>/clone` checked out at `7c4dede5` (read with `git`, `grep`, `sed`).
- `<d>/facts.py` over that clone into `<d>/facts.out`: every `file:line` below, the cell census and the new-token counts (`MISSING 0`).
- `shasum -a 256` of the six seat tools.

**What the drafter did NOT run:** no build, no test, no mutant, no lock, no commit, no push, no device, tenant or Azure call. Every test number below is PREDICTED unless it is marked otherwise.

**BASE is `main` at the stamp (Stamp S2).** The drafter read `7c4dede56c0d47f1786b0612f2667647c15cee08` (PR 105's squash, one parent `c4dff40f`), tree `ab5b78ce7536a0bb387b28ed816f04df0ee9f625`, 947 tracked files. You cut ONE new branch `b2383/x162-n7b-print-device-scan` from BASE, add ONE commit inside THE OWNED PATHS, and push only that branch. Tuesday opens the pull request. **No rebase in this lane.**

## THE AUTHORITY (quoted, never paraphrased)
- Plan B2356 §BLUF 5 (`tuesday/briefs/2026-11-30_B2356_OXPD-NEXT-LANES.md:16`): "N7b adds print through `PrintJobSender`, the device registry, and the real scan start."
- Plan B2356 lane row (`...NEXT-LANES.md:93`): "print (`MyDriveFiles.DownloadAsync` → `PrintJobSender` over `HttpIppTransport` with the printer's pin), the scan start through `Oxpd1ScanCaller`, a device table (address, pin, credential)"; owned paths (`:79`): "the same as N7a, plus `Datasec.Suite.Jobs.Transport` gaining a ProjectReference".
- Kit X152 r1 (`tuesday/briefs/2026-11-30_B2365_SEAT-X152_oxpd2-n7a-host-app-routes-r1.md:357`): "**Owed to N7b:** print, the device table, the scan start through `Oxpd1ScanCaller`, and the device's `EndUserSession` at sign-out."
- Commission B2383 lane B: "FIRST ITEMS: gate B2382 F1 ... and F2 ...: cells RED at BASE, GREEN after, mutants per finding. B2382 F3 ... is included if it sits in the same paths." "Any device call, HP-facing step, or Azure step is a STOP."
- Gate B2382 (`tuesday/briefs/2026-12-01_B2382_verify/VERDICT.md`, section Findings): F1 "If a parallel request's broker refusal or a sign-out runs `EndSession` inside that window, the scan POST still opens a job and a `PanelScans` entry for a dropped session and calls the starter"; F2 "`Prune` runs only inside `ScanAsync`"; F3 "two early 413 returns in `ReceiveAsync` sit outside the `finally`".
- **Every D-line and Q-line below is Tuesday's choice as coordinator. None is the product owner's, unless the stamp says so.**

## BLUF
1. **Part F (first in the commit's order of reading):**
   - **F1:** `EndSession` now drops the panel session FIRST. `PanelScans.TryOpen` refuses, under its own lock, a session the table no longer holds. After a successful start, a scan that is no longer open answers `403` SignInAgain. Cells N01 (the window before the open) and N02 (the window during the start) are RED at BASE.
   - **F2:** every panel page and the receiver forget, close and wipe the open scans that are past the scan window OR whose panel session is gone (idle-swept), before anything else. Cell N03 is RED at BASE.
   - **F3:** no code. The README names both early `413` answers as intended (F3's own HOW: "none needed now").
2. **Part N (N7b):**
   - **D-N1 the device table** (the plan's Q-N7b-1, open since 30 Nov): configuration `Suite:Devices:<i>:*`, with the device's admin password held in the host's secret store BY NAME (Q-N1, default; **may be the product owner's**).
   - **D-N2 the scan start:** `Oxpd1PanelScanStarter` makes three admin calls through `Oxpd1ScanCaller` (default basic options, default file options, `StartScanJob`). It is bound in place of `NotWiredPanelScanStarter`.
   - **D-N3 print:** the print page (`GET`) and the print (`POST`): `MyDriveFiles.DownloadAsync`, then `PrintJobSender` over `HttpIppTransport` with the device's pin, behind a new seam `IPanelPrinter`.
   - **D-N4 `EndUserSession` is NOT in this lane.** No library calls it: `EndUserSession` occurs in 1 file under `src/`, the Server README (MEASURED; control: 3 files under `contracts/`). Adding a caller is an `Adapters.Oxpd1` change, outside the owned paths (Q-N4).
3. **Size (DERIVED):** 7 new source files, 29 new test cases, 4 landed cells changed (H12, P13, P20, P22), 15 mutants, two `ProjectReference` lines and two lock files. One seat, one G1 gate (security surface: a device admin credential is used by the host for the first time).
4. **Nothing in this lane touches a device, the tenant or Azure.** Every device answer is a fake's or the rig's own loopback host; the success path of a real scan start and a real print is NEVER RUN (a device run needs its own word).

Project root `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`<project>`). The shared checkout `<project>/2_Project_Files` (`<repo>`) is **READ ONLY**. **Your clone: `<project>/.tools/b2383-x162/clone` (`<clone>`)**, origin `git@github.com:datasecau/OXPd_2.git`. Lane folder `<project>/.tools/b2383-x162` (`<lane>`). Tools `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2356/seat-tools/` (READ and COPY only; the same six files kits X152 and X160 used). **Port block: none of your own.** The rigs bind `https://127.0.0.1:0`; the device records of N06 and N09 point at the rig's own HTTPS port.

**You do NOT:**
- open, comment on, close or merge a pull request; push any ref but `b2383/x162-n7b-print-device-scan`; push to `main`; force-push; or amend, reset or rebase a pushed commit;
- change a repository or organisation setting or a code-scanning alert, or call Jira;
- write any file of `<repo>` or of `<project>/.tools/b*/**` but `<lane>`;
- write `heavy-slots` or a lock folder except through the runner;
- change any path outside THE OWNED PATHS; add a package;
- touch the slnx, the props, `.github/**`, `build/**`, `packaging/**` or `deploy/**`, or any library folder (`src/Datasec.Suite.{Panel,Jobs,Jobs.Transport,OneDrive,Graph,Sessions,Identity.Entra,Adapters.Oxpd1,Adapters.Oxpd1.Agents,Devices,Data}/**`, `contracts/**`);
- connect to any printer, device, tenant or host but `127.0.0.1`; read `Source_Documents/`, any key folder, `<project>/4_Credentials/.env` or a sibling project;
- message a human; run az, docker or ssh beyond what `git` runs; send HTTP to any host but through `gh api -X GET` and `git`;
- delete anything (quarantine to `<lane>/_quarantine/`); type `cd`.

**Every id, token, name, address, password, pin and file byte in the tests is SYNTHETIC and made in the test.**

model: claude-opus-5-5. `<project>/CLAUDE.md:7` "every agent on this project runs on the newest Opus" (RELAYED from kit X160). **Launch carries `BRIEF_SEAT_LEVEL=opus` and `CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude` inside the quotes.** Gate: **ONE G1 gate**.

## READ WHOLE, BEFORE STEP 1 (long files in pages of at most 100 lines)
1. This kit (your Step-0 copy).
2. `<project>/CLAUDE.md`, and the last six entries of `<project>/1_Project_Definition/CLARIFICATIONS.md`.
3. Gate B2382 `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2382_verify/VERDICT.md`.
4. Kit X160 `.../tuesday/briefs/2026-12-01_B2377_SEAT-X160_oxpd2-n7a-followup-s12.md`, sections THE CODE's D-F lines, THE CONTROLS, THE WORK, HEAVY and STANDING LINES, and kit X152 r1's HEAVY and STANDING LINES (they apply here unless this kit says otherwise).
5. In `<clone>` at BASE, whole: every file of `src/Datasec.Suite.Server/` and `tests/Datasec.Suite.Server.Tests/`. Also `src/Datasec.Suite.Adapters.Oxpd1/{Oxpd1Scan,Oxpd1Client,Oxpd1ClientOptions,Oxpd1ReadResult}.cs`, `src/Datasec.Suite.Jobs/{PrintJobSender,PrintJobTypes,ScanReceiver,JobSpool}.cs`, `src/Datasec.Suite.Jobs.Transport/{HttpIppTransport,HttpIppTransportOptions,IppTransportException}.cs`, `src/Datasec.Suite.OneDrive/MyDriveFiles.cs`, `src/Datasec.Suite.Panel/Apps/OneDrive/{PrintPage,OneDriveViews}.cs`, `src/Datasec.Suite.Secrets/{ISecretStore,SecretValue}.cs`, `src/Datasec.Suite.Sessions/ITokenBroker.cs`.

## THE DECISIONS (each Tuesday's default; each a Question at the stamp)
**Part F:**
- **D-F1 (gate F1): the ended session cannot open or keep a scan.**
  - (a) `PanelSessions` gains `internal bool IsLive(string id)`: under its lock, the sweep, then `ContainsKey`. It does not change the entry's last use.
  - (b) `EndSession` (BASE `PanelRoutes.cs:506`) runs, in this order: `sessions.Drop(session.Id);` then `foreach (PanelScan open in scans.RemoveSession(session.Id)) receiver.CloseScan(open.Job);` then `WipeSession(session.Id)`. **At BASE the order is RemoveSession (`:510`), Drop (`:515`), WipeSession (`:516`).**
  - (c) `PanelScans.TryOpen` becomes `internal PanelScanOpen TryOpen(PanelSession session, Func<string, bool> isLive, SpoolJobId job, string? folderItemId, out string? scanId)`, with `internal enum PanelScanOpen { Opened, Busy, Ended }` in `ScanRoutes.cs`. Under the `PanelScans` lock it first calls `isLive(session.Id)` (false: `Ended`), then the BASE rule (one scan a session, `MaxSessions` entries: `Busy`), then adds.
  - (d) **Lock order (DERIVED, frozen): `PanelScans`' lock may take `PanelSessions`' lock inside it; never the reverse.** `EndSession` takes each alone. Why this closes the window: a `TryOpen` that saw the session live added its entry before releasing the `PanelScans` lock, so the `RemoveSession` that follows `Drop` finds and closes it; a `TryOpen` after `Drop` answers `Ended`.
  - (e) `ScanAsync` (BASE `:323`): `Ended` runs `Abandon` and answers `403` SignInAgain; `Busy` runs `Abandon` and answers `409` TryLater, as at BASE.
  - (f) After the starter returns (BASE `:333`), `if (!scans.TryFind(scanId, out _))`: `Abandon(receiver, spool, ticket.JobId)` and `403` SignInAgain (the session ended during the start; `EndSession` already closed the scan). `WipeJob` of a gone job is an empty wipe (`JobSpool.cs:197`, DERIVED); if `CloseScan` or `WipeJob` throws for a gone job in your run, STOP.
  - **Named residue (OUTSIDE THE FRAME i):** a sign-out landing while the device call itself runs. The device may scan; its upload meets a scan id the host no longer holds: `404`, nothing stored. No device cancel is sent (D-N2).
- **D-F2 (gate F2, Q-F2): tidy before every panel page and the receiver.**
  - (a) `PanelScans.Prune()` (BASE `ScanRoutes.cs:333`) becomes `internal IReadOnlyList<PanelScan> Prune(Func<string, bool> isLive)`: it removes and returns every entry at least as old as the scan window OR whose session `isLive` says is gone.
  - (b) `PanelScans` gains `internal void Tidy(PanelSessions sessions, ScanReceiver receiver, JobSpool spool)`: `Prune(sessions.IsLive)`, then `CloseScan` and `WipeJob` for each entry returned.
  - (c) Callers: the FIRST line of `LiveSessionAsync` (before `SessionOf`); `SignOutAsync` before `SessionOf`; and `ScanRoutes.ReceiveAsync` after the HTTPS check and before `TryFind` (it gains a `PanelSessions sessions` parameter). The BASE prune loop in `ScanAsync` (`:317` to `:320`) is REMOVED (its tidy runs in `LiveSessionAsync`).
  - **Named residue (OUTSIDE THE FRAME ii, README Limits):** with no panel or receiver request at all on the host, a never-posted scan's empty job folder stays until the next such request, the spool's own expiry, or a restart.
- **D-F3 (gate F3): README only.** The receiver paragraph says that the declared-length `413` and the "limit can no longer be set" `413` leave the scan and its job as they are, by design (no secret checked yet), and that the second is reached by no request the drafter can name (DERIVED). No code.

**Part N:**
- **D-N1 (Q-N1): the device table.** New `S/Panel/PanelDevices.cs`:
  - `internal sealed record PanelDevice(string Serial, string Host, int SoapPort, string CertificateSha256, Uri PrinterUri, string AdminPasswordSecret)`, with `ToString()` returning the fixed text `PanelDevice`.
  - `internal sealed class PanelDevices`: `internal PanelDevices(IEnumerable<PanelDevice> devices)`; `internal bool TryGet(string serial, [MaybeNullWhen(false)] out PanelDevice device)` (ordinal); `internal static PanelDevices Read(IConfiguration configuration)`.
  - Keys, per entry `i` = 0, 1, ...: `Suite:Devices:<i>:Serial` (`Oxpd1CallbackCredentials.IsDeviceKey`), `:Host` (the `Oxpd1ClientOptions` host rule: a DNS name or an IP address only), `:SoapPort` (optional, 1 to 65535, default `Oxpd1ClientOptions.DefaultSoapPort`), `:CertificateSha256` (64 hexadecimal characters), `:PrinterUri` (absolute, scheme `ipps` or `https`, no user information, no query, no fragment, its host EQUAL to `Host`), `:AdminPasswordSecret` (a secret NAME of the host's secret store; the shape `SecretNames` accepts, read at source).
  - Any entry that breaks a rule, or a serial given twice, makes `Read` throw the landed `SuiteHostException` in the form `SuiteHostOptions.Read` uses (read it at source). Its text names the key, NEVER the value.
  - `ServerHost` registers `PanelDevices.Read(builder.Configuration)` as a singleton next to `PanelScans`. No `Suite:Devices` section means an empty table; the host still starts.
  - **The admin password is never in configuration.** It is read from the secret store, by name, at each device call.
- **D-N2 (Q-N2): the scan start.** New `S/Panel/Oxpd1PanelScanStarter.cs`, `internal sealed class Oxpd1PanelScanStarter : IPanelScanStarter`, constructor `(PanelDevices devices, Func<ISecretStore> store)`.
  - `PanelScanStart` (BASE `PanelScanStarter.cs:15`) gains a fourth member `string Secret` (the ticket's secret, 43 base64url characters, DERIVED from `ScanReceiver.cs:59` to `:61`); its `ToString` stays fixed. `ScanAsync` passes `ticket.Secret`.
  - `StartAsync`: no device record for `start.Device` → `PanelScanStartException`. Otherwise ONE `Oxpd1Client` for the call, disposed after it, with `new Oxpd1ClientOptions(device.Host, [device.CertificateSha256], device.AdminPasswordSecret) { SoapPort = device.SoapPort }` and a `readSetting` that reads that secret's value from the store as UTF-8 text and disposes the store's value at once (a missing secret is null).
  - Then three calls through `Oxpd1ScanCaller.CallAsync`, each `with { Execute = true }`: `DefaultBasicOptions()`, then `DefaultFileOptions(basic.FileType, basic.ColorMode)`, then `StartScanJob(start.UiContextId, basic, file, start.Destination, start.Secret, "scan")`. A result whose `Outcome` is not `Oxpd1Outcome.Answered`, a missing option set or job id, or ANY exception → `PanelScanStartException`. No value enters the exception.
  - No server context id, no cancel, no record file.
  - `ServerHost` binds `services => new Oxpd1PanelScanStarter(services.GetRequiredService<PanelDevices>(), () => services.GetRequiredService<ISecretStore>())` in place of `AddSingleton<IPanelScanStarter, NotWiredPanelScanStarter>()` (BASE `ServerHost.cs:80`). The class `NotWiredPanelScanStarter` STAYS (cell P13 uses it as an inner starter, `PanelCellTests.cs:430`).
- **D-N3 (Q-N3): print.** New `S/Panel/PanelPrinter.cs`:
  - `internal interface IPanelPrinter { Task PrintAsync(PanelDevice device, ReadOnlyMemory<byte> pdf, CancellationToken token); }`; `internal sealed class PanelPrintException : Exception` (fixed message `The document was not printed.`); `internal sealed class IppPanelPrinter : IPanelPrinter`.
  - `IppPanelPrinter.PrintAsync`: `new HttpIppTransport(new HttpIppTransportOptions { CertificateSha256 = device.CertificateSha256 })` (disposed after), `new PrintJobSender(transport, new PrintJobSenderOptions())`, ONE `SendAsync` with `PrinterUri = device.PrinterUri`, `RequestingUserName = "datasec-panel"`, `JobName = "OneDrive document"`, `DocumentFormat = "application/pdf"`. Any exception, or a result whose state the sender reports as not accepted (read `PrintJobState` at source; name the states you take as accepted in STATUS), → `PanelPrintException`. No tracking poll.
  - Routes: `GET /panel/onedrive/print` maps to a NEW `PanelRoutes.PrintPageAsync`; `POST` stays `PrintAsync` (BASE `:355`, `ServerHost.cs` Map lines).
  - `PrintPageAsync`: the live session (else `403` SignInAgain); exactly one `file` query value (two: `400` General); a handle the session holds whose kind is `EntryKind.File` (else `404` NotFound); `PrintPage.IsPrintable` (else `400` General); then `PrintPage.Render(new EntryView(handle, item.Name, EntryKind.File), item.Parent, session.FormKey)`.
  - `PrintAsync` (POST), in order: HTTPS; the live session; the form (`413` as `ScanAsync`); the key (`403` NotAllowed); exactly one `file`, held, a File, printable (`400`/`404` as the page); the device record of `session.Device` (none: `503` TryLater, **nothing downloaded**); `MyDriveFiles.DownloadAsync(item.ItemId, new SessionGraphTokens(broker, session.Handle, session.Device), RequestAborted)` (any of the exceptions `BrowseAsync` catches, or `DriveFileException`: `503` TryLater); `IPanelPrinter.PrintAsync` (`PanelPrintException` or any exception: `503` TryLater); the downloaded bytes are zeroed in a `finally` (`CryptographicOperations.ZeroMemory`; read `DriveFileBytes` at source for how to reach them, and if they cannot be zeroed, say so in STATUS). Success: `303` to the browse page of `item.Parent` (none: the root), `Cache-Control: no-store`.
  - `ServerHost` binds `AddSingleton<IPanelPrinter, IppPanelPrinter>()`.
- **D-N4 (Q-N4): `EndUserSession` is owed to a library lane.** The README's sentence "`EndUserSession` on the device is not called." (BASE `README.md:224`) stays.
- **D-N5: the project.** `S/Datasec.Suite.Server.csproj` gains exactly two lines: `<ProjectReference Include="../Datasec.Suite.Adapters.Oxpd1/Datasec.Suite.Adapters.Oxpd1.csproj" />` and `<ProjectReference Include="../Datasec.Suite.Jobs.Transport/Datasec.Suite.Jobs.Transport.csproj" />`. The two lock files `S/packages.lock.json` and `T/packages.lock.json` change by the project entries one unlocked restore writes (MEASURED at BASE: `datasec.suite.adapters.oxpd1` and `datasec.suite.jobs.transport` are on 0 lines of each; `datasec.suite.logging` is already on 2 lines of each). No package.
- **D-N6 (README):** the header's "Not wired yet" list loses print, the device table and the scan start (BASE `README.md:7` to `:10`); the routes table's two print rows and the print bullet (`:219`) describe D-N3; a section "Devices" names D-N1's keys and says the admin password is read from the secret store by name at each call; Limits gain D-F1's and D-F2's named residues and D-F3's line.

## THE OWNED PATHS (closed list; property first)
**The property:** `git diff --name-status <BASE>..HEAD` lists only files under `src/Datasec.Suite.Server/` and `tests/Datasec.Suite.Server.Tests/`; no file is deleted or renamed. (`S` = `src/Datasec.Suite.Server`, `T` = `tests/Datasec.Suite.Server.Tests`.)

| Path | A/M | What |
|---|---|---|
| `S/Panel/PanelRoutes.cs` | M | D-F1 (b, e, f), D-F2 (c), D-N3 routes |
| `S/Panel/ScanRoutes.cs` | M | D-F1 (c), D-F2 (a, b, c), `PanelScanOpen` |
| `S/Panel/PanelSessions.cs` | M | D-F1 (a) |
| `S/Panel/PanelScanStarter.cs` | M | D-N2 `Secret` member |
| `S/Panel/PanelDevices.cs` | A | D-N1 |
| `S/Panel/Oxpd1PanelScanStarter.cs` | A | D-N2 |
| `S/Panel/PanelPrinter.cs` | A | D-N3 |
| `S/ServerHost.cs` | M | D-N1, D-N2, D-N3 registrations; the print GET map line |
| `S/Datasec.Suite.Server.csproj`, `S/packages.lock.json` | M | D-N5 |
| `S/README.md` | M | D-F3, D-N6 |
| `T/packages.lock.json` | M | D-N5 |
| `T/PanelFakes.cs` | M | ADDITIONS ONLY: `PanelRig.StartAsync` gains a last parameter `Action<IServiceCollection>? extra = null`, invoked last inside the `replace` lambda; `FakeGraph` gains `internal void File(string itemId, string name, byte[] bytes)` that scripts the item GET (the shape `MyDriveFiles.ReadDownloadItem` accepts, read at source) with a download address on host `download.example.test` answering the bytes (a scripted item only; every other item GET stays `404`, so `Downloads` keeps counting) |
| `T/HostCellTests.cs` | M | H12's reference list gains `Datasec.Suite.Adapters.Oxpd1` and `Datasec.Suite.Jobs.Transport` (ordinal order); nothing else |
| `T/PanelCellTests.cs` | M | P13 and P20: `Assert.IsType<NotWiredPanelScanStarter>` (lines `:419` and `:628`) becomes `Assert.IsType<Oxpd1PanelScanStarter>`; P22 renamed `P22_print_of_a_handle_never_issued_is_404_and_downloads_nothing`, its two answers `404` NotFound; nothing else |
| `T/PanelEndCellTests.cs`, `T/PanelEndFakes.cs` | A | N01 to N03; `GateBroker`, `GateStarter` (compile against BASE) |
| `T/PanelDeviceCellTests.cs`, `T/PanelDeviceFakes.cs` | A | N04 to N10; `FakePrinter` |

**NOT yours:** every other path, including `HostRig.cs`, `AgentRig.cs`, `CompositionRig.cs`, `SignInFakes.cs`, `CellWatch.cs`, `CellWatchTests.cs`, `SignInCellTests.cs`, `AgentRouteCellTests.cs`, `CompositionCellTests.cs`, `CellBoundTests.cs` and the test csproj. A need to change one is a STOP. **Proven at Step 6 by `git diff --cached --name-status <BASE>`.**

**The partition (FOR TUESDAY):** lane A (seat X161, the Server.Tests hang) owns paths in `T/` too; its kit did not exist when this kit was written (`ls tuesday/briefs | grep B2383A` empty at the drafter's last read). **This lane's `T/` paths are exactly the eight above.** `T/PanelFakes.cs` (a rig that creates a host), `T/HostCellTests.cs` and `T/PanelCellTests.cs` are the likely shared ones. Two lanes that both list a path never run beside each other: Tuesday orders them at the stamp (S3).

## FACTS (MEASURED by the drafter unless marked; re-print each at Step 2)
1. **BASE.** `7c4dede5...`, tree `ab5b78ce...`, 947 tracked files. The two owned folders hold 38 blobs (`<d>/owned_blobs_7c4dede5.txt`). Origin at 04:52: 0 open pull requests; `matching-refs/heads/b2383` 0 rows (control `heads/b2` 66 rows); `private` true, `permissions.push` true.
2. **BASE's hosted numbers** (Tuesday's `hosted3.py` over `7c4dede5`, `fleet/state/s353/main_7c4dede5/hosted3.out`, RELAYED and re-read by the drafter): linux and windows `total: 3746` (twice each), `skipped: 4` and `21`, `failed: 0`, `GUARD: clean (34 files)` and `(35 files)`, `RULES: clean (947 files)`, `UNIT-TEST FLOOR: ran 121, floor 121`, last line `HOSTED 7c4dede5...: PASS`.
3. **Pointers at BASE** (`<d>/facts.out`): every `file:line` in THE DECISIONS and THE OWNED PATHS. Re-print by `grep -n -F` at Step 2; a moved line is followed and named.
4. **The cell census at BASE** (`facts.py`): Server.Tests holds 14 `.cs` files, Fact 67, Theory 30, InlineData 131; P cells P01 to P30.
5. **New tokens at BASE** (`grep -r -o -i -F` over `tests/`, `build/`, `.github/` and `src/Datasec.Suite.Server`): each of `IsLive(`, `PanelScanOpen`, `Tidy(`, `Oxpd1PanelScanStarter`, `IPanelPrinter`, `IppPanelPrinter`, `PanelPrintException`, `PanelDevices`, `PanelDevice(`, `Suite:Devices`, `GateBroker`, `GateStarter`, `FakePrinter`, `PrintPageAsync`, `PanelEndCellTests`, `PanelDeviceCellTests`, `Action<IServiceCollection>? extra`, `x162`, `b2383` is on 0 lines. Controls: `PanelScans` 48, `TryOpen` 2. (`N01_` is on 6 lines, in other test projects; this lane's labels sit in new classes, so a label is `PanelEndCellTests.N01`.)
6. **The landed cells that pin what this lane changes** (DERIVED by reading; the census was over ALL of `tests/`):
   - **H12** (`HostCellTests.cs:255`) lists the ten `ProjectReference` names exactly: it changes (THE OWNED PATHS).
   - **P13** (`PanelCellTests.cs:414`, assertion `:419`) and **P20** (`:623`, assertion `:628`) assert the host binds `NotWiredPanelScanStarter`: they change. With no device record, P13's `503` TryLater and its folder count are unchanged (D-N2 refuses).
   - **P22** (`:664`) posts the handle text `SYNTHETICfile0001`, never issued: under D-N3 that is `404`, not `503`: it changes.
   - **P04** (cookie-less print row, `:169`), **P23** `printget` and `printpost` (`:689`, `:690`: after the broker sign-out) keep `403` SignInAgain: `PrintPageAsync` and `PrintAsync` check the live session first.
   - **P11** (`:336`) asserts the start's `Device`, `UiContextId` and `Destination` (`:350` to `:357`); the added `Secret` member changes none of its assertions. **P17** keeps its marker checks (the new code logs nothing).
   - **P24 to P30** keep their answers: D-F1 changes `EndSession`'s order, not its effect; D-F2 adds a tidy that, in their arrangements, finds nothing past the window and no swept session (P26 advances the clock and posts a scan from device B: its tidy now runs in `LiveSessionAsync` instead of the removed loop, with the same effect).
   - **A03** lists only `/oxpd1` routes; the route count under `/panel` is unchanged (the print GET is re-pointed, not added).
   - No landed cell constructs `PanelScans`, calls `TryOpen`, `Prune` or `RemoveSession`, or constructs `PanelScanStart` (`grep -F` over `tests/`: the only `TryOpen` and `Prune(` lines are in `src/`).
7. Toolchain, CodeQL: as kit X160's FACTS 8 (RELAYED). **Local CodeQL: NOT runnable.**

## THE NEW CELLS (each `[Fact(Timeout = HostRig.CellTimeoutMilliseconds)]` or `[Theory(Timeout = HostRig.CellTimeoutMilliseconds)]`; every summary names each device request as the cell's ASSUMPTION and every Microsoft or device answer as the fake's)
**Test-side helpers (FROZEN names):**
- `T/PanelEndFakes.cs`: `GateBroker : ITokenBroker` (forwards every member to the host's `TokenBroker`; `internal Func<Task>? Gate { get; set; }`: the FIRST `GetTokenAsync(SessionHandle, string, ...)` after it is set takes it (sets it null BEFORE running it), awaits the inner call, then runs it under `HostRig.BoundedAsync(_ => gate(), HostRig.DefaultStepBound, "gate")`, then returns the inner token); `GateStarter : IPanelScanStarter` (runs its gate the same way, then returns).
- Registered by the cell through `extra`: `services.AddSingleton<ITokenBroker>(s => new GateBroker(s.GetRequiredService<TokenBroker>()))`.
- `T/PanelDeviceFakes.cs`: `FakePrinter : IPanelPrinter` (records each device and the bytes it was given; `Refuse` throws `PanelPrintException`).

**Part F cells, in `T/PanelEndCellTests.cs` (they use only test-side members and members present at BASE: they are the red-first set):**

| Cell | Arrangement | Must assert | At BASE (PREDICTED) |
|---|---|---|---|
| N01 `[Theory]` rows `signout`, `refusal` | entry; key read; `FakeScanStarter`; the gate set just before ONE scan POST (key, one valid UI context). `signout`: the gate POSTs the sign-out with the key from a SECOND client with the copied cookie (`200`). `refusal`: the gate runs `rig.Broker.SignOut(handle, device)` and then a `GET` of the launcher from the second client (`403`) | the scan POST `403` SignInAgain; the starter saw 0 starts; `rig.SpoolFolders` 0; `rig.Sessions.Count` 0 | both RED (`303`, 1 start, folders 1) |
| N02 `[Theory]` rows `signout`, `refusal` | as N01, the gate in a `GateStarter` set as the `FakeScanStarter`'s `Inner` | the scan POST `403` SignInAgain; 1 start; folders 0; an upload to the start's destination `404` | both RED (`303`) |
| N03 `[Theory]` rows `receiver`, `page` | device A opens a scan (scan id from the start's destination). `receiver`: `rig.Clock.Advance(ScanWindow + 1 s)`, then a receiver POST to a synthetic scan id never issued (`404`). `page`: `rig.Clock.Advance(PanelSessions.IdleTimeout + 1 s)`, then device B (`PanelValues.OtherDevice`) enters and GETs the launcher (`200`) | `rig.SpoolFolders` 0; `PanelScans.TryFind(<A's scan id>)` false | both RED (folders 1, found true) |

**Part N cells, in `T/PanelDeviceCellTests.cs` (new types: no red-first; the mutants are their control):**

| Cell | Arrangement | Must assert |
|---|---|---|
| N04 `[Theory]` rows `good`, `nohost`, `badpin`, `badprinter`, `printerhostdiffers`, `nosecretname`, `twoserials` | an in-memory configuration with one entry (two for `twoserials`), each row breaking one rule of D-N1; a planted value `SYNTHETICvalue0004` in the broken key | `good`: `TryGet` true and each field as configured, `SoapPort` 7627 when absent. Every other row: `SuiteHostException` whose message holds the key and NOT the planted value |
| N05 `[Fact]` | the composed host (`PanelRig.StartAsync()`, no `Suite:Devices`) | the starter is `Oxpd1PanelScanStarter`; the printer is `IppPanelPrinter`; `TryGet(PanelValues.Device)` false |
| N06 `[Theory]` rows `nodevice`, `wrongpin`, `nosecret` | the host's own starter; `extra` registers a `PanelDevices`: `nodevice` a record for `OtherDevice` only; `wrongpin` a record for `Device` at `127.0.0.1`, `SoapPort` = the rig's HTTPS port, a pin of 64 `a` characters, its secret put in the store; `nosecret` the rig's right pin (`rig.Pin`) and no secret in the store | the scan POST `503` TryLater; `rig.SpoolFolders` 0; `PanelScans` holds no scan of the session (a second scan POST is `503`, not `409`) |
| N07 `[Theory]` rows `pdf`, `notpdf`, `folder`, `unknown`, `two` | browse a scripted folder holding `a.pdf`, `b.txt` and a folder; take their handles from the page | `pdf`: `200`, the body equals `PrintPage.Render(...)` of that entry with the session's key; `notpdf`: `400` General; `folder`, `unknown`: `404` NotFound; `two`: `400` General. `rig.Graph.Downloads` 0 in every row |
| N08 `[Fact]` | two device records (`Device`, `OtherDevice`); `FakePrinter`; `FakeGraph.File` scripts `a.pdf` inside a folder; browse into the folder, then the print POST with the key | `303` to the folder's browse page; the printer saw ONE job, its device the `Device` record and its bytes the scripted bytes; `Downloads` 1 |
| N09 `[Theory]` rows `nokey`, `nodevice`, `downloadfails`, `printerrefuses`, `wrongpin` | as N08; `nokey`: no key; `nodevice`: no record for `Device`; `downloadfails`: the file not scripted (the fake's `404`); `printerrefuses`: `FakePrinter.Refuse`; `wrongpin`: the HOST'S `IppPanelPrinter`, the record's printer `https://127.0.0.1:<rig port>/ipp/print`, a pin of 64 `a` characters | `nokey`: `403` NotAllowed, `Downloads` 0, 0 jobs; `nodevice`: `503` TryLater, `Downloads` 0; `downloadfails`: `503`, 0 jobs; `printerrefuses`, `wrongpin`: `503` TryLater, `Downloads` 1 |
| N10 `[Fact]` | N06's `wrongpin` arrangement with the secret value `SYNTHETICadmin0010`, then N08's print | no `rig.Logs` line holds `SYNTHETICadmin0010` or `PanelValues.FileMarker`; control: a planted log line holding the marker is captured |

**Counts (PREDICTED, DERIVED):** 6 + 23 = **29 new cases**. Server.Tests: files 14 → 18; Fact 67 → 70 (N05, N08, N10); Theory 30 → 37; InlineData 131 → 157. Landed cells changed: H12, P13, P20, P22 (no case added or removed).

## THE MUTANTS (FROZEN by name, behaviour and expected reds; ONE edit each over your green code, in `<lane>/gate/mutants_x162.json` in `mutants_c3.py`'s form, written BEFORE the green run of Step 4)
| Name | Behaviour broken | Expected red (at least) |
|---|---|---|
| `mOpenIgnoresEnd` | `TryOpen` does not call `isLive` | `PanelEndCellTests.N01` |
| `mStartNoRecheck` | the `TryFind` after the start is removed | `PanelEndCellTests.N02` |
| `mReceiverNoTidy` | `ReceiveAsync` does not call `Tidy` | `PanelEndCellTests.N03` |
| `mPagesNoTidy` | `LiveSessionAsync` does not call `Tidy` | `PanelEndCellTests.N03` |
| `mTidyKeepsOrphans` | `Prune` ignores `isLive` | `PanelEndCellTests.N03` |
| `mDevicesAnyPin` | the pin's shape is not checked | `PanelDeviceCellTests.N04` |
| `mDevicesPrinterAnyHost` | the printer's host is not compared with `Host` | `PanelDeviceCellTests.N04` |
| `mDevicesLastWins` | a second entry of a serial replaces the first | `PanelDeviceCellTests.N04` |
| `mHostKeepsNotWired` | the host binds `NotWiredPanelScanStarter` | `PanelDeviceCellTests.N05` |
| `mPrintNoKeyCheck` | the print POST's key test is removed | `PanelDeviceCellTests.N09` |
| `mPrintDownloadsFirst` | the device record is looked up after the download | `PanelDeviceCellTests.N09` |
| `mPrintAnyFile` | `IsPrintable` is not checked | `PanelDeviceCellTests.N07` |
| `mPrintFolderOk` | the `EntryKind.File` test is removed | `PanelDeviceCellTests.N07` |
| `mPrintFirstDevice` | the printer is handed the table's first record, not the session's device | `PanelDeviceCellTests.N08` |
| `mPrintBackToRoot` | success answers `303` to the root, not the file's folder | `PanelDeviceCellTests.N08` |

ONE suite (`Datasec.Suite.Server.Tests`). The run's last line must read `MUTANTS: 15 of 15 MATCH, 15 of 15 undone equal`. A row that cannot be ONE edit is `STOPPED: NEEDS TUESDAY <name>`. X152's and X160's rows are not re-run; their cells must stay green.

## THE REQUIRED SECTION (properties; at least these shapes)
- **P1:** an ended panel session opens no scan and keeps none (N01, N02, P23).
- **P2:** an open scan never outlives its window or its session past the next panel or receiver request (N03, P26).
- **P3:** no value reaches a page, a log or an exception text: no admin password, pin, host, item id or file byte (N04, N10, P17).
- **P4:** no POST acts without the key (P12, P27, N09 `nokey`).
- **P5:** nothing is downloaded for a print that has no device (N09 `nodevice`) or no printable file (N07).
- **P6:** a device or printer certificate other than the pinned one is refused (N06 `wrongpin`, N09 `wrongpin`).
- **P7:** the bounds hold (B01 covers every new cell).
- **P8:** only H12, P13, P20 and P22 change among the landed cells.

**OUTSIDE THE FRAME (name each in STATUS by reading; no cell):**
- (i) D-F1's residue (a sign-out during the device call);
- (ii) D-F2's residue (no request at all);
- (iii) every real device answer: the three scan calls, the IPP job, the upload's form and credential (UNMEASURED until a device run with its own word);
- (iv) `EndUserSession` (D-N4);
- (v) the admin password as a .NET `string` in memory for the call (the adapter's `readSetting` API, `Oxpd1Client.cs:52`);
- (vi) the hosted Server.Tests hang (lane A).

## THE CONTROLS
- **Red first:** copy ONLY `T/PanelEndCellTests.cs`, `T/PanelEndFakes.cs` and the `T/PanelFakes.cs` additions onto BASE (no product change). Build, and run the Server executable whole. Print each N01 to N03 row's outcome against the "At BASE" column.
  - A row PREDICTED RED that is GREEN is `STOPPED: NEEDS TUESDAY <cell> <row> green before the code`.
  - Every landed cell must stay green at this step; one that is red is a STOP of the same form.
- **Green (PREDICTED):** the Server executable `Failed: 0`; the whole solution `failed: 0`.
- **A red of a landed cell other than H12, P13, P20 and P22 is a STOP.** So is a red whose cause is a FROZEN name or a status, or a .NET, xunit or library behaviour this kit assumed (`STOPPED: NEEDS TUESDAY <cell> <message>`).
- **If any run shows a Server cell at its 120 s bound, copy its CELL-WATCH lines into STATUS and STOP** (`STOPPED: NEEDS TUESDAY Server.Tests hang <cell>`); never re-run to green it.
- **Selectors: NONE** for the green proof and the mutants (kit X152's rule).

## THE TOOLS
`<src>` holds the same six files as kits X152 and X160, at the same sha256 values (MEASURED again by the drafter at 04:52:06):
```
6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62  clone.py
df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28  heavy.py
969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce  hosted3.py
08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27  mutants_c3.py
ee3228031095bfdf0a4cc3db69df5ed8a15e00bf647538dadfc78e9318ba1278  run_step.py
6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb  words.py
```
A difference is a STOP. **NEVER RUN by this drafter:** all six tools, and the Step-6 checks script you write.

## THE WORK
0. **Step 0:** STATUS at `<project>/1_Project_Definition/Briefs/2026-12-01_B2383_X162_STATUS.md`.
   - FIRST line `PROGRESS B2383-X162: PENDING`, within 5 minutes. The REFUSE checks come first.
   - Copy the kit into `Briefs/` (`cp -n`, `cmp`, sha256, 0 unfilled slots). Print `date`, `LC_ALL=C uptime` and `df -g`.
   - Target READY = Step 0 + 420 minutes; push by + 390; HARD STOP = S7. The LAST line is a `WORKING:` line, updated after each step.
1. **Setup:** kit X152's Step 1, token for token, with these names, except:
   - after `clone.py` (it clones `main`), `git -C '<clone>' switch -c b2383/x162-n7b-print-device-scan <BASE>`; `rev-parse HEAD` must print BASE (S2) and `HEAD^{tree}` its tree;
   - the owned blobs must equal `<d>/owned_blobs_7c4dede5.txt` when BASE is `7c4dede5` (another BASE: print the list and name the difference);
   - BASE's hosted run: `hosted3.py <BASE sha40>` with FACTS 2's numbers must print `PASS` (a FAIL only for "a job name twice" is answered as kit X160's ANSWER-1 answered it; any other FAIL is a STOP);
   - then BASE's local restore (`CI=true`), the build and the Server executable `Total:`; then write `predictions.txt` (PREDICTIONS).
2. **READ WHAT YOU BUILD ON** (READ WHOLE item 5). Re-print FACTS 3 to 6. Write `<lane>/scratch/reading.md`: `SuiteHostException`'s form, `SecretNames`' rule, `DriveFileBytes`, `PrintJobState`, `ReadDownloadItem`'s accepted shape, `Oxpd1Outcome`'s members, the lock of `ScanReceiver.CloseScan`. Where the source differs from this kit, follow the source and say so under DEVIATIONS (a FROZEN name or status never moves).
3. **RED FIRST** (THE CONTROLS), then THE CODE: Part F, then Part N. The csproj's two lines, then ONE unlocked restore (no `CI`) that writes the two lock files, printed by `git diff --stat`; every later restore carries `CI=true`. HEAVY, one job at a time. Write `cells.txt`.
4. **GREEN, then the mutants:** the Server executable `Failed: 0`; the whole solution `failed: 0` (`TIMEOUT=1800`); the rows file and its sha256; `--list` must read `LIST: 15 mutants, 1 suites, <n> cells`; the run must end `MUTANTS: 15 of 15 MATCH, 15 of 15 undone equal`; then the build and the executable again.
5. **THE CHAIN** (kit X152 Step 5): the locked `--force` restore, the build, the tests, both publishes, both `GUARD:` lines, `unittest` (`Ran 121`), and `repo_rules.py`. PREDICTED: `RULES: clean (954 files)`; guards 38 and 39 (DERIVED from kit X152's ANSWER-3 rule: each new assembly in the publish adds its `.dll` and `.pdb`; `Datasec.Suite.Adapters.Oxpd1` and `Datasec.Suite.Jobs.Transport` are not in BASE's Server lock, MEASURED). Print the file-list difference against BASE's publish by name. **A difference of exactly those four files a leg is not a STOP; record it under FOR TUESDAY. Any other difference is a STOP.**
6. **CHECKS** (your `python3 -I` script, each with a planted control that must FIRE):
   - (1) the property; (2) no file outside the owned list; (3) the csproj diff is exactly D-N5's two added lines; (4) no library file;
   - (5) landed test files: `git diff -U0` shows only added lines, except H12's one list line in `HostCellTests.cs` and, in `PanelCellTests.cs`, the two `IsType` lines and P22's name and status lines;
   - (6) every FROZEN name by `grep -n -F`;
   - (7) none of `PanelPaths`' seven `"/panel/` literals in `S/Panel/*.cs`;
   - (8) no `ILogger`, `Log` call or `Console.Write` in the added `S/` lines;
   - (9) `B2[0-9]{3}` and `X1[0-9]{2}` 0 over the added lines and the message (controls `_B2383_` and `_X162_`);
   - (10) no host but `example.test` and `127.0.0.1` in added lines;
   - (11) D-F1's order: in `EndSession`, the line holding `sessions.Drop(` comes before the line holding `RemoveSession(` (control: the BASE text, where it does not);
   - (12) no added `S/` line holds `Suite:Devices` with a value, a 64-hex literal, or the word `password` outside a member or key NAME.
   Then gitleaks and `words.py` (`WORDS: clean (2 files)`), and `CodeQL local: NOT RUN (not runnable here; the proof is the pull request's hosted check)`.
7. **Commit, push, hosted** (kit X152 Step 7, with its names):
   - ONE commit; subject at most 300 characters starting `OXPd panel:`; body the one attribution line `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`;
   - `merge-base --is-ancestor <BASE> HEAD` rc 0; push by sha to `refs/heads/b2383/x162-n7b-print-device-scan` (no force); read it back: `compare/<BASE>...<head>` ahead 1, behind 0;
   - `hosted3.py <sha40> --wait` with PREDICTIONS' numbers, last line `HOSTED <sha40>: PASS`;
   - **a red job is `STOPPED: NEEDS TUESDAY`; never re-run.** A linux red at a Server cell's 120 s bound: copy the job's CELL-WATCH lines into STATUS first;
   - a branch push starts no CodeQL: write `CodeQL: owed to the pull request (Tuesday)`.
8. **Context band and handover:** kit X152 Step 8, with `B2383-X162`.
9. **STATUS sections:** Step 0 | Q AS STAMPED | Toolchain | PRIOR WORK | THE TOOLS | BASE | BASE'S RUNS | PREDICTIONS | THE READING | RED FIRST | THE CODE | GREEN | THE MUTANTS | THE REQUIRED SECTION | OUTSIDE THE FRAME | THE CHAIN | CHECKS | COMMIT AND PUSH | HOSTED RUN | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY | Commits. **LAST LINE on finish:** `READY B2383-X162: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2383-X162: next <step> | done <steps>`.

**PRIOR-WORK CHECK (Step 1):** `matching-refs/heads/b2383` 0 rows; `git grep -c -F 'PanelScanOpen' HEAD -- src tests` finds nothing, rc 1 (control: `PanelScans` at least 1); no open pull request from a `b2383` branch.

## PREDICTIONS (write into `predictions.txt` at Step 1; all PREDICTED, DERIVED from FACTS 2 and THE NEW CELLS)
| Tree | total (both legs) | skipped L/W | rules | unit/floor | guards L/W | Server executable |
|---|---|---|---|---|---|---|
| your branch head on BASE `7c4dede5`, the push run | **3775** | 4 / 21 | **954** | 121 / 121 | 38 / 39 | BASE's `Total:` + 29 |

`failed: 0` everywhere; `MUTANTS: 15 of 15`; `HOSTED <sha40>: PASS`. If BASE at the stamp is not `7c4dede5`, re-derive every number from that BASE's hosted run and print the arithmetic. **The pull request's checks (Tuesday's): linux, windows, rules, secret-scan, Analyze (csharp, python, actions) and `CodeQL` all `success`, `CodeQL` with 0 new alerts.**

## FOR RECORDS (copy into STATUS as RELAYED; no text of yours in any project file)
- The panel's open scans can no longer outlive their panel session: a session ended by a sign-out or a broker refusal opens no scan, a scan whose session ended during its start answers SignInAgain, and every panel page and the receiver forget the scans past their window or of a swept session first.
- The host now holds a device table in its configuration (address, certificate pin, printer address, and the NAME of the secret that holds the device's admin password). The scan start calls the device through the OXPd 1.x scan calls with that password; print downloads the PDF from My Drive and sends it to the device's printer address over IPP with its pin. Both are proved against fakes and the host's own loopback address only; no device has been called.
- The receiver's two early 413 answers keep the scan by design.
- Owed: the device's EndUserSession at sign-out (a library change); a device run of scan and print (its own word); the hosted Server.Tests hang.

## FOR TUESDAY
- **Q-N1 is the plan's Q-N7b-1 and the first place the host keeps a device admin credential.** Whether that is Tuesday's to answer or the product owner's is Tuesday's call before the stamp.
- **The partition with lane A** (THE OWNED PATHS).
- **THE G1 BRIEF:** read `<BASE>..<head>` whole and every red-first row. Ask: can an ended session still open or keep a scan; can any path download or print without the key, the device record or a printable file; can any value (password, pin, item id, file byte) reach a page, a log or an exception; is the lock order of D-F1 (d) kept everywhere; does the device table refuse every malformed entry at build. Also read the hosted run and the PR's CodeQL check.

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY`; checked BEFORE `<lane>` is made)
- A stamp slot is unfilled (`/usr/bin/grep -c -E '_''_''_''_'` over the Step-0 copy must print 0), or the last line is not `READ-WHOLE-BY-TUESDAY: DONE ...`.
- BASE (S2) is not `main`'s head at your Step 1, or `main` holds a commit after BASE that touches `src/Datasec.Suite.Server/` or `tests/Datasec.Suite.Server.Tests/` (`compare/<BASE>...main` files).
- A branch `b2383/*` exists.
- **Any pane holding `OXPd2` but those S3 allows; more than one `Datasec/OXPd2-X162` pane; or any pane of a lane that owns a path of THE OWNED PATHS.**
- `.private` or `.permissions.push` is not `true`; dotnet is not `10.0.404`; gitleaks is not `8.30.1`; `<src>` is missing or a sha256 differs; less than 25 GiB is free; `heavy-slots` holds anything but `2` and a line feed.

## HEAVY
Kit X152's HEAVY section applies **token for token**, with `<lane>` and `'B2383 seat X162'`. One heavy job at a time through `<lane>/gate/heavy.py`; exactly ONE unlocked restore (Step 3), every other restore with `CI=true`. Allow about 160 minutes of heavy work in all: Steps 1 (4 jobs), 3 (about 6), 4 (4 + 32 + 2) and 5 (5).

## STANDING LINES
Kit X152's STANDING LINES and HOLDS apply, with one change: the project file change allowed is D-N5's two `ProjectReference` lines and the two lock files.

**No message to any human. No Jira. No tenant, printer, device or Azure. Never skip a failure. Never delete. Not run = NOT RUN. Source beats this kit for pointers and counts; a FROZEN name, a status, a cell's assertion or a mutant's expected red is never changed by you.**

## Questions with defaults (Tuesday answers at the stamp)
- **Q-F2:** tidy on every panel page and the receiver (default). Alternative: a background timer. Cost: the rig's clock (`SignInClock`, `SignInFakes.cs:222`) drives no timer, so a timer needs a new clock seam and a cell that waits on real time.
- **Q-N1:** the device table in configuration, the admin password by secret NAME (default). Alternatives: the registry (`Datasec.Suite.Data`, not started by the host: README "no database start"); or a table keyed by the agent's callback credential record. Cost of the default: the operator configures each device by hand.
- **Q-N2:** the scan start uses the device ADMIN credential (default; the adapter's only sender for the scan calls, `Oxpd1Scan.cs` enum summary). Alternative: hold the lane until a guest sender exists (a library lane).
- **Q-N3:** print job fields fixed (`datasec-panel`, `OneDrive document`; no user name or file name leaves the host) (default). Alternative: the file's name as the job name.
- **Q-N4:** `EndUserSession` owed to a library lane (default). Alternative: STOP N7b until that lane lands.
- **Q9:** names: `X162`, `b2383-x162`, branch `b2383/x162-n7b-print-device-scan`, pane `Datasec/OXPd2-X162`; READY at Step 0 + 420; one G1 gate; Opus.

## Stamp
The unstamped copy reads 9 such lines (S1 to S8 and the last line).
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed): ____
- (S2) BASE (`main`'s head and tree; no Server path changed after `7c4dede5`; `matching-refs/heads/b2383`): ____
- (S3) STATE AT THE STAMP (the live `Datasec/OXPd2` panes allowed beside this one; lane A's state and the partition; `<lane>` absent; `heavy-slots`): ____
- (S4) Q-ANSWERS (Q-F2, Q-N1 and who answered it, Q-N2, Q-N3, Q-N4, Q9): ____
- (S5) LAUNCH WINDOW: ____
- (S6) PORT BLOCK AND MODEL RECEIPT (none of its own; level opus; both variables inside the quotes): ____
- (S7) HARD STOP: ____
- (S8) HEAVY-SHA (`<src>/heavy.py`; `df9add82...` MEASURED by the drafter at 04:52): ____

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X162 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2383B_SEAT-X162_oxpd2-n7b-print-device-scan-session.md'"`.

READ-WHOLE-BY-TUESDAY: ____

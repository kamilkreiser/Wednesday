From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X461 (kit B3039B, lane UP2): Universal Print lab job source, off by default; BACKLOG 400.** One commit. HEAVY (Server.Tests), serial slot AFTER X459. Drafter built nothing: a failure traced to this text: STOP q.

## WHY (MEASURED by drafter B3039B at main bb19c12c)
`SP` = `src/Datasec.Suite.Server/Panel`, `ST` = `tests/Datasec.Suite.Server.Tests`. `HJ` = `SP/PanelHeldJobs.cs`, `LH` = `SP/LabHeldJobs.cs` (new), `UR` = `SP/UniversalPrintRoutes.cs`, `SV` = `src/Datasec.Suite.Server/ServerHost.cs`, `LT` = `ST/PanelLabHeldJobsCellTests.cs` (new); READ ONLY: `UT` = `ST/PanelUniversalPrintCellTests.cs`, `PF` = `ST/PanelFakes.cs`, `DF` = `ST/PanelDeviceFakes.cs`, `CR` = `ST/CompositionRig.cs`, `PP` = `SP/PanelPrinter.cs`, `AR` = `SP/PanelAutoRelease.cs`.
- `SV:143` registers `NotWiredHeldJobs` (`HJ:45-54`): held and pull answer 503 (`UR:101-109`, `UR:209-217`), so the first page and its info, guide and settings links are never served through the host (BACKLOG 400).
- Device print path: `IppPanelPrinter` (`PP:31`, `SV:142`); OneDrive print finds the device by `PanelDevices.TryGet(session.Device, ...)` (`PanelRoutes.cs:518`). Key pattern: `PanelAutoReleasePolicy.Read` (`AR:45-64`; UP34-UP36, `UT:863-921`).
- **DESIGN (Tuesday's, inside the product owner's 2026-12-11 instruction to build Universal Print for the Sunday test):** a LAB source behind configuration, OFF by default: fixed test jobs, each released as ONE fixed test page printed on the session's device. No Microsoft endpoint.

## RULES (CLOSED; else a STOP question)
1. **`LH`** holds two types, nothing else.
   - `internal static class PanelHeldJobSource`: `internal const string Key = "Suite:UniversalPrint:LabHeldJobs";` and `internal static Func<IServiceProvider, IPanelHeldJobs> Read(IConfiguration configuration)`: null check; absent, empty or exactly `off` (ordinal) gives `_ => new NotWiredHeldJobs()`; exactly `on` gives `services => new LabHeldJobs(services.GetRequiredService<PanelDevices>(), services.GetRequiredService<IPanelPrinter>())`; else `throw new SuiteHostException(SuiteHostFailure.InvalidOptions, Key)`.
   - `internal sealed class LabHeldJobs : IPanelHeldJobs`, ctor `(PanelDevices devices, IPanelPrinter printer)`; `internal const int Count = 3;`, `IdPrefix = "lab-test-"`, `NamePrefix = "Lab test page "`, `internal static readonly DateTimeOffset Submitted = new(2026, 12, 13, 0, 0, 0, TimeSpan.Zero);`. **List**: cancel check, k = 1..3 as `new PanelHeldJob(IdPrefix + k, NamePrefix + k, 1, Submitted)` (invariant), every session alike (stateless). **Release**: no device record for `session.Device` throws `PanelHeldJobsException` before any print; per id in order: not one of the three ids is failed + 1 with no print; else ONE `printer.PrintAsync(device, TestPage(), cancel)`: returned is sent + 1, `OperationCanceledException` while `cancel.IsCancellationRequested` rethrows, any other exception is failed + 1. Returns `new PanelReleaseCounts(sent, failed)`. `internal static byte[] TestPage()` per T-PDF, a NEW array each call. Null checks on every argument; no log, no other member.
2. **`SV`**: the ONE line `builder.Services.AddSingleton<IPanelHeldJobs, NotWiredHeldJobs>();` becomes T9. Nothing else in `SV`.
3. **`HJ`** lines 4-6 (BASE) become T1-T4; **`UR`** lines 59-60 become T5-T8. Nothing else in either.
```
T1 /// The host's source of the user's held print jobs for the Universal Print pick page and its release. The host chooses
T2 /// it at build (<see cref="PanelHeldJobSource"/>): by default <see cref="NotWiredHeldJobs"/>, which fails every read
T3 /// and every release; <see cref="LabHeldJobs"/> only when configuration turns the lab source on. Nothing in this file
T4 /// calls a service, the printer, the job spool or the print path.
T5 /// No real job source is wired: by default the host's own (<see cref="NotWiredHeldJobs"/>) fails every read and every
T6 /// release, so the pick page answers 503 with its list-unavailable state and nothing is released or printed; the lab
T7 /// source (<see cref="LabHeldJobs"/>), only when configuration turns it on, lists fixed test jobs and prints one fixed
T8 /// test page for each job released. No job id is rendered or
T9         builder.Services.AddSingleton<IPanelHeldJobs>(PanelHeldJobSource.Read(builder.Configuration));
M1 Server: a lab job source for Universal Print, off by default
M2 The host's held jobs source is chosen at build. Absent, empty or off keeps the
M3 source that fails every call; on selects a lab source that lists three fixed
M4 test jobs and prints one fixed test page on the session's device for each job
M5 released. Any other value refuses the build by its key. Backlog 400.
```
T1-T9: the text after the label and ONE space is the line, leading spaces included.
**T-PDF**: `StringBuilder`, invariant culture. `content` = `BT /F1 24 Tf 72 760 Td (Datasec panel lab test page) Tj ET`. Bodies 1-5: `<< /Type /Catalog /Pages 2 0 R >>`; `<< /Type /Pages /Kids [3 0 R] /Count 1 >>`; `<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>`; `<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>`; `"<< /Length " + content.Length + " >>\nstream\n" + content + "\nendstream"`. Write `%PDF-1.4\n`; per body i: record offset, `i 0 obj\n` + body + `\nendobj\n`; record xref offset; `xref\n0 6\n0000000000 65535 f \n`, per offset `D10` + ` 00000 n \n`; `trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n` + xref offset + `\n%%EOF\n`; `Encoding.ASCII.GetBytes`. The drafter's Python mirror: 602 bytes, sha256 `c32420e5f73ac8c520a5a299ee8190a047a401f5035eff3b364be4d0f18eba16`, poppler reads 1 A4 page with the text (C# not compiled by the drafter).

## CELLS AND PREDICTION
`LT`: class `PanelLabHeldJobsCellTests`, namespace `Datasec.Suite.Server.Tests.PanelCells`, cells `Timeout = HostRig.CellTimeoutMilliseconds`; own device record as `UT:1115-1119`; `FakePrinter` (`DF:14`), `CompositionRig`, `PanelRig.StartAsync(also: ...)` (`PF:443`).
- **LB01** `[Fact]` host default (`new CompositionRig().Build()`, no key): `IPanelHeldJobs` is `NotWiredHeldJobs`. **The off-by-default cell.**
- **LB02** `[Theory]` rows `absent`, `empty`, `off`, `on`: `Read` over in-memory configuration, resolved in a `ServiceCollection` with `new PanelDevices([])` and a `FakePrinter`: NotWired x3, `LabHeldJobs` for `on`.
- **LB03** `[Theory]` rows `ON`, `On`, `true`, `yes`, `on,off`, `1`: `SuiteHostException`, Kind InvalidOptions, Setting = Key; message holds the key, not the row.
- **LB04** `[Fact]` `Build("--Suite:UniversalPrint:LabHeldJobs=on")` resolves `LabHeldJobs`; a new rig with `=yes` throws by the key.
- **LB05** `[Fact]` host: rig with the device table, a `FakePrinter`, `IPanelHeldJobs` = factory of `LabHeldJobs` over rig services. Open; GET held 200 holds each name (at least once; row markup is UP1's) and hrefs `CommonPaths.UniversalPrintInfo`, `CommonPaths.UniversalPrintGuide`, `UniversalPrintPaths.Settings`; GET each of the three 200 (BACKLOG 400); GET pull 200 equals `PullPromptPage.Render(new PullPromptView(3), key, Standard).Html`; POST pull (key) 200 equals `ReleaseResultPage.Render(new ReleaseResultView(3, 0), Standard).Html`; printer: 3 jobs, device serial each, bytes equal `TestPage()`.
- **LB06** `[Fact]` LB05 with `Refuse = true`: result `(0, 3)`, 3 print attempts.
- **LB07** `[Fact]` rig session (`rig.Sessions.Find(cookie)!`): lab over the rig table releases `["SYNTHETICunknown"]` as `(0, 1)`, no print; lab over `new PanelDevices([])` throws `PanelHeldJobsException`, no print.
- **LB08** `[Fact]` `TestPage()`: ASCII, 602 bytes, the sha256 above, starts `%PDF-1.4\n`, ends `%%EOF\n`, xref offset k points at `k 0 obj\n`, startxref at `xref\n`, two calls two arrays.
Red-first (Read stubbed to NotWired for every value; Release `(0, n)`, no device check, no print): reds at least LB02[on], LB03 x6, LB04, LB05, LB06, LB07; print LB01, LB08 either way.
Mutants (run, undone, `git diff --quiet`). Census at BASE, cells with NO held-jobs fake that GET held or pull: UP05 (`UT:150`), UP17 (`UT:453`) only (UP32, UP42: settings only; `CommonRoutesCellTests.cs:402` never GETs held).
- **mDefaultOn** absent/empty give the lab factory: reds **LB01, LB02[absent], LB02[empty], UP05, UP17** exactly.
- **mNoPrint** a lab id counts sent with no print: reds **LB05, LB06** exactly.
- **mUnknownSent** a non-lab id counts sent: red **LB07** only.
- **mLenient** other values read as off: reds **LB03 x6, LB04** exactly.
Any other red: STOP q. Server.Tests **+16** cases, whole **T+16**; tracked files **+2** (`A` `LH`, `LT`), rules S2's + 2 (both PREDICTED).

## PLACES
**BASE** = S2's main, which MUST hold X459's merge (REBASE-AFTER-X459: X459 owns `SV`; this kit changes ONE `SV` line; if UP1 has landed, re-run the mutant census on its `UT`). `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b3039b-x461`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; S6's tools); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b3039b/x461-oxpd-up-lab-held-jobs` (push only it); launch name `Datasec/OXPd2-X461`; never `cd`. dotnet `<project>/.tools/dotnet/dotnet` (10.0.404 at drafting), `DOTNET_ROOT` its folder.
**OWNED PATHS** (`<lane>/gate/owned_x461.txt`; `diff --name-status --no-renames <BASE>`) exactly `M` `HJ`, `UR`, `SV`; `A` `LH`, `LT`. **Any other: STOP.**
**PARTITION** (breach = STOP), both sides. This seat: the 5 above (`SV` one line). STOP list (`S/` = `src/Datasec.Suite.`, `T/` = `tests/Datasec.Suite.`): **X459** (kit B3037A) `SP/PanelSessions.cs`, other `SV` lines (it inserts below `SV:184`), `S/Server/RequestTiming.cs`, `ST/{PanelScreenTimeoutCellTests,RequestTimingCellTests}.cs`, and PH's `S/Server/README.md`, `PanelAssets.cs`, `PanelStyle.cs`, `ShellFrameTests.cs`; **PH** `S/Server/Oxpd1/{PanelPhoneSignIn,PhoneLink,PhoneLinkRoutes}.cs`, `S/Server/README.md`, `S/Panel/{PanelAssets.cs,PanelStyle.cs,README.md,Hub/**}`, `T/Panel.Hub.Tests/**`, `T/Panel.Tests/{ShellFrameTests,PlaybookStyleTests}.cs`, `ST/{PanelPhone*,PhoneLink*}.cs`; **PA** `S/Panel/Apps/{Teams,SharePoint,Mailflow,OneDrive,Common}/**`, `S/Panel/States/StateAction.cs`, `T/Panel.{Teams,SharePoint,Mailflow,OneDrive}.Tests/**`; **A2** `S/Adapters.Oxpd1.Agents/**` + tests, `S/Adapters.Oxpd1/README.md`; **F** `build/release_guard.py`, `build/tests/test_release_guard.py`, `.github/workflows/ci.yml`; **R** `BACKLOG.md`, `CLARIFICATIONS.md`, `SETUP_RUNBOOK.md`; **UP1** (kit B3039A) `S/Panel/Apps/UniversalPrint/**`, `T/Panel.UniversalPrint.Tests/**`, and `UT` (READ ONLY here); **UP4** `S/UniversalPrint/{Registration,Ipp}/**`, `S/Jobs.Transport/**`, `S/AdminApi/UniversalPrint/**` + tests. Shared: `SV` only (one line, after X459). OUT: 486 (tile on: needs `ShellFrameTests.cs:64` (PH, X459) and `PanelRoutes.cs:169`; FOLLOW-UP), 367 (no JobMap used), Server README rows (PH's; after PH).

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; S2 not naming X459's merge in BASE; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b3039b` not 0 (control `heads/b2836` 4); dotnet not 10.0.404; an `x461` name in `<briefs>` but this seat's; a pane S3 refuses; BASE blobs not `HJ` `5fc07b85e4`, `UR` `2ca48b19dd` (S2 may re-name them); `LH` or `LT` at BASE; `PanelHeldJobSource` or `LabHeldJobs` at BASE (`git grep -c -i`; control `NotWiredHeldJobs` fires); the Rule 2 source line in `SV` not exactly once.

## THE WORK
0. FIRST line of `<briefs>/2026-12-11_B3039B_X461_STATUS.md`: `PROGRESS B3039B-X461: PENDING` in 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (clock by `date`, same command).
1. **Setup**: `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`, tools, owned list, `<lane>/gate/commit-message-x461.txt` (M1, a blank line, M2-M5, labels off), its sha256 in STATUS; `python3 -I <lane>/clone.py '<clone>' seat`; `switch -c` at S2. **PRIOR WORK** (`gh api -X GET`, project `GH_CONFIG_DIR`): open PR or branch on an owned path: STOP. Re-print WHY's lines at BASE (mismatch: STOP q). dotnet via `heavy.py` only (`CI=true -p:NuGetAudit=false`, restore `--locked-mode`); print the Server.Tests total; 0: STOP.
2. **Compile first**: Rules 1-3 and `LT`, then each mutant's text once (one at a time, undone): a compile error is a STOP q, never your own fix.
3. **Tests first**: red-first as predicted, else STOP. Filter `FullyQualifiedName~PanelLabHeldJobsCellTests` (print the class line and one test name; total 0: STOP).
4. **Green**: 0 warnings; Failed 0; Server.Tests = Step 1's + 16; print `TestPage()` sha256 (not the T-PDF value: STOP q); the four mutants, reds as predicted (filter `~PanelLabHeldJobsCellTests|~PanelUniversalPrintCellTests`).
5. **Chain**: `git add` the 5; OWNED PATHS by program (plant `PanelRoutes.cs` in a scratch list: fires; quarantine); lock files equal BASE; `git grep -c -i LabHeldJobs -- '*.json' packaging` 0 (control `git grep -c -i Suite__ -- packaging` fires): no shipped config turns it on; ONE whole run (`heavy.py`): `failed: 0` (RECORDED, not a STOP: class 247, a Server.Tests cell ending at its 120 s bound with a CELL-WATCH `step start` line; class 204, a red ALONE of `ContextTests.N08`, `N14`, `ScanTests.S08`, `S11`, `WriteTests.W05` or Lab `Oxpd1WriteTests.V04` with `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch); `python3 -I build/repo_rules.py .` clean at S2's count + 2.
6. **CHECKS**: `words.py` on message and added lines, exit 0; `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` over both 0 (control `_X461_` fires); non-ASCII added 0; `(?i)microsoft|graph\.|https?://` over added `LH` lines 0 (control: a scratch copy with `https://x` fires).
7. **Commit, push, hosted**: ONE commit `-F`; configured identity only (no `git -c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`; print `git log --format='%h %ae | %ce'`); push; `python3 -I <lane>/hosted3.py <sha40> <lane>/logs --wait --total <T+16> --hardened-scan` plus `--rules --skipped-linux --skipped-windows --unit --floor --guard-linux --guard-windows` at S2's values (`--rules` + 2). **Main moved**: rebase (owned conflict: STOP), Steps 1, 4, 5 again, `--total` moved main's + 16. Hosted red: STOP, never re-run. Tuesday lands by SQUASH (`<project>/CLAUDE.md:82`).
8. **CONTEXT**: ~70% no new step; ~75% `<briefs>/2026-12-11_B3039B_X461_HANDOVER.md`, last line `HANDOVER B3039B-X461: next <step> | done <steps>`.
9. STATUS: PRIOR WORK, red-first, mutant reds, NOT RUN (device, browser, cloud); FOR RECORDS at `<sha40>`: 400 met through the host with the lab source on (default off: still 503); lab host setting `Suite__UniversalPrint__LabHeldJobs=on` (UNMEASURED on the lab image). **LAST LINE:** `READY B3039B-X461: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## READ LIST, HEAVY, HOLDS
Whole: `<project>/CLAUDE.md`. `awk` ranges at BASE (50550 B with CLAUDE.md, at drafting): `HJ` 1-54, `UR` 1-130, 480-533, `SV` 131-146, `PP` 1-79, `AR` 20-70, `UT` 1-60, 147-161, 450-463, 888-921, 1098-1125, `PF` 392-470, 530-590, `DF` 1-31, `CR` 17-60, 131-150. HEAVY: `heavy.py` queues, never a STOP; whole run last. No device, tenant, Azure, Graph, Universal Print service or HP action; no human message; quarantine, never delete; no seat id in repo. No history.md entry, even at wrap: STATUS only.

## Questions with defaults
Q1 unpredicted red: (a) STOP q; (b) go on. Q2 cell unwritable: (a) STOP q; (b) drop it. Q3 analyzer warning on Rule 1 code: (a) STOP q naming it; (b) suppress.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (main sha40 holding X459's merge; hosted Total T; guards; skipped; unit/floor; rules count; blobs HJ, UR): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

READ-WHOLE-BY-TUESDAY: ____

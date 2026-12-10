From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X462 (kit B3039C, lane UP4): a cloud IPP client with the device token, fakes only.** One commit, gate **G1**. Drafter built nothing: a failure traced to this text: STOP q.

## WHY (MEASURED by drafter B3039C at bb19c12c, read-only scratch clone; RELAYED where said)
`<I>` = `src/Datasec.Suite.UniversalPrint/Ipp`, `<R>` = `src/Datasec.Suite.UniversalPrint/Registration`, `<T>` = `tests/Datasec.Suite.UniversalPrint.Tests`. New, ABSENT at BASE: `CC` = `<I>/CloudIppClient.cs`, `CO` = `<I>/CloudIppClientOptions.cs`, `CE` = `<I>/CloudIppException.cs`, `CR` = `<I>/CloudIppError.cs`, `CT` = `<T>/Cloud/CloudIppClientTests.cs`, `FH` = `<T>/Cloud/FakeCloudHandler.cs`. READ ONLY: `TH` = `<R>/CloudDeviceTokenHolder.cs`, `RX` = `<R>/RegistrationException.cs`, `FI` = `<T>/Registration/FakeIssuer.cs`, `RS` = `<T>/Registration/RegistrationSupport.cs`, `HT` = `src/Datasec.Suite.Jobs.Transport/HttpIppTransport.cs`.
- Nothing sends IPP to the print service with the device token: `CloudIpp` in 0 files of `src`+`tests` (control `CloudDeviceToken` 13); `Authorization` in 0 files of `src/Datasec.Suite.UniversalPrint` (control Adapters.Oxpd2 23). `HT` is the DEVICE path, pinned to a printer certificate (`HT:44`).
- Parts: `TH:66`, `TH:145`, `<I>/IppWriter.cs:17`, `<I>/IppReader.cs:34`.
- RELAYED, `1_Project_Definition/Analysis/A3_onedrive-sharepoint-universalprint-source.md:193`, `:314`: IPP INFRA is a POST of `application/ipp` to `{print}/printers/{id}` with a "device bearer"; UNMEASURED at the service. Next piece: the token issuer (`<R>/README.md:15`).

## RULES (CLOSED; else a STOP question)
1. **CR** `public enum CloudIppError { HostRefused, TokenRefused, SendFailed, Unauthorized, AnswerRefused }`, one-line summaries.
2. **CE** shaped as `RX`: `public sealed class CloudIppException : Exception`, `internal` ctor `(CloudIppError reason)`, `Reason`, no inner exception, messages E1-E6.
3. **CO** `public sealed class CloudIppClientOptions`, ONE member `public IReadOnlyList<string> AllowedHosts { get; set; } = [];`, summary O1.
4. **CC** `public sealed class CloudIppClient`, summary S1-S5; ONE public ctor `(CloudIppClientOptions options, CloudDeviceTokenHolder tokens, HttpMessageHandler handler)` (`ThrowIfNull` each; hosts copied once; a null entry `ArgumentException`); `ToString()` = `nameof(CloudIppClient)`; `public async Task<IppPacket> SendAsync(RegistrationId id, Uri address, IppPacket request, CancellationToken cancellationToken)`: a. `ThrowIfNull` address, request. b. `HostRefused` unless: absolute, `https`, no user info, query or fragment, port 443, `Host` ordinal-equal to an entry. c. `ThrowIfCancellationRequested`. d. `using` the token of `tokens.GetAsync` (its exceptions unchanged). e. `TokenRefused` unless 1+ bytes, each 0x21..0x7E. f. POST, `Version11` + `RequestVersionExact`, `ByteArrayContent(IppWriter.ToBytes(request))` typed `application/ipp`, `Authorization` Bearer + the token as ASCII. g. `new HttpMessageInvoker(handler, disposeHandler: false)` per call; caller cancel rethrown, else `SendFailed`. h. 401/403: `tokens.Invalidate(id, token)` (copy not yet disposed), `Unauthorized`; other non-200 or media type not `application/ipp` (any case): `AnswerRefused`. i. `IppReader.ReadAsync`: caller cancel rethrown; other exception or a foreign `RequestId`: `AnswerRefused`. Never a resend; `CC` holds no `SocketsHttpHandler`, `HttpClientHandler`, `HttpClient`.
5. **FH** `internal sealed class FakeCloudHandler : HttpMessageHandler`: settable `Answer(request, call)` (default throws `InvalidOperationException`); records each call under a lock (method, version, URI, auth scheme/parameter, media type, body); `Calls`; static `Ipp(IppPacket)` = a 200 IPP answer.
```
S1 /// <summary>
S2 /// The IPP client of the print service: one HTTPS POST of <c>application/ipp</c> per call, to an allowed host only (none
S3 /// by default), with the device token as a Bearer header (the Workpath client's form, unmeasured at the service),
S4 /// through the caller's handler: it opens no connection itself, resends nothing, and on a 401 or 403 drops the held token.
S5 /// </summary>
O1     /// <summary>The hosts a call may reach, compared whole with the address's host; empty by default.</summary>
E1 HostRefused => "The print service address is not allowed."
E2 TokenRefused => "The device token cannot be sent as a header."
E3 SendFailed => "The request could not be sent."
E4 Unauthorized => "The print service refused the device token."
E5 AnswerRefused => "The print service's answer was refused."
E6 _ => "The print service call was refused."
M1 UniversalPrint: an IPP client for the print service that carries the device token
M2 One HTTPS POST per call to an allowed host (none by default), the device token
M3 as a Bearer header; a 401 or 403 drops the held token; nothing is resent. Cells
M4 CX01 to CX09 use an in-process handler only; CX09 finds no Microsoft host name
M5 in the test files. Backlog 191 in part: the print service's host rule.
```
Label, ONE space, the line, kept word for word. C# lines at most 140 characters.

## CELLS AND PREDICTION
`CT`: `public sealed class CloudIppClientTests` in `Datasec.Suite.UniversalPrint.Tests.Cloud`; host `print.test.invalid`; `Expect.NewId()`; `FI`; awaits take `TestContext.Current.CancellationToken`. 0/0 = no handler or issuer call.
- **CX01** [Fact] default options: `HostRefused`, 0/0.
- **CX02** [Theory] 9 rows, host allowed: `http://`, `ipps://`, `https://u@`, `?a=1`, `#f`, `:8443`, `other.test.invalid`, `x.print.test.invalid`, `print.test.invalid.evil.invalid`: `HostRefused`, 0/0.
- **CX03** [Fact] `GetJobs`: 1 call; POST, 1.1, the URI, Bearer + token 1, IPP media type, body = the request's bytes; result = the answer; issuer 1.
- **CX04** [Theory] token `abc` + 0x20, 0x7F, 0x0D, 0x0A or 0xC3: `TokenRefused`, handler 0.
- **CX05** [Theory] 401, 403: `Unauthorized`, 1 call, issuer 1; then 200: next call succeeds, issuer 2, bearer token 2's.
- **CX06** [Theory] 500; 302; 200 `text/html`; 200 IPP, request id + 1; 200 IPP cut to 5 bytes: `AnswerRefused`.
- **CX07** [Fact] handler throws `HttpRequestException`: `SendFailed`; a cancelled token: `OperationCanceledException` (any subtype), 0/0.
- **CX08** [Fact] the five reasons (default options; 0x7F; handler throws; 401; 500): messages E1-E5 without host, token text or `id.Value`; `InnerException` null; client `ToString()` `CloudIppClient`.
- **CX09** [Fact] no real host: 1 public ctor, with one `HttpMessageHandler` parameter; root = walk up from `AppContext.BaseDirectory` to `Datasec.Suite.slnx` (BASE pattern, 17 test files); files `.cs .json .csproj .props .targets .xml .config .runsettings` under `<T>` and `src/Datasec.Suite.UniversalPrint`, no `bin`/`obj`: at least 85 (BASE tracked); R1 0 matches; control `"print." + "microsoft" + ".com"` matches (split, so no self-hit).
`R1 (?i)[a-z0-9-]+\.(microsoft|microsoftonline|windows|azure|office|office365|live)\.(com|net)`: drafter count over both folders at BASE 0 (control `src/Datasec.Suite.Graph/GraphOptions.cs` 1).
**UP.Tests +26** (PREDICTED). Filter by the full class name (xUnit v3, `Directory.Packages.props:12`; flag form UNMEASURED: print the exe's help); print every Total; **Total 0: STOP**.
**Red-first**: STUB `        if (_options is not null) { throw new NotImplementedException(); }` (your field name) first in `SendAsync`: red = CX01-CX08 (25 rows), CX09 green.
**Mutants** (alone, run, undone, `git diff --quiet`): **mAnyHost** host test true: CX01, CX02 rows 7-9, CX08. **mNoBearer**: CX03, CX05 x2. **mNoInvalidate**: CX05 x2. **mAnyByte** (no step e): CX04 x5, CX08. **mAnyRequestId**: CX06 id row. Other red: STOP q.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b3039c-x462`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; S6); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b3039c/x462-oxpd-up-cloud-ipp-client` (push only it); launch `Datasec/OXPd2-X462`; never `cd`. dotnet `<project>/.tools/dotnet/dotnet` (10.0.404 at drafting), `DOTNET_ROOT` its folder, first on `PATH`. No port.
**OWNED PATHS** (`<lane>/gate/owned_x462.txt`; `diff --name-status --no-renames <BASE>`) exactly `A` of `CC`, `CO`, `CE`, `CR`, `CT`, `FH`. **Any other: STOP** (csproj, lock files, `src/Datasec.Suite.Jobs.Transport/**`, `src/Datasec.Suite.AdminApi/**` unchanged).
**PARTITION** (breach = STOP), both sides: this seat ADDS the 6 only. STOP list (`S/` = `src/Datasec.Suite.`, `T/` = `tests/Datasec.Suite.`): PH `S/Server/Oxpd1/{PanelPhoneSignIn,PhoneLink,PhoneLinkRoutes}.cs`, `S/Server/README.md`, `S/Panel/{PanelAssets.cs,PanelStyle.cs,README.md}`, `S/Panel/Hub/**`, `T/Panel.Hub.Tests/**`, `T/Panel.Tests/{ShellFrameTests,PlaybookStyleTests}.cs`, `T/Server.Tests/{PanelPhone*,PhoneLink*}.cs`; PA `S/Panel/Apps/{Teams,SharePoint,Mailflow,OneDrive,Common}/**`, `S/Panel/States/StateAction.cs`, `T/Panel.{Teams,SharePoint,Mailflow,OneDrive}.Tests/**`; A2 `S/Adapters.Oxpd1.Agents/**`, `T/Adapters.Oxpd1.Agents.Tests/**`, `S/Adapters.Oxpd1/README.md`; F (X458, LIVE) `build/release_guard.py`, `build/tests/test_release_guard.py`, `.github/workflows/ci.yml`; R `BACKLOG.md`, `CLARIFICATIONS.md`, `SETUP_RUNBOOK.md`, others' STATUS; X459 `S/Server/Panel/**`, `S/Server/ServerHost.cs`, `S/Panel/LauncherPage.cs`, their cells; UP1 `S/Panel/Apps/UniversalPrint/**`, `T/Panel.UniversalPrint.Tests/**`; UP2 `S/Server/Panel/{UniversalPrintRoutes,PanelHeldJobs,LabHeldJobs}.cs`, `S/Panel/PanelShell.cs`, `T/Server.Tests/PanelUniversalPrint*`. 0 shared.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b3039c` not 0 (control `heads/b3030a` 1 at drafting); dotnet not 10.0.404; an `x462` name in `<briefs>` but this seat's; a pane S3 refuses; an owned path present at BASE; BASE blobs not `TH` `c055458ede`, `RX` `afcea8f34b`, `FI` `4cbdff05cc`, `RS` `e6c2765fc8`, UP csproj `43c8428b0b`, UP.Tests csproj `478957a9ab` (a moved READ ONLY file: no refuse, re-print WHY).

## THE WORK
0. FIRST line of `<briefs>/2026-12-11_B3039C_X462_STATUS.md`: `PROGRESS B3039C-X462: PENDING` in 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>`, clock by `date` in the same command.
1. **Setup**: `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`, tools, owned list, `<lane>/gate/commit-message-x462.txt` (M1, blank, M2-M5, labels off, LF; sha256 in STATUS); `python3 -I <lane>/clone.py '<clone>' seat`; `switch -c` at S2. **PRIOR WORK** (`gh api -X GET`): an open PR or branch touching `CloudIpp*` or `<T>/Cloud/`: STOP. Re-print WHY's lines (`grep -n`; mismatch: STOP q). dotnet only via `heavy.py` (`CI=true -p:NuGetAudit=false`, restore `--locked-mode`): build, UP.Tests whole, its Total; 0: STOP.
2. **Compile first**: the six files, build (warnings are errors); STUB and each mutant once, undone. Compile error in a frozen line: STOP q, never the seat's fix.
3. **Tests first.** STUB in, class filtered: red as predicted, else STOP. STUB out: Failed 0; UP.Tests Total = Step 1's + 26. Mutants: reds as predicted.
4. **Chain:** `git add` the 6; OWNED PATHS by program (plant `S/AdminApi/UniversalPrint/README.md` in a scratch list: fires; quarantine); lock files equal BASE; UP.Tests whole Failed 0; `python3 -I build/repo_rules.py .` clean at S2's count. No local whole-solution run.
5. **CHECKS:** `words.py` on message and added lines, exit 0; `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` over both 0 (control `_X462_` fires); non-ASCII added 0; R1 over added lines 0 (control fires); `SocketsHttpHandler|HttpClientHandler|new HttpClient\(` over the 6 files 0 (control `HT` 1).
6. **Commit, push, hosted.** ONE commit `-F`; configured identity only (no `git -c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`; print `git log --format='%h %ae | %ce'` = the repo's `user.email`); push; `python3 -I <lane>/hosted3.py <sha40> <lane>/logs --wait --total <T+26> --hardened-scan` plus `--rules --skipped-linux --skipped-windows --unit --floor --guard-linux --guard-windows`, each S2's. **Main moved**: rebase (owned conflict: STOP), Steps 1, 3, 4 again; `--total` moved main's + 26. Hosted red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% `<briefs>/2026-12-11_B3039C_X462_HANDOVER.md`, last line `HANDOVER B3039C-X462: next <step> | done <steps>`.
8. STATUS: PRIOR WORK, red-first, mutant reds, NOT RUN (service, tenant, device); FOR RECORDS at `<sha40>`: 191 in part (print service host rule); 57, 302 untouched. **LAST LINE:** `READY B3039C-X462: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## READ LIST, HEAVY, HOLDS
Whole: `<project>/CLAUDE.md` (12166 B). `awk` ranges at BASE: `TH` 1-70, 140-200; `<R>/CloudDeviceToken.cs` 1-80; `RX` 1-40; `FI` 1-30, 130-150; `RS` 185-300; `<I>/IppPacket.cs` 55-90; `<I>/IppWriter.cs` 1-70; `<I>/IppReader.cs` 20-45; `HT` 1-101; `T/Adapters.Oxpd1.Agents.Tests/Action/ActionNamesReadBackTests.cs` 120-135; `<T>/Registration/CloudDeviceTokenHolderTests.cs` 1-47; A3 190-200, 310-320 (45858 B with CLAUDE.md). HEAVY: dotnet queues in `heavy.py`, never a STOP. **No send to any Microsoft endpoint; no tenant, Azure, Graph, device, HP or human contact**; no Jira write; quarantine, never delete; no seat id in repo. **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 unpredicted red: (a) STOP q; (b) go on. If a whole run is made, classes 247 (a `Datasec.Suite.Server.Tests` cell ending at its 120 s bound with a CELL-WATCH `step start` line) and 204 (a red ALONE of `ContextTests.N08`/`N14`, `ScanTests.S08`/`S11`, `WriteTests.W05` or Lab `Oxpd1WriteTests.V04`, with `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch) are RECORDED, not a STOP; a hosted red is a STOP. Q2 an analyzer warning on a RULES member: (a) STOP q naming it; (b) suppress.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (main sha40; hosted Total T; guard counts; skipped; unit/floor; rules count): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

READ-WHOLE-BY-TUESDAY: ____

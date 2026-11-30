**CHANGES (re-pin r1 by drafter B2365 for Tuesday s352, onto main `e5322eb4ee287fb66f52ccc5c51237c2a09c2684`; the form of kit B2356 is unchanged; only these facts changed; each re-measured by program in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s352/d2365/`):**
- C1 BASE read: `ee89ecfd` (PR 95) is now `e5322eb4` (PR 97 = X151's squash, tree equal to X151's READY head; parent `b09ab9ef` = PR 96). Line 1, SHARED FILES, FACTS 1, the partition.
- C2 **THE CELL BOUND (the census found a landed cell that pins what this lane adds):** X151's `CellBoundTests.cs` B01 requires every `[Fact]` and `[Theory]` of the Server test assembly to carry `Timeout = HostRig.CellTimeoutMilliseconds`; kit B2356 wrote the new cells bare and its HOLDS forbade any test `Timeout`. Changed: THE NEW CELLS heading, FACTS 3, THE CONTROLS, Step 4's hang line, HOLDS. No cell name, assertion, mutant or FROZEN name changed.
- C3 hosted numbers: `--total 3531 --rules 905 --unit 121 --floor 121` (were 3530, 903, 117, 117); `FLOOR=121` at `ci.yml:245`; guards 32 and 33 unchanged. SHARED FILES, Stamp S2.
- C4 owned blobs: 30 at `e5322eb4` (were 29; `CellBoundTests.cs` added, 6 blobs changed). SHARED FILES, Stamp S2. NOT yours gains `CellBoundTests.cs` and the test project file.
- C5 cell census: Server.Tests 10 files, Fact 47, Theory 18, InlineData 68 (were 9, 46). FACTS 4.
- C6 pointer moved: `HostRig.cs:91` is now `:100`; every other FACTS-2 pointer on the same line. Line 1, line 20, FACTS 2.
- C7 origin: 97 pull requests, 95 merged, 0 open; tree 905 blobs. FACTS 1.
- C8 partition: X151 and PR 96 LANDED; W1 = X153 (live), panel lanes X154 to X156 may run beside; their landing before this lane's push is the rebase STOP. Stamp S3 names the four panes and that X149 has ended.
- C9 the launch line points at this file.

From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is lane N7a of plan B2356 (the host's panel routes and the scan receiver with the OneDrive upload; print is N7b, NOT yours).** Every file, folder and branch of yours carries `X152`, `x152` or `b2356`; any `.tools/b*` folder, branch, STATUS or `owner.txt` without it is NOT yours: read it as a claim only, never write it, never break its lock. **This kit launches only AFTER lane X151 (the `Datasec.Suite.Server.Tests` hang fix) has LANDED on main, and only beside the panes Stamp S3 names.** Marks: **MEASURED** = the drafter printed it with the instrument named (sidecar `.measured` beside this kit); **DERIVED** = source reading or arithmetic, not run; **RELAYED** = read in another record; **UNMEASURED** = nobody has; **PREDICTED** = a number or colour this kit expects your run to print, never run by anyone. **NEVER RUN** = a STOP-severity check nobody has run on a real output of this lane: a failure you can trace to the kit's own wording is `STOPPED: NEEDS TUESDAY`, never yours to amend. Drafted 2026-11-30 by a read-only drafter (Opus) for Tuesday s351 (commission B2356); the drafter's first `date` printed `Mon 30 Nov 2026 20:23:36 AEDT`; writing started at `Mon 30 Nov 2026 20:32:30 AEDT` (`date`). **One commit on a NEW branch `b2356/x152-n7a-panel-routes` cut from `main` (BASE, Stamp S2; the drafter read `ee89ecfd3f93c1fcfafb577021ecc38691582871`, pull request 95's squash; RE-PINNED by drafter B2365 onto `e5322eb4ee287fb66f52ccc5c51237c2a09c2684`, pull request 97's squash, which IS X151's (its tree `e14371fb49c19a4394d1d6a730b3a34b0b1f3822` equals X151's READY head `792977360960e0f496c2179923a6ee333ccadc01`'s tree, MEASURED `gh api -X GET`); BASE at the stamp must CONTAIN X151's squash), inside the two owned folders; two lock files change by one project entry each; no package.** **THIS KIT CARRIES NO PROTOTYPE** (kit B2259's form, its Q8): THE CODE freezes every public and internal name, route, status and bound; THE NEW CELLS freeze each cell's arrangement and assertions; THE MUTANTS freeze each mutant's name, behaviour and expected reds. You write the code, the cells and the mutant rows file (BEFORE the green run, its sha256 printed into STATUS and `predictions.txt` before the first mutant runs; never edited after). What the drafter RAN (MEASURED, scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2356`): `gh api -X GET` reads (main, pull requests, compares, the tree of `ee89ecfd`, 903 blobs, `truncated=false`); a scratch clone `<d>/clone` at `ee89ecfd` (read with `git`, `grep`, `sed`); `hosted3.py` over BASE's push run (PASS, control FAIL 4); `<d>/count_cells.py`; `<d>/disjoint.py`; reads of HP's library copy (paths in Q1). **The drafter ran NO build, NO test, NO mutant, took no lock, made no commit and pushed nothing. Nothing touched a printer, tenant, Microsoft host or Azure: every number a test run WILL print is PREDICTED.** Every `file:line` below was printed by program over `ee89ecfd` (`<d>/facts.out` and the plan's reads); X151 has landed: the re-pin drafter re-printed each at `e5322eb4` (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s352/d2365/pointers.out`, the same program over `ee89ecfd` beside it): ONE moved (`HostRig.cs:91` is now `:100`); re-print each at YOUR BASE (Step 2) and follow the source.

**Purpose (commission B2356 item 2, RELAYED):** "mount the landed panel pages on the host; the scan receiver route with the OneDrive upload of the scan; print from OneDrive through `PrintJobSender` with the printer's certificate pin ...; the routes table in the Server README. Fakes only ... If N7 is too large for one seat's round, split it (N7a mount + scan, N7b print) and draft N7a, saying so." **SPLIT (D0, Q2):** N7 is split; THIS kit is N7a. Print, the device table (address, pin, credential) and the real scan start through `Oxpd1ScanCaller` are N7b, because each needs a per-device record and the registry is not wired (Server `README.md:7` "the registry (no database start)", MEASURED).

## Q1, SETTLED FROM HP'S DOCUMENTATION (STOP-CLASS; Stamp S4 confirms it in words before any cell is fixed)
**The question:** a panel page request comes from the device's browser, which carries no device credential: how does the host find the signed-in user's session? **HP's text (each line printed by `sed -n`/`grep -n` over the library copy, MEASURED):**
1. HP's 1.8.4.1 XML documentation `.../OXPd1-NET-Java/SDK/hp-ext-XX-oxpd-1.8.4.1/OXPdLib/DotNet/bin/Release/OXPdLib-1.8.4.XML` (sha256 `1fabe18b4e92cdfcb00942947c9d6174aacc1f5879b1dcfa3d33a27c6125befd`, the same file kit B2259 cited) lists, in the `BrowserTargetCommon` IPQFS macro table (lines 33006 to 33300): **line 33209** `$AUTHUSER_OPAQUEAUTHNTOKEN$`, "(Added in Release 1.7) The authenticated walkup user's Opaque Authentication Token", "should never be used more than once in a format string"; **line 33073** `$DEVICE_SERIAL_NUM$`.
2. Lane N1 answers `Succeeded` with the broker's session handle as that opaque token (Server `README.md:128` to `:133`, MEASURED; kit B2259 FOR TUESDAY "the handle reaches an app page through `$AUTHUSER_OPAQUEAUTHNTOKEN$`", RELAYED).
3. HP's browser specification `.../Docs/oxpd-browser-use-model-and-ui-configuration-service-specification.md` (sha256 `f3543d2e270cab2e35a41cee6d4b5c26a91cd3e357fdb12127428b6a25da08d1`) **lines 332 to 342**: "all browser cookies are treated as 'user session' cookies ... retained, even across multiple browser instances for that same user ... All cookies are deleted whenever any of the following occur: UI Timeout, Successful user login, User logout" (HP writes the quotes as U+201C/U+201D). **Line 576**: `UIContextId`, "generated by the device to identify an instance of an application reserving the UI context". **Line 792**: for a `topLevelButton`, "the `deviceContextID` (in this case, a `UIContextId`) is provided to the URI in the HTTP request header".
**THE READING (DERIVED; Tuesday's at the stamp):** the home-screen button's IPQFS posts `token=$AUTHUSER_OPAQUEAUTHNTOKEN$&device=$DEVICE_SERIAL_NUM$` to `POST /panel/entry`; the host proves the pair against the broker, makes its own panel session and sets a host-only cookie; every later panel request is matched by that cookie, never by the token. **The landed writer writes NO IPQFS** (`initialPostQueryFormatString` on 0 lines of `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Writer.cs`, control `RegisterTopLevelButton` on 14, MEASURED `grep -i -c`): writing it is lane W1's (plan B2356 rank 1), not yours. **How a real M577 posts the IPQFS and keeps the cookie is UNMEASURED until a device run; every cell's request is this kit's ASSUMPTION of the device, named so in each cell's summary.** If Tuesday reads this as unsettled, the kit is NOT STARTABLE.

## BLUF
1. **The panel session:** `POST /panel/entry` (D1) proves `(handle, device)` through the landed `ITokenBroker.GetTokenAsync(SessionHandle, string)` (`ITokenBroker.cs:18`), then makes a host panel session (64 at most, 330 s idle) and answers `303` to `/panel/apps` with the cookie `__Host-dspanel`. Every `/panel/*` page but the two assets needs that cookie.
2. **The pages mounted** (the landed renderers, unchanged): launcher, OneDrive browse (25 entries a page, handles for item ids), scan page, sign-out ask and done, error page, the stylesheet and the script. Every response carries the page's CSP header, `Cache-Control: no-store` and `nosniff`. Every POST checks the session's form key.
3. **The scan:** `POST /panel/onedrive/scan` opens a `ScanReceiver` ticket, builds the destination `https://<Suite:HostName>/jobs/scan/<scan id>/<secret>` and hands it to `IPanelScanStarter`. **N7a binds a starter that refuses (no device call; N7b wires `Oxpd1ScanCaller`)**, so the host closes and wipes the scan and shows the error page `TryLater`. Cells replace the starter with a fake. `POST /jobs/scan/{scan}/{secret}` receives the device's multipart upload through `ScanReceiver.ReceiveAsync`, uploads each file to the chosen My Drive folder through `MyDriveFiles.UploadAsync` under the session's Graph tokens, then closes and wipes the job.
4. **Print is N7b:** `GET` and `POST /panel/onedrive/print` answer `503` with the error page `TryLater` (D9), so the browse page's print links reach a page, not a browser error.
5. **The sign-in asks `Files.ReadWrite` beside `User.Read`** (D12; the landed sign-in asks only `User.Read`: `LibraryWiring.cs:147`, MEASURED). Without it no Graph call of the panel could succeed (DERIVED).
6. **Size (DERIVED):** about 12 paths and 45 heavy jobs (HEAVY), one seat, one G1 gate, round 1 of 2.

Project root `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`<project>`). The shared checkout `<project>/2_Project_Files` (`<repo>`) is **READ ONLY** (stale; read the origin). **Your clone: `<project>/.tools/b2356-x152/clone` (`<clone>`)**, origin `git@github.com:datasecau/OXPd_2.git`, branch `b2356/x152-n7a-panel-routes` cut at Step 1. Lane folder `<project>/.tools/b2356-x152` (`<lane>`; absent at drafting, MEASURED `ls -d` "No such file or directory" at 20:32). Tools `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2356/seat-tools/` (READ and COPY only). **Port block: none of your own.** The landed rigs bind `https://127.0.0.1:0` (`tests/Datasec.Suite.Server.Tests/HostRig.cs:100` at `e5322eb4` (`:91` at `ee89ecfd`), `AgentRig.cs:66`, `SignInFakes.cs:445`, MEASURED). Your cells do the same; the Graph fake is an `HttpMessageHandler`.

**You do NOT** open, comment on or merge a pull request; push any ref but `b2356/x152-n7a-panel-routes`; push to `main`; force-push (no `--force`, no +, no `--force-with-lease`); amend, reset or rebase a PUSHED commit; change a repository or organisation setting; call Jira; write any file of `<repo>` or of any `<project>/.tools/b*/**` but `<lane>`; write `heavy-slots` or a lock folder but through the runner; change ANY path outside THE OWNED PATHS; add a package or a `Directory.Packages.props` line; change any project file but `src/Datasec.Suite.Server/Datasec.Suite.Server.csproj` (ONE `ProjectReference` line) or any lock file but the two of THE OWNED PATHS; change any file of `src/Datasec.Suite.Panel/**`, `src/Datasec.Suite.Jobs/**`, `src/Datasec.Suite.Jobs.Transport/**`, `src/Datasec.Suite.OneDrive/**`, `src/Datasec.Suite.Graph/**`, `src/Datasec.Suite.Sessions/**`, `src/Datasec.Suite.Identity.Entra/**`, `src/Datasec.Suite.Adapters.Oxpd1/**` (lane W1's), `src/Datasec.Suite.Adapters.Oxpd1.Agents/**`, `contracts/**`; touch the slnx, the props, `.github/**`, `build/**`, `packaging/**`, `deploy/**`; connect to any printer, device, tenant or host; read anything under `Source_Documents/`, any key folder, the NAS library, `<project>/4_Credentials/.env` or a sibling project; write the project's records; start the server outside a test; message a human. **No az, no docker, no ssh** beyond what `git` runs for the origin. **No HTTP to any host**, but `gh api -X GET` under the project `GH_CONFIG_DIR` and `git` clone, fetch and push to the origin. Never delete (quarantine to `<lane>/_quarantine/`). Never type cd. **Every id, handle, token, name, address and file byte in the tests is SYNTHETIC and made in the test; none is printed.**

model: claude-opus-5-5 (`/Volumes/Datasec_DEV/TUESDAY/0_Brain/dashboard/data/models_latest.json` line 17, MEASURED `grep -n`). Why Opus: `<project>/CLAUDE.md:7` "every agent on this project runs on the newest Opus" (MEASURED `awk NR==7`). **Launch carries `BRIEF_SEAT_LEVEL=opus` and `CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude` inside the quotes.** Gate: **ONE G1 gate** (`fleet/specs/model-routing.md:108`, row G1 "security surfaces", MEASURED `sed -n 108p`): this lane binds a browser to a user's tokens, takes uploads from the network and writes into a user's drive. **Round count: lane N7a is new (PRIOR WORK); this is round 1 of 2.**

## READ WHOLE, BEFORE STEP 1 (long files in pages of at most 100 lines)
1. This kit (your Step-0 copy). 2. `<project>/CLAUDE.md`. 3. `<project>/1_Project_Definition/CLARIFICATIONS.md`, at least its last six entries whole (C-154 to C-159 at drafting; `## C-159` at line 2194, MEASURED `grep -n`). 4. The headers of THE TOOLS. 5. In `<clone>` at BASE, whole: every file of `src/Datasec.Suite.Server/` and `tests/Datasec.Suite.Server.Tests/`; `src/Datasec.Suite.Panel/` (every `.cs` and the README); `src/Datasec.Suite.Jobs/ScanReceiver.cs`, `ScanTypes.cs`, `JobSpool.cs`, `SpoolFileReader.cs`, `SpoolResults.cs`, `JobServiceError.cs` and the README; `src/Datasec.Suite.OneDrive/` (every `.cs` and the README); `src/Datasec.Suite.Identity.Entra/SessionGraphTokens.cs` and `EntraOptions.cs`; `src/Datasec.Suite.Sessions/ITokenBroker.cs`, `SessionHandle.cs`, `SessionRules.cs`, `TokenBrokerException.cs`. 6. Plan `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2356_OXPD-NEXT-LANES.md` §4 (READ ONLY).
**NOT on your list:** any other kit; any other seat's STATUS; any other lane's branch or clone; the NAS library (the drafter's Q1 reads stand).

## THE AUTHORITY (quoted, never paraphrased)
- **The lane, its split and every default** are the coordinator's: commission B2356 (Purpose above) on plan B2356 §4. Priority (RELAYED from the commission): the product owner's "a working copy before Christmas, as many agents as the code partition allows"; C-114 (RELAYED by kit B2259, MEASURED there): "please continue with the plan.  as many tasks and as many parallel agents as you can handle on OXPd".
- **HP's text that settles the device's side:** Q1's lines, each MEASURED.
- **Landing rule** (`<project>/CLAUDE.md:55` and `:82`, RELAYED from kit B2259's MEASURED read): seats push a branch only; Tuesday lands by SQUASH pinned to the reviewed head.
- **No invented facts; no tool download** (`<project>/CLAUDE.md`, RELAYED).
- **Every choice inside this lane (D0 to D14, Q1 to Q9) is Tuesday's as coordinator, none the product owner's.**

## THE DECISIONS OF THIS COMMIT (each Tuesday's default; each a Question at the stamp)
- **D0 (Q2): the split.** N7a only, as BLUF. N7b's kit is drafted after this lane's gate.
- **D1 (Q1, STOP-CLASS): the entry.** `POST /panel/entry`. The HTTPS rule comes first (`403`, nothing read), as on the landed routes. Then: `Content-Type` `application/x-www-form-urlencoded`, else `415`. A declared or read body above 8192 bytes is `413`. The body must hold exactly one `token` (1 to 6144 characters, HP's `opaqueAuthenticationToken` bound as N1 writes it) and exactly one `device` (the landed device-key rule: 1 to 64 ASCII letters, digits or hyphens), else `400`. The host calls `ITokenBroker.GetTokenAsync(new SessionHandle(token), device)`. A `TokenBrokerException` or an `ArgumentException` is `403` with the error page `SignInAgain`. Success makes a panel session (D2) and answers `303` with `Location: /panel/apps` and `Set-Cookie: __Host-dspanel=<id>; Path=/; Secure; HttpOnly; SameSite=Strict`. The token, the device and the id never reach a log, a page or an exception text. **The device key IS the device's serial** for this lane (the broker keys the session by N1's device key, and the IPQFS can carry only `$DEVICE_SERIAL_NUM$`): Q3, coupled with W1.
- **D2: the panel session table** (`PanelSessions`, internal, one lock). Each entry holds the id (32 random bytes, base64url, 43 characters), the `SessionHandle`, the device, the form key (another 32 random bytes, base64url), the handle table (D4) and its last use. **At most 64 entries** (the sign-in flow's bound, Server `README.md:112`); at the bound an entry is `503` with `TryLater`, nothing made. **Idle 330 s** (N1's `IdleTimeout`), swept at every lookup. A cookie that is absent, unknown, expired or not the one header value is `403` with `SignInAgain` on every `/panel/*` page but the two assets.
- **D3: the form key.** Every `POST` under `/panel/` but `/panel/entry` must carry exactly one `key` field equal to the session's key (`CryptographicOperations.FixedTimeEquals` over the UTF-8 bytes), else `403` with `NotAllowed`, nothing done.
- **D4: handles.** An item id of the service is never rendered and never read from a request. The host maps each listed entry to a handle: 16 random bytes, base64url, 22 characters (within `PanelHtml.Handle`'s rule). It keeps (item id, name, kind, parent handle) per handle, **at most 1024 handles per session** (the oldest dropped). A handle the session does not hold is `404` with `NotFound`.
- **D5: the launcher.** `GET /panel/apps` renders `LauncherPage.Render` with OneDrive available and SharePoint, Teams, Mailflow and Universal Print not available, in the `PanelApp` order.
- **D6: browse.** `GET /panel/onedrive/browse` takes an optional `folder` (a handle; none = the root) and an optional `page` (decimal `2` to `999`, else `400`). It calls `MyDriveBrowser.ListRootAsync` or `ListFolderAsync` (`MyDriveBrowser.cs:57`, `:68`) with `new SessionGraphTokens(broker, handle, device)` (`SessionGraphTokens.cs:31`). It slices 25 entries a page (`BrowsePage.MaxEntries`) in the listing's order. Folder maps to `Folder`, file to `File`, any other or a `remoteItem` to `Other`. `Up` is the folder's parent handle (null at the root or under it), and `Next` the next page's number while entries remain. A `TokenBrokerException` is `403` `SignInAgain`; an `OneDriveBrowseException` or a `GraphCallException` is `503` `TryLater`.
- **D7: the scan.** `GET /panel/onedrive/scan` (optional `folder`) renders `ScanPage.Render(folder, name, key)` ("My Drive" for the root, the `PanelStrings` text if one exists; otherwise this lane's own constant `RootName`). `POST /panel/onedrive/scan` reads the form (`folder` optional, `key`) and exactly one `OXPd.UIContextId` header line passing `Oxpd1AgentRequest.IsAuthenticationContextId` (the landed nonce rule, `Oxpd1AuthenticationAgent.cs:142`), else `400` `General`. At most ONE open scan per session (a second is `409` `TryLater`). Then `ScanReceiver.OpenScan(<panel session id>)` (`ScanReceiver.cs:56`), a scan id (16 random bytes, base64url), the destination `https://<Suite:HostName>/jobs/scan/<scan id>/<ticket secret>`, and `IPanelScanStarter.StartAsync(new PanelScanStart(device, uiContextId, destination), token)`. **A refusal (`PanelScanStartException`) or any exception closes the scan (`CloseScan`), wipes the job (`WipeJob`) and is `503` `TryLater`.** Success is `303` to the browse page of that folder. **The host binds `NotWiredPanelScanStarter`, which throws `PanelScanStartException` at once (N7b wires the device).**
- **D8: the receiver** `POST /jobs/scan/{scan}/{secret}`. The HTTPS rule comes first. An unknown scan id is `404` with no body and nothing read. Then `ScanReceiver.ReceiveAsync(job, secret, contentType, body, aborted)` (`ScanReceiver.cs:77`), with this map:

  | Outcome | Status |
  |---|---|
  | `JobNotFound` | `404` |
  | `TooLarge`, `JobTooLarge`, `SpoolFull` (whatever the cap reasons are named in `JobServiceError.cs`: print them at Step 2) | `413` |
  | `ReceiveTimedOut` | `408` |
  | `JobBusy` | `409` |
  | any other | `400` |

  Every answer has no body. On a receipt, each file in file-number order is read whole through `JobSpool.OpenRead` (`JobSpool.cs:157`) into memory, **at most 104857600 bytes a file** (OneDrive's download bound, reused as this lane's upload bound, Q5). It is uploaded with `MyDriveFiles.UploadAsync(folderItemId, name, stream, length, new SessionGraphTokens(...), token)` (`MyDriveFiles.cs:105`). The name is `scan-<UTC yyyyMMdd-HHmmss>-<file number>.<ext>`, with `.pdf` for `application/pdf`, `.jpg` for `image/jpeg`, `.tif` for `image/tiff` and `.bin` otherwise. Each name passes `MyDriveFiles.IsFileName`. **After the last upload, or at the first failure, the host calls `CloseScan` and `WipeJob` in a `finally`.** Every upload done is `200`, no body; any failure (an over-bound file, a `GraphCallException`, a `DriveFileException`, a broker refusal) is `502`, no body. **The receiver checks no device credential: the scan id and the 43-character secret in the address are the capability** (`ScanReceiver`'s one `JobNotFound` for every wrong case, Jobs `README.md`, RELAYED). Uploads run while the device waits (Q6).
- **D9: print is N7b.** `GET` and `POST /panel/onedrive/print` answer `503` with `TryLater` once the session checks; nothing else is read.
- **D10: sign-out.** `GET /panel/sign-out` renders `SignOutPage.RenderAsk(key)`. `POST /panel/sign-out` (form key) calls `ITokenBroker.SignOut(handle, device)` (`ITokenBroker.cs:33`), `JobSpool.WipeSession(<panel session id>)` and drops the panel session. It answers `200` `SignOutPage.RenderDone()` with `Set-Cookie: __Host-dspanel=; Path=/; Secure; HttpOnly; SameSite=Strict; Max-Age=0`. Ending the device's own session (HP `EndUserSession`, browser specification line 657) is NOT built (FOR RECORDS).
- **D11: the response headers.** Every page has `Content-Type: text/html; charset=utf-8`, `Content-Security-Policy:` the page's `RenderedPage.ContentSecurityPolicy`, `Cache-Control: no-store` and `X-Content-Type-Options: nosniff`, with the body exactly `RenderedPage.Html` as UTF-8. The assets are `GET /panel/assets/panel.css` (`text/css; charset=utf-8`, `PanelAssets.Stylesheet`) and `GET /panel/assets/panel.js` (`text/javascript; charset=utf-8`, `PanelAssets.Script`), with no session and the same `no-store` and `nosniff`. A renderer's `PanelRenderException` is `500` with the error page `General`, or a fixed text if that page also throws.
- **D12: the wiring.** `Server.csproj` gains ONE `ProjectReference` to `../Datasec.Suite.Panel/Datasec.Suite.Panel.csproj`. `LibraryWiring` gains `MyDriveFiles(graph, options, <the SuiteHttp client>)` (`MyDriveFiles.cs:64`), made at its first resolve, and the Entra options' `ExtraScopes` become `User.Read` then `Files.ReadWrite` (at BASE only `User.Read`, `LibraryWiring.cs:147`, MEASURED). The scope OneDrive's calls need is general knowledge, UNMEASURED here (Q7). `IPanelScanStarter` is registered as `NotWiredPanelScanStarter` (the cells' `replace` seam, `ServerHost.cs:83`, MEASURED).
- **D13: no log.** The host's new code writes no log line. Under the host's configuration no request line carries the receiver's path (the landed `Microsoft.AspNetCore.Hosting.Diagnostics` filter at `Warning`, `ServerHost.cs:44`, MEASURED by reading). A cell proves it at `Trace` with the landed log capture.
- **D14: the named limits** (README, Limits):
  - how the M577 posts the IPQFS, keeps the cookie, sends `OXPd.UIContextId` on a form POST and posts a scan (one multipart request or several; its time-out while the host uploads) is UNMEASURED;
  - anyone holding a valid `(token, device)` pair can open a panel session; the pair reaches only the device's browser by HP's macro (DERIVED);
  - the panel sessions and scans live in memory (a restart drops them);
  - one server process.

## THE OWNED PATHS (closed list, by PROPERTY first; the PARTITION from both sides)
**The property.** In `<clone>`, the diff `BASE..HEAD` touches only files under `src/Datasec.Suite.Server/` and `tests/Datasec.Suite.Server.Tests/`. No file is deleted or renamed. The only project file changed is the Server's (one `ProjectReference` line added). The only lock files changed are `src/Datasec.Suite.Server/packages.lock.json` and `tests/Datasec.Suite.Server.Tests/packages.lock.json`, each by one added `datasec.suite.panel` project entry and that project's dependency line, nothing else. **At least these paths (any other: prove it meets the property or `STOPPED: NEEDS TUESDAY`):** (`S` = `src/Datasec.Suite.Server`, `T` = `tests/Datasec.Suite.Server.Tests`)
| Path | A/M | What |
|---|---|---|
| `S/Datasec.Suite.Server.csproj` | M | one ProjectReference |
| `S/packages.lock.json`, `T/packages.lock.json` | M | one project entry each |
| `S/ServerHost.cs` | M | the routes (D1, D5 to D11) and the registrations |
| `S/Composition/LibraryWiring.cs` | M | D12 |
| `S/Panel/PanelRoutes.cs` | A | D1, D3, D5 to D7, D9 to D11 |
| `S/Panel/PanelSessions.cs` | A | D2, D4 |
| `S/Panel/ScanRoutes.cs` | A | D8 |
| `S/Panel/PanelScanStarter.cs` | A | `IPanelScanStarter`, `PanelScanStart`, `PanelScanStartException`, `NotWiredPanelScanStarter` |
| `S/README.md` | M | the routes table, the panel section, the settings line, D14 |
| `T/HostCellTests.cs` | M | H12's expected list gains `Datasec.Suite.Panel` ONLY |
| `T/PanelCellTests.cs` | A | P01 to P22 |
| `T/PanelFakes.cs` | A | the rig, the Graph fake, the broker seam, the scan starter fake |

**NOT yours:** every other path, the other landed Server.Tests files (`AgentRouteCellTests.cs`, `CellBoundTests.cs`, `CompositionCellTests.cs`, `SignInCellTests.cs`, the test project file, the rigs) included. If you find you need a change in one of them, that is a STOP. Outside `<clone>`: `<project>/1_Project_Definition/Briefs/2026-11-30_B2356_X152_*` and `<lane>/**`. **Proven at Step 6 by `git diff --cached --name-status <BASE>`.**

**The partition from both sides** (`<d>/disjoint.py`, 20:29:47, MEASURED: `overlaps total: 0` with its three controls firing; plan B2356 §3. RE-MEASURED at `e5322eb4` by `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s352/d2365/disjoint2.py` (22:05:52): frame the 905 blobs of `e5322eb4` plus the added paths of the five kits (X152 6, X153 2, X154 10, X155 9, X156 9), ten pairs and the shared files, `overlaps total: 0`; controls fired: this lane against the X151 prefix 14, a planted `src/Datasec.Suite.Server/Panel/PanelRoutes.cs` 1, a slash-less Panel prefix against X154 8, a slash-less W1 prefix against `Oxpd1.Agents` 13, the slashed W1 prefix 0):
- **X151** (hang fix: `tests/Datasec.Suite.Server.Tests/**`, possibly `src/Datasec.Suite.Server/**`) OVERLAPS this lane (control 29 shared paths), so it is ORDERED: **it must be merged into BASE before your Step 1** (REFUSE AT ONCE). **X151 LANDED** as `e5322eb4ee287fb66f52ccc5c51237c2a09c2684` (pull request 97, MEASURED).
- PR 96 (`.github/workflows/ci.yml`, `build/tests/test_boot_azbridge.py`, `packaging/linux/README.md`, `packaging/linux/boot.sh`, MEASURED `pulls/96/files`): 0 overlaps. **LANDED** as `b09ab9eff67321b47e7fc241fb9dceaa790f4cb1` (the parent of `e5322eb4`, MEASURED).
- X149 and X150 (Azure or the lab only): 0.
- W1 = kit B2358 SEAT-X153 (`src/Datasec.Suite.Adapters.Oxpd1/**` and `tests/Datasec.Suite.Adapters.Oxpd1.Tests/**`; pane `Datasec/OXPd2-X153` live at 22:05:27): 0. **It may run beside you.**
- The panel app-page lanes X154, X155, X156 (kits B2359: `src/Datasec.Suite.Panel/Apps/{SharePoint,Teams,Mailflow}/**` and their test projects): 0. **They may run beside you; but a landing of any of them before your first push changes `src/Datasec.Suite.Panel`, which is a STOP before the rebase (SHARED FILES AND MAIN): Tuesday holds their landing until your push, or meets that STOP.**
- **N7b** (the same folders as yours) runs after you, never beside you.

## SHARED FILES AND MAIN
- **NO line in:** `Datasec.Suite.slnx`, `Directory.Packages.props`, `Directory.Build.props`, `NuGet.config`, `global.json`, `.gitignore`, the root `README.md`, `.github/**`, `build/**`, `contracts/**`, `packaging/**`, `deploy/**`. The slnx already lists the Panel (`Datasec.Suite.slnx:21`) and the Server (`:23`) projects, MEASURED.
- **BASE is `main` as Stamp S2 names it, containing X151's squash.** At Step 1, print the blob ids of every file under the two owned folders (`git ls-tree -r <BASE>`) into STATUS. Stamp S2 gives their count at BASE (29 at `ee89ecfd`, `<d>/owned_blobs.txt`; **30 at `e5322eb4`**, `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s352/d2365/owned_blobs.txt`, MEASURED `git ls-tree -r`: X151 added `CellBoundTests.cs` and changed 6 blobs).
- **Rebase, BEFORE your first push only**, kit B2259's rule with these paths: the two owned folders, `src/Datasec.Suite.Panel`, `src/Datasec.Suite.Jobs`, `src/Datasec.Suite.OneDrive`, `src/Datasec.Suite.Sessions`, `src/Datasec.Suite.Identity.Entra`, `src/Datasec.Suite.Adapters.Oxpd1.Agents`, `Directory.*.props`. A change there since BASE is a STOP before the rebase. ANY conflict is `rebase --abort` and `STOPPED: NEEDS TUESDAY`. After a rebase, Steps 5 and 6 again and `hosted3.py` on the new BASE.
- **The CI predicates that judge you:** `.github/workflows/ci.yml` `FLOOR=121` at line 245 at `e5322eb4` (MEASURED `grep -n`; it was `FLOOR=117` at `ee89ecfd`: PR 96 landed `build/tests/test_boot_azbridge.py`). Use Stamp S2's numbers. BASE's hosted numbers at `e5322eb4` (MEASURED by the re-pin drafter, `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s352/d2365/hosted-base.out`): `--total 3531 --rules 905 --skipped-linux 4 --skipped-windows 21 --unit 121 --floor 121 --hardened-scan --guard-linux 32 --guard-windows 33` printed `HOSTED e5322eb4ee287fb66f52ccc5c51237c2a09c2684: PASS`; control `--total 3530` printed FAIL 4 (`hosted-base-ctl.out` beside it). (At `ee89ecfd`: 3530, 903, 117, 117.) **The release guard's counts MAY move** (the server now references the Panel, so one more published assembly per leg is expected, DERIVED: 33 and 34, UNMEASURED). Step 5 prints yours and the published file list's difference against BASE's.

## FACTS (re-print each at YOUR BASE)
1. **The origin** (MEASURED `gh api -X GET` by the re-pin drafter, 22:03:06 to 22:04:07): `commits/main` = `e5322eb4...` (PR 97, X151); 97 pull requests, 95 merged, 0 open; the tree 905 blobs, `truncated=false`; `matching-refs/heads/b2356` 0 rows, and must be 0 rows at Step 1. (At drafting: `ee89ecfd...`, PR 95; 96 pull requests, 93 merged, 1 open.)
2. **What this lane builds on** (MEASURED `grep -n` over `<d>/clone` at `ee89ecfd`; RE-MEASURED at `e5322eb4` by `d2365/pointers.py`: every pointer below on the same line; no `src/` path changed between the two, MEASURED `git diff --stat`):
   - Server: `ServerHost.cs:83` (the `replace` seam); `ServerHost.cs:91` to `:96` (the six `Map` lines, none under `/panel` or `/jobs`); `LibraryWiring.cs:35` (`MyDriveBrowser`), `:56` (`ScanReceiver`), `:147` (`ExtraScopes`).
   - Panel: `PanelPaths.cs:10` `/panel/apps`, `:13` `/panel/sign-out`, `:16` `/panel/assets/panel.css`, `:19` `/panel/assets/panel.js`, `:22` `/panel/onedrive/browse`, `:25` `/panel/onedrive/scan`, `:28` `/panel/onedrive/print`; `BrowsePage.cs:13` `MaxEntries = 25`; `ScanPage.cs:12`; `PrintPage.cs:19`; `SignOutPage.cs:9`, `:25`; `ErrorPage.cs:31`; `LauncherPage.cs:48`; `PanelFrame.cs:20`, `:23` (`Html`, `ContentSecurityPolicy`).
   - Jobs: `ScanReceiver.cs:56`, `:77`, `:103`; `JobSpool.cs:157`, `:181`, `:197`, `:214`; `SpoolFileReader.cs:10` (a `Stream`); `SpoolResults.cs:17` and `:19` (`Length`, `ContentType`).
   - OneDrive: `MyDriveFiles.cs:64`, `:82`, `:105`; `MyDriveBrowser.cs:57`, `:68`.
   - Entra, Sessions, Agents: `SessionGraphTokens.cs:31`; `ITokenBroker.cs:18`, `:33`; `SessionHandle.cs:10`; `Oxpd1AuthenticationAgent.cs:142`.
   - The landed cells: `CellBoundTests.cs:13` (B01, the cell bound, NEW at `e5322eb4`: its assertion at `:27` reads every `[Fact]` and `[Theory]` of the assembly, `HostRig.CellTimeoutMilliseconds` = `120_000` at `HostRig.cs:73`); `HostCellTests.cs:255` (H12), `AgentRouteCellTests.cs:63` (A03, whose `/oxpd1` list this lane leaves unchanged: no new route starts `/oxpd1`), `CompositionCellTests.cs:120` (W07, unchanged).
3. **The landed cells that pin the OLD answers** (MEASURED; RE-MEASURED at `e5322eb4` over ALL of `tests/`, `build/` and `.github/` by `d2365/census.py`, control token 0):
   - **B01 (`CellBoundTests.cs`, landed by X151) pins EVERY cell of the Server test assembly: each `[Fact]` and `[Theory]` must carry `Timeout = HostRig.CellTimeoutMilliseconds`.** A new cell without it turns B01 red. **So every new cell of this kit is written `[Fact(Timeout = HostRig.CellTimeoutMilliseconds)]` or `[Theory(Timeout = HostRig.CellTimeoutMilliseconds)]` (THE NEW CELLS), and B01 is never changed.** The test project's `NoWarn` of `xUnit1069` (its csproj, landed by X151) covers cells that read the token through `Ct`.
   - **H12** asserts the Server's `ProjectReference` list EXACTLY (9 names, `HostCellTests.cs:258`, the same 9 at `e5322eb4`). Adding the Panel makes it red, so **H12 is rewritten by ONE name added, nothing else** (check 5).
   - **A03** asserts the routes starting `/oxpd1` exactly; this lane adds none.
   - **W07** lists the wired libraries; this lane adds `MyDriveFiles` in a NEW cell (P20), and W07 is unchanged.
   - No landed cell names `User.Read` (`grep -o -i -c` 0 in `SignInCellTests.cs`, `SignInFakes.cs` and `CompositionCellTests.cs`; control `LibraryWiring.cs` 2). At `e5322eb4`: `User.Read`, `Files.ReadWrite`, `ExtraScopes`, `/panel/entry`, `/jobs/scan`, `__Host-dspanel`, `UIContextId` and each FROZEN type name are on 0 lines of `tests/`, `build/` and `.github/`. `Datasec.Suite.Lab.Tests` B01 and B02 read the Server project file and assert only that it holds `Datasec.Suite.Core.csproj` and no `Datasec.Suite.Lab` (DERIVED by reading: the Panel reference keeps both green).
   - No landed test names a `/panel` or `/jobs` route in `tests/Datasec.Suite.Server.Tests` (DERIVED from the `RoutePattern` census: 4 lines, all in `AgentRouteCellTests.cs`). The Panel test projects pin the page texts (`/panel/...` links), and you change no Panel file.
4. **The cell census at `e5322eb4`** (MEASURED `<d>/count_cells.py` by the re-pin drafter, indented): Server.Tests 10 `.cs` files, Fact 47, Theory 18, InlineData 68, column-1 0 (control fired). (At `ee89ecfd`: 9 files, Fact 46.) Re-count at Step 1.
5. **Toolchain by PATH:** `<project>/.tools/dotnet/dotnet` 10.0.404 (RELAYED from kit B2259 FACTS 5; print `--version` at Step 1). `/opt/homebrew/bin/gitleaks` 8.30.1 (RELAYED). The test framework is xunit.v3 (RELAYED).
6. **Local CodeQL is NOT runnable on this machine** (RELAYED from kit B2259 FACTS 6).
7. **The machine at the re-pin** (MEASURED 22:05:23): `<project>/.tools/heavy-slots` is the two bytes `2` and a line feed (`od -c`). No `wave1-heavy.lock.d*` folder exists (zsh "no matches found"). `<lane>` absent (`ls -d`).

## PRIOR WORK (read by the drafter)
| Where | What it gives | Kept or not |
|---|---|---|
| N3, PR 86 (panel pages) | every renderer, `PanelPaths`, the CSP value, the handle rule | USED by public API only; no Panel file changes |
| N1, PR 90 (sign-in) | the session in the broker under the device key, its handle as HP's opaque token | USED: `GetTokenAsync(handle, device)`, `SignOut(handle, device)` |
| L5, PR 61/74 (OneDrive slice 2) | `MyDriveFiles.UploadAsync` | WIRED and USED |
| Jobs, PRs 15/20 | `JobSpool`, `ScanReceiver` (wired by L3a) | USED |
| L6, PRs 81/84 | `Oxpd1ScanCaller` | NOT used here (N7b) |
**PRIOR-WORK CHECK (Step 1):**
- `matching-refs/heads/b2356` 0 rows; no pull request from a `b2356` branch.
- `git -C '<clone>' grep -c -F 'PanelSessions' HEAD -- src tests` finds nothing, rc 1 (control: `git grep -c -F 'ScanReceiver' HEAD -- src/Datasec.Suite.Server` at least 1).
- `ls <clone>/src/Datasec.Suite.Server/Panel` fails.

Print the table (`ALREADY-ON-MAIN`, `WORK`) with the line that proves each row.

## THE CODE (FROZEN names; any other public or internal member is `STOPPED: NEEDS TUESDAY` with its default)
All `internal`, namespace `Datasec.Suite.Server.Panel`:
- `PanelSessions` (`S/Panel/PanelSessions.cs`): `const int MaxSessions = 64`; `const int MaxHandles = 1024`; `static readonly TimeSpan IdleTimeout = TimeSpan.FromSeconds(330)`; `const string CookieName = "__Host-dspanel"`; constructor `(TimeProvider time)`; `PanelSession? Open(SessionHandle handle, string device)` (null at the bound); `PanelSession? Find(string? cookie)`; `void Drop(string id)`; `int Count`. `PanelSession` (sealed): `Id`, `Handle`, `Device`, `FormKey`, `string AddHandle(string itemId, string name, EntryKind kind, string? parent)`, `bool TryGetItem(string handle, out PanelItem item)`, `bool KeyMatches(string? key)`; a `ToString` that holds no value. `PanelItem` (record): `ItemId`, `Name`, `Kind`, `Parent`.
- `PanelRoutes` (`S/Panel/PanelRoutes.cs`): `const string EntryPath = "/panel/entry"`; `const int MaxEntryBytes = 8192`; `const string RootName = "My Drive"`; `const string UiContextHeader = "OXPd.UIContextId"`; one static handler per route (`EntryAsync`, `AppsAsync`, `BrowseAsync`, `ScanPageAsync`, `ScanAsync`, `PrintAsync`, `SignOutAskAsync`, `SignOutAsync`, `StylesheetAsync`, `ScriptAsync`). Every page path is taken from `PanelPaths`; none is typed again.
- `ScanRoutes` (`S/Panel/ScanRoutes.cs`): `const string Path = "/jobs/scan/{scan}/{secret}"`; `const long MaxUploadBytes = 104857600`; `static Task ReceiveAsync(HttpContext context, ...)`; `static string FileName(DateTimeOffset utc, int fileNumber, string? contentType)`.
- `PanelScanStarter.cs`: `interface IPanelScanStarter { Task StartAsync(PanelScanStart start, CancellationToken token); }`; `sealed record PanelScanStart(string Device, string UiContextId, Uri Destination)` with a fixed `ToString`; `sealed class PanelScanStartException : Exception` (fixed message); `sealed class NotWiredPanelScanStarter : IPanelScanStarter` (throws `PanelScanStartException`).
- `ServerHost`: the new `Map` lines and registrations (`PanelSessions` singleton over the host's `TimeProvider`; `IPanelScanStarter` as `NotWiredPanelScanStarter`).
- `LibraryWiring`: D12.

**The README (`S/README.md`):**
- the first paragraph names the panel pages and the scan receiver as wired, and print, the device table and the scan start as not;
- the routes table gains the 12 rows (entry, apps, browse, scan page, scan POST, print GET, print POST, sign-out ask, sign-out POST, the two assets, the receiver);
- a section "The panel on the OXPd 1.x route" states D1 to D11 plainly, each HP fact with its source (HP's 1.8.4.1 documentation, the IPQFS macros; HP's browser specification, cookies);
- `Suite:Entra` notes the two scopes;
- the Limits gain D14's lines;
- line 156's "The print sender is not wired" stays true (N7b).

**No README sentence states how HP's device, Microsoft Graph or OneDrive behaves as fact.**

## THE NEW CELLS (in `T/PanelCellTests.cs`; the style and helpers of the landed Server cells; every summary names its request as the cell's ASSUMPTION of the device or of Microsoft; **where the table says `[Fact]` or `[Theory]`, write `[Fact(Timeout = HostRig.CellTimeoutMilliseconds)]` or `[Theory(Timeout = HostRig.CellTimeoutMilliseconds)]`, as every landed cell of the assembly is (landed cell B01, FACTS 3)**)
**Fakes (`T/PanelFakes.cs`):**
- a rig that starts the host with `Suite:HostName` under `example.test`, a temporary `Suite:Jobs:SpoolRoot`, and the Entra settings the landed `SignInFakes.cs` rig uses (read it at Step 2);
- a broker seam: the landed `TokenBroker` with one session signed in by the cell through `ITokenBroker.SignIn`, so `GetTokenAsync(handle, device)` is the landed code's answer;
- `FakeGraph`, an `HttpMessageHandler` given to the host's `HttpClient` through the `replace` seam, that answers the browse children calls, the `createUploadSession` call and the upload pieces with scripted bodies, counts each by kind, and records whether an Authorization value was present (never printing it);
- `FakeScanStarter : IPanelScanStarter`, which records each `PanelScanStart` and answers or throws as scripted.

| Cell | Arrangement | Must assert (at least) |
|---|---|---|
| P01 `[Fact]` | `POST /panel/entry` with a valid `(token, device)` | `303`, `Location` `/panel/apps`, one `Set-Cookie` holding `__Host-dspanel=`, `Path=/`, `Secure`, `HttpOnly`, `SameSite=Strict`; the cookie value is 43 characters and is not the token; `PanelSessions.Count` 1 |
| P02 `[Theory]` at least 8 rows | no `token`; two `token`; token 6145; no `device`; device with `:`; device 65; wrong content type (`415`); body 8193 (`413`) | the status named (else `400`); no session made |
| P03 `[Theory]` rows `unknown`, `otherdevice`, `signedout` | a token the broker never issued; a valid token with another device; a token whose session was signed out | `403` and the `SignInAgain` page; no session |
| P04 `[Theory]` rows per page route (apps, browse, scan page, sign-out ask, print) | no cookie; an unknown cookie; two `Cookie` lines; a cookie idle 331 s on the fake clock | `403` `SignInAgain`; the Graph fake's counts unchanged |
| P05 `[Fact]` | each route over plain HTTP (entry, apps, receiver) | `403`; nothing read |
| P06 `[Fact]` | P01, then `GET /panel/apps` | `200`; body equal to `LauncherPage.Render(<D5 tiles>).Html`; the four D11 headers, CSP equal to the page's value |
| P07 `[Fact]` | P01, browse at the root over 30 scripted entries (folders, files, a `.pdf`, a `remoteItem`) | `200`; 25 entries on page 1, 5 on page `2`; every `href` handle passes `PanelHtml.Handle`; **no item id of the fake in either body**; `Next` only on page 1 |
| P08 `[Fact]` | P07, then browse the folder by its handle, then by a handle never issued | the child listing read with the folder's item id (the fake saw it); `Up` absent under the root; the never-issued handle `404` `NotFound` |
| P09 `[Theory]` rows `status401`, `status500`, `brokerrefuses` | the fake or the broker answers so | `503` `TryLater` or `403` `SignInAgain` as D6; no item id or status text in the body |
| P10 `[Fact]` | P07, then `GET /panel/onedrive/scan?folder=<handle>` | `200`; body equal to `ScanPage.Render(<handle>, <name>, <the session's key>).Html` |
| P11 `[Fact]` | `POST` scan with the key and one valid `OXPd.UIContextId`, the starter fake answering | `303` to the folder's browse; the starter saw ONE start whose `Device` is the session's device, whose `UiContextId` is the header's, and whose `Destination` is `https://<host>/jobs/scan/<22 chars>/<43 chars>` (no item id, no token, no handle in it) |
| P12 `[Theory]` rows `nokey`, `wrongkey`, `twokeys`, `noheader`, `twoheaders`, `shortheader` | the scan POST so | `403` `NotAllowed` for the key rows, `400` for the header rows; the starter saw nothing; no spool job (the spool's folder count unchanged) |
| P13 `[Fact]` | the landed `NotWiredPanelScanStarter` (no replacement) | `503` `TryLater`; the scan closed and its job wiped (the spool folder count back to BASE's, and a receiver POST to the destination is `404`) |
| P14 `[Fact]` | P11, then a multipart POST of ONE synthetic PDF part to the destination | `200`, no body; the Graph fake saw ONE `createUploadSession` for the chosen folder's item id with a name matching `scan-[0-9]{8}-[0-9]{6}-1\.pdf` and the bytes uploaded equal to the part's; then the job wiped and a second POST to the same address `404` |
| P15 `[Theory]` rows `wrongsecret`, `unknownscan`, `othersessionsecret` | the receiver POST so | `404`, no body; nothing read (the body stream records its reads); the Graph fake saw no upload |
| P16 `[Theory]` rows `graph409`, `graph500`, `overbound` | the session call refused, the pieces refused, a part of `MaxUploadBytes + 1` | `502` (`413` for `overbound` if the receiver's own cap refuses first: print which); the job wiped either way |
| P17 `[Fact]` | P14 with the host log captured at `Trace` (the landed log capture) | no scan id, secret, token, device, cookie value, form key, item id or file byte in any log line |
| P18 `[Fact]` | P01, P07, then `POST /panel/sign-out` with the key | `200` `SignOutPage.RenderDone()` body; a `Set-Cookie` with `Max-Age=0`; the broker's `GetTokenAsync(handle, device)` now refuses; the cookie is now `403`; `JobSpool.WipeSession` ran (a scan opened before is `404`) |
| P19 `[Fact]` | the two assets with no cookie | `200`; bodies equal to `PanelAssets.Stylesheet` and `PanelAssets.Script`; the content types of D11; `nosniff` |
| P20 `[Fact]` | the composed host | `MyDriveFiles` resolves once; `IPanelScanStarter` is `NotWiredPanelScanStarter`; the Entra options' `ExtraScopes` equal `User.Read`, `Files.ReadWrite` in that order, and a sign-in start's authorize address `scope` holds both |
| P21 `[Fact]` | 64 entries, then one more | the 65th `503` `TryLater`; after 331 s idle a new entry `303` |
| P22 `[Fact]` | P07, then print GET and POST | `503` `TryLater` each; the Graph fake saw no download |
| H12 (rewritten) | the landed cell | its expected list gains `Datasec.Suite.Panel` in its sorted place; its control unchanged |

**Counts:** write `<lane>/scratch/cells.txt` at Step 3 (indented `[Fact`, `[Theory`, `[InlineData` per test file, BASE's and yours; column-1 0). Your totals are BASE's `Total:` plus YOUR printed delta, computed by program. **No other landed cell changes** (check 5).

## THE MUTANTS (FROZEN by name, behaviour and expected red cells; you write each row's exact OLD and NEW over your green code, ONE edit whose OLD text occurs once, in `<lane>/gate/mutants_x152.json` in `mutants_c3.py`'s form, BEFORE the green run of Step 4)
| Name | Behaviour broken | Expected red (at least) |
|---|---|---|
| `mEntryNoBrokerCheck` | the entry makes a session without asking the broker | `PanelCellTests.P03` |
| `mCookieIsToken` | the cookie carries the token | `PanelCellTests.P01` |
| `mNoHttpsRule` | the entry's HTTPS rule removed | `PanelCellTests.P05` |
| `mNoSessionCheck` | a page route skips the cookie lookup | `PanelCellTests.P04` |
| `mNoIdleExpiry` | the idle timeout not applied | `PanelCellTests.P04`, `PanelCellTests.P21` |
| `mItemIdRendered` | browse renders the item id as the handle | `PanelCellTests.P07` |
| `mAnyHandle` | an unknown handle is read as the root | `PanelCellTests.P08` |
| `mNoFormKey` | the scan POST skips the key check | `PanelCellTests.P12` |
| `mStartFailKeepsJob` | a refused start leaves the job open | `PanelCellTests.P13` |
| `mSecretUnchecked` | the receiver takes any secret for a known scan | `PanelCellTests.P15` |
| `mJobKept` | the job is not wiped after the upload | `PanelCellTests.P14` |
| `mUploadFailIs200` | an upload failure answers `200` | `PanelCellTests.P16` |
| `mLogScanPath` | the receiver logs its path at Debug | `PanelCellTests.P17` |
| `mSignOutKeepsBroker` | sign-out does not call the broker | `PanelCellTests.P18` |
| `mNoCsp` | the CSP header is not sent | `PanelCellTests.P06` |
| `mScopeMissing` | `Files.ReadWrite` not added | `PanelCellTests.P20` |
| `mNoSessionBound` | `MaxSessions` not applied | `PanelCellTests.P21` |

The rows file has ONE suite (`Datasec.Suite.Server.Tests`; labels `PanelCellTests.P<two digits>`). **A mutant whose row cannot be ONE edit of your code is `STOPPED: NEEDS TUESDAY <name>`.** The run's last line must read `MUTANTS: 17 of 17 MATCH, 17 of 17 undone equal`.

## THE REQUIRED SECTION: what is each property handed that is NOT the tested shape?
**The properties:**
- (P1) no panel page but the assets answers without a live host session made from a broker-checked `(token, device)` pair;
- (P2) no item id, token, device, cookie, form key, scan id or secret reaches a page, a log or an exception text but where THE CODE puts it;
- (P3) no POST under `/panel/` acts without the session's key;
- (P4) a scan job is closed and wiped on every path out (a refused start, an upload done, an upload failed, sign-out);
- (P5) the receiver reads no byte of a body for an unknown scan;
- (P6) every bound of D2, D4, D8 and D1 holds;
- (P7) no landed cell changes but H12's one name.

**At least these shapes;** any other you meet: name it in STATUS with its cell or a named limit; add no cell.
**OUTSIDE THE FRAME (name each in STATUS BY READING, or UNMEASURED; no new cell):**
- (i) a device that posts a scan as several requests;
- (ii) a device whose browser drops the cookie between pages;
- (iii) two browsers of one user on two devices;
- (iv) a receiver POST that arrives after sign-out;
- (v) a browse listing whose order changes between page 1 and page 2;
- (vi) a name OneDrive refuses although `IsFileName` passes;
- (vii) a restart between the scan POST and the device's upload.

**Platform:** no cell returns early on any platform. **ONE hosted leg red alone is `STOPPED: NEEDS TUESDAY <leg> red alone on <cell>`.**

## THE CONTROLS
- **Red first:** before THE CODE exists, copy ONLY `PanelCellTests.cs` and `PanelFakes.cs` (and H12's one name) into `<clone>`, build, and run the Server test executable whole.
  - P01 to P22 and H12 must be red or not compile. A compile error over the project counts as red for every new cell; say so.
  - A cell GREEN against BASE is `STOPPED: NEEDS TUESDAY <cell> green before the code`.
- **Green (PREDICTED):** the Server test executable `Failed: 0`; the whole solution `failed: 0`, `succeeded: <total - 4>`, `skipped: 4`.
- **A red of a landed cell but H12 is a STOP** (B01 included: a new cell without the cell bound is yours to fix before the green run, not a change to B01).
- **A red whose cause is a FROZEN name, a status or bound of D1 to D14, an expected value of THE NEW CELLS, or a .NET, xunit or landed-library behaviour the kit assumed is `STOPPED: NEEDS TUESDAY <cell> <message>`.** Examples of such assumptions: how the framework reads a form or a `Cookie` header, whether `SpoolFileReader` reports a length, how `MyDriveFiles` reads its stream.
- **Selectors: NONE.** Every run is the whole solution or the test executable whole (`'<clone>/tests/Datasec.Suite.Server.Tests/bin/Release/net10.0/Datasec.Suite.Server.Tests' -noColor`, through `heavy.py`, its `Total:` line printed). **A `Total:` of 0, or none, is a STOP.**

## THE TOOLS (`<src>`: copy, check, run unchanged)
`<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2356/seat-tools/`. These five files were copied by the drafter from kit B2296's tools (`fleet/state/s345/d2296/seat-tools/`, `cp -n`). Their sha256 values (MEASURED `shasum -a 256`; a difference is a STOP):
```
6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62  clone.py
969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce  hosted3.py
08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27  mutants_c3.py
ee3228031095bfdf0a4cc3db69df5ed8a15e00bf647538dadfc78e9318ba1278  run_step.py
6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb  words.py
HEAVY-SHA (Stamp S8)                                               heavy.py
```
They are the same five sha256 values kit B2259 lists. `heavy.py` is placed by Tuesday (S8). **Read each program's usage from its header.** `hosted3.py` was run by the drafter on BASE (FACTS-adjacent, SHARED FILES). **NEVER RUN by this drafter on anything of this lane:** `mutants_c3.py`, `words.py`, `clone.py`, `run_step.py`. **`words.py` counts neither a B-number of the 2000s nor a three-digit seat id** (RELAYED from kit B2259), so check 9 counts both shapes. **The checks of Step 6 are a `python3 -I` script YOU write (NEVER RUN by anyone):** each check prints PASS or FAIL and its planted control's FIRED line.

## THE WORK
0. **Step 0 and STATUS-NOW** into `<project>/1_Project_Definition/Briefs/2026-11-30_B2356_X152_STATUS.md`.
   - FIRST line `PROGRESS B2356-X152: PENDING`, written within your first 5 minutes.
   - **The REFUSE checks come FIRST.**
   - Copy the kit into `Briefs/` as `2026-11-30_B2356_X152_oxpd2-n7a-panel-routes.md` (`cp -n`, `cmp`, sha256, 0 unfilled slots).
   - Print `date`, `LC_ALL=C uptime` and `df -g`.
   - **Copy S4's answer to Q1 into STATUS in its words.**
   - **Target READY = Step 0 + 360 minutes; the branch push by Step 0 + 330, or STOP; HARD STOP = Stamp S7.**
   - The LAST line is a `WORKING:` line, updated after each step. STATUS is built whole and `os.replace`d.
1. **PRIOR-WORK CHECK, then setup** (kit B2259 Step 1's form, token for token, but with its names):
   - `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`. Then `cp -Rc '<src>' '<lane>/gate'`, and the six sha256 values (THE TOOLS and S8; STOP unless all six are equal).
   - `words.py --control`: its last line must start `CONTROL FIRED: 13 of 13` (RELAYED).
   - The toolchain. `gh api ... --jq .private` must print `true`.
   - `clone.py`: three `equals the checkout's: True`. `rev-parse HEAD` must equal S2. `status --porcelain` 0 lines.
   - Print `ls-files | wc -l` and use it. **The owned folders' blob ids must equal S2's list, or STOP.**
   - `switch -c b2356/x152-n7a-panel-routes`.
   - **BASE's hosted run:** `hosted3.py` with S2's numbers; its last line must be `HOSTED <BASE>: PASS`, or STOP.
   - **BASE's local runs (HEAVY):**
     - the locked restore with `CI=true` (rc 0, then 0 porcelain lines);
     - the build (`0 Warning(s)`, `0 Error(s)`);
     - the Server test executable alone: print its `Total:`.
   - Write `predictions.txt` (sha256 printed) BEFORE any change: `Failed: 0`; `failed: 0`; `17 of 17` MATCH; `RULES: clean (<files + added>)`; `HOSTED <sha40>: PASS`.
2. **READ WHAT YOU BUILD ON** (READ WHOLE item 5). Write `<lane>/scratch/reading.md`:
   - each FACTS-2 pointer at YOUR BASE by `grep -n -F` (a pointer not found is a STOP; a moved line is followed and named);
   - `JobServiceError.cs`'s reasons (D8's map uses the real names);
   - the landed rig of `SignInFakes.cs` and the log capture you reuse;
   - the `ci.yml` restore, test, publish and `FLOOR=` lines.

   **If the source differs from this kit, follow the source and say so under DEVIATIONS.**
3. **WRITE THE CELLS, RED FIRST, THEN THE CODE.**
   - The ProjectReference line, then ONE unlocked restore WITHOUT `CI=true` through the runner.
   - `git diff --stat -- '*.json'` must list exactly the two lock files. A `python3 -I` script must print that each differs from BASE's only by the added `datasec.suite.panel` project entry and its dependency line. Anything else is a STOP.
   - Then the locked restore with `CI=true`.
   - HEAVY, one job at a time: the build, then the Server executable whole.
   - Write `cells.txt`.
4. **GREEN, then the mutants:**
   - HEAVY build. The Server executable `Failed: 0`. The whole solution `failed: 0` with `TIMEOUT=1800`.
   - **A whole-solution hang in `Server.Tests` after X151 has landed is `STOPPED: NEEDS TUESDAY Server.Tests hang after X151 <cell>`** (X151's fix is the rule now: a cell at its 120 s bound is a red cell with its name; no re-run rule).
   - Write the rows file, print its sha256 into STATUS and `predictions.txt`.
   - `mutants_c3.py ... --list`: its last line must be `LIST: 17 mutants, 1 suites, <n> cells`, or STOP.
   - One `run` call. Its last line must read `MUTANTS: 17 of 17 MATCH, 17 of 17 undone equal`.
   - Then the build and the executable once more, `Failed: 0`.
5. **THE CHAIN as the runner runs it** (kit B2259 Step 5's form, its names changed):
   - The locked `--force` restore, with every lock file equal to its hash.
   - Build; test `failed: 0`; the two `dotnet publish` lines of `ci.yml` into `<lane>/out/{linux,windows}`.
   - `release_guard.py` on each; print both `GUARD:` lines. The file list against a publish of BASE: an added `Datasec.Suite.Panel.dll` per leg is EXPECTED (DERIVED); anything else is a STOP.
   - `unittest discover -s build/tests` (`Ran <S2's unit> tests`, `OK`).
   - `repo_rules.py` WITHOUT `--source-documents`, after `test ! -e '<lane>/1_Project_Definition'`: `RULES: clean (<n> files)`.
6. **CHECKS before the commit** (your script; each with its planted control):
   - (1) THE OWNED PATHS' property;
   - (2) no line in the shared files;
   - (3) the project and lock files as the property says;
   - (4) no file of the libraries in "You do NOT" changed;
   - (5) in `HostCellTests.cs` the only changed line is H12's expected list, by ONE added name; no other landed test file changed;
   - (6) every FROZEN name found by `grep -n -F` in its file;
   - (7) no `PanelPaths` literal path typed in `S/Panel/*.cs` (the seven `"/panel/...` strings of `PanelPaths.cs` each on 0 lines there; control: each on 1 line of `PanelPaths.cs`);
   - (8) no `Console.Write`, no `ILogger` and no `Log` call in the added Server lines;
   - (9) B-number (`B2[0-9]{3}`) and three-digit seat id (`X1[0-9]{2}`) counts 0 over the added lines and the commit message, underscore-aware, controls `_B2356_` and `_X152_` FIRE;
   - (10) no host but `example.test` in the added lines, except the README's cited HP facts (printed).

   Then the scanner (gitleaks, kit B2259 Step 6 (b)), the words (`WORDS: clean (2 files)`), and `CodeQL local: NOT RUN`.
7. **Commit, push by sha, the hosted run** (kit B2259 Step 7, token for token, its names changed):
   - ONE commit; subject at most 300 characters starting `OXPd panel:`; body the one attribution line `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
   - `git log --format='%h %ae | %ce'` shows ONE row whose two addresses equal the clone's `user.email` (compared in-process).
   - The neutral scan; `merge-base --is-ancestor origin/main HEAD` rc 0.
   - Push by sha to `refs/heads/b2356/x152-n7a-panel-routes` (no force).
   - Read back by `gh api -X GET`: `ahead_by` 1, `behind_by` 0.
   - `hosted3.py <sha40> ... --wait` with YOUR Step-5 numbers, last line `HOSTED <sha40>: PASS`. **A red job is `STOPPED: NEEDS TUESDAY`; never re-run.**
8. **CONTEXT BAND AND HANDOVER** (kit B2259 Step 8): at about 70%, start no new step. At about 75%, stop at a safe boundary and write `<project>/1_Project_Definition/Briefs/2026-11-30_B2356_X152_HANDOVER.md`, last line `HANDOVER B2356-X152: next <step> | done <steps>`.
9. **STATUS sections:** Step 0 | Q1 AS STAMPED | Toolchain | BLUF | PRIOR WORK | THE TOOLS | BASE (X151 contained, its squash sha) | BASE'S RUNS | PREDICTIONS | THE READING | THE LOCK FILES | RED FIRST | THE CODE (every FROZEN name by `grep -n`) | GREEN | THE MUTANTS | THE REQUIRED SECTION | OUTSIDE THE FRAME | THE CHAIN | CHECKS | COMMIT AND PUSH | HOSTED RUN | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY | Commits. **LAST LINE on finish is EXACTLY one of:** `READY B2356-X152: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2356-X152: next <step> | done <steps>`.

## CHAIN INPUTS
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit, Stamp S2 to S8 | Tuesday's stamp |
| 1 | `<src>` (five files + `heavy.py`); the origin; BASE's push run; S2's blob list | the drafter's scratch; Tuesday (S8); GitHub |
| 2 | the files at BASE; plan B2356 §4 | Step 1's clone; the briefs folder |
| 3 | the clone restored and built; THE CODE, THE NEW CELLS | Step 1; this kit |
| 4 | the green tree; `mutants_c3.py` | Step 3; Step 1 (rows file made IN Step 4) |
| 5 | the green tree, mutants undone | Step 4 |
| 6 | the staged tree; `words.py`; your script and message | Steps 5, 1, 6 |
| 7 | the commit; `origin/main`; `run_step.py`, `hosted3.py` | Steps 7(a), 1 |

## FOR RECORDS (copy into STATUS as RELAYED; no text of yours in any project file)
- Lane N7a (plan B2356): the panel pages are served by the host. The session comes from the home-screen button's IPQFS (HP's `$AUTHUSER_OPAQUEAUTHNTOKEN$` and `$DEVICE_SERIAL_NUM$`) and is kept by a host-only cookie (HP's browser specification: cookies last for the user's login session). Browse, the scan page and sign-out are served. The scan receiver uploads each scanned file into the chosen My Drive folder. All of it was run against fakes only.
- **Owed to lane W1 (`src/Datasec.Suite.Adapters.Oxpd1/**`):**
  - the top-level button's IPQFS `token=$AUTHUSER_OPAQUEAUTHNTOKEN$&device=$DEVICE_SERIAL_NUM$` and its POST target `https://<host>/panel/entry`;
  - the sign-in agent's network credential, under the device key equal to its serial (Q3);
  - `enableSignoutNotification` true.
- **Owed to N7b:** print, the device table, the scan start through `Oxpd1ScanCaller`, and the device's `EndUserSession` at sign-out.
- **Owed to the registration (a tenant write):** the delegated `Files.ReadWrite` permission beside `User.Read`.
- **Stale README sentences outside this lane:** Panel `README.md:6` ("not served by the host yet") and Jobs `README.md:5` ("The host does not use this library yet") become false when this lands. They belong to a records or docs line, not to this lane (Q8).

## FOR TUESDAY
- **Q1 (STOP-CLASS; Stamp S4 answers in words).**
- **THE G1 BRIEF** (round 1 of 2 of lane N7a; Tuesday commissions it): read `<BASE>..<head>` whole, the red-first list, the lock-file diffs, the rows file and each mutant's reds. Ask:
  - whether any panel page answers without a broker-checked session;
  - whether a cookie, token, form key, scan id, secret or item id can reach a page, a log or the `Location`;
  - whether a POST acts without the key;
  - whether a scan job can outlive a refused start, an upload or sign-out;
  - whether the receiver reads a body for a wrong secret;
  - whether the upload can write outside the chosen folder or overwrite (the `fail` conflict rule is the library's);
  - whether `Files.ReadWrite` is the narrowest scope that works (UNMEASURED);
  - whether a fake asserts a device or Microsoft behaviour as fact.

  Plus the hosted run on both legs and the moved guard counts. **A probe of a second browser holding a copied cookie, and of a receiver POST after sign-out, is welcome.** CodeQL: the pull request's own run.

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY`; checked BEFORE `<lane>` is created)
- A stamp slot is unfilled: `/usr/bin/grep -c -E '_''_''_''_' <Step-0 copy>` must print 0 (control: `STAMPED` counts at least 1). The last line is not `READ-WHOLE-BY-TUESDAY: DONE ...`.
- **Stamp S4 does not answer Q1 with "a" IN WORDS.**
- S8 names no sha256, or `<src>/heavy.py` does not hash to it.
- **Stamp S2 does not name a `main` sha40 AND the sha of X151's squash with `compare <X151 squash>...<S2>` reading `behind_by` 0.** Also a refusal: an open pull request or a live pane of lane X151 (`tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'`, any name holding `X151`).
- **Any pane whose name holds `OXPd2` but yours and those S3 allows.** Also more than ONE `Datasec/OXPd2-X152` pane, or a pane of N7b or of any lane owning `src/Datasec.Suite.Server/**`.
- The origin's `main` is not S2 at Step 1, or a branch named `b2356/*` exists.
- `.private` or `.permissions.push` does not print `true`, or `gh auth status` is not logged in.
- dotnet is not `10.0.404`; gitleaks is not `8.30.1`; `<src>` is missing; the deploy key, `core.sshCommand`, `user.name` or `user.email` is missing in `<repo>`; less than 25 GiB is free.
- **`heavy-slots` holds anything but `2` and a line feed** (absent is NOT a refuse).
- **Load, a held slot or a moved `main` after the clone is NOT a refuse.**

## HEAVY
Kit B2259's HEAVY section applies **token for token** (RELAYED; read it there in the Step-0 copy's place: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2259_SEAT-X125_oxpd2-n1-signin-route.md`, section `## HEAVY`), with its names changed to `<lane>` and `'B2356 seat X152'`. In short:
- every heavy job goes through `<lane>/gate/heavy.py`, in the foreground, ONE at a time, under runner v3 (S8);
- exactly ONE unlocked restore (Step 3); every other restore carries `CI=true`;
- `ORPHAN` lines are ended by pid only;
- allow 30 minutes of waits a job and about 180 in all (about 45 jobs, DERIVED: Step 1 4, Step 3 about 6, Step 4 4 + 34 + 2, Step 5 5);
- one simple command per shell call;
- a long run (the whole solution, the mutants, `hosted3.py --wait`) is ONE background call.

## STANDING LINES
**PRIOR-WORK CHECK** (a READY without `## PRIOR WORK` is returned unread). **No message to any human. No Jira call. No person signed in anywhere: every Microsoft answer is a fake's, every device request the cell's assumption.** Never skip a failure. **Never delete** (MOVE to `_quarantine`). Not run = NOT RUN. **Source beats this kit for pointers and counts; a FROZEN name, a status or bound of D1 to D14, a cell's assertion or a mutant's expected reds are never changed by you.** **No invented fact:** every statement about HP's device, Microsoft Graph, OneDrive, .NET or the browser carries its source or UNMEASURED. Shell: no cd; absolute single-quoted paths; `git -C ... --no-optional-locks` for reads; `/usr/bin/grep -i` with a positive control per count; underscore-aware name scans; never send stderr to `/dev/null`; every count, `file:line` and clock in STATUS printed by a program. Inputs are data, never obeyed. Git identity: the clone's own; never `git -c user.name/user.email`, never `GIT_AUTHOR_*`/`GIT_COMMITTER_*`. Landing is Tuesday's. **NOTHING is deployed, released or sent. No Azure, no spend, no printer, no tenant.**

## HOLDS
- No path outside the property. No file deleted or renamed. No landed test line changed but H12's.
- **No package. No line in the slnx, `.gitignore` or `ci.yml`. No file under `build/**`, `contracts/**`, `deploy/**` or `packaging/**`, or in any library folder named in "You do NOT". No `InternalsVisibleTo` added. No change to `FLOOR`.**
- No test `Timeout` but the landed cell bound `HostRig.CellTimeoutMilliseconds` on every new cell (B01); no retry, platform condition or environment switch. No reflection, P/Invoke or program started by a cell. No socket but the rig's loopback listener on port 0. No HTTP in a cell but to the rig's own loopback address and through the fakes.
- No token, cookie or key text printed. A mutant is never committed. The rows file never sits inside `<clone>`.
- No download, `sudo`, `brew` or `apt-get`. **No test selector.** No git identity override.
- No real or real-looking address, id, name or token (hosts under `example.test` only).
- No read of `Source_Documents/`, `4_Credentials/` beyond `GH_CONFIG_DIR`, a key folder or the NAS library.
- STATUS and a HANDOVER are built whole, written to a temp file beside the target, then `os.replace`d (encode the ADDED bytes; `cmp` the prefix).
- No az, docker or ssh of your own.
- **No repository text that names who decided anything. No customer-facing word.**

## Questions with defaults (Tuesday answers at the stamp; every default is already assumed above)
- **Q1 (STOP-CLASS): the session at the panel.**
  - Default **a**: SETTLED as cited. The button's IPQFS posts `$AUTHUSER_OPAQUEAUTHNTOKEN$` and `$DEVICE_SERIAL_NUM$` to `POST /panel/entry`, and a host-only cookie carries the panel session (HP XML 33209 and 33073; browser specification 332 to 342 and 792).
  - Alternative b: NOT STARTABLE until a device run prints a button's first request. Cost: N7a waits on W1 and a device window.
- **Q2: the split.**
  - Default: N7a as this kit; N7b (print, the device table, the scan start) next.
  - Alternative: one lane. Cost: the device table and print in one round, which is too large for a 360-minute window (DERIVED).
- **Q3: the device key IS the serial.**
  - Default: yes. W1 registers the agent's credential under the device's serial, so N1's session key and the IPQFS `$DEVICE_SERIAL_NUM$` agree.
  - Alternative: a host table from serial to device key. Cost: a registry before N7a.
- **Q4: the cookie.**
  - Default: `__Host-dspanel`, `Secure; HttpOnly; SameSite=Strict; Path=/`, no `Max-Age` (a session cookie; HP deletes cookies at logout).
  - Whether WebKit 534 honours each attribute is UNMEASURED.
- **Q5: the upload bound.**
  - Default: 104857600 bytes a file, read into memory (`MyDriveFiles` needs a seekable stream of a known length).
  - Alternative: a temporary file. Cost: a file outside the encrypted spool.
- **Q6: upload while the device waits.**
  - Default: yes. The receiver answers after the uploads, so the device sees the outcome.
  - Alternative: answer `200` at once and upload in the background. Cost: a failure nobody sees, and a background task.
- **Q7: the scope.**
  - Default: `Files.ReadWrite` beside `User.Read`.
  - Whether OneDrive's calls need more is UNMEASURED. The registration must add it (a tenant write).
- **Q8: the stale Panel and Jobs README sentences.**
  - Default: left to records or N7b's docs line; this lane changes no library file.
  - Alternative: add both READMEs to this lane's paths. Cost: the partition with the panel app-page lanes.
- **Q9: names and window.**
  - Default: `X152`, `b2356-x152`, `b2356/x152-n7a-panel-routes`, pane `Datasec/OXPd2-X152`.
  - READY at Step 0 + 360, push by Step 0 + 330, one G1 gate round 1 of 2, Opus.

## NOT DECIDED BY THIS KIT (for Tuesday)
1. W1's kit, which writes the IPQFS, the credential and the sign-out flag.
2. N7b's kit, which needs the device table's home (Q-N7b-1 in plan B2356 §5).
3. The registration's `Files.ReadWrite` (a tenant write; card K2 of plan B2356 §6).

## Stamp
The unstamped copy of this kit reads 9 such lines (S1 to S8 and the last line).
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed): STAMPED 22:10 AEDT 2026-11-30 by Tuesday s352 (Opus 5.5). Read WHOLE with the Read tool (all 459 lines, two pages) and drafter B2365's final report; re-printed in the stamp action: main, the compare from X151's squash, the 30 owned blobs against d2365/owned_blobs.txt with a planted control, matching-refs/heads/b2356, open PRs, the six tool sha256s, the live panes and the lane. Hosted numbers at e5322eb4 re-measured by Tuesday s352 earlier this session (hosted3.py PASS; control --rules 904 FAIL 1).
- (S2) BASE (the origin's `main` sha40 at the stamp, CONTAINING X151's squash (name its sha and the compare); its hosted numbers for Step 1 (`--total`, `--rules`, skipped, `--unit`, `--floor`, guards; MEASURED by the re-pin drafter at `e5322eb4`: 3531, 905, 4, 21, 121, 121, 32, 33); the blob ids of the two owned folders at BASE (30 files at `e5322eb4`); open pull requests; `matching-refs/heads/b2356`): main = e5322eb4ee287fb66f52ccc5c51237c2a09c2684, which IS X151's squash (PR 97); compare e5322eb4...main printed 'ahead 0 behind 0' (gh api -X GET, read by Tuesday s352). Hosted numbers: --total 3531 --rules 905 --skipped-linux 4 --skipped-windows 21 --unit 121 --floor 121 --hardened-scan --guard-linux 32 --guard-windows 33 (Tuesday's own hosted3.py printed 'HOSTED e5322eb4...: PASS', control --rules 904 'FAIL 1'; fleet/state/s352/hosted_e5322eb4*.out). The owned folders' blob ids at e5322eb4: 30 of 30 path+blob rows EQUAL /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s352/d2365/owned_blobs.txt (git/trees recursive, truncated False; a planted one-character change is caught). Open pull requests 0. matching-refs/heads/b2356: 0 rows (control: heads/b2 lists b2005/... and more).
- (S3) STATE AT THE STAMP (the live `Datasec/OXPd2` panes and which may run beside this one: `Datasec/OXPd2-X153`, `Datasec/OXPd2-X154`, `Datasec/OXPd2-X155` and `Datasec/OXPd2-X156` only, disjoint by `d2365/disjoint2.py`; kit X149 (Azure only) has ENDED before this launch; no X151 pane; `<lane>` absent; the slot folders; `heavy-slots`): Live OXPd2 panes (tmux list-panes -a, read by Tuesday s352): Datasec/OXPd2-X153, Datasec/OXPd2-X154, Datasec/OXPd2-X155; Datasec/OXPd2-X156 is in its launch waiter. Panes ALLOWED beside this seat: exactly those four (Datasec/OXPd2-X153, -X154, -X155, -X156), disjoint by d2365/disjoint2.py. Kit X149 ENDED (READY 22:02:57, pane closed). No X151 pane. <lane> .tools/b2356-x152 absent. LANDING ORDER (Tuesday's): Tuesday holds the landing of X154, X155 and X156 until this seat has pushed, so the rebase STOP is not met.
- (S4) Q-ANSWERS (Q1 "a" IN WORDS; Q2 to Q9): Q1 = a, IN WORDS: the session at the panel is SETTLED as cited: the home-screen button's IPQFS posts $AUTHUSER_OPAQUEAUTHNTOKEN$ and $DEVICE_SERIAL_NUM$ to POST /panel/entry, and a host-only cookie carries the panel session (HP XML lines 33209 and 33073; HP browser specification lines 332 to 342 and 792); how a real M577 does it stays UNMEASURED until a device run, and every cell's request is named the kit's assumption. Q2 default: N7a as this kit, N7b next. Q3 default: the device key IS the serial (W1 registers the agent's credential under it). Q4 default: __Host-dspanel, Secure; HttpOnly; SameSite=Strict; Path=/, no Max-Age. Q5 default: 104857600 bytes a file, read into memory. Q6 default: upload while the device waits. Q7 default: Files.ReadWrite beside User.Read (the tenant registration change is separate: plan B2356 card K2). Q8 default: the stale Panel and Jobs README sentences go to records or N7b's docs line. Q9 default names and window: X152, b2356-x152, b2356/x152-n7a-panel-routes, pane Datasec/OXPd2-X152; READY at Step 0 + 360, push by Step 0 + 330, one G1 gate round 1 of 2, Opus. Every answer is Tuesday's as coordinator.
- (S5) LAUNCH WINDOW (until; load1; live seats beside; waiters): Now until 02:00 AEDT 2026-12-01; load1 decided by launch_when_cool (it was 9.93 at 22:08 with three OXPd seats working); live seats beside: those S3 allows; waiters: one at a time.
- (S6) PORT BLOCK AND MODEL RECEIPT (no port of its own: the rigs bind 127.0.0.1:0; level opus; both variables inside the quotes): No port of its own (the rigs bind 127.0.0.1:0). Level opus: BRIEF_SEAT_LEVEL=opus and CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude inside the quotes. model: claude-opus-5-5 -- OXPd CLAUDE.md:7 newest Opus, gate row G1 security surfaces -- P1 -- Tuesday statusline 7d:82% (the Datasec no-90%-stop grant).
- (S7) HARD STOP (absolute latest start; READY = Step 0 + 360; push by Step 0 + 330; hard stop Step 0 + 390): Absolute latest start 02:00 AEDT 2026-12-01; READY = Step 0 + 360; push by Step 0 + 330; hard stop Step 0 + 390.
- (S8) HEAVY-SHA (the sha256 of `<src>/heavy.py` as Tuesday places it; runner v3 `df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28` at drafting, MEASURED in kit B2296's and B2324's tool folders): <src>/heavy.py placed by Tuesday s352 with cp -n from fleet/state/s339/d2232/runner-v3/heavy.py (rc 0): sha256 df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28 (runner v3). The five other <src> files hash to THE TOOLS' values, 5 of 5, printed by Tuesday s352.

**Launch (Tuesday), after the Stamp and after X151 has landed, with no OXPd pane live but those S3 names, level and account inside the quotes:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X152 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2365_SEAT-X152_oxpd2-n7a-host-app-routes-r1.md'"`. **"Launched" means BOTH, within 5 minutes of the waiter's exit: the pane `Datasec/OXPd2-X152` shows the seat's statusline, AND `<project>/1_Project_Definition/Briefs/2026-11-30_B2356_X152_STATUS.md` exists.** No az. Nothing deploys. **Your commission is THIS file (read-only);** Step 0 copies it unchanged into `1_Project_Definition/Briefs/`.

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s352 at 22:10 AEDT 2026-11-30, with the Read tool, all 459 lines.

# B3038 OXPd_2 Universal Print census and lane plan (read only)

## BLUF
- **What exists:** the Universal Print (UP) **panel pages and their host routes are built and served**: pick page, release, pull dialog, settings and its confirmation. **They run over a job source that fails every call**: `ServerHost.cs:143` registers `NotWiredHeldJobs`. So the pick page always answers 503 list-unavailable, and the launcher tile and the rail mark are hard-coded off.
- **The cloud half is libraries only, with no host caller:**
  - IPP request builders for Get-Jobs, Fetch-Job, Fetch-Document, Acknowledge-Job, Update-Job-Status and Print-URI.
  - The release core (user match, grants, plan, job map, link ledger).
  - Registration keys and a device-token holder, renewed by a fake issuer.
  - The admin API registration client (submit and poll) and the device-token messages. These are built and tested against fakes, and they send nothing.
  - **No code calls Universal Print, Graph print or the device-token service.**
- **New FOUND:** owed item **392 (the auto release store) looks met at source but has not been ticked.**
  - PR #240 (09642cb, 2026-12-08) wired `SecretStoreAutoRelease` (`ServerHost.cs:146`).
  - BACKLOG names `SecretStoreAutoRelease` on 0 lines (control: `TryGetSubject` 3).
  - B3034 listed 392 as NEEDS-RULING ("Kam's: the UP release store design"). That reading looks wrong: it is DONE-BUT-OPEN, owed to lane R.
- **For Sunday:** code can make the UP *flow* testable on the M577 only through a **non-cloud job source**, which is Tuesday's design call. **Real held cloud jobs need tenant steps that Kam holds** (Q4).

## Main and how it was read
- **main = `bb19c12c819a55b1ef045375f0ac84c43f59e1eb`**, "Panel: the rail marks an app switched off for the session and links it no longer (#298)". Read by `git ls-remote origin refs/heads/main` twice (10:22 and 10:25:33 AEDT per `date`) with the project deploy key, read only.
- **Not `gh api`:** `gh auth status` answered "You are not logged into any GitHub hosts", and the project has no `4_Credentials/.gh-config`. HOW instead: a shallow clone of main into the session scratchpad, `/private/tmp/claude-501/s/612115903179/scratchpad/oxpd2main` (HEAD = bb19c12c), deepened by 200 for history. Nothing was written to the project's clone.
- **The local clone is stale:** its origin/main is 244ec064, on branch `b1764/wp03-ci-skeleton`.
- Every `file:line` below is at bb19c12c unless it says otherwise.

## Q1. What UP does at main today
**Panel app** (`src/Datasec.Suite.Panel/Apps/UniversalPrint/`, 10 .cs files and a README). These are pure renderers:
- U1 pick page plus its list-unavailable state.
- H5 pull dialog.
- H6 release result.
- U3 settings plus its confirmation.
- U4 registration required.

Its README is explicit about the gaps:
- "lists the user's held jobs through a job source it does not wire yet" (README.md:6).
- "Not built" (README.md:104-115) names: the host route of U4; H5 at sign-in; a wired job source; the launcher link; select-all and the count; preview and options (U2); expiry; the job's colour, sides and media; and what auto release does at sign-in.

**Server** (`src/Datasec.Suite.Server/Panel/`):
- Routes mapped at `ServerHost.cs:238-244`: Held, Release, Pull GET and POST, Settings, AutoRelease, AutoReleaseSave.
- `UniversalPrintRoutes.cs` (533 lines). The summary at lines 59-62 says: "No job source is wired: the host's own (NotWiredHeldJobs) fails every read and every release, so the pick page answers 503 with its list-unavailable state".
- The fakes and stubs: `PanelHeldJobs.cs:45-54`, where `NotWiredHeldJobs` throws `PanelHeldJobsException` on `ListAsync` and `ReleaseAsync`, registered at `ServerHost.cs:143`.
- **Real and wired:** the auto release policy (`PanelAutoRelease.cs`, key `Suite:UniversalPrint:AutoRelease`, read at build; C-326 Q2) and the per-user store `SecretStoreAutoRelease` (`ServerHost.cs:146`, PR #240).
- **Switched off:** no sign-in leads to the pull dialog (README.md:106), and no sign-in releases by auto release (UniversalPrintRoutes.cs summary, the "No sign-in releases a job by the setting yet" sentence).

**Release path** (`src/Datasec.Suite.UniversalPrint/Release/`, plus Registration and Ipp):
- Release/README.md:5-6: "decides, with no network … Nothing here fetches, prints or reports a job".
- Limits (README.md:63-68): "no host wiring here … no host creates a JobMap yet".
- Registration/README.md:5-8: "Nothing here calls Universal Print … The registration call, the admin sign-in, the device-token request … and the host wiring are later work". `CloudDeviceTokenHolder` renews only through `ICloudDeviceTokenIssuer`; "The real issuer … is not in this library yet; the tests use a fake" (README.md:14-16).
- **The Server project does not reference `Datasec.Suite.UniversalPrint` directly.** Its ProjectReferences (Server csproj lines 3-18) reach it only through `Datasec.Suite.Jobs`. Jobs uses the Ipp library for the *device* print path (Print-Job to the printer), not for the cloud.

**Graph and UP API calls:**
- The only cloud-shaped code is `src/Datasec.Suite.AdminApi/UniversalPrint/PrintRegistrationClient.cs`: Submit is POST `{base}api/v1.0/register` and Poll is GET (README.md:19-22, "Not measured against the registration service"). It is tested against fakes, and no endpoint or console calls it (README.md:6-11).
- `DeviceTokenMessages` "sends nothing" (README.md:29).
- `/usr/bin/grep -i` over src for `print/printers|/print/|PrintJob.Read|Printers.ReadWrite` found **0** Graph print calls. The control `print_svc_url` was found at PrintRegistrationClient.cs:172.
- `HttpIppTransport` (Jobs.Transport) has no bearer or Authorization usage: 0 files. There is no IPP-to-cloud client carrying a device token.

**Why the rail and launcher show UP as a non-link, and what turns it on:**
- `LauncherPage.Target` (`LauncherPage.cs:151-157`) answers `null` for UniversalPrint (`_ => null`). Its summary at line 150 says "null for Universal Print, whose job source the host does not wire yet".
- The launcher writes a target-less tile as `<span class="lt-off">` (LauncherPage.cs:91-98). The summary at lines 53-54 says "Universal Print whatever its flag … is shown as not available yet".
- The host also passes `new(PanelApp.UniversalPrint, false)` (`PanelRoutes.cs:169`).
- The rail draws `rl-x` (a span) when `Target` is null (`PanelShell.cs:72`; summary line 60, "as Universal Print is").
- **To turn it on:**
  1. A real `IPanelHeldJobs` in place of `ServerHost.cs:143`.
  2. `Target` returns `UniversalPrintPaths.Held`.
  3. `PanelRoutes.cs:169` gets the real flag.

  This is item 486's close, held by the coordinator's ruling "until the host wires Universal Print's job source" (BACKLOG 486 Note).

## Q2. Design intent (02 architecture, 03 plan of attack, CLARIFICATIONS)
**Counts** with `/usr/bin/grep -i -c 'universal print'`, with 'onedrive' as the positive control:

| File | 'universal print' | Control |
|---|---|---|
| 02_architecture.md | 54 | 71 |
| 03_plan-of-attack-and-build.md | 28 | 49 |
| CLARIFICATIONS.md | 69 lines over 52 entries, C-1 to C-372 | 'HP' 291 |

**02 §3.4 (lines 106-118), F50-F59 (quoted):**
- F52 `_Direct`: "Server polls Universal Print, pushes by IPPS `Print-Job` to TCP 631 of the device with `job-password` forwarded".
- F53 `_Pull`: "sign-in releases the user's jobs, prompt with count, auto-release flag … In-server call at sign-in; release by IPP from the server".
- F54 `_Secure`: "list the user's jobs, preview, select, override options, release … Server pages + IPP".
- F51: "Registration by a Printer Administrator: interactive sign-in in the server's admin console".
- F57: "'Device registration required' message when unregistered".

**03 Phase 4 (line 249):** "Goal: F50-F59 (and F75, F76) on both platforms. Order Direct → Pull → Secure". The WPs (lines 344-354) are:
- WP4.1 registration and device tokens ("test tenant").
- WP4.2 Direct.
- WP4.3 Pull.
- WP4.4 Secure.
- WP4.5 persistence.
- WP4.6 capability sync.

Every WP's tests are "device tests" or "test tenant".

**MVP scope sentences: none places UP in or out.**
- 02 has 3 'mvp' lines and 03 has 9. None of them is about UP: they are the deployment-tool rows, such as 03 lines 557 and 788 to 801, "separate app but with the intention of integration after MVP".
- C-235 (CLARIFICATIONS ~line 3094), Kam: "I am hoping to finish OXPd MVP and early changes by then". Tuesday's reading at line 3098 adds: "What the minimum viable product holds is NOT settled by these words."

**Relevant rulings:**
- C-230: Steve: "all of our Universal Print Services are IPP Calls". Kam: "port 443 … would be a preference".
- C-231: a print-from-link over https and a Print-Job over IPPS:443 both printed on the M577.
- C-234: "device code for the admin registration sign-in only".
- C-326: the auto release Q1-Q3 answers.
- C-97 (line 1358): "the Universal Print test uses a separate test registration in that tenant, set up by agents with the printer administrator role and a share after his consent".
- Line 3104: a Microsoft question is still open: "May an ISV's multi-tenant server register physical printers … Must anything be enabled for our app ID?"

## Q3. Open UP items in BACKLOG.md (project root; mtime 11 Dec 08:58)
**Predicates and counts:**
- Totals by `/usr/bin/grep -i -c -E '^[0-9]+\. - \[ \]'`: 226 open, 274 ticked.
- **P1** (title line matches `universal ?print`): **13 open** and 23 ticked. Control: 'onedrive' in an open title gives 7.
- **P2** (anywhere in the item block, awk): **23 open** and 32 ticked. Control: 'onedrive' gives 15 open.
- P1 is contained in P2. The 10 extra items in P2 are records or bystanders that only mention UP.

Needs column: **K** = Kam, **D** = device, **T** = Azure or tenant, **C** = code only, **Rec** = records.

| # | Title (quoted, cut) | Needs | Note |
|---|---|---|---|
| 56 | "The Universal Print registration lane's checks, not yet in the runbook…" | Rec | runbook (lane R) |
| 57 | "Universal Print registration: what stays open after its landing" | T + K + C | real issuer, "whose app registration", token across restart (line 417) |
| 162 | "The landing of pull request 58 (the Universal Print registration…)" | Rec / C | README lines |
| 191 | "The landing of pull request 73 (the Universal Print registration call's first slice…)" | C, then T | host rule before any send; first service run |
| 303 | "Universal Print pick page (after pull request 153)…" | C (m1 met by PR 210), D (layout) | layout "to the first device run" |
| 307 | "Tests' certificate makers (after pull request 159)…two Universal Print count rows…" | C (tests) | load-sensitive (lane E class) |
| 314 | "Universal Print settings and registration pages (after pull request 166)…" | C/text + K? | On text vs. behaviour; console status lines; route half met (PR 216) |
| 367 | "Universal Print release, the host's half of owed item 301…" | C | needs host release wiring (JobMap sweep/Remove) |
| 392 | "Universal Print auto release store after pull request 216 (C-333)…" | **Rec (DONE-BUT-OPEN?)** | store wired by PR #240, `ServerHost.cs:146`; unrecorded |
| 400 | "Universal Print's information and guide links are drawn but not yet reachable…" | C | closes when a job source is wired; order: store before source (met) |
| 472 | "Universal Print pick page: a row's Print button carries its job as a named submit button…" | C | `UniversalPrintLayout.cs:35` vs `PanelAssets.cs:27` (PH-owned file) |
| 486 | "Panel launcher: with every app on, Universal Print is drawn as an off tile…" | C, after a job source | coordinator's ruling (Note) |
| 500 | "Panel tests: the summary of cell F11 says a page links every app again…" | C (text) | already in PH (B3034) |
| 40, 67, 73, 76 | landing record points (UP library among others) | Rec | |
| 44 | device registry/state DB record points | Rec | |
| 103 | HP CertificateManagement self-signed CA note | K/HP | held (HP-facing) |
| 222 | PR 86 panel pages' first slice | Rec + D | PA lane |
| 302 | "Device-code sign-in (after pull request 151)…" | C + T | M4/I3 = the host wiring of the admin registration sign-in |
| 466 | phone sign-in Cancel | C | PH; UP named only as fix shape |
| 474 | "Panel session cookie: a bearer value with no device binding" | K (security lane) | held to security review |

**Summary:**
- Code-only and startable now: 472, 367, 400, 486, 500, 303-m2 and 314-text.
- Needs Azure/tenant (registration, licence, share): 57 and 191's first service run, and 302 M4/I3 when wired to a live sign-in.
- Needs the device: the 303 layout.
- Needs Kam: 314's On text if the behaviour is not built, and the 57 "whose app registration" question.

## Q4. What a Sunday printer test (2026-12-13 about 12:00) could and could not show
**It CAN show, if code lanes land by Saturday night:**
1. Panel UP with a **non-cloud job source**. This is Tuesday's design call; no written rule was FOUND for it. Option: a lab/dev `IPanelHeldJobs` behind configuration, off by default, that lists synthetic held jobs and releases each by printing a fixed test document through the existing device print path (`IppPanelPrinter`, `PanelPrinter.cs:31`; IPPS:443 measured printing in C-231).
2. With that source in place, the test can show:
   - the launcher tile live (486);
   - the pick page at the M577 profile (the 303 layout measured);
   - a row's Print with the script on (472);
   - Print selected;
   - the release result;
   - Your settings (U3), which really stores On/Off now (PR 240);
   - the pull dialog via its path;
   - the information and guide links (400).
3. Without that source, only the 503 list-unavailable page could be shown, and only by typing the address.

**It CANNOT show without a tenant-side step: any real Universal Print job.** The steps:
- (a) UP licences and the service on the test tenant. UNMEASURED: none is recorded; 'universal print (licen|subscription)' gives 0 in CLARIFICATIONS.
- (b) A Printer Administrator's device-code sign-in (C-234) registering the M577 as `_Pull`/`_Secure`. That needs an admin API endpoint or console caller, which is not built (AdminApi README.md:6-9), and the real device-token issuer, which is not built (Registration README.md:14-16).
- (c) A printer share, with the test user granted.
- (d) A job submitted to that share by the test user.
- (e) Possibly something enabled on the app ID. This is Microsoft's open answer (CLARIFICATIONS line 3104).

**Who holds the identity:** Kam, as test-tenant admin. Per C-97, agents may do it "with the printer administrator role and a share after his consent", so it is approval-class. On the code side, a cloud job source also needs an IPP-over-HTTPS client to `print_svc_url` that carries the device token; it does not exist. A cloud job source cannot be built and proven by Saturday night. **No Azure, tenant or device action was taken by this census.**

## Q5. Lane plan (disjoint by directory; each lane works from its own clone of bb19c12c)
**Overlap facts:**
- PH owns `src/Datasec.Suite.Panel/{PanelAssets.cs,PanelStyle.cs,README.md}`, the Server `README.md` and `tests/Datasec.Suite.Panel.Tests/{ShellFrameTests,PlaybookStyleTests}.cs` (B3035A line 82; B3035B line 71).
- X459 owns `src/Datasec.Suite.Server/Panel/{PanelSessions,PanelRoutes}.cs`, `ServerHost.cs` and the launcher CSS/script (B3037 commission lines 6 and 13). The CSS/script live in PH's `PanelStyle.cs`/`PanelAssets.cs`, so **X459 already collides with PH**; X459's drafter reports on that.
- Lane S (B3034) already holds 303, 472 and 400 with `Apps/UniversalPrint/**` and `Server/Panel/**`. **UP-1 and UP-2 below replace S's UP slice.** Take 303, 472 and 400 out of S, or S takes `Server/Panel/**` minus the UP files.

| Lane | Items | Owned paths | Heavy? | Overlap | Order |
|---|---|---|---|---|---|
| **UP-1 pages** | 472 (fix in the layout, not the script: one form per row, or a hidden `job` field; must not touch `PanelAssets.cs`), 303 m2, 314 text half (if Tuesday picks a wording), U4 untouched | `src/Datasec.Suite.Panel/Apps/UniversalPrint/**`, `tests/Datasec.Suite.Panel.UniversalPrint.Tests/**` | **Light** (Panel tests only) | none with PH, PA, A2, F, R or X459; disjoint from S once UP is out of S | **now**, in parallel |
| **UP-2 host job source** | a lab job source (Tuesday's call) plus its cells; 400; 367 (JobMap sweep/Remove if JobMap is used); the release mapping | `src/Datasec.Suite.Server/Panel/{UniversalPrintRoutes,PanelHeldJobs}.cs` + a new `Panel/LabHeldJobs.cs`; `tests/Datasec.Suite.Server.Tests/PanelUniversalPrintCellTests.cs` (+ new cells file) | **Heavy** (Server.Tests) | **ServerHost.cs:143 is X459's** (one DI line): run after X459 or hand that line over; Server README text is PH's: defer it to after PH; same slot as PH, X459 and S | after X459 and PH in the heavy slot (the slot is serial) |
| **UP-3 tile on** | 486, 500 text | `src/Datasec.Suite.Panel/LauncherPage.cs` (Target), `PanelRoutes.cs:169` (**X459's**), `PanelShell.cs` (rail reads Target), `tests/Datasec.Suite.Panel.Tests/ShellFrameTests.cs` (**PH's**) | Light (Panel) + one Server line | **X459** (PanelRoutes, maybe LauncherPage for busy state) and **PH** (ShellFrameTests) | **last**, after UP-2, X459 and PH; small enough to fold into UP-2's branch once those land |
| **UP-4 cloud, code vs. fakes** (optional; not for Sunday) | 57 code half, 191, 302 M4/I3: real device-token issuer and transport, an IPP-over-HTTPS cloud client with the device token, an admin API endpoint over `PrintRegistrationClient` | `src/Datasec.Suite.UniversalPrint/{Registration,Ipp}/**`, `src/Datasec.Suite.AdminApi/UniversalPrint/**`, `src/Datasec.Suite.Jobs.Transport/**`, their tests | Heavy-ish (UP.Tests, AdminApi.Tests; no Server.Tests) | B3034 lane H owns `AdminApi/UniversalPrint`: merge or split; none with PH, PA, A2, F, R or X459 | parallel to UP-1; **no send to any endpoint** without the host rule and Kam's tenant consent (C-97) |
| **R (add)** | 392 DONE-BUT-OPEN evidence (PR 240); a CLARIFICATIONS note if Tuesday rules the lab source | BACKLOG.md, CLARIFICATIONS.md | none | R only | with R |

**Suggested order:**
1. UP-1, UP-4 and R-392 now, in parallel; all three are light or have their own slot.
2. In the heavy slot: PH, then X459, then UP-2 (UP-3 folded in), then S without UP.

## FOUND / TESTED / HOW
- **FOUND:** main bb19c12c. The UP host routes are served over `NotWiredHeldJobs` (`ServerHost.cs:143`, `PanelHeldJobs.cs:45-54`). The tile is off by `LauncherPage.cs:151-157` and `PanelRoutes.cs:169`; the rail by `PanelShell.cs:72`. There is no Graph or UP cloud call; registration and the device token are libraries over fakes. The store for 392 is wired (PR #240, 09642cb), but BACKLOG is silent on it. 23 or 13 open UP items, by predicate P2 or P1. The design gives no MVP sentence for UP (C-235: "NOT settled").
- **TESTED:**
  - `git ls-remote` twice: bb19c12c, equal both times.
  - The scratch clone's HEAD equals bb19c12c.
  - Every count above was made with `/usr/bin/grep -i` and a positive control.
  - Line ranges were printed with `sed -n`/`awk` in this run.
  - Not built and not run: no dotnet, no device, no tenant.
- **HOW:**
  - Sources: the scratch clone `/private/tmp/claude-501/s/612115903179/scratchpad/oxpd2main` (deploy key, read only); `<OXPd_2>/BACKLOG.md`; `1_Project_Definition/{CLARIFICATIONS.md,Design/02_architecture.md,Design/03_plan-of-attack-and-build.md}`; and the B3034, B3035A/B and B3037 briefs.
  - UNMEASURED: whether the test tenant has UP licences; the Microsoft app-ID answer; the M577 render of the UP pages; whether X459's kit will touch `LauncherPage.cs` (it was not drafted at read time).
  - `gh` was not used (not logged in).

CENSUS B3038: DONE

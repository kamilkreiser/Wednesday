STARTABLE NOW: UP-A, T1, C1 (each disjoint from X487 by path AND test project; each still queues for heavy slot 2, see H0)

# B3108: OXPd_2 next-lanes sweep (read-only), for Tuesday s567, 2026-12-12 ~01:10 AEDT

Abbreviations: `<P>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `GET` = `gh api -X GET` with `GH_CONFIG_DIR=<P>/4_Credentials/.gh-config`, repo `datasecau/OXPd_2`; `MAIN` = `16066f1a7907f116d255acfae6a6fecd4f98d05f` (re-read by GET `branches/main` during this sweep: still that sha; open PRs 0 by GET `pulls?state=open`). `TAR` = the tarball of MAIN read by GET and parsed in memory by `python3 -I` (nothing extracted to disk). Kit = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-12_B3105A_SEAT-X487_oxpd-flow1-serverhost-wiring.md`.

## H0. The live lane and the slot facts every lane below inherits
- X487 OWNED (kit line 31, legend kit lines 3 and 30): A `src/Datasec.Suite.Server/Oxpd1/CardTapWiring.cs`, `tests/Datasec.Suite.Server.Tests/Oxpd1CardTapWiringCellTests.cs`; M `src/Datasec.Suite.Server/ServerHost.cs`, `src/Datasec.Suite.Server/Oxpd1/ActionRoute.cs`, `.../Oxpd1/Oxpd1OnboardAgentVerb.cs`, `.../Oxpd1/Oxpd1RegisterCardReaderVerb.cs`, `.../Oxpd1/Oxpd1RegisterOwnedReaderVerb.cs`, `src/Datasec.Suite.Server/README.md`, `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/Oxpd1SecurityActionSignature.cs`, `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/README.md`, `tests/Datasec.Suite.Server.Tests/AgentRouteCellTests.cs`, `.../Oxpd1RegisterCardReaderVerbTests.cs`, `.../Oxpd1RegisterOwnedReaderVerbTests.cs`. Test project: `Datasec.Suite.Server.Tests` (HEAVY).
- X487 also READS by line number at its Step 5 `AR:9-10` and `AR:19` (`AG/Action/README.md`), kit line 44 (Step 5) and line 15 (SPEC 5: "`AR` is NOT owned ... `AR:11-12` ... FOR RECORDS, not edited"). A lane that moves AR's lines before X487 lands can turn X487's Step 5 print into a mismatch.
- X487 state at 01:06:26: STATUS `<P>/1_Project_Definition/Briefs/2026-12-12_B3105A_X487_STATUS.md` last line `WORKING: Step 1 setup 2026-12-12 01:02:50 AEDT`; it holds heavy slot 1: `<P>/.tools/wave1-heavy.lock.d/owner.txt` line 1 `x487 | pid 9845 | base-server: dotnet test --project .../Datasec.Suite.Server.Tests.csproj ... | slot 1 | 2026-12-12 01:05:31`.
- Slots: `<P>/.tools/heavy-slots` = `2`; `<P>/.tools/heavy-light-projects` ABSENT (cat: No such file). By heavy.py's docstring (kit-tools-a `heavy.py` lines 16-20) that means NO light-project bypass: every build, restore and `dotnet test` of every lane below takes a heavy slot. So with X487 on slot 1, the lanes below share slot 2 one job at a time (heavy.py queues, never a STOP). `uptime` at 01:06: load 14.46 10.98 7.53 (LOAD_MAX 24 per the lesson `0_Brain/learnings/2026-12-09_oxpd-as-many-agents-as-possible-standing-to-christmas.md:15`).
- Kam's frame: C-392 (`<P>/1_Project_Definition/CLARIFICATIONS.md:4466`) "Please build universal print and everything else you can"; C-393 (`:4472`) the coordinator's call: the lab M577 tests Universal Print through a lab held-jobs source, "the cloud code is built against fakes in parallel, and nothing is sent to the cloud; his consent for the test registration that C-97 names is asked only when that code is ready". The lab source landed: PR 305 "Server: a lab job source for Universal Print, off by default" merged 2026-12-11T04:31:04Z (GET `pulls?state=closed`); `src/Datasec.Suite.Server/Panel/LabHeldJobs.cs:17` key `Suite:UniversalPrint:LabHeldJobs`.

## Ranking (serves Sunday or the Christmas working copy, then disjointness from X487, then light before heavy)
1. UP-A: Universal Print cloud job list and release core over fakes (+ items 502, 503). Christmas working copy; fully disjoint; light test project but heavy slot (H0).
2. T1: text-only lane (items 508, 510, 511, 512, 513 first half, 514). Neither Sunday nor a feature; disjoint; light.
3. C1: cells-only lane (items 506, 515, 516, tests only). Disjoint; light.
- No startable lane serves Sunday's 13:00 test (C-395, `CLARIFICATIONS.md:4482`): what Sunday needs beyond X487 is device, deploy and verb work that is the product owner's (B3105 drafter report lines 145-160; B3084 drafter report lines 98-121), and the one code item that would show on the Sunday pick page (UP-C) runs X487's test project (below).
- HELD until X487 lands: UP-B, UP-C, T2. CARDS (not lanes): K1-K4. Conditional: A1 (Android).

---

## UP-A. Universal Print: the held-job list reader and the cloud release core, over fakes (STARTABLE NOW)
FOUND
- What exists on MAIN (tree by GET `git/trees/MAIN?recursive=1`, 1600 entries, not truncated): `src/Datasec.Suite.UniversalPrint/{Ipp,Registration,Release}/`, `src/Datasec.Suite.UniversalPrint.Cloud/` (CloudIppClient, CloudIppClientOptions, CloudIppError, CloudIppException), `src/Datasec.Suite.AdminApi/UniversalPrint/` (registration flow, device-token issuer), `src/Datasec.Suite.Server/UniversalPrint/UniversalPrintRegisterVerb.cs`, the panel pages `src/Datasec.Suite.Panel/Apps/UniversalPrint/`, the host routes `src/Datasec.Suite.Server/Panel/UniversalPrintRoutes.cs`; tests `tests/Datasec.Suite.UniversalPrint.Tests/{Cloud,Registration,Release}/`, `tests/Datasec.Suite.AdminApi.Tests/UniversalPrint/`, `tests/Datasec.Suite.Panel.UniversalPrint.Tests/`.
- Landed UP PRs (GET `pulls?state=closed`, titles): 304 cloud IPP client (2026-12-11T03:20:45Z), 305 lab job source, 306 launcher tile, 308 printer registration verb + device-token issuer, 309 release of held jobs at sign-in.
- Nothing composes the cloud pieces (TAR census, whole-word, `.cs/.md/.csproj`): `CloudIppClient` named only in its own 2 src files + `tests/.../Cloud/CloudIppClientTests.cs`; `new JobMap(` only in 2 test files (`JobMapTests.cs`, `ReleaseSurfaceTests.cs`); `ReleasePlan` and `LinkLedger` only in `src/Datasec.Suite.UniversalPrint/Release/` and its tests. Controls: each name hits its own defining file.
- The host's job source is `NotWiredHeldJobs` (throws on every read and release) unless the lab switch is on: `src/Datasec.Suite.Server/Panel/PanelHeldJobs.cs:46-55`, `LabHeldJobs.cs:24-39`, registered at `ServerHost.cs:144` (`PanelHeldJobSource.Read(builder.Configuration)`).
- What is missing, by MAIN's own text: `src/Datasec.Suite.UniversalPrint/Release/README.md:63-65` "the host's sign-in hook, its pages and its release request are later work, as are the job list reading that fills a `HeldJob`, the fetch, the delivery, and a sweep of the job map on a timer or its `Remove` at a job's end"; `Registration/README.md:8-9` "the job map, the orphan report, the removal flow and the host wiring are later work"; `AdminApi/UniversalPrint/README.md:12-13` "the host wiring (no host container registers the issuer yet) are later work".
- The list reader is absent: `IppAnswerReader` (`src/Datasec.Suite.UniversalPrint/Ipp/IppAnswerReader.cs`) has exactly FetchJob (:20), FetchDocument (:39), UpdateJobStatus (:57), PrintUri (:66), no Get-Jobs reader; `IppRequestBuilder.GetJobs` exists (`IppRequestBuilder.cs:45`). TAR census of `GetJobs` in UniversalPrint paths: request side only (IppOperation.cs:13, IppRequestBuilder.cs 4 lines, tests: request/builder fixtures); no answer fixture for Get-Jobs. `HeldJob(int CloudJobId, string? OriginatingUserUri, string? Name, int? Pages, DateTimeOffset? Submitted)` at `Release/HeldJob.cs:8`.
- Items it should carry (both owed "to the lane that wires the cloud client", `<P>/BACKLOG.md:4063-4070` and `:4071-4078`): 502, the allowed-host check made once on the sent address (`CloudIppClient.cs:47` `if (!IsAllowed(address))`, re-read at MAIN); the reader's second fix shape is library-side: "the client should refuse when response.RequestMessage.RequestUri is no longer the sent address" (BACKLOG.md:4067); 503, two summaries (`CloudIppException.cs:4` "The one exception of the cloud IPP client.", re-read at MAIN; `CloudIppClient.cs:40`, `:67`).
- Project shape needs no csproj, lock or solution change for a library-level lane: `src/Datasec.Suite.UniversalPrint.Cloud/Datasec.Suite.UniversalPrint.Cloud.csproj` references `../Datasec.Suite.UniversalPrint/...` and gives `InternalsVisibleTo Datasec.Suite.UniversalPrint.Tests`; `tests/Datasec.Suite.UniversalPrint.Tests/...csproj` references both src projects (GET contents).
- Generation: not OXPd2-only. The UP routes `ServerHost.cs:245-254` sit outside every `#if !SUITE_EDITION_OXPD1` block (the blocks are :2-5, :14-16, :52-55, :90-100, :204-207), so UP ships in the OXPd 1.x edition; the cloud side is printer-generation neutral.
- Kam: none to BUILD (C-393 says the cloud code is built against fakes). Running it against the service is card K1/K2.
- Proposed OWNED dirs: `src/Datasec.Suite.UniversalPrint/Ipp/` (a Get-Jobs answer reader, new or in `IppAnswerReader.cs`), `src/Datasec.Suite.UniversalPrint.Release/`-side additions only if needed (`src/Datasec.Suite.UniversalPrint/Release/`), `src/Datasec.Suite.UniversalPrint.Cloud/` (a release orchestrator over the client: list via Get-Jobs + `UserMatch`, release via Fetch-Job, Fetch-Document, a delivery seam, Acknowledge-Job, Update-Job-Status, `JobMap`; plus 502 and 503), `tests/Datasec.Suite.UniversalPrint.Tests/`. Must NOT touch `src/Datasec.Suite.Server/**` (the `IPanelHeldJobs` adapter is UP-B), `src/Datasec.Suite.AdminApi/**`, any csproj/lock.
- Shares with X487: NO path (none of the 13), NO test project (UniversalPrint.Tests is not Server.Tests). Server references UniversalPrint transitively, so X487's rebase would rebuild these libraries; a library-only change alters no Server behaviour.
- Heavy or light: light test project, but H0 applies (slot 2).
TESTED
- Read: the four UP READMEs by GET (grep of later/not wired/owed lines), `CloudIppClient.cs` public surface (:14, :23, :43), `IppOperation.cs`, `IppRequestBuilder.cs` and `IppAnswerReader.cs` public members, `HeldJob.cs`, `JobMap.cs`, `ReleasePlan.cs` member lines, both csproj files, BACKLOG 502-505, CLARIFICATIONS C-392/C-393/C-97.
- NOT read: the infra_hpam reference source under `Source_Documents/` (where a Get-Jobs answer's shape would be read from; whether it holds one is NOT ESTABLISHED); `ReleaseGrants.cs`, `UserMatch.cs` bodies; `FakeCloudHandler.cs`. Not compiled, not run. Whether the service's Get-Jobs answer carries the originating user value `UserMatch` needs is UNMEASURED.
HOW
- Instrument: GET contents/tree at MAIN; TAR census (`python3 -I`, tarfile in memory) with each name's own defining file as the positive control.

## T1. Text-only lane: comments, summaries and one README (STARTABLE NOW)
FOUND (each line re-read at MAIN unless marked)
- 508 `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Security.cs:7-8` "(a client id and its secret, which HP takes on a register and never / gives back)" (BACKLOG.md:4111; owed "to the next lane that touches the OXPd 1.x client's security file").
- 510 `src/Datasec.Suite.Identity/README.md:31-32` "...which this / library never holds." (BACKLOG.md:4127).
- 511 `src/Datasec.Suite.Identity/ICardBlobCodec.cs:4-5` "(the card key's holder, another component's: ... is not in / this library)" (BACKLOG.md:4135; its line-15 half not re-read by this sweep).
- 512 `src/Datasec.Suite.Identity/README.md` lines 9, 39, 63 (BACKLOG.md:4143; lines not re-read by this sweep, read at 74582840 by R459, and MAIN differs from 74582840 only under `apps/` per kit line 8).
- 513, first half only: `tests/Datasec.Suite.Adapters.Oxpd1.Tests/OwnedAccessoryRegistrationTests.cs:11` "Every serial, address, user name and password is SYNTHETIC" (loopback at :91, :167 per BACKLOG.md:4151, not re-read). The second half (`tests/Datasec.Suite.Server.Tests/Oxpd1RegisterOwnedReaderVerbTests.cs:16`) is `ROT`, X487-OWNED: goes to T2.
- 514 `tests/Datasec.Suite.SignIn.Tests/PhoneBadgePolicyTests.cs:5` "its three names" while `PhoneBadgePolicy.cs:17` names four (BACKLOG.md:4159).
- Kam: none. Generation: OXPd 1.x / shared libraries; none OXPd2-only.
- OWNED (proposed): the five files above, M only. Test projects whose build the lane triggers: Adapters.Oxpd1.Tests, SignIn.Tests, Identity.Tests (comment-only changes: 0 behaviour). Shares with X487: NO path, NO test project.
- EXCLUDED on purpose: `AG/Action/README.md:11-12` ("Later slices bring the registration of the action agent on a device, the binding of a signing client to / a device, the handlers per trigger, and the device run that measures what a device sends.", re-read at MAIN) is stale (B3105 drafter report line 118, D6) but X487 prints `AR:9-10` and `AR:19` by number at Step 5 (H0): T2. Also excluded: 507 (`SRD`), 509 (`RCT`), both X487-OWNED.
TESTED
- Re-read at MAIN by TAR: Oxpd1Security.cs 5-9, Identity/README.md 29-33, ICardBlobCodec.cs 3-5, PhoneBadgePolicyTests.cs 4-6, OwnedAccessoryRegistrationTests.cs 10-12, AG/Action/README.md 8-20. Not re-read: Identity/README.md 9/39/63, ICardBlobCodec.cs:15, the loopback lines.
HOW
- TAR line prints; X487 OWNED compared by full path against kit lines 3, 30, 31.

## C1. Cells-only lane: three test gaps, no src change (STARTABLE NOW)
FOUND
- 506 `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/ActionEndpointTests.cs:11` "(N01 to N24)" (re-read at MAIN); a source rule or cell that the endpoint parses only through its seam (BACKLOG.md:4095-4102).
- 515 `tests/Datasec.Suite.SignIn.Tests/PhoneProximityLevelTests.cs:92` row `"g0a1a2a3a4a5a6a7a8a9aaabacadaeaf"`, `:94` BG18 (re-read at MAIN): rows with a non-hex character in the middle and at the end (BACKLOG.md:4167).
- 516 a late completion of an expired reserve after a new card, cells near CT08 (`CardTriggerHandlerTests.cs:195`) and CT15 (`:315`), re-read at MAIN (BACKLOG.md:4175). Its optional code half (`Oxpd1CardTriggerHandler.cs:216`, the redundant `session.ReserveId is null`) is OUT: X487 composes that handler (kit SPEC 1 line 11, READ LIST kit lines 50-51), so C1 stays tests-only.
- Kam: none. Generation: OXPd 1.x (Agents) and phone badge (SignIn); none OXPd2-only.
- OWNED (proposed): `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/ActionEndpointTests.cs`, `.../Action/CardTriggerHandlerTests.cs`, `tests/Datasec.Suite.SignIn.Tests/PhoneProximityLevelTests.cs`. No `src/` path. Shares with X487: NO path; test projects Agents.Tests and SignIn.Tests, not Server.Tests.
- Light (two small test projects), H0 applies. Note 516 "late completion" and 506 "a parse outside the seam" are reader findings: whether each new cell is red under its mutant is the lane's to predict, not established here.
TESTED: the three anchors above re-read at MAIN by GET contents; bodies of the cells NOT read.
HOW: GET contents + `sed -n`.

---

## HELD until X487 lands (each shares a path or Server.Tests with X487)
### UP-B. Universal Print host wiring of the cloud source (after UP-A and X487)
- An `IPanelHeldJobs` over UP-A's core, its switch beside `PanelHeldJobSource` (`LabHeldJobs.cs:14-39`), registration of `CloudDeviceTokenHolder`/`CloudDeviceTokenIssuer`/`CloudIppClient` in `ServerHost.cs` (X487-OWNED `SH`), the handler with no redirects (502's first fix shape, BACKLOG.md:4067), a real `IPanelPullCancel` (`ServerHost.cs:149` registers `NotWiredPullCancel`; X470 STATUS FOR RECORDS (a), `<P>/1_Project_Definition/Briefs/2026-12-11_B3057C_X470_STATUS.md:26`), the `universalprint-register` row in the Server README (`SRD`, X487-OWNED; X468 STATUS line 23). HEAVY (Server.Tests). Needs K1/K2 before any run against the service, not to build.
### UP-C. Pick page: block a second tap after a sent form; three stale texts (items 505 part 2, 504)
- `src/Datasec.Suite.Panel/PanelAssets.cs:25` and `UniversalPrintLayout.cs:40` (BACKLOG.md:4087-4094); 504's texts at `HeldJobsPage.cs:83,85`, `src/Datasec.Suite.Panel/README.md:59`, and `tests/Datasec.Suite.Server.Tests/PanelUniversalPrintCellTests.cs:1144` (BACKLOG.md:4079-4086). Path-disjoint from the 13, BUT: the third text is in Server.Tests, and `PanelAssets` is named 5 times in Server.Tests (TAR count per test project: Panel.Tests 20, Panel.Hub.Tests 9, Server.Tests 5, Panel.UniversalPrint.Tests 3), so its proof runs X487's test project. It is the one code item that would show on Sunday's pick page (lab source); whether it should change before Sunday's image is the coordinator's call. 505 part 1 (does the M577 browser honour the `form` attribute) is a device measure: card K4.
### T2. Server-side texts
- 507 (`SRD:921`, `:880`), 509 (`RCT:15-16`), 513 second half (`ROT:16`), `AR:11-12`. All X487-OWNED except AR, which X487 reads by line number (H0).
### Flow-1 follow-ons named by X487's kit as OUT (kit line 33)
- flow 2 (Q2), the action route's Basic credential vs the runtime token (F1), the sign-in after a reserve (Q5), per-device caps (Q3): all in `src/Datasec.Suite.Server/**` by their nature; F1 waits on Sunday's Authorization-scheme capture (B3105 drafter report lines 121-126).

## A1. Android badge module fixes (CONDITIONAL; not counted as startable)
- 518 `BadgeFlowModel.kt:34,41-42` (cancelled start stays Working), 519 `BadgeSeams.kt:4`, `BadgeRegistration.kt:42` (public fields), 517 README flag (BACKLOG.md:4183-4206; lines NOT re-read by this sweep). Paths `apps/android/**` only: disjoint from X487, no dotnet, no heavy slot.
- Blocker: the build uses the coordinator's staged Gradle home outside the repository (item 520, BACKLOG.md:4207) and the CLAUDE.md "Toolchain" rule says a seat never downloads an SDK or a tool; whether that staged home exists now and where is NOT ESTABLISHED by this sweep. 521 (a hosted Gradle job) edits `.github/workflows/ci.yml`, which X487's hosted step depends on (`hosted3.py ... --total <T+20>`, kit Step 7, line 46): hold 521 until X487 lands. Flow 2 is "a later, separate kit" by Tuesday's S4 Q2 (kit line 63), so A1's priority under the 1.8/1.9 focus is the coordinator's call.

## CARDS (the product owner's, not lanes)
- K1 Universal Print test registration: his tap 2026-11-27 17:51:05 "a, Separate test registration" (`CLARIFICATIONS.md:1330`); C-393 asks his consent "only when that code is ready" (`:4472`). Whether the registration exists: NOT ESTABLISHED.
- K2 Licence and roles: Business Premium for the test user, "Universal Print included" (`CLARIFICATIONS.md:1350`, `:1354`); Printer Administrator role, a print share and an assigned user (B2156 plan line 148, item D4). Whether bought/assigned: NOT ESTABLISHED.
- K3 Sunday's device and verb steps (deploy, X480 `--execute`, owned-reader `--execute`, Authorization-scheme capture): B3105 drafter report lines 145-160.
- K4 Pick page `form` attribute on the M577 browser (item 505 part 1, BACKLOG.md:4091).

## Records-only work owed (one possible R lane)
- No new records entry is owed by this sweep's reads that R459 did not already write: R459 READY with "new 508 to 516 | new 517 to 521" (`2026-12-12_B3106A_R459_STATUS.md`, last line).
- Owed FOR RECORDS, not yet in BACKLOG by this sweep's search: `AG/Action/README.md:11-12` stale (B3105 drafter report line 118, D6; kit line 15). Count of `Later slices bring` in BACKLOG.md: NOT RUN by this sweep (a records seat should grep it, with a control, before adding).
- X470 FOR RECORDS (a)-(d) (`X470_STATUS.md:26`) and X468 FOR RECORDS (`X468_STATUS.md:23`): whether each has a BACKLOG item is NOT ESTABLISHED by this sweep.
- R lane paths: `BACKLOG.md`, `CLARIFICATIONS.md` only: disjoint from X487 (kit line 32 names R459's records files as the only live records partition).

## Plan files re-checked against MAIN
- B2156 (`2026-11-27_B2156_OXPD-ALL-APPS-BY-CHRISTMAS.md:53`) quotes the UP README "Nothing here calls Universal Print ... the job map, the orphan report, the removal flow and the host wiring are later work": still true of `Registration/README.md:5-9` at MAIN; its UP lane ownership (`:111`) "`src/Datasec.Suite.UniversalPrint/**`, its tests, `src/Datasec.Suite.AdminApi/UniversalPrint/**`" is stale: AdminApi UP and the Server verb landed (PR 308). B2154 NOT read beyond its existence (181 lines).

## Not done / disclosed
- BACKLOG holds 242 open items of 521 (`/usr/bin/grep -c` of `- [ ]` item lines 242, of all item lines 521); only 502-521 were swept item by item. Older open items may hold further disjoint lanes: NOT swept.
- Branches: GET `branches?per_page=100` returned 100 (a full page; later pages NOT read). Open PRs 0.
- Deviation: one scratch file was written outside this output, the MAIN tree listing `/private/tmp/claude-501/s/870654169723/scratchpad/tree.txt` (read data, session scratchpad). No other write; no code, kit, message, Jira, fetch or checkout.

SWEEP B3108: DONE

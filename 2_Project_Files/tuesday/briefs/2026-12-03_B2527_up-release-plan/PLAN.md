PLAN B2527: 7 lanes, first lane startable yes (U0 IPP vocabulary, U2 release core, U4 Secure pick page and U5a device-code sign-in need no X213 result, no tenant, no printer and touch no live lane's path); ports: 443 only on the customer network for every Universal Print leg, with ONE measured exception that Universal Print does not add: OXPd 1.x sign-in already needs server-to-printer 7627 (measured open); the Print-URI-over-http branch would add a plain-text printer-to-server fetch and is not recommended.

# B2527: build plan, Universal Print release on OXPd (pull at sign-in over 443, a Secure pick page)

Read-only planner for Tuesday s368, 2026-12-03 (clock at start 10:14:49 AEDT). Main re-read at writing: `7e2c053c87471b9c8101e32e0d009231b1ac1b3d` (MEASURED `gh api -X GET repos/datasecau/OXPd_2/commits/main`, twice, unchanged since 10:08; 0 open pull requests). Code read from the tarball of that sha in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s368/d2527/src/`. X213 (M577 Print-URI tests) is RUNNING: its STATUS at 10:16:53 said `WORKING: Step 3 (T0 ...)`; no result was in when this plan was written, so every X213 outcome is planned as a branch (section 4).

**Whose reading this is.** The build target is the coordinator's reading, stated on the board at 10:09 (bf-94f0ceab8b45): "once the M577 https print-from-link test has results and the Universal Print design is written up, build the Universal Print release on OXPd: pull jobs sent at sign-in over port 443, and a Secure print page to pick jobs". The product owner's own words were "port 443 is almost always open ... lets that would be a preference" (09:52) and "fantastic. Once ready, proceed to the build" (10:08:03). He did not word the scope; this plan does not treat the reading as his ruling.

Marks: MEASURED (run or read by me at source, instrument named), DOCUMENTED (a published page, URL given, read 2026-12-03), RELAYED (another file's statement), DERIVED (my reasoning), UNMEASURED.

---

## 1. The design in one page

**Shape (unchanged from the design of record, D15 and F50-F54, option 1 of the delivered analysis):** our server is the Universal Print connector for the printers. Each printer is registered as up to three cloud printers (`_Direct`, `_Pull`, `_Secure`, C-14). The server talks to Microsoft outbound only, and delivers to the printer by IPP over TLS on 443. Nothing of ours runs on the printer.

**A. At deployment (once per printer, admin present)**
1. A Printer Administrator signs in once (device code, delegated `Printer.Create`; DOCUMENTED: `printer: create` is delegated-only, "Application: Not supported", https://learn.microsoft.com/en-us/graph/api/printer-create, updated 2026-11-17). The registration route the code already builds is the Workpath one (`POST {base}api/v1.0/register` then a poll; `src/Datasec.Suite.AdminApi/UniversalPrint/README.md`), read from the Workpath app's code, never from the service (UNMEASURED; question M2 to Microsoft stays open). Graph's `printer: create` takes an optional `connectorId`, "ID of the connector acting as a proxy to the printer" (DOCUMENTED, same page): the documented alternative route.
2. Per (printer, flavour): RSA-2048 key and signing request (BUILT: `RegistrationKeys`), submit and poll (BUILT: `PrintRegistrationClient`), attach the issued certificate (BUILT: `AttachCertificate`; refuses every certificate until the real issuer is configured: UNMEASURED which issuer), device-token request (messages BUILT, sending NOT built).
3. The admin shares the three cloud printers in the Universal Print portal and gives users access (customer step; for the test tenant: agents, under C-97).
4. Onboarding pins the printer's certificate and records its IPP address (BUILT in the device table: `PrinterUri` ipps/https with a required port, `CertificateSha256`; `src/Datasec.Suite.Server/Panel/PanelDevices.cs:71-79`). The M577's 443 now presents the lab-CA-signed certificate (X191, RELAYED in the B2521 answer).

**B. Always running (the server, no one at the printer)**
- One background worker per server polls Universal Print over HTTPS 443 with each registration's device token: IPP INFRA `Get-Jobs` per cloud printer (Workpath polls every 10 s per device, design 5.6.5, RELAYED). Built: the IPP codec, `Get-Jobs` and `Acknowledge-Job` builders, operation codes for `Fetch-Job`, `Fetch-Document`, `Update-Job-Status` (MEASURED: `IppOperation.cs:9-18`, `IppRequestBuilder.cs:42,74`); not built: their builders, the HTTPS client, the worker.
- `_Direct`: fetch with Range resume (BUILT: `ResumableDocumentStream`) and push at once (route below). `_Pull` and `_Secure`: **list only, do not fetch**: the jobs stay held in Universal Print until release (DERIVED from the Workpath flow the design ports; that a held job stays fetchable for the hold period is UNMEASURED).
- Only one node polls a given registration (R11; cloned connectors "interfere with each other", RELAYED from the analysis).

**C. Per sign-in (the user at the M577)**
1. The printer reports the sign-in to our server (OXPd 1.x authentication agent: printer-to-server; BUILT in `src/Datasec.Suite.Server/Oxpd1/SignInFlow.cs` and `Adapters.Oxpd1.Agents`). The server, in process, takes that **verified sign-in event** (device serial + user) as the only key that may release jobs (design line 681: the device token is not user-bound).
2. `_Pull`: count that user's held jobs (whole-value match of `job-originating-user-uri` against the candidate set {UPN, mail}; the rule is fixed by spike S9, UNMEASURED). Show the release dialog (F17) or auto-release by `UPAR`. Release = for each job: `Fetch-Job`/`Fetch-Document` from Universal Print (443 outbound), deliver to that device (route below), `Update-Job-Status`/`Acknowledge-Job` back.
3. `_Secure`: the user taps our Universal Print tile; **the Secure pick page** (a panel page served by our server, printer-to-server 443) lists the user's held jobs; the user ticks one or more and taps Release; the server releases the picks exactly as in step 2. Preview and option overrides (F54, F76) are a second slice, not this release.

**D. Delivery to the printer: three branches (X213 decides which ship)**
| Branch | Legs on the customer network | Status |
|---|---|---|
| **P: push Print-Job** (X213 case T1) | server -> printer `ipps://<printer>:443/ipp/print`, pinned TLS; nothing from printer to server | BUILT end to end for OneDrive print (`IppPanelPrinter`, `HttpIppTransport`, `PrintJobSender`); never run against a printer (UNMEASURED until T1). `job-password` forwarding for PIN jobs NOT built (only listed as a supported-attribute name). **Recommended default.** |
| **Us: Print-URI, https** (X213 Hc) | server -> printer 443 (the Print-URI request); printer -> server 443 (fetch of a one-use link) | Print-URI request NOT built (no `0x0003` operation, 0 source files outside READMEs). Works only if Hc prints. |
| **Uh: Print-URI, http** (X213 T2a/T2b) | server -> printer 443; printer -> server plain http on a non-443 port | Same as Us plus an http listener; the document crosses the LAN in clear (CORRECTION-1). **Not recommended**; built only on the product owner's word (card K3). |
Print-URI started from a page in the printer's own browser (OXPdJS `PriorityPrintUri`) is NOT in this plan: X213 tests plain IPP Print-URI only, and CORS is a per-printer admin setting OXPd cannot set (B2521, RELAYED).

**E. Where state lives**
| State | Where | Built? |
|---|---|---|
| Private key + issued certificate per (printer, flavour) | secret store, record `uprint/<32 hex>` | BUILT (library), host wiring not |
| Device token | memory only; one issuer call per registration after a restart | BUILT (holder) |
| Device -> its three registration ids, printer URI, pin | device table in configuration (`Suite:Devices:<i>:...`), three new optional keys | pin and URI BUILT; registration keys NOT |
| Held Pull/Secure jobs | **in Universal Print** (not on our server, not on the printer: D16, C-14) | n/a |
| A release in progress, job map (cloud job id <-> printer job id), one-use links | server memory, bounded, swept; lost at restart (the cloud still holds unreleased jobs) | NOT built |
| Direct job bytes in flight | encrypted spool (`JobSpool`), wiped after delivery | BUILT |

**F. Ports, every one**
| Leg | Direction | Port | Status |
|---|---|---|---|
| Universal Print registration, device token, IPP INFRA polling and fetch | server -> Microsoft | 443 (internet) | DOCUMENTED pattern; UNMEASURED for our app |
| Panel pages (Secure pick page, pull dialog), OXPd callbacks | printer -> server | 443 (the server's https listener; the deployed port is a host setting) | DERIVED |
| Print-Job push (branch P), Print-URI request (Us/Uh) | server -> printer | 443 (X213 runs every IPP call on 443) | T1 pending |
| Print-URI fetch | printer -> server | 443 (Us) or plain http, non-443 (Uh) | Hc / T2a pending |
| OXPd 1.x sign-in agent registration, UI configuration | server -> printer | **7627** | MEASURED open (B2521 table); already required by OXPd sign-in, not by Universal Print |
| Device-code sign-in | admin's phone -> Microsoft | 443 | n/a |
631, 80, 9100, 515 are not used.

---

## 2. Lanes

Partition rule: every lane's paths are disjoint from each other and from the live lanes: **X211** = `src/Datasec.Suite.Server/**` + `tests/Datasec.Suite.Server.Tests/**`; **L11 round 2** waits on X211 and shares `src/Datasec.Suite.Server/Panel/PanelRoutes.cs`; **X212** (live) holds ten named `M` files under `src/Datasec.Suite.Panel/` (none under `Apps/UniversalPrint/`) plus one OneDrive test file, and refuses any `A` row. No build lane below adds a project, a package, or edits the slnx, `Directory.Packages.props`, `build/**` or `.github/**`. Every build lane works against fakes: no tenant, no printer, no Microsoft call. Lane text in the "builds" column is repository-safe (no B-number, seat or person).

| Lane | Owned paths (only it writes) | Builds (against fakes) | Cells / size | Startable now, or waits on |
|---|---|---|---|---|
| **U0 IPP vocabulary** | `src/Datasec.Suite.UniversalPrint/Ipp/**`; the root-level files of `tests/Datasec.Suite.UniversalPrint.Tests/` (not `Registration/`, not `Release/`) | Request builders for `Fetch-Job`, `Fetch-Document`, `Update-Job-Status`, `Update-Document-Status` (if the Workpath reading names it), `Print-URI` (operation 0x0003, `document-uri`), and a `job-password` operation attribute; readers of their answers; byte fixtures from the Workpath reading | about 25 cells; S (0.5 day) | **Startable now.** |
| **U1 cloud client** | `src/Datasec.Suite.AdminApi/UniversalPrint/**`, `tests/Datasec.Suite.AdminApi.Tests/UniversalPrint/**` | The device-token request sent (with the host rule for its endpoint first, owed 191), an issuer for the token holder; an IPP-INFRA-over-HTTPS client (device token as bearer) for `Get-Jobs`, `Fetch-Job`, `Fetch-Document` with Range resume, `Acknowledge-Job`, `Update-Job-Status`; the registration wait loop with a bound and the certificate attach | about 45 cells; M-L (1.5-2 days) | Waits on **U0** landing (its builders). No csproj change: AdminApi already references Graph and UniversalPrint (MEASURED). |
| **U2 release core** | `src/Datasec.Suite.UniversalPrint/Release/**` (new folder), `tests/Datasec.Suite.UniversalPrint.Tests/Release/**` (new) | Pure, no network (the library's surface cell bans `System.Net`, MEASURED `SurfaceTests.cs:234`): held-job view model; the user match (candidate set {UPN, mail}, whole-value, configurable until S9); the release grant bound to one verified sign-in event (device, user, expiry, single use); the release plan per flavour; the job map; the one-use link ledger (32 hex, one GET, then refused, short life) used only by branches Us/Uh | about 40 cells; M (1 day) | **Startable now.** |
| **U3 device delivery** | `src/Datasec.Suite.Jobs/**`, `tests/Datasec.Suite.Jobs.Tests/**`, `src/Datasec.Suite.Jobs.Transport/**` | Branch P: `job-password` forwarded on Print-Job; a streamed send from the cloud fetch (no whole-document buffer). Branches Us/Uh (only if X213 says so): a Print-URI sender over the same pinned transport, and its job tracking | P: about 15 cells, S; Print-URI: about 15 cells, S | Waits on **U0**; the Print-URI half waits on **X213** (section 4). |
| **U4 Secure pick page** | `src/Datasec.Suite.Panel/Apps/UniversalPrint/**` (new), `tests/Datasec.Suite.Panel.UniversalPrint.Tests/**` | Server-rendered panel pages in the existing app pattern (own `Paths`, `Strings`, `Views`): the held list (name, pages, time; tick boxes; Release selected; empty and error states), the pull dialog (count; release all, keep, cancel: F17), the release result. Rendering only; the routes are U6's | about 30 cells; M (1 day) | **Startable now** (new folder only; touches none of X212's ten files). If it needs a shared Panel file (launcher tile text, `PanelPaths`), it waits on **X212** landing. |
| **U5 registration flow** | `src/Datasec.Suite.Identity.Entra/DeviceCode/**` (new), `tests/Datasec.Suite.Identity.Entra.Tests/DeviceCode/**` (new), `src/Datasec.Suite.AdminApi/Registration/**` (new), `tests/Datasec.Suite.AdminApi.Tests/Registration/**` (new) | U5a: device-code sign-in of a Printer Administrator for the registration resource (0 device-code source files on main, MEASURED with a positive control of 3 files for `Files.ReadWrite`). U5b: a batch registration of three flavours per device under one sign-in, nothing stored but the registration records | U5a about 20 cells, S-M; U5b about 20 cells, M | **U5a startable now**; U5b waits on **U1**. |
| **U6 host wiring** | `src/Datasec.Suite.Server/UniversalPrint/**` (new), `src/Datasec.Suite.Server/Datasec.Suite.Server.csproj` and its two lock files (add the AdminApi reference), the Universal Print lines in `ServerHost.cs`/`LibraryWiring.cs`/`PanelDevices.cs`, the Universal Print routes in `PanelRoutes.cs`, `tests/Datasec.Suite.Server.Tests/UniversalPrint/**` | The poller as a hosted service (one node), the sign-in hook into the release core, the Pull dialog and Secure page routes, the release POST, the Direct loop, the admin registration endpoints; (branch Us/Uh) the one-use document route | about 50 cells; L (2 days) | Waits on **X211 landing AND L11 round 2 landing** (both own Server files; L11 shares `PanelRoutes.cs`), and on U1-U5. Runs `Server.Tests`, so under the wave lock. |
| **D device run** | the run's lane folder only | not a build lane (section 3) | at most 4 pages | Waits on U6 landed, X213 result, cards K1, K2, K4 |

**Parallel today:** U0, U2, U4, U5a (four seats, four test projects: UniversalPrint.Tests root, UniversalPrint.Tests/Release, Panel.UniversalPrint.Tests, Identity.Entra.Tests). U0 and U2 share one test project (`Datasec.Suite.UniversalPrint.Tests`) but not one file; their heavy jobs serialise on that project's lock. **Second wave:** U1 and U3 (after U0), U5b (after U1). **Last:** U6. Rough elapsed: about 4-5 working days with four seats, if X211 and L11 round 2 land in that time (DERIVED, not a promise).

**A records lane (not code):** writing the design into `1_Project_Definition/Design/02_architecture.md` 5.6.5 (branch chosen, ports, the 443 rule) and a CLARIFICATIONS note waits on X213's result and on the live records seat (R392) leaving those files.

---

## 3. The device run (lane D, the only lane that uses the M577)

**At most 4 pages:** one Direct job, one Pull job released at sign-in, one Secure job picked on the page (3 pages, branch P), plus 1 page only if a Print-URI branch shipped. Nothing on 631, 80, 9100 or 515.

**What must be true first:**
1. U0-U6 landed on main; the run uses main's build on the lab host.
2. X213 finished, its T1 (push over 443) PRINTED; otherwise branch P is not shippable and the run waits on a new plan.
3. Test tenant: the separate test registration (C-97) with the Printer Administrator role on one user and consent given (K1); the Business Premium licence assigned to the test user (K2, C-101 RELAYED, its state UNMEASURED); the three cloud printers shared to the test user (agents, under C-97 after K1).
4. The M577 on and free (card K4: one device window), no other device seat, its 443 certificate unchanged from the pin.
5. The lab server reachable from the printer on 443 and able to reach the printer on 443 and 7627 (measured at X88/X191 for test ports; RELAYED).
6. Steps: register 3 flavours (one admin device-code sign-in), submit one 1-page synthetic PDF to each cloud printer from the test user, wait for Direct to print, sign in at the panel (Entra panel sign-in; card sign-in only if the reader is in), accept the pull dialog, open the Universal Print tile, pick the Secure job, release. Evidence: job states from Universal Print and from the printer (`job-impressions-completed`), page count by program.
7. Afterwards: registrations kept or removed per K1's option (removal of the cloud printer object is not promised, design 5.6.5; spike S13 UNMEASURED).

---

## 4. X213 outcomes: which lane each unlocks or kills
| X213 outcome | Effect on the lanes |
|---|---|
| T1 PRINTED | Branch P confirmed: U3 core and the device run go ahead as planned. |
| T1 REFUSED/ABORTED | Branch P is in doubt on 443: U3 core still builds against fakes; the device run waits; a 631 comparison (the kit's D7 option) or a new plan is needed. |
| Ha..Hd all REFUSED `uri-scheme-not-supported` | Kills branch Us. U3's Print-URI half and U2's link ledger are cut unless K3 = Uh. |
| Hd only PRINTED/TLS-FAIL | Us only with HP's `print-uri-*` attributes: U0 adds them; U3 sends them. |
| Ha PRINTED | SECURITY finding (no server authentication on fetch): Us is not shipped; push stays default. |
| Ha, Hb ABORTED TLS-FAIL and Hc PRINTED | Unlocks Us: U3 Print-URI half and U2 ledger build; onboarding must keep our CA in the store X191 used. Push stays default unless the product owner prefers the pull leg. |
| Hc ABORTED TLS-FAIL | Us needs the OXPd CA store import first (the kit's C2, Q4): Us waits; push ships. |
| T2a PRINTED, T2b ONE-USE PROVEN | Uh is possible; built only if K3 = Uh. |
| T2a REFUSED or not run | Kills Uh. |

---

## 5. Product-owner inputs, as card texts

**K1 (needed before the device run; not before any build lane)**
Question: OXPd Universal Print test: do you give your admin consent now for agents to set up the separate test registration in the test tenant (a Printer Administrator role on one test user, consent for registering printers, and three shares of the M577 to the test user)?
- a. Yes, agents do it by Graph now; production untouched; a list of what was made goes to you.
- b. You click the consent yourself from steps we send; agents do the rest.
- c. Not yet.
Recommendation: a. Default (if no answer): c, nothing is consented and the device run waits.

**K2 (needed before the device run)**
Question: OXPd: is the Business Premium licence (with Universal Print) now on the test user, or may an agent read the tenant to check?
- a. Yes, it is assigned.
- b. Not yet; I will assign it by a date I give.
- c. An agent may read the tenant's licences (read only) and tell me.
Recommendation: c. Default: b, the device run waits.

**K3 (needed only if X213 shows https fetch is refused and http fetch works)**
Question: OXPd Universal Print release: if the M577 can only fetch documents over plain http, should held jobs still go to it by our server pushing them over 443 (encrypted), or also by the printer fetching a one-time plain-http link?
- a. Push over 443 only.
- b. Also offer the one-time http link, named as a security limit.
Recommendation: a. Default: a.

**K4 (needed for the device run)**
Question: OXPd Universal Print: may agents use the M577 for one test window after the build lands, at most 4 pages (one Direct, one Pull, one Secure, and one only if a printer-fetch route ships), registering it as three test printers in the test tenant?
- a. Yes, in the next window you switch on.
- b. Yes, at a time you name.
- c. Not yet.
Recommendation: a. Default: c.

**K5 (not blocking any lane; a design question for later)**
Question: Microsoft published in September 2026 a cloud release API (a user's held jobs at a printer, and release, with the user's own sign-in). Should we keep the Workpath-equivalent route for Pull and Secure, and ask Microsoft about the new one before any change?
- a. Keep the Workpath route; ask Microsoft.
- b. Plan a switch to the new API now.
Recommendation: a. Default: a.

OQ-9 (whose app registration in production) stays open and blocks no build lane: the test uses the separate test registration the product owner chose on 2026-11-27 (C-97).

---

## 6. Microsoft's published API, what was read (DOCUMENTED, fetched 2026-12-03)
- https://learn.microsoft.com/en-us/graph/universal-print-concept-overview (updated 2025-08-06): pull printing by `printTaskDefinition` (application permissions), virtual printer, `printTaskTrigger`; "When the user swipes a badge at a physical printer device, the printer notifies your application"; redirect "will only succeed if there is a printTask in processing state ... started by a trigger that this app created".
- https://learn.microsoft.com/en-us/graph/api/resources/printtasktrigger (updated 2024-11-21): `event` printEvent; only value `jobStarted` (plus the sentinel).
- https://learn.microsoft.com/en-us/graph/api/printjob-redirect (updated 2025-11-08): Application `PrintJob.Manage.All` only; delegated "Not supported".
- https://learn.microsoft.com/en-us/graph/api/printer-create (updated 2026-11-17): delegated `Printer.Create` (higher `Printer.FullControl.All`, `Printer.ReadWrite.All`); Application "Not supported"; `connectorId` "ID of the connector acting as a proxy to the printer"; 202 with `Operation-Location`.
- https://learn.microsoft.com/en-us/graph/api/resources/printjob (updated 2026-11-20): methods include Release ("Release a printJob held in the cloud for secure release") and Release wait; properties `isFetchable`, `redirectedFrom/To`, `releasedDateTime`.
- https://learn.microsoft.com/en-us/graph/api/printjob-release and https://learn.microsoft.com/en-us/graph/api/printjob-releasewait (both ms.date 2026-09-23, updated 2026-11-24): delegated only (`PrintJob.ReadWriteBasic` for release, `PrintJob.ReadBasic` for releaseWait), Application "Not supported"; releaseWait returns "the signed-in user's printJob objects that are held in the cloud for secure release and can be released at the specified physical printer", including jobs sent to `pullPrintPrinter` resources the printer is a member of.
- https://learn.microsoft.com/en-us/graph/api/resources/pullprintprinter (updated 2026-11-20): a virtual printer "for later release at any member printer"; `printers` membership, `includeAllPrinters`.
- https://learn.microsoft.com/en-us/graph/api/printer-list-jobs (updated 2025-11-13): Application `PrintJob.ReadBasic.All` least; `$filter=createdBy/userPrincipalName eq '{upn}'`.
- Not read in this lane: the permissions reference page for `PrintJob.ReadWrite.All` itself; the IPP INFRA protocol (Microsoft publishes no page for it that I read; the design reads it from the Workpath code: RELAYED); `jobStarted` change-notification delivery.

---

## 7. What is NOT measured
- Everything about the IPP INFRA protocol the connector uses (Get-Jobs filters, Fetch-Job/Fetch-Document forms, how long a held job stays fetchable, Update-Job-Status semantics): read from the Workpath app's code by the design, never from Microsoft or the service.
- Whether Microsoft lets a third-party server register printers it does not run on, by which route and client id (M1-M3, OQ-9); the real certificate issuer; the device-token endpoint's host.
- Which value of `job-originating-user-uri` identifies a user (S9).
- Whether a cloud-held Pull/Secure job can be released through a connector-registered printer by our own logic without Microsoft's badge integration counting a second release (M4).
- Whether Microsoft's 2026-09 `release`/`releaseWait` work with a connector-registered printer, or with our app's tokens at all.
- Every X213 result (pending at writing); whether this M577 prints any job from another host.
- Whether 443 on the M577 accepts `job-password` (PIN) jobs.
- Licence state of the test user; whether consent was given; whether shares exist.
- HPAM: nothing beyond Steve's relayed words of 09:55 ("as soon as a Sign-in takes place our HPAM application ... is responsible for communicating with Azure universal Print and checking its Registered Printers and if any Pull jobs are ready ... and then our HPAM app ... will grab the IPP job from the Portal an start printing"). Which port HPAM delivers on, whether it fetches by Print-URI or pushes, and how it identifies the user: UNMEASURED.
- The sizes and the 4-5 day elapsed figure: DERIVED estimates.

## 8. Planner's own notes
- Accidental read: a `find` for `BACKLOG.md` under the project matched a file under `1_Project_Definition/Source_Documents/` (a vendored repository's `BACKLOG.md`) and printed its line count and four `grep -c` counts (all 0). No line of it was printed or read. The project's own `BACKLOG.md` at the project root was then used.
- Nothing written outside this folder and `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s368/d2527/` (the tarball and its extraction). No git write, no device, tenant, Azure, Jira or browser call; GitHub GETs only; Microsoft Learn pages fetched read-only.

# B2988 OXPd_2 lane sweep (read only)

Date: Thu 10 Dec 2026 19:40 AEDT (printed by `date`). Main by ls-remote: 748838dba921101192701f526f1c7b26a184d71e. BACKLOG.md is at the project root (not in 1_Project_Definition). Items counted by regex `^N. - [ ]`.

TOTAL OPEN: 239 (483 numbered, 244 ticked). STARTABLE 138 | NEEDS-RULING 45 | NEEDS-DEVICE 24 | HELD 9 | BLOCKED-BY-RESTYLE 18 | DONE-BUT-OPEN 5 (sum 239).

Method limits: classed from each item title, Where and Why-deferred lines, not the full body. Restyle owned paths = 44 lines of .tools/b2979a-x428/gate/owned_x428.txt (Panel/*, PanelRoutes.cs, ServerHost.cs, Server/README.md, SuiteHostOptions.cs, Panel* tests incl. Hub PhoneSignInPageTests). I could not cat-file main in the project repo (its fetch is stale at 6e2629b); main checked in the x428 clone, read-only.

## DONE-BUT-OPEN (cite on main 748838db, unticked) (5)
#424 | The operator verbs' summary and the Server REA | Oxpd1OnboardAgentVerb.cs:18-22 on main now says one-line plus one more
#456 | Action route cells: no cell pins that the sign | ActionEndpointTests.cs:427 N13; #288 subject pins verify-before-parse (confirm)
#457 | OXPd 1.9 Action and Security services: the con | Oxpd1ActionNames.cs:4; contracts/oxpd1/README.md:24; #284 read-back cells
#458 | OXPd 1.x contracts after the 1.9 files: the RE | contracts/oxpd1/README.md:8-10 cites 1.9.0 jar
#483 | Security README: lines 40 to 43 name only the  | Security/README.md ~38-41 names xmlns in attribute values

## HELD (9)
#1 | The bundle tool (HP's SPU) in the pipeline, an | HP tool, HP support closed
#2 | The SHA-256 fingerprint of the real SDK develo | HP CA file
#103 | First-run step 3 (the upload and delete of the | HP question
#159 | Server: a serial's hash is held in memory unti | OXPd2-only callbacks
#207 | The landing of pull request 80 (the OXPd 1.x c | C-375: no accessories path
#255 | The landing of pull request 113 (the OXPd 1.x  | C-375
#258 | Requirement on the host slice of the card path | C-375
#265 | The landing of pull request 120 (the OXPd 1.x  | C-375
#435 | The OXPd 2 inbound callback handler accepts on | 12-09 OXPd2-only ruling

## BLOCKED-BY-RESTYLE (touches owned files) (18)
#222 | The landing of pull request 86 (the panel page | panel pages
#238 | The landing of pull request 98 (the panel's Te | Teams pages tests
#239 | The landing of pull request 99 (the panel's Sh | SharePoint pages tests
#242 | The landing of pull request 100 (the panel's M | Mailflow pages tests
#244 | The landing of pull request 103 (cells for the | page tests
#249 | The landing of pull request 107 (cells for the | OneDrive pages tests
#280 | Panel shell (after pull request 131): the land | PanelStyle/Shell
#303 | Universal Print pick page (after pull request  | HeldJobsPage+tests
#314 | Universal Print settings and registration page | UP pages+PanelRoutes
#324 | Panel common option pages (after pull request  | host routes
#367 | Universal Print release, the host's half of ow | host wiring
#439 | Server README: the cross-site POST gap of the  | Server/README.md
#465 | Panel hub README: the phone sign-in's printer  | Hub tests
#468 | Panel script: no test in CI executes the panel | PanelAssets.cs
#469 | Test browser model: `BrowserDisabled` reads a  | PhoneSignInPageTests
#470 | Panel script and its test model: class tokens  | PanelAssets.cs
#471 | Doc lines over 120 characters in the phone sig | Panel README, Hub
#472 | Universal Print pick page: a row's Print butto | UP layout+tests

## NEEDS-RULING (who: question) (45)
#10 | The test framework brings a telemetry extensio | Tuesday: pick test framework
#12 | The repository rules read lines, not YAML | Tuesday: allow a YAML parser?
#13 | Whether a newer .NET 10 SDK patch than `10.0.4 | Tuesday: place newer SDK?
#15 | No check is required by a repository setting | Kam: required check on ruleset
#16 | The secret scanner's own limits | Tuesday: scanner decision
#18 | Whether hosted minutes on this private reposit | Kam: org billing
#24 | The workflow language is not analysed by code  | org owner: code scanning
#25 | The standing review rule for pipeline and buil | Tuesday: rules file
#26 | The launcher does not export the dotnet home a | Tuesday: launcher text
#28 | The lane branch is still on the origin | Tuesday: remove old ref
#29 | Four Jira Task texts name no requirement row | Tuesday: Jira texts
#31 | Corrections proposed by the two source reads o | Tuesday: A12 corrections
#38 | Open questions for the product owner that are  | Kam: questions to OXPD2-1
#226 | The product owner's OXPd 1.x Development Feedb | Kam: feedback v1.1 points
#283 | The M577 CA-certificate run (2026-12-02): its  | Tuesday: run record
#352 | Table tool of the M577 scan profile run (seen  | Tuesday: his tools
#357 | VM tool vm2659.py of the mock server VM's move | Tuesday: his tools
#359 | Records tool of the records pass of 2026-12-05 | Tuesday: his tools
#360 | Azure CLI's own files after the Microsoft sign | Tuesday: az files = credentials
#382 | Microsoft sign-in from the M577 panel (seen at | Kam: sign-in at panel
#383 | Panel screen time-outs (the product owner's wo | Kam: screen time-outs design
#384 | Panel entry page (the product owner's words of | Kam: entry page
#389 | Panel key enrolment for every device after pul | Kam: per-device panel key design
#390 | Panel key after pull request 214 (C-331): the  | Kam: key issue design
#392 | Universal Print auto release store after pull  | Kam: UP release store design
#420 | Phone sign-in at the M577: Microsoft refused t | Kam/tenant: MS refused account
#421 | The phone sign-in page reloads itself every 5  | Kam: phone page flicker fix shape
#422 | The phone sign-in page's QR code opens login.m | Kam: QR host AADSTS
#423 | The coordinator's CodeQL wait tool reads the s | Tuesday: his CodeQL tool
#427 | QUESTION: the ID token's issuer is compared on | Kam: issuer compare question
#431 | The OXPd 2 contract generator's one-arm anyOf  | Kam: one-arm anyOf reading
#440 | Attack vector, phone link: a phished link, the | Kam: 1-in-3 number match
#441 | Attack vector, agent self-test: the test brows | Kam: agent self-test
#442 | Attack vector, QR code: a lookalike host or a  | Kam: install-guide answer
#443 | Attack vector, shared printer: the next person | Kam: shared printer design
#444 | Attack vector, agent self-test: the test brows | Kam: agent self-test
#445 | Attack vector, agent self-test: the agent-held | Kam: agent-held code
#446 | Attack vector, phone link: a bystander spends  | Kam: bystander pick design
#447 | Attack vector, printer browser: the panel page | Kam: CSP hardening
#448 | Attack vector, agent sign-in: unauthenticated  | Kam: agent start design
#449 | Attack vector, test app registration: public c | Kam: tenant change
#450 | Attack vector, panel entry: the token path is  | Kam: cross-site refusal design
#467 | Panel pages: a tap made before the panel scrip | Kam: tap-guard design
#473 | Phone sign-in number match: a POST with no `pi | Kam: pick behaviour
#474 | Panel session cookie: a bearer value with no d | Kam: cookie binding design

## NEEDS-DEVICE (printer, tenant, Azure or a person) (24)
#5 | The container image has never been built on th | needs docker
#6 | The Windows leg has never been run on this mac | needs Windows
#8 | A first launch of `Launch_Claude.command` by a | Kam launches
#30 | What no review measured | machine/capture
#32 | Two facts from the source read of the SDK fold | printer/simulator
#115 | OP-20, narrowed: the tenant test for an item i | test tenant
#166 | The mock client's Azure foundation, built on 2 | Azure foundation
#219 | Server VM template: what must exist or be meas | VM deploy
#223 | The landing of pull request 87 (the server VM  | VM deploy
#230 | The mock client server's first deploy on 2026- | VM boot
#231 | The mock client server's certificate from the  | VM cert
#232 | The mock client's certificate authority, made  | Kam ceremony
#235 | Step S4 of the lab connector plan on 2026-11-3 | Relay/azbridge
#240 | The lab connector's identity and its azbridge  | lab Mac Azure
#241 | The mock Relay's public endpoint opened for on | Relay
#284 | The next M577 button test (with the device run | M577 button
#316 | Two device records kept on the lab M577 after  | M577 records
#323 | Panel PDF protection page (after pull request  | printer browser
#335 | The product owner's action (his ruling of 2026 | M577+Kam
#358 | Mock server VM's data disk (seen at its move o | VM clean-up
#406 | The upload result page's count line and its tw | M577
#430 | The phone link QR's whole-pixel module holds o | real host+device
#475 | Walk-away at the printer: whether the next per | printer
#482 | Phone sign-in device tests: the forwarder's 3- | device session

## STARTABLE (138) in lanes sharing no files, ranked for 1.9 first
1. Lane A Action+Security agents. Items [461,477,478,479,480,481,270,196,243,245]. Dirs: src/Datasec.Suite.Adapters.Oxpd1.Agents/{Action,Security}; tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests. Slot: project build; heavy slot only for the closing whole-solution test. 1.9 link: 1.9 card tap (C-375) rides this route. Quote: Action endpoint cells/comments: "N20 name overclaims", catch list at Oxpd1ActionEndpoint.cs:187.
2. Lane F Build and CI python. Items [14,17,20,21,27,50,130,274,35,56]. Dirs: build/{release_guard,repo_rules,squash_scan}.py; .github/workflows. Slot: no dotnet slot; hosted CI after push. 1.9 link: release gate before any 1.9 build ships. Quote: release guard has no release mode; G4 route text.
3. Lane B Phone sign-in server. Items [433,437,438,462,463,464,466,426,229,250,259]. Dirs: src/Datasec.Suite.Server/Oxpd1/{PanelPhoneSignIn,AgentHandlers,PhoneLink}.cs; tests/Datasec.Suite.Server.Tests/PanelPhone*, Oxpd1/*. Slot: HEAVY (Server.Tests). 1.9 link: phone passkey test Dec 10/15 depends. Quote: TryHold/TryPick races, null-host cells, 300 s timeout.
4. Lane C Operator verbs, onboarding. Items [425,429,432,415,310,356]. Dirs: src/Datasec.Suite.Server/Oxpd1/*Verb.cs; src/Datasec.Suite.Onboarding; tests/.../Server.Tests/Oxpd1; tests/Datasec.Suite.Lab.Tests/Print. Slot: HEAVY (Server.Tests) except 432 text. 1.9 link: M577 first-run ops. Quote: OV08 mutants, owed line on StoppedUnknown, device-option cells.
5. Lane D Server panel routes beside the restyle. Items [364,403,261,266,256,252,246,200,173]. Dirs: src/Datasec.Suite.Server/Panel/{SharePointRoutes,ScanRoutes,PanelSessions,UniversalPrintRoutes}.cs not PanelRoutes.cs; tests Server.Tests excluding the 3 owned Panel*Cell files. Slot: HEAVY. 1.9 link: scan upload path. Quote: scan/print routes: result texts, handle strings.
6. Lane G Docs and registers. Items [385,459,476,374,67]. Dirs: 1_Project_Definition/{Design,Registers}; READMEs outside owned. Slot: text only, none. 1.9 link: none. Quote: doc 02 drift vs code.
7. Lane H Graph app modules. Items [275,277,212,202,203,205,257,264,295,302,171,191,215,213,184,180,178,189,193,169,132]. Dirs: src/Datasec.Suite.{Mailflow,SharePoint,Teams,OneDrive,UniversalPrint,Identity.Entra}; their tests (not Panel). Slot: HEAVY per module. 1.9 link: Christmas app parity. Quote: reconcile double-send, upload piece refusal.
8. Lane I OXPd 1.x client and Lab. Items [85,155,125,128,139,144,147,151,154,158,160,172,176,183,187,194,209,217,225,251,260]. Dirs: src/Datasec.Suite.Adapters.Oxpd1, src/Datasec.Suite.Lab, DeviceToken client. Slot: HEAVY. 1.9 link: 1.8 write path. Quote: read time-out narrowing, masked id.
9. Lane E Test hardening, flaky cells. Items [436,267,289,292,247,307,326,164,248,237,234,228,227]. Dirs: tests/Datasec.Suite.{Contracts,Lab,Server}.Tests (non-Panel). Slot: HEAVY, load-sensitive: run alone. 1.9 link: hosted CI reliability. Quote: 120 s-bound cells W11, R07, S12; N11 comment.
10. Lane R Records lane. Items [33,34,36,37,39,40,41,42,43,44,46,49,57,72,73,76,78,86,91,97,104,105,123,162,165,167,174,220,233,236,400,434]. Dirs: 1_Project_Definition/Briefs STATUS, BACKLOG.md, READMEs of landed libs. Slot: text only, none. 1.9 link: none: file or close "not yet filed" lists. Quote: "none is a breach today by the reader's grading".

Heavy-slot lanes: A (final gate), B, C, D, E, H, I. No-slot lanes: F (python), G and R (text), C-432 text. Only one heavy lane at a time; B and D both touch Server.Tests, so run them in turn. Start tonight: A first, F and G beside it (no slot).

Per-item quotes are given for non-STARTABLE classes only (15 KB cap); STARTABLE items are listed by number per lane.

## Questions for Tuesday (default)
1. Records lane R is 32 "not yet filed" lists with no code: file as one text pass or skip? Default: one pass, last.
2. Mark 424,456,457,458,483 ticked? Default: yes after a records seat reads them.
3. Lane A touches code the 1.9 sign-in switch (after Fri 18) will use; no wiring into routes before the floor (C-376). Default: cells and comments only.
4. Lanes B and D both run Server.Tests: one heavy slot each in turn. Default: B first.

SWEEP B2988: DONE

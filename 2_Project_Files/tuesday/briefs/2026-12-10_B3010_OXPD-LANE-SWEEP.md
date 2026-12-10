# B3010 OXPd_2 lane sweep (read only; replaces B2988)

Date: Thu 10 Dec 2026 23:57:35 AEDT (printed by `date`). Main by ls-remote: 087be3f3ba9b8251d806ed97f546a18bd657afbf (PRs 289 restyle, 290, 291 merged; PR list: only 292 open). BACKLOG.md is at the project root (not in 1_Project_Definition). Items counted by regex `^N. - [ ]` on the file as it is now.

TOTAL OPEN: 242 (496 numbered). STARTABLE 139 | NEEDS-RULING 45 | NEEDS-DEVICE 27 | HELD 9 | BLOCKED-IN-FLIGHT 20 | DONE-BUT-OPEN 2 (sum 242). Since B2988: 10 closed (385,424,426,457,458,477-481), 13 new (484-496). The old BLOCKED-BY-RESTYLE class (18) is gone: PR 289 merged, so 15 of them are STARTABLE and 3 (439,469,471) are now blocked by PR 292 instead.

Method limits: classed from title, Where, Symptom heads, not the whole body; 140 STARTABLE items are listed by number per lane, quotes only for lane heads and non-startable rows (16 KB cap). Items naming X442/PR 292 files were moved to BLOCKED-IN-FLIGHT; items whose Where I could not read in full may hide an overlap, so a kit's Step 0 re-reads its item against main. No whole-body check of each ruling: NEEDS-RULING rows are carried from B2988 (still open, none answered in C-386..C-388, which are the 20:16 look approval, the Action fix-round yes and the pace word).

In flight: PR 292 (10 files: Entra/EntraSignIn.cs + EntraTests.cs; Server/Oxpd1/{AgentHandlers,PanelPhoneSignIn,PhoneLink,PhoneLinkRoutes}.cs; Server/README.md; Server.Tests PanelPhoneMatchCell/PanelPhoneSignInCell/PhoneLinkRouteCell tests). X442 (a47cf0a7, 9 files: AdminApi/UniversalPrint/README.md, Identity/README.md, OneDrive/{MyDriveFiles.cs,README.md}, SharePoint/{README.md,SharePointBrowser.cs}, tests AdminApi DeviceTokenMessagesTests, Identity EnrolTests, OneDrive FileTests); gets a words-only README fix next. Also left over by X442 (B3004 report, verdicts A/B): 169 download time-out cell (needs an async fake in FileFake.cs, own kit H3), 132 MyDriveBrowser.cs:12 summary, 193 dot-ending ids (C-122 rule, not code), 191 retry set and first-service-run lists, 205 later slices, 169 allocation (needs a measurement).

## DONE-BUT-OPEN (2)
#456 | Action route cells: no cell pins that the signatur | ActionEndpointTests.cs:427-439 N13 asserts calls
#483 | Security README: lines 40 to 43 name only the Body | Security/README.md:40-41 names xmlns in attribut

## BLOCKED-IN-FLIGHT (20)
#72 | Identity service card store after its landing: wha | X442: Identity/README.md
#132 | The landing of pull request 50 (the OneDrive modul | X442: OneDrive README (left after: MyDriveBrowse
#169 | The landing of pull request 61 (the OneDrive modul | X442: MyDriveFiles/FileTests (left: download tim
#191 | The landing of pull request 73 (the Universal Prin | X442: UP README (left: retry set, item 186)
#193 | The landing of pull request 74 (the second round o | X442: SharePointBrowser.cs/README (left: item 18
#202 | The landing of pull request 78 (the Graph layer's  | X442: Identity EnrolTests/README
#203 | Universal Print registration: a certificate the co | X442: DeviceTokenMessagesTests/UP README
#205 | The landing of pull request 79 (the Universal Prin | X442: UP README/tests
#433 | The phone entry's two null-host branches have no c | PR 292: PanelPhoneSignIn.cs
#434 | The phone entry's look at a link reads its state a | PR 292: PanelPhoneSignIn.cs
#437 | Phone link callback: two callbacks with the same s | PR 292: PhoneLinkRoutes.cs/PhoneLink.cs
#438 | Phone link Sign in: no cell pins that Entra's star | PR 292: PanelPhoneSignIn.cs
#439 | Server README: the cross-site POST gap of the phon | PR 292: Server/README.md
#462 | Sign-in agent handler: the session's idle timeout  | PR 292: AgentHandlers.cs
#463 | Phone sign-in pick: the printer's pick reads the l | PR 292: PanelPhoneSignIn.cs
#464 | Phone sign-in pick: a matched entry whose code is  | PR 292: PanelPhoneSignIn.cs
#466 | Phone sign-in number match: a Cancel tapped while  | PR 292: PanelPhoneSignIn.cs
#469 | Test browser model: BrowserDisabled reads a quoted | PR 292 tests (PanelPhone*CellTests) 
#471 | Doc lines over 120 characters in the phone sign-in | PR 292: PanelPhoneSignIn.cs line 483
#496 | Phone sign-in: an expired phone link keeps its pen | PR 292 file PanelPhoneSignIn.cs/PhoneLink.cs

## HELD (9)
#1 | The bundle tool (HP's SPU) in the pipeline, and a  | HP tool, HP support closed
#2 | The SHA-256 fingerprint of the real SDK developmen | HP CA file
#103 | First-run step 3 (the upload and delete of the dev | HP question
#159 | Server: a serial's hash is held in memory until th | OXPd2-only callbacks
#207 | The landing of pull request 80 (the OXPd 1.x card  | C-375: no accessories path
#255 | The landing of pull request 113 (the OXPd 1.x card | C-375
#258 | Requirement on the host slice of the card path, be | C-375
#265 | The landing of pull request 120 (the OXPd 1.x card | C-375
#435 | The OXPd 2 inbound callback handler accepts only a | 12-09 OXPd2-only ruling

## NEEDS-DEVICE (27)
#5 | The container image has never been built on this m | needs docker
#6 | The Windows leg has never been run on this machine | needs Windows
#8 | A first launch of Launch_Claude.command by a perso | Kam launches
#30 | What no review measured | machine/capture
#32 | Two facts from the source read of the SDK folder t | printer/simulator
#115 | OP-20, narrowed: the tenant test for an item in My | test tenant
#166 | The mock client's Azure foundation, built on 2026- | Azure foundation
#219 | Server VM template: what must exist or be measured | VM deploy
#223 | The landing of pull request 87 (the server VM lane | VM deploy
#230 | The mock client server's first deploy on 2026-11-3 | VM boot
#231 | The mock client server's certificate from the mock | VM cert
#232 | The mock client's certificate authority, made on 2 | Kam ceremony
#235 | Step S4 of the lab connector plan on 2026-11-30 (t | Relay/azbridge
#240 | The lab connector's identity and its azbridge prog | lab Mac Azure
#241 | The mock Relay's public endpoint opened for one ad | Relay
#284 | The next M577 button test (with the device run of  | M577 button
#316 | Two device records kept on the lab M577 after the  | M577 records
#323 | Panel PDF protection page (after pull request 180) | printer browser
#335 | The product owner's action (his ruling of 2026-12- | M577+Kam
#356 | Server store record entra/client-secret (seen at t | record on the mock server VM (Azure, oxpd2-dev-r
#358 | Mock server VM's data disk (seen at its move of 20 | VM clean-up
#406 | The upload result page's count line and its two ne | M577
#430 | The phone link QR's whole-pixel module holds only  | real host+device
#475 | Walk-away at the printer: whether the next person  | printer
#482 | Phone sign-in device tests: the forwarder's 3-minu | device session
#484 | Panel restyle: the printer test waits for the prod | Kam approved look (C-386); printer test + lab re
#487 | Panel at 800x600: a 40 px empty band below the fra | whether the printer draws the band UNMEASURED; p

## NEEDS-RULING (45)
#10 | The test framework brings a telemetry extension as | Tuesday: pick test framework
#12 | The repository rules read lines, not YAML | Tuesday: allow a YAML parser?
#13 | Whether a newer .NET 10 SDK patch than 10.0.404 ex | Tuesday: place newer SDK?
#15 | No check is required by a repository setting | Kam: required check on ruleset
#16 | The secret scanner's own limits | Tuesday: scanner decision
#18 | Whether hosted minutes on this private repository  | Kam: org billing
#24 | The workflow language is not analysed by code scan | org owner: code scanning
#25 | The standing review rule for pipeline and build fi | Tuesday: rules file
#26 | The launcher does not export the dotnet home and p | Tuesday: launcher text
#28 | The lane branch is still on the origin | Tuesday: remove old ref
#29 | Four Jira Task texts name no requirement row | Tuesday: Jira texts
#31 | Corrections proposed by the two source reads of th | Tuesday: A12 corrections
#38 | Open questions for the product owner that are not  | Kam: questions to OXPD2-1
#226 | The product owner's OXPd 1.x Development Feedback  | Kam: feedback v1.1 points
#283 | The M577 CA-certificate run (2026-12-02): its reco | Tuesday: run record
#352 | Table tool of the M577 scan profile run (seen at t | Tuesday: his tools
#357 | VM tool vm2659.py of the mock server VM's move of  | Tuesday: his tools
#359 | Records tool of the records pass of 2026-12-05 (C- | Tuesday: his tools
#360 | Azure CLI's own files after the Microsoft sign-in' | Tuesday: az files = credentials
#382 | Microsoft sign-in from the M577 panel (seen at the | Kam: sign-in at panel
#383 | Panel screen time-outs (the product owner's words  | Kam: screen time-outs design
#384 | Panel entry page (the product owner's words of 202 | Kam: entry page
#389 | Panel key enrolment for every device after pull re | Kam: per-device panel key design
#390 | Panel key after pull request 214 (C-331): the key  | Kam: key issue design
#392 | Universal Print auto release store after pull requ | Kam: UP release store design
#420 | Phone sign-in at the M577: Microsoft refused the t | Kam/tenant: MS refused account
#421 | The phone sign-in page reloads itself every 5 s wh | Kam: phone page flicker fix shape
#422 | The phone sign-in page's QR code opens login.micro | Kam: QR host AADSTS
#423 | The coordinator's CodeQL wait tool reads the summa | Tuesday: his CodeQL tool
#427 | QUESTION: the ID token's issuer is compared on the | Kam: issuer compare question
#431 | The OXPd 2 contract generator's one-arm anyOf rule | Kam: one-arm anyOf reading
#440 | Attack vector, phone link: a phished link, then a  | Kam: 1-in-3 number match
#441 | Attack vector, agent self-test: the test browser s | Kam: agent self-test
#442 | Attack vector, QR code: a lookalike host or a stic | Kam: install-guide answer
#443 | Attack vector, shared printer: the next person inh | Kam: shared printer design
#444 | Attack vector, agent self-test: the test browser f | Kam: agent self-test
#445 | Attack vector, agent self-test: the agent-held cod | Kam: agent-held code
#446 | Attack vector, phone link: a bystander spends the  | Kam: bystander pick design
#447 | Attack vector, printer browser: the panel pages ar | Kam: CSP hardening
#448 | Attack vector, agent sign-in: unauthenticated star | Kam: agent start design
#449 | Attack vector, test app registration: public clien | Kam: tenant change
#450 | Attack vector, panel entry: the token path is a be | Kam: cross-site refusal design
#467 | Panel pages: a tap made before the panel script ha | Kam: tap-guard design
#473 | Phone sign-in number match: a POST with no pick fi | Kam: pick behaviour
#474 | Panel session cookie: a bearer value with no devic | Kam: cookie binding design

## STARTABLE (139) in lanes sharing no files, ranked
Rank key: the morning printer session / apps end to end, then 1.9, then the rest. "Heavy" = whole-solution build/test.
1. Lane P Panel follow-ups (restyle landed). Items [485,486,488,489,222,238,239,242,244,249,280,303,465,468,470,472,400,324]. Dirs: src/Datasec.Suite.Panel/** and tests/Datasec.Suite.Panel*.Tests (all Panel test projects). Not Server. Slot: project build of Panel projects, heavy only for the closing whole-solution test. Why first: 488 "the left rail links the apps that are switched off for the session, and a tap on one gets 403" (PanelShell.cs:61-79), 486 UP tile drawn lt-off, 485 empty 64 px strip on the four signed-out pages (StatePage.cs:108): all show on the printer tomorrow. 489 PB01 does not fit-check the launcher or the rail.
2. Lane A Action+Security agents. Items [461,490,491,492,493,494,495,270,196]. Dirs: src/Datasec.Suite.Adapters.Oxpd1.Agents/{Action,Security,Callbacks}; tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests. Slot: project build; heavy only for the closing test. 1.9: the card-tap route (C-375). Cells and comments only, no route wiring (C-376). 490: "two mutants of its filter survive".
3. Lane F Build and CI python. Items [14,17,20,21,27,50,130,274,234]. Dirs: build/{release_guard,repo_rules,squash_scan}.py, build/tests, .github/workflows/ci.yml. Slot: none (python, hosted CI after push). 1.9: release gate before a 1.9 build ships. Quote 14: "The release guard has no release mode".
4. Lane S Server panel routes (not phone). Items [364,403,415,261,266,256,252,246,200,173,314,367]. Dirs: src/Datasec.Suite.Server/{Panel/*,Composition/*} except the PR 292 files; UniversalPrint/Release/JobMap.cs (367); tests/Datasec.Suite.Server.Tests excluding PanelPhone*/PhoneLink*. Slot: HEAVY (Server.Tests). Use: scan/print end to end. Must wait for PR 292 if it touches Server.Tests cells it also edits.
5. Lane C Operator verbs and onboarding. Items [425,429,310,432,229,250,259]. Dirs: src/Datasec.Suite.Server/Oxpd1/*Verb.cs, src/Datasec.Suite.Onboarding, tests/Datasec.Suite.Onboarding.Tests, tests/Datasec.Suite.Lab.Tests/Print. Slot: HEAVY except 432 text. M577 first-run ops.
6. Lane I OXPd 1.x client and Lab. Items [85,125,128,139,144,147,151,154,155,158,160,172,176,183,187,194,209,217,225,243,245,251,260,105]. Dirs: src/Datasec.Suite.Adapters.Oxpd1, src/Datasec.Suite.Lab, tests for both. Slot: HEAVY. 1.8 write path.
7. Lane H Graph modules outside X442 files. Items [275,277,212,257,264,171,227,295,302,178,180,184,189,213,215]. Dirs: src/Datasec.Suite.{Mailflow,Teams,SharePoint (not README/SharePointBrowser.cs),Identity.Entra (not EntraSignIn.cs/EntraTests.cs)}; their tests. Slot: HEAVY per module. Christmas app parity. Hold 227/171/295/302 until PR 292 lands if they touch the two Entra files.
8. Lane E Test hardening. Items [436,267,289,292,247,307,326,164,248,237,228]. Dirs: tests/Datasec.Suite.{Contracts,Lab,Server}.Tests non-Phone. Slot: HEAVY, load-sensitive: run alone, so last.
9. Lane G Docs and registers. Items [459,476,374]. Dirs: 1_Project_Definition/Design/02_architecture.md, Mailflow/README.md. Slot: none.
10. Lane R Records. Items [33,34,35,36,37,39,40,41,42,43,44,46,49,56,57,67,73,76,78,86,91,97,104,123,162,165,167,174,220,233,236]. Dirs: BACKLOG.md and Briefs STATUS only (text; one seat, since all edit BACKLOG.md). Slot: none. Lowest rank.
Overlaps: P and S are disjoint by directory; S, C, I, E and H are all heavy and sharing Server.Tests/Lab.Tests, so run one heavy lane at a time (the single slot). No-slot lanes (F, G, R) run beside any heavy lane. R is the only BACKLOG.md writer.

## Recommend: draft kits now for
1. Lane P (morning printer session: rail, UP tile, state frame, fit check). 2. Lane A (1.9 card tap cells; 490 mutants). 3. Lane F (no heavy slot, runs beside P).
Next: Lane S after PR 292 lands; Lane H part 3 (X442 leftovers) after X442.

## Questions for Tuesday (default)
1. Lane P: may it touch the launcher UP tile (486, cause UNMEASURED) before a device run shows why? Default: yes, measure by program first, fix only if the cause is in the repo.
2. Mark 456 and 483 ticked, and 424,457,458 are already closed? Default: yes, one records seat.
3. Lane A: cells and comments only, no wiring before C-376's floor. Default: yes.
4. Lanes P and F in parallel, one heavy lane at a time after. Default: P first for the slot.
5. 487 (40 px band at 800x600) and 484: wait for the printer session. Default: yes.


SWEEP B3010: DONE

STARTABLE LANES: 4 now (RG, LAB, ONB, PNL), each disjoint from X490, PR 319 (merged), T1, C1 and each other; 2 more QUEUED (OX1 after T1, AGT after C1); 22 of 242 open items STARTABLE (9 of them already T1/C1)

# B3117: OXPd_2 BACKLOG wide sweep (read-only), for Tuesday s569, Sat 2026-12-12 02:27-02:40 AEDT

Abbreviations: `<P>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `BL` = `<P>/BACKLOG.md` (the file is at the project root, not `1_Project_Definition/`; 4239 lines, sha256 `1d53f7d0...7ef7d04e`, unchanged between 02:27 and 02:33); `GET` = `gh api -X GET` with `GH_CONFIG_DIR=<P>/4_Credentials/.gh-config`, repo `datasecau/OXPd_2`; `TAR` = the tarball of `16066f1a7907f116d255acfae6a6fecd4f98d05f` (GET, 02:28), read in memory by `python3 -I`. **Main measured**: `16066f1a...` at 02:27:48; at 02:33:30 main = `fc48e96ccb54ed68b75d74865a403fe4208135c8` = PR 319's merge_commit_sha (GET `pulls/319`: closed, merged). GET `compare/16066f1a...fc48e96c`: ahead_by 1, and its 12 files equal PR 319's 12 files (`diff` of the sorted lists, empty). So every anchor below that is not one of those 12 files reads the same at `fc48e96c`. Open PRs at 02:33: 0.

## H0. Count and method
- Open items: `/usr/bin/grep -i -c -E '^[0-9]+\. - \[ \]' BL` = **242**; control `'^[0-9]+\. - \[x\]'` = 279; all numbered items 521 = 242 + 279 (B3108's 242 / 521 agree). A loose `- \[.\]` count with any indent reads 4 (the item lines carry an `N. ` prefix; that is why the anchored form is used).
- Each open item was parsed by program (title, Where, Why deferred, Fix shape, Closed-in-part and Evidence notes). Every item's Where and Why were read; full bodies (cut at 1.5-2.6 KB) of 14, 20, 85, 155, 222, 228, 229, 238, 239, 242-245, 249, 251, 259, 260, 267, 270, 274, 307, 403, 430, 432, 436, 468, 469, 497, 500, 501; Why/Evidence of 171, 227, 250, 277, 292, 295, 302, 427. Items 502-521 carry B3108's verdicts, updated for PR 319's merge.
- Categories are the commission's five plus three I needed, named as a deviation: **C** COORDINATOR (the coordinator's tools, rules, runbook, Jira, branches, staging: no repository lane), **L** LATER (owed to a change that does not exist yet; nothing to do now), **U** NOT READ (a landing's record bundle whose points were not read one by one).

## Totals (by program over all 242; missing 0, extra 0)
STARTABLE 22 | HELD 79 | KAM 68 | DONE-LOOKING 9 | OXPD2-ONLY 6 | C 17 | L 3 | U (not read) 38.

---

## LANES (STARTABLE), ranked by Christmas-working-copy value, then lightness
Disjointness was checked BY PROGRAM (`scratchpad/py/disjoint.py`): each lane's OWNED paths and test projects against X490's 13 paths (my list's `LC_ALL=C sort | shasum -a 256` = `eafc074a...ce651f`, equal to kit B3111A R0), Server.Tests, PR 319's 12 files and UniversalPrint.Tests, T1 and C1 as B3108 proposes them, and each other. Planted control (a lane holding `ServerHost.cs` and a PR 319 test file): FIRED on X490 (path + Server.Tests) and PR 319. Every OWNED path exists at main (0 `NOT AT MAIN`). Result: RG, LAB, ONB, PNL share nothing with anything; OX1 shares Adapters.Oxpd1.Tests with T1; AGT shares Adapters.Oxpd1.Agents.Tests with C1.

### 1. RG: the release guard (items 501, 274) - STARTABLE NOW
FOUND
- 501: `build/release_guard.py:367` `member_data = archive.read(member)`, `:371` counts only those bytes (re-read in TAR): a ZIP member whose declared size understates its stream hides the rest. Fix shape in the item: after `archive.read`, require the decompressor reached the end of its stream and consumed compress_size, else G3.
- 274 (Minor F1, F2 of PR 127's review): G4 fires only on `/oxpd2/` with both slashes; the upload case in `build/tests/test_oxpd1_edition.py` (lines 109-116 by the item) is met by any earlier release-mode guard whatever folder it judges. F3-F5 are recorded limits, not owed.
- Christmas value: this guard judges the OXPd 1.x edition's published folders (`ci.yml:87` `release_guard.py out/linux-oxpd1 --edition oxpd1`, `:120` the Windows one). Kam: none. Generation: the 1.x edition.
- OWNED: `build/release_guard.py`, `build/tests/test_release_guard.py`, `build/tests/test_oxpd1_edition.py`. Test: python `build/tests` only; no dotnet project, so no heavy slot. `ci.yml` is NOT owned (H0 of B3108: X490's hosted step depends on it).
- Coupling: added python cells change the hosted unit count; X490 Step 7 passes `--unit 168 --floor 168`. If RG lands first, X490's main-moved rule re-reads the counts from that main's push run. Item 130 (the release guard's records bundle, PR 49) has the same paths; its points are NOT read: the drafter reads them.
TESTED: TAR lines 364-372 of the guard; ci.yml guard lines by TAR grep (4 hits, plus 1 sha256 line); `test_pipeline_controls.py` names the guard only in two fixture strings (:149-150), so it does not fingerprint it.

### 2. LAB: the lab tool's timing cells (items 267, 292 R07 half, 260 point 1, 250 point 4, 228) - STARTABLE NOW
FOUND
- R07 (`tests/Datasec.Suite.Lab.Tests/Print/PrintTests.cs:120-129`, re-read): the bound is now 10 s (PR 139, the comment at :124-126) and the guard 120 s (PR 172, item 292 Evidence), but the count still reads after a time bound; sighted red at least 5 times under load (267 Evidence). Owed: a wait on the stub's own signal, a clock seam in the Lab command (292: "a product change").
- V04 (`tests/Datasec.Suite.Lab.Tests/Oxpd1/Oxpd1WriteTests.cs:137`, its 10 s wall bound at :25, re-read): "a clock for the Lab command is a separate lane" (260 point 1; 250 point 4). V04 is one of class 204's RECORDED flaky reds in every whole run (kit B3111A HEAVY): fixing it removes a recurring noise from every lane's chain to Christmas.
- 228: `tests/Datasec.Suite.Lab.Tests/Oxpd1/LabPipe.cs`, the release and writer open the pipe for writing and can wait for ever on an already-red row.
- Not in the server: `src/Datasec.Suite.Server/Datasec.Suite.Server.csproj` has 17 ProjectReferences and none is Lab (TAR grep), so no Server.Tests build is triggered.
- OWNED (proposed): `src/Datasec.Suite.Lab/Commands/Print/PrintCommand.cs`, `.../Print/README.md`, `src/Datasec.Suite.Lab/Commands/Oxpd1/Oxpd1Command.cs`, `.../Oxpd1/README.md`, `tests/Datasec.Suite.Lab.Tests/Print/PrintTests.cs`, `.../Print/PrintStub.cs`, `tests/Datasec.Suite.Lab.Tests/Oxpd1/Oxpd1WriteTests.cs`, `.../Oxpd1/Oxpd1Stub.cs`, `.../Oxpd1/LabPipe.cs`. Test project: Lab.Tests (heavy slot). Kam: none (no device run: stubs only).
- Bundles 105, 154, 158 (Lab) have overlapping paths; their points are NOT read: the drafter reads them before widening OWNED.

### 3. ONB: onboarding engine cells, tests only (items 229, 259 points 1-2) - STARTABLE NOW
FOUND
- 229: the checks before a write and before an undo step (`src/Datasec.Suite.Onboarding/Oxpd1Onboarder.cs:74`, `:132`, re-read) and a remove that throws in the undo "are driven by no test". At main the cell names hold `B10_add_that_throws`, `B11_cancellation_during_an_add`, `U06_cancellation_during_a_remove` (TAR grep of `public async Task` lines for cancel|throw in OnboardTests.cs and UndoTests.cs: those 3 only), so cancellation *during* a call is covered; between calls and a throwing remove in the undo look open: the drafter confirms with a mutant per check.
- 259: QB16's control row differs from its refused row in two places (point 1); QB15's white-space row reaching the binding as text is by reading, a mutant owed (point 2).
- OUT: 229's "read back on a stopped undo" is a product change in `src/Datasec.Suite.Onboarding/`, which the Server references (csproj line 17) and the X490-owned onboarding verb calls: kept out so the lane stays tests-only.
- OWNED: `tests/Datasec.Suite.Onboarding.Tests/OnboardTests.cs`, `UndoTests.cs`, `OnboardingBindingTests.cs`, `OnboardingFakes.cs`. Test project: Onboarding.Tests. Value: device onboarding is how a 1.x printer joins the working copy; light.

### 4. PNL: two Panel test summaries (items 497, 500) - STARTABLE NOW
- 497 `tests/Datasec.Suite.Panel.Tests/PlaybookStyleTests.cs:339` still "PB12 pins the stylesheet free of @media, !important, longhands and bounds on them" (re-read); fix shape: "the longhands it reads".
- 500 `tests/Datasec.Suite.Panel.Tests/ShellFrameTests.cs:226` still "a page links every app again" (re-read); fix shape: "a page links Teams again".
- OWNED: those two files; test project Panel.Tests. Text only, 0 behaviour; lightest. Could be folded into T1 (no shared project).

### 5. OX1 (QUEUED after T1): OXPd 1.x end-user-session cells (item 251 points 1 and 3)
- `Oxpd1SessionCaller.Read` refuses six non-empty shapes, one has a row; three rows (attribute, text, wrongname) and a mutant each are owed; the two null guards have no cell. OWNED `tests/Datasec.Suite.Adapters.Oxpd1.Tests/EndUserSessionTests.cs`. Shares Adapters.Oxpd1.Tests with T1: start when T1 lands. Value: the sign-out call the panel uses on the M577.

### 6. AGT (QUEUED after C1): one Agents text (item 249 point 4)
- `src/Datasec.Suite.Adapters.Oxpd1.Agents/Callbacks/IssuedOxpd1CallbackCredential.cs:16` "The user name the device presents" and `:19` "The password the device presents" name no scheme while the device's Basic use is unmeasured (re-read). Builds Agents.Tests (C1's) and Contracts.Tests (K6b reads every `.cs` under src, item 249 point 2). Start when C1 lands, or add to T1 if Tuesday accepts T1 then sharing Agents.Tests with C1.

### FOR TUESDAY (found while checking)
- **T1 and C1 share a test project**: T1 edits `tests/Datasec.Suite.SignIn.Tests/PhoneBadgePolicyTests.cs`, C1 edits `tests/Datasec.Suite.SignIn.Tests/PhoneProximityLevelTests.cs` (B3108's own OWNED lists): both build and run SignIn.Tests. B3108 called both disjoint from X487 only, not from each other. If B3114 and B3115 run in parallel, Tuesday decides whether a shared light test project between two seats is acceptable (paths are disjoint).
- Items 502 and 503 look closed by PR 319 (`fc48e96c`): B3116 owns the tick.

---

## HELD (79): shares X490's paths or Server.Tests, or the host lane it is building
- Host or Server.Tests (65): 159, 160, 164, 165, 169, 171, 173, 176, 183, 187, 191, 194, 200, 209, 222, 225, 227, 237, 238, 239, 242, 245, 246, 247, 248, 252, 256, 261, 266, 289, 295, 302, 303, 310, 314, 324, 326, 356, 389, 390, 400, 415, 421, 425, 429, 434, 439, 440, 442, 443, 446, 447, 448, 450, 462, 463, 465, 466, 467, 469, 471, 473, 474, 496, 499. Path: `src/Datasec.Suite.Server/**` or `tests/Datasec.Suite.Server.Tests/**` by each Where line; for 238, 239, 242 the test half is closed by PR 103 (their Evidence notes) and only host points stay; 295 and 302 keep only their Server half (Evidence notes); 421 `PhoneSignInPage.cs:200` `RefreshMeta` 5 s still at main, its fix polls a host route.
- X490's card-path wiring (5): 196, 207, 255, 258, 265 (owed to "the host-wiring slice of the card path": `CTW`, `SH`).
- Server.Tests pins or X490 paths (4): 403 (`ScanResultRoutesCellTests.cs:230` pins "the service refused the file"), 504, 507, 509 (B3108).
- `.github/workflows/ci.yml` (4): 21, 27, 234, 521 (X490 Step 7's hosted step).
- UP-B (1): 367 (`JobMap` sweep owed to the host's release wiring).

## KAM (68): the question, one line per group
- Device run on the M577 (may the coordinator book it, and which rows?): 144, 147, 283, 284, 316, 323, 335, 406, 475, 484, 487, 505, 270 (a real request capture), 430 (production host name and a device read).
- Panel design rulings: 382 (which Microsoft sign-in path from the panel), 383 (which screens time out, how long), 384 (skip the entry page?), 422 (QR to Microsoft or to our page), 280 (approval of the look), 226 (feedback v1.1 items).
- Tenant or Entra: 115 (OP-20 tenant test), 275 and 277 (measure reconcile against a tenant), 420 (phone sign-in refusal re-test), 427 (issuer in Unicode form: refuse at construction or compare on IdnHost), 449 (public client flows off), 441, 444, 445 (agent self-test profile, host check, code apart from password).
- Azure, VM, relay, CA: 166, 174, 219, 220, 223, 230, 231, 232, 233, 235, 236, 240, 241, 358, 360, 482.
- HP, toolchain or package: 1 (HP's SPU in CI), 2 (dev CA fingerprint), 5 (docker), 6 (Windows), 10 (test framework telemetry), 468 (a JavaScript engine in the test run), 517, 518, 519 (Android: the staged Gradle home, B3108 A1).
- Org settings or open decisions: 8, 14 (release mode in packaging, OXPD2-24), 15, 16, 18, 20, 24, 30, 31, 32, 38 (OXPD2-1), 57, 103 (ask HP via OXPD2-1), 212 (E3.4 deviation approval).

## DONE-LOOKING (9): a records seat confirms
- 85: `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1ClientOptions.cs:86-88` (re-read) already says the work after the body is bounded by `MaxAnswerBytes` and depth, not `Timeout`; the remaining cap is "if a device can send such an answer".
- 155: `src/Datasec.Suite.Lab/Commands/Oxpd1/README.md:359-362` (TAR grep) names the masked-copy limit and the `[removed:children]` mark.
- 243 (points 1-3 by PR 104 per the item's Evidence; point 4 by PR 109 `AgentBodySchemaTests`, per item 251's Where), 244 (point 1 by PR 107 ON01-ON04, item 249; point 2 `tests/Datasec.Suite.Panel.Tests/PanelHtmlTests.cs:57` pins the surrogate cut).
- 485: `src/Datasec.Suite.Panel/States/StatePage.cs:109` draws `frame` without `rl-on` when signed out; 486: `src/Datasec.Suite.Panel/LauncherPage.cs:158` links Universal Print to `UniversalPrintPaths.Held`.
- 432: "may be closed by the next records pass that finds no lane wants them".
- 502, 503: PR 319 merged (`fc48e96c`).

## OXPD2-ONLY (6): 36, 46, 123, 431, 435, 436 (contracts/oxpd2, Adapters.Oxpd2, Contracts.Tests).
## C, COORDINATOR (17): 12, 13, 17, 25, 26, 28, 29, 33, 35, 44, 50, 56, 352, 357, 359, 423, 520.
## L, LATER (3): 37 (broker wiring, its own change), 307 (the next round of the test certificate makers, or the next keychain red), 374 (`src/Datasec.Suite.Mailflow/README.md:162` stays true while 0 files under src outside Mailflow call `ReconcileSendAsync`, TAR grep).

## NOT READ (38 bundles, points not read one by one)
34, 39, 40, 41, 42, 43, 49, 67, 72, 73, 76, 78, 86, 91, 97, 104, 105, 125, 128, 130, 132, 139, 151, 154, 158, 162, 167, 172, 178, 180, 184, 189, 193, 213, 215, 217, 257, 264. Each is a landing's "other record points" (README lines, cells, limits; every one graded "none is a breach today"). They may hold more disjoint cells or text fixes (most in Secrets, Data, Jobs, Cards, Identity, Teams, SharePoint, Mailflow, OneDrive and the Lab). Not swept here; a second sweep can take them by module. 105, 154, 158 sit on LAB's paths and 130 on RG's: each lane's drafter reads its own.

## TESTED / HOW
- Instruments: GET (branches/main, pulls/319, pulls/319/files, pulls?state=open, compare, tarball); `/usr/bin/grep -i -c` with the closed-item count as control; `python3 -I` over TAR (line prints and greps, each grep printing its COUNT) and over BL (item parse); `disjoint.py` with a planted control that fired.
- Classification is a reader's sort from each item's Where/Why text plus the re-reads above; a lane's drafter re-reads each anchor at the main it measures. Not compiled, not run; no mutant applied.
- Writes: this file only, plus scratch files under `/private/tmp/claude-501/s/874197235935/scratchpad/` (tarball, tree, item parse, classification, tools). Nothing under `!CODING`, no git write, no Jira, no mail, no message.

SWEEP B3117: DONE

From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X492 (kit B3115A): lane C1, cells only**: one commit on a new branch `b3115a/x492-oxpd-c1-cells` off main that adds three cells and two Theory rows to three TEST files and closes the test halves of BACKLOG items 506, 515 and 516. NO `src/` change is committed: every product edit in this lane is a mutant, made in the clone, run and undone byte-equal. OXPd 1.x (the action agent and the card tap of `AG`) and the phone badge library (`SignIn`); nothing OXPd2-only. The drafter wrote no code and compiled nothing; a failure traced to this text is a STOP q.

## WHY (MEASURED by drafter B3115: `gh api -X GET` and a tarball of main in the drafter's scratchpad; main read 16066f1a at 02:27:56, then fc48e96ccb54ed68b75d74865a403fe4208135c8 at 02:32:31 = PR 319's merge commit, which touched only the 12 Universal Print paths; the 6 blobs below equal at both shas)
- 506 (`<project>/BACKLOG.md:4095`): `AET:11` still says "(N01 to N24)"; N25 (`AET:654`) sees only a parse made THROUGH the seam `Parser` (`AE:32`, called once at `AE:115`). A direct parse of the bytes beside the seam is invisible to every cell, because the strict parse (`Oxpd1AuthenticationAgent.cs:424-457`) returns null on any `XmlException` and never throws. The reader's fix shape: "a source cell or rule asserting AE holds no direct `Parse(` call". The source-cell form exists in the same test project: `CallbackCredentialTests.cs:364-414` (K13, `Root` by the solution file, `Count` ordinal).
- 515 (`BACKLOG.md:4167`): BG18's one non-hex row (`PPT:92`) is non-hex at index 0 only, and the uppercase row (`PPT:89`) is refused at index 0 too, so a check of the length and the first character passes every row. The check: `PBP:106-122`, its loop `foreach (char c in badgeId)` at `PBP:113`.
- 516 (`BACKLOG.md:4175`): no cell runs an expired reserve, a new card held, then a late completion of the old id. `CTH:157` (completion returns when no reserve), `CTH:168` (ordinal id check), `CTH:210-213` (the card-report expiry `Clear`), `CTH:216` (`session.Card is null && session.ReserveId is null`). The code half (the redundant `ReserveId` check) is OUT (Q2).
- **PRIOR WORK** (drafter, GET at 02:32): open PRs 0 (PR 319 merged 2026-12-11T15:31:42Z as fc48e96c); `matching-refs/heads/b3115a` 0, control `heads/b3050a` 1.

## SPEC (CLOSED; anything else is a STOP q). Test files only.
1. **`AET`**: the summary at line 11 reads "(N01 to N26)". New Fact `N26_the_endpoint_parses_the_bytes_through_its_seam_only_by_the_library_s_source` after N25, with a summary in K13's form, and two private helpers copied from `CallbackCredentialTests.cs:389-414` (`Root`, `Count`, unchanged). The cell reads `Path.Combine(Root, "src", "Datasec.Suite.Adapters.Oxpd1.Agents", "Action", "Oxpd1ActionEndpoint.cs")` and asserts, by `Count`: `Parser(envelope)` 1, `Parser(` 1, `{ get; init; } = Oxpd1AuthenticationAgentEndpoint.Parse;` 1, `signature.IsDeviceClient(` 1, and 0 each of `Parse(`, `.Load(`, `LoadXml`, `XmlReader`, `XmlDocument`; then the ordinal index of `signature.IsDeviceClient(` is below that of `Parser(envelope)`. Every count is the drafter's at BASE (sidecar).
2. **`CTT`**: the summary at line 14 reads "(CT01 to CT20)". New Fact `CT20_a_late_completion_of_an_expired_reserve_after_a_new_card_reaches_no_sink_and_the_new_card_keeps_its_own_reserve` after CT19, CT19's form (`CardTriggerRig`, `Time.Advance`, `Tap(server, ordinal: 2, usages: CardTriggerRig.TapBUsages)`): (a) start, tap A, `first = Hid()`, one operation; (b) advance `DefaultCardLifetime + 1 s`; (c) tap B; (d) completion of `first.OperationId`: sink empty; (e) `second = Hid()`: one operation; (f) completion of `first.OperationId` again: sink empty; (g) completion of `second.OperationId`: one taken, its card `CardTriggerRig.CardB`.
3. **`PPT`**: two `InlineData` rows after line 92: `"a0a1a2a3a4a5a6a7g8a9aaabacadaeaf"` (non-hex at index 16 only) and `"a0a1a2a3a4a5a6a7a8a9aaabacadaeag"` (non-hex at index 31 only), each 32 characters (drafter, python). No other line.

## LIMITS (into the PR body)
L1 N26 is a census of ONE file's text: a parse through a helper in another file, or under a name the census does not list, is not seen. L2 CT20 is a fakes cell; how a device frames a late completion is UNMEASURED, as the class summary says. L3 the redundant `ReserveId` check at `CTH:216` stays (Q2); mutant mReserveCheckGone measures the reader's "equivalent" claim. L4 no product line changes, so no behaviour changes.

## SECURITY (C3)
No route, caller, credential or product line changes. N26 pins the parse after the signature and binding; CT20 pins that a stale reserve id never signs in a later card.

## CELLS (synthetic values only; reuse the rigs' constants)
N26 (1 case), CT20 (1 case), BG18 +2 rows. New cases: 4 PREDICTED (`Datasec.Suite.Adapters.Oxpd1.Agents.Tests` +2, `Datasec.Suite.SignIn.Tests` +2). Each is a pin on behaviour already at BASE: PREDICTED GREEN at BASE with the product unchanged (drafter: N26's counts measured on BASE's text; CT20 and the rows by a reader's model, `ct_model.py` in the drafter's scratchpad, NOT compiled). Red proof is Step 4's mutants, not a red-first run.

## PLACES
**BASE** = main as S2 names it. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b3115a-x492`; `<clone>` = `<lane>/clone`; `<src>` = S6's tool folder (READ-ONLY); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Aliases: `AG` = `src/Datasec.Suite.Adapters.Oxpd1.Agents`, `AT` = `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests`, `AE` = `AG/Action/Oxpd1ActionEndpoint.cs`, `CTH` = `AG/Action/Oxpd1CardTriggerHandler.cs`, `PBP` = `src/Datasec.Suite.SignIn/PhoneBadge/PhoneBadgePolicy.cs`, `AET` = `AT/Action/ActionEndpointTests.cs`, `CTT` = `AT/Action/CardTriggerHandlerTests.cs`, `PPT` = `tests/Datasec.Suite.SignIn.Tests/PhoneProximityLevelTests.cs`. Never `cd`; no port. dotnet `<project>/.tools/dotnet/dotnet` (10.0.404).
**OWNED PATHS** (`<lane>/gate/owned_x492.txt`, 3 lines, `LC_ALL=C sort`, sha256 `5928d548c987b89b6bfce9896e44d0d1699a068658faa9bbe33332c57e04f4ec` by the drafter; `git diff --name-status --no-renames BASE`): `M` `AET`, `CTT`, `PPT`. **Any other: STOP.** No `src/`, csproj, lock or solution file.
**PARTITION** (breach = STOP): drafter's `partition.py` over the 3 OWNED against X490's 13 (`<project>/.tools/b3105a-x487/gate/owned_x487.txt`, sha256 `eafc074a...` = kit B3111A R0) and PR 319's 12 (GET `pulls/319/files`): 0 path hits, 0 test-project hits (taken projects: `Datasec.Suite.Server.Tests`, `Datasec.Suite.UniversalPrint.Tests`). Planted controls fired: `tests/Datasec.Suite.Server.Tests/Oxpd1RegisterOwnedReaderVerbTests.cs` (path and project), `tests/Datasec.Suite.Server.Tests/SomeNewCellTests.cs` (project), `src/Datasec.Suite.UniversalPrint.Cloud/CloudIppClient.cs` (path). The mutated product files `AE`, `CTH`, `PBP` are in neither set. X490 edits `AG/Security/Oxpd1SecurityActionSignature.cs` and `AG/Security/README.md` (docs per kit B3111A line 41): if X490 lands first, `AT` rebuilds against it; no conflict.

## REFUSE AT ONCE (Step 0)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; `<lane>` exists; `matching-refs/heads/b3115a` not 0, or control `heads/b3050a` not 1 (a 0 means the instrument failed: STOP q); main neither S2's BASE nor a main whose new paths since BASE miss all 3 OWNED and `AE`, `CTH`, `PBP`; dotnet not 10.0.404; an `x492` name in `<briefs>` but this seat's; a blob (first 10 hex) at BASE not as S2 names it (re-print every WHY pointer by `awk NR==`; a mismatch: STOP q).

## THE WORK
0. FIRST line of `<briefs>/2026-12-12_B3115A_X492_STATUS.md`: `PROGRESS B3115A-X492: PENDING`; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>`, the clock by `date` in the same command.
1. **Setup**: `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`; write `owned_x492.txt` by program, print its sha256 (S8's value, else STOP); `python3 -I <src>/clone.py '<clone>' seat`; `git -C '<clone>' switch -c b3115a/x492-oxpd-c1-cells origin/main`; HEAD = BASE else STOP. Every build and test through `python3 -I '<src>/heavy.py' '<lane>' x492 <label> '<clone>' CI=true TIMEOUT=1800 -- dotnet test --project <csproj> -c Release -p:NuGetAudit=false` (restore `--locked-mode`; it queues for a slot, never a STOP). Print each project's Total at BASE: `SA` (Agents.Tests), `SS` (SignIn.Tests); a 0: STOP.
2. **Cells**: SPEC 1-3. Build 0 warnings; Agents.Tests `SA` + 2, SignIn.Tests `SS` + 2, failed 0 in each (PREDICTED). A red at this step: STOP q (Q3).
3. **No product step**: `git -C '<clone>' diff --name-only BASE -- src` prints nothing.
4. **Mutants** (one at a time, anchored replace, anchor count asserted 1, compiled, run, undone byte-equal, `git diff --quiet` on that path after). Form: X486's `<project>/.tools/b3097a-x486/scratch/mutants.py` (READ-ONLY, sha256 S6), copied to `<lane>/scratch/mutants.py` changing ONLY `L`, the owner word (`x492`), `PR` made a per-mutant field (Agents.Tests or SignIn.Tests csproj), the `M` list and the red regex (unchanged form `[A-Z]{1,2}[0-9]{2}_`); print the `diff`. Anchors are the drafter's (`mut_sim.py`, each count 1 at BASE); PREDICTED red sets:

| Mutant | File | Change | PREDICTED red |
|---|---|---|---|
| mDirectParse | `AE` | after `AE:95` add `_ = Oxpd1AuthenticationAgentEndpoint.Parse(envelope);` | N26 |
| mDirectReader | `AE` | after `AE:95` add `System.Xml.XmlReader.Create(new MemoryStream(envelope)).Dispose();` | N26 |
| mBypassSeam | `AE` | `AE:115` `Parser(envelope)` becomes `Oxpd1AuthenticationAgentEndpoint.Parse(envelope)` | N25 (row true), N26 |
| mLateTakesNewCard | `CTH` | `CTH:210-216`: the expiry's `session.Clear();` becomes `session.Card = null;` AND `&& session.ReserveId is null` dropped from `:216` (one anchor, lines 210-216) | CT20 |
| mExpiryKeepsReserve | `CTH` | `CTH:212` only: `session.Clear();` becomes `session.Card = null;` (anchor `:210-213`) | CT20 |
| mAnyId | `CTH` | X486's anchor: the id check `CTH:168-171` and its blank line removed | CT08, CT15, CT20 |
| mReserveCheckGone | `CTH` | `:216` `&& session.ReserveId is null` dropped | none (survives: the reader's equivalent mutant) |
| mFirstCharOnly | `PBP` | `PBP:113` `badgeId` becomes `badgeId[..1]` | BG18 (both new rows) |
| mFirstAndLastOnly | `PBP` | `PBP:113` `badgeId` becomes `badgeId[..1] + badgeId[^1..]` | BG18 (the index-16 row only) |

   MEASURED part: mAnyId's CT08, CT15 (X486 STATUS line 39, `<briefs>/2026-12-11_B3097A_X486_STATUS.md`). Everything else is a READER'S GUESS the seat measures: CT20 by the drafter's Python model of `CTH` (it reproduces X486's measured sets for mAnyId's CT08, mHeldPastExpiry, mNoExpiry), BG18 by hand, N26 by `mut_sim.py`, N25's row by reading. BG18's red ROW is read from the log's failed lines. Another red set, or a compile error: STOP q.
5. **Chain**: OWNED by program (plant `src/Datasec.Suite.Server/ServerHost.cs` in a scratch list: fires); lock files equal BASE; `/usr/bin/grep -n -E '\((N01 to N26|CT01 to CT20)\)'` over `AET` and `CTT`: 1 each (control: `(N01 to N24)` at BASE by `git show BASE:<path>` fires); ONE whole-solution run (`dotnet restore ... --locked-mode` first) `failed: 0`, total printed; `python3 -I '<clone>/build/repo_rules.py' '<clone>'` clean at S2's rules count (no file added).
6. **CHECKS**: Step 7's message in `<lane>/scratch/commit_msg.txt`; over it and the added lines: `python3 -I <src>/words.py` exit 0; 0 hits of `(?i)(?<![A-Za-z0-9])X4[0-9]{2}(?![0-9])` and `(?i)(?<![A-Za-z0-9])B3[0-9]{3}(?![0-9])` (controls fire); non-ASCII 0; no person's name.
7. **Commit, push, hosted**: ONE commit `-F` (subject `Tests: the action route's parse through its seam, a late reserve completion, phone badge ids with a non-hex middle and end`; body: SPEC 1-3, Limits L1-L4, cells N26, CT20, BG18's two rows, items 506, 515, 516's cell); the repo's identity only; `git push origin HEAD`; `python3 -I <src>/hosted3.py <sha40> <lane>/logs --wait --total <T+4> --hardened-scan --rules <R>` with S2's other values. **Main moved** (X490 may land first): rebase (a conflict on an owned path: STOP), Steps 1 (blobs, WHY pointers, anchors), 4, 5 again, T and R from that main's own push run; push `--force-with-lease=<branch>:<last pushed sha>`. Hosted red: STOP, never re-run.
8. **CONTEXT**: ~70% no new step; ~75% `<briefs>/2026-12-12_B3115A_X492_HANDOVER.md`, last line `HANDOVER B3115A-X492: next <step> | done <steps>`.
9. STATUS: PRIOR WORK, cells green, mutant reds, whole run, hosted; NOT RUN (a device). **LAST LINE:** `READY B3115A-X492: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## READ LIST
Whole: `<project>/CLAUDE.md`. Ranged at BASE: `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1ActionEndpoint.cs` 28-33, 90-120; `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1CardTriggerHandler.cs` 150-222, 330-362; `src/Datasec.Suite.SignIn/PhoneBadge/PhoneBadgePolicy.cs` 70-123; `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/ActionEndpointTests.cs` 1-25, 630-682; `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/CardTriggerHandlerTests.cs` 1-25, 225-240, 370-430, 480-530; `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Callbacks/CallbackCredentialTests.cs` 364-414; `tests/Datasec.Suite.SignIn.Tests/PhoneProximityLevelTests.cs` 1-22, 86-100.

## HOLDS
`heavy.py` queues, never a STOP. No product line committed; no device, tenant, Azure, HP or reader action; no human message; no Jira; no PR opened, edited or merged (Tuesday's); quarantine, never delete; no seat id or person name in the repo; synthetic values only. RECORDED in a LOCAL whole run, never a STOP (kit B3111A HOLDS form): class 247 and class 204 as kit B3111A names them. Every hosted red: STOP.

## Questions with defaults
Q1 506's proof: (a) a source cell N26 in `AET` (K13's form); (b) a rule in `build/repo_rules.py` (a new owned path, outside cells). Default (a). Q2 516's code half (`CTH:216`'s redundant check, a comment or its removal): (a) OUT, this lane is tests only (sweep B3108 C1); (b) in. Default (a); BACKLOG 516 then holds the code half only, for a records seat. Q3 an unpredicted red or a red at Step 2: (a) STOP q. Default (a). Q4 CT20's two late completions: (a) one Fact (SPEC 2 d and f); (b) two Facts. Default (a).

## Stamp
- (S1) STAMP: ____
- (S2) BASE (main sha40; hosted T; rules R; skipped; unit/floor; guards; blobs, drafter at fc48e96c = at 16066f1a: `AET` 98ccd19486, `CTT` 1ae697817e, `PPT` 87ad828de4, `AE` 7fa4986254, `CTH` 505d677178, `PBP` 11590560bc): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`clone.py`, `heavy.py`, `hosted3.py`, `words.py`; X486 `mutants.py`, drafter 935b957e7cc54e9d84645d12cd8474eccbf69fa955de49950f14e7af2090213a): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____
- (S8) SHARED FILES (OWNED 3, sha256 of `owned_x492.txt`; live lanes and their overlap): ____

READ-WHOLE-BY-TUESDAY: ____

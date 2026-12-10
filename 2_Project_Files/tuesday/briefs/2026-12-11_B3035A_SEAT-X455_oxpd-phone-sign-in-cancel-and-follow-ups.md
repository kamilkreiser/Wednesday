From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X455 (kit B3035A, lane PH, HEAVY): BACKLOG 466 first, then 469, 463, 434, 496, 465, 471, 500, 497.** One commit, gate **G1**. Drafter built nothing and compiled nothing: a failure traced to this text is a STOP q.

## WHY (MEASURED by drafter B3035A at bb19c12c, source by `gh api -X GET` tarball; BASE line numbers)
`PA` = `src/Datasec.Suite.Panel/PanelAssets.cs`, `PS` = `src/Datasec.Suite.Panel/PanelStyle.cs`, `PRM` = `src/Datasec.Suite.Panel/README.md`, `PSP` = `src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs`, `PPS` = `src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs`, `PL` = `src/Datasec.Suite.Server/Oxpd1/PhoneLink.cs`, `SRM` = `src/Datasec.Suite.Server/README.md`, `SFT` = `tests/Datasec.Suite.Panel.Tests/ShellFrameTests.cs`, `PBT` = `tests/Datasec.Suite.Panel.Tests/PlaybookStyleTests.cs`, `PST` = `tests/Datasec.Suite.Panel.Hub.Tests/PhoneSignInPageTests.cs`, `PMT` = `tests/Datasec.Suite.Server.Tests/PanelPhoneMatchCellTests.cs`, `PCT` = `tests/Datasec.Suite.Server.Tests/PanelPhoneSignInCellTests.cs`, `KT` = `tests/Datasec.Suite.Server.Tests/PhoneLinkCellTests.cs`, `PRT` = `tests/Datasec.Suite.Server.Tests/PhoneLinkRouteCellTests.cs`.
- **466** (the product owner's 2026-12-11 ruling, option a: "Grey out Cancel once a number is tapped"). `PA:29-37`: a sent `ps-pick` form disables every `ps-num` button only; Cancel is `<button class="btn ps-sec">` in its own form (`PSP:288`). `PS:333` styles `.btn.ps-sec`; the only `[disabled]` rules are `PS:320` and `PS:393`. Server: `PPS:703` awaits the redeem with `context.RequestAborted`; `PPS:705` catches `EntraException` only; the Entra client rethrows the caller's `OperationCanceledException` (`src/Datasec.Suite.Identity.Entra/EntraTokenClient.cs:91-95`). Fix shape from `src/Datasec.Suite.Server/Panel/UniversalPrintRoutes.cs:97`.
- Census of the script (whole `tests/` and `src/`): `SFT:17` sha256 `3ae92cd6...`, `SFT:197` 802 bytes, `SFT:198` 22 line feeds, `SFT:188` "802 bytes"; `PST:849-858` `PickClause` (nine literals, read by P14 `PST:621` and P15 `PST:665`); P15 `PST:670` expects `["Cancel"]` enabled after a number; `EnabledAfter` `PST:831-846` models `ps-num` only (`PST:839`). `indexOf(' ps-num ')` is in 2 files (PA, PST; control `indexOf(' ps-pick ')` same 2). PageRuleTests:63 (ES5 scan) and PanelCellTests:613 (served text equals the constant) read the script unpinned.
- **469**: `BrowserDisabled` (`PST:773`, `PMT:621`) is matched on raw attribute text (`PST:797`, `PST:840`, `PMT:645`), so `class="a disabled b"` reads disabled; `BrowserBody` (`PST:785`, `PMT:633`) ignores `form`, `formaction`, `formmethod`.
- **463**: code met by PR 292 (`PPS:171`, one `Pick` read); no cell pins that `Pick` answers Linked or Away unchanged: `.Pick(` in `KT` on 9 lines (125, 196, 198, 211, 213, 238, 252, 258, 296), none on a Linked or Away link.
- **434**: `TryLook` (`PPS:120`) reads `entry.Link.State` (`PPS:131`) and `entry.Link.Choices` (`PPS:132`) in two link-lock sections (`PL:108-119`, `PL:149-160`). Its F5 (link path in request logs) is answered at source: `SRM:877-879` (FOUND; FOR RECORDS only).
- **496**: the spend bound counts Away and Matching only (`PPS:263`); a Matching link that times out ends Expired (`PL:355-370`) and its entry, with its started Microsoft sign-in, stays until a look, a restart of its device or the 22-minute sweep. `MaxSpent` text: `PPS:37-42`, `SRM:321`, `SRM:860`. PL05 (`PRT:205`) stays green under the fix (a replaced entry is dropped).
- **465**: README half met (PR 296). No cell reaches `PPS:801-811` (broker refuses) or `PPS:814-820` (session table full) after a matched pick. Precedents (test-only): a decorated `ITokenBroker` through `ServerHost.Build`'s replace callback (`PanelMailComposeCellTests.cs:276`, `:339`); the session table filled to `PanelSessions.MaxSessions` (`PanelCellTests.cs:647`).
- **471**: of the five lines, two are already wrapped at BASE (Panel README, Hub README: no line over 120 in the Forms/number paragraph); left: `PPS:484` (130), `PSP:274` (243), `PSP:368` (275).
- **500** `SFT:225-226`; **497** `PBT:339`. **439**: met at source, NO change (`SRM:324-327` names the refusal; cells XS01-XS05 in `PhoneLinkCrossSiteCellTests.cs`): FOR RECORDS only.

## RULES (CLOSED; anything else is a STOP question)
1. **466 client.** `PA:33` becomes T1, T2. `PA:13-14` become T3-T5. After `PS:333` insert T6. `PRM:69-70` become T7-T9. `SFT:17` value becomes `e59514d13bfc406f4bdb3d721773473da8a2a529480fe2b3ca025b56de2d7764`; `SFT:188` "802" becomes "861"; `SFT:197` 802 becomes 861; `SFT:198` 22 becomes 23. In `PST`: `PickClause`'s fifth literal becomes T1, T2 (as C# literals, same indent) and its summary says "ten literals"; `PST:839` becomes T10; the `EnabledAfter` summary says "holds ps-num or ps-sec"; `PST:670` becomes `Assert.Empty(EnabledAfter(html, number));`; P15's summary sentence "only Cancel stays enabled" becomes "Cancel is disabled too". New cell **P18** (below).
2. **466 server.** Before `PPS:705` insert T11-T14 (exactly `UniversalPrintRoutes.cs:97`'s shape).
3. **469.** In BOTH `PST` and `PMT`, after the `BrowserDisabled` field insert H1-H8 (a blank line before each summary); in `BrowserBody` after `string tag = ...;` insert H9, H10; each `BrowserDisabled.IsMatch(x)` (`PST:797`, `PST:840`, `PMT:645`) becomes `IsDisabled(x)`. Cells **P17**, **M15**.
4. **463.** No product change. Cell **K15**.
5. **434.** In `PL` after `Choices` (`PL:149-160`), a blank line, then `internal PhoneLinkState Look(out IReadOnlyList<int> choices)` with a one-line summary: under ONE `lock (_sync)`: `Tick();`, `choices = _state == PhoneLinkState.Matching ? (int[])_choices.Clone() : [];` (as `PL:156`), `return _state;`. `PPS:131-132` become ONE line `            PhoneLinkState state = entry.Link.Look(out IReadOnlyList<int> choices);`; the rest of `TryLook` unchanged (its three-choice check stays). Cell **K16**.
6. **496.** `PPS:263`'s predicate becomes `e.Link.SignInState is not null` (an entry is in the table only until it is ended and dropped). `PPS:37-42`, `SRM:321` and `SRM:860` say "spent links still held" for "spent and not ended", nothing else. Cell **PL13**.
7. **465.** Test-only seams in `PCT` (`PhoneRig.StartAsync` gains an optional broker replacement, default unchanged; `PhoneEntra` gains `HoldCode`). Cells **M16**, **M17**, **M18**. A product seam: STOP q.
8. **471.** Rewrap `PPS:484`, `PSP:274`, `PSP:368` at <= 120 characters, same indent and `///`, NO word changed: the word sequence of each comment block, read by program, equal before and after.
9. **500.** In `SFT:226` "a page links every app again" becomes "a page links Teams again". **497.** In `PBT:339` "!important, longhands and bounds" becomes "!important, the longhands it reads and bounds". Nothing else in either summary.
```
T1         "                    var c = ' ' + all[k].className + ' ';\n" +
T2         "                    if (c.indexOf(' ps-num ') >= 0 || c.indexOf(' ps-sec ') >= 0) {\n" +
T3     /// (class <c>ps-pick</c>), every number button of the page (class <c>ps-num</c>) and the match's Cancel (class
T4     /// <c>ps-sec</c>) are disabled too, so a second tap on another number, or on Cancel, sends nothing while the
T5     /// pick is answered. It is written as ordinary string literals, one per
T6         ".btn.ps-sec[disabled] { border-color: #94A3B8; background-color: #F1F5F9; color: #475569; /* bg:#F1F5F9 */ }\n" +
T7   sent; a sent number of the phone sign-in's match (class `ps-pick`) disables every number button (`ps-num`) and the
T8   match's Cancel (`ps-sec`, drawn grey) of the page, so no Cancel is sent while the pick is answered. The number
T9   match's forms and buttons write their class tokens apart by single spaces, because the script splits
T10             .Where(b => !(numbers && Tokens(b.Groups[1].Value).Any(t => t is "ps-num" or "ps-sec")))
T11         catch (OperationCanceledException) when (context.RequestAborted.IsCancellationRequested)
T12         {
T13             return;
T14         }
H1     /// <summary>A quoted attribute value, taken out before a name is read: a value holding a name is none.</summary>
H2     private static readonly Regex BrowserQuoted = new(@"""[^""]*""", RegexOptions.CultureInvariant);
H3     /// <summary>An attribute that sends a form elsewhere or another way; the model refuses it.</summary>
H4     private static readonly Regex BrowserOverride =
H5         new(@"\s(?:form|formaction|formmethod|formenctype|formtarget)(?=[\s=/>]|$)", RegexOptions.CultureInvariant);
H6     /// <summary>True when the attribute text of a tag holds the name disabled outside every quoted value.</summary>
H7     private static bool IsDisabled(string attributeText) =>
H8         BrowserDisabled.IsMatch(BrowserQuoted.Replace(attributeText, "\"\""));
H9             string unquoted = BrowserQuoted.Replace(control.Groups[2].Value, "\"\"");
H10             Assert.False(BrowserOverride.IsMatch(unquoted), "the model does not read a form* attribute: " + tag);
M1 Phone sign-in: Cancel greys out once a number is tapped; follow-ups
M2 A tap on a number of the match now disables the match's Cancel with the
M3 numbers (drawn grey), and the host catches a redeem the printer aborts.
M4 A page look reads a link's state in one link step, spent links count
M5 against the bound while their entry is held, the test browser model
M6 reads disabled as a name and refuses form overrides, and the match's
M7 503 answers have cells. Doc lines rewrapped; two cell summaries fixed.
M8 Backlog 466, 469, 463, 434, 496, 465, 471, 500, 497.
```
Each T/H line: the text after the label and ONE space is the line, leading spaces included (T6 is 122 characters, as its neighbours in `PS` run longer: Q3).

## CELLS AND PREDICTION (every new cell `[Fact]`; Server async cells `[Fact(Timeout = HostRig.CellTimeoutMilliseconds)]`)
- **P18** (`PST`, after P16) `P18_a_disabled_cancel_is_drawn_grey`: `Declaration(PanelStyle.PhoneSignIn, ".btn.ps-sec[disabled]", n)` reads `#94A3B8` (border-color), `#F1F5F9` (background-color), `#475569` (color); its rule's index in `Selectors(PanelStyle.PhoneSignIn)` is after `.btn.ps-sec`'s; control: `.btn.ps-sec` color reads `#0D293C`.
- **P17** (`PST`) `P17_the_browser_model_reads_disabled_as_a_name_and_refuses_a_form_override`: `EnabledAfter("<form><button class=\"a disabled b\">18</button></form><form><button>47</button></form>", "47")` equals `["18"]`; control: with `<button disabled class="x">18</button>` it is empty; `BrowserBody` of a post form holding `<button formaction="/b">18</button>` throws and the message holds "form* attribute"; control: the same without formaction returns the action and the hidden pair.
- **M15** (`PMT`, sync `[Fact]`) `M15_the_browser_model_reads_disabled_as_a_name_and_refuses_a_form_override`: a hidden input `class="a disabled b"` is still sent; the formaction refusal and its control as P17.
- **M16** (`PMT`) `M16_a_redeem_the_printer_aborts_is_caught_and_opens_no_session`: `MatchingAsync`; `rig.Entra.HoldCode = true` (the code request is kept in `CodePosts`, then awaits `Task.Delay(Timeout.Infinite, cancellationToken)`); the right pick sent with its own `CancellationTokenSource`; once `CodePosts` holds 1 (bounded poll), cancel it; then a bounded wait (<= `HostRig.DefaultStepBound`) for the hosting line that the match request finished; assert: no captured log line holds `OperationCanceledException` or `TaskCanceledException`; sessions 0; `CodePosts` equals `[Code]`; `rig.Phone.Count` 0.
- **M17** (`PMT`) `M17_a_matched_pick_the_broker_refuses_is_503_with_the_binder_cleared`: broker replaced so `SignIn` throws `TokenBrokerException`; the right pick: 503, `ErrorPage` TryLater, `Set-Cookie` the cleared binder, sessions 0.
- **M18** (`PMT`) `M18_a_matched_pick_with_the_session_table_full_is_503_and_signs_the_handle_out`: `PanelSessions` filled to `MaxSessions` first (test-only); the right pick: 503 TryLater, binder cleared, sessions still `MaxSessions`, the broker holds no handle of the pick's device.
- **K15** (`KT`) `K15_a_pick_on_a_linked_or_away_link_hands_nothing_and_changes_nothing`: a Linked link and a spent (Away) link: `Pick("0", out code)` returns that state, code null, state unchanged; then the held callback and the right pick: Matched.
- **K16** (`KT`) `K16_the_look_reads_the_state_and_its_choices_in_one_step`: Linked: Linked, no choices; Matching: Matching, the three choices equal `Choices`; after `MatchLife` on the clock: Expired, no choices.
- **PL13** (`PRT`) `PL13_a_spent_link_whose_match_ran_out_still_counts_against_the_bound`: 16 devices' links spent and taken to Matching by the real path; clock + `PhoneLink.MatchLife`; a 17th device's new link: POST is 503 with the not-finished page and nothing spent; control: device 0 starts again, then the 17th spends (302).
Red-first: all test-side edits of Rules 1, 3, 7, 9 and the cells but K16, with `PA`, `PS`, `PPS`, `PL` at BASE: **reds = P14 (3 rows; `PickClause` not in the BASE script), P15 (3 rows), F09, P18, P17, M15, M16, PL13**; green: K15, M17, M18 (pins of BASE behaviour). K16 is written after Rule 5 (it calls `Look`, absent at BASE: a compile error, not a red) and is green on arrival. Mutants (run, undone, `git diff --quiet`):
- **mCancelLive** T2 back to BASE's `ps-num` test: reds **P14, P15, F09** (all rows); nothing else.
- **mGreyGone** T6 deleted: red **P18** only.
- **mNoCatch** T11-T14 deleted: red **M16** only.
- **mQuoted** `IsDisabled` returns `BrowserDisabled.IsMatch(attributeText)` (both copies): reds **P17, M15**.
- **mBound** Rule 6 predicate back to BASE: red **PL13** only.
PREDICTED-MINIMUM for each: an extra red on a named cell of the same file is printed, not a STOP; any other red: STOP q. Counts (PREDICTED, unmeasured): Panel.Hub.Tests **+2**, Server.Tests **+6**, Panel.Tests **+0**, whole **T+8**; tracked files +0 (all `M`), so RULES = S2's.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b3035a-x455`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; S6's four tools); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b3035a/x455-oxpd-phone-sign-in-cancel` (push only it); launch name `Datasec/OXPd2-X455`; never `cd`. dotnet `<project>/.tools/dotnet/dotnet` (10.0.404), `DOTNET_ROOT` its folder.
**OWNED PATHS** (`<lane>/gate/owned_x455.txt`; `diff --name-status --no-renames <BASE>`) exactly `M` of the 14 aliases above (`PA`, `PS`, `PRM`, `PSP`, `PPS`, `PL`, `SRM`, `SFT`, `PBT`, `PST`, `PMT`, `PCT`, `KT`, `PRT`); a subset is allowed only if a STOP answer drops an item. **Any other path: STOP**, including `PhoneLinkRoutes.cs`, `Hub/README.md`, `Hub/PhoneLinkPage.cs`, `PhoneLinkCrossSiteCellTests.cs`.
**PARTITION** (breach = STOP), both sides. This seat owns the 14 above. STOP list (other lanes of this wave): **PA lane** `src/Datasec.Suite.Panel/Apps/{Teams,SharePoint,Mailflow,OneDrive,Common}/**`, `src/Datasec.Suite.Panel/States/StateAction.cs`, `tests/Datasec.Suite.Panel.{Teams,SharePoint,Mailflow,OneDrive}.Tests/**`; **A2 lane** `src/Datasec.Suite.Adapters.Oxpd1.Agents/**`, `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/**`, `src/Datasec.Suite.Adapters.Oxpd1/README.md`; **F lane** `build/{release_guard,repo_rules,squash_scan}.py`, `build/tests/**`, `.github/workflows/ci.yml`; **R lane** `<project>/BACKLOG.md`, `<project>/1_Project_Definition/CLARIFICATIONS.md`, `<project>/SETUP_RUNBOOK.md`, Briefs STATUS of others. X454 owns no repo path. 0 shared. Items 467, 473 (beside these files) are the product owner's: do not touch.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b3035a` not 0 (control `heads/b2836` 4); dotnet not 10.0.404; an `x455` name in `<briefs>` but this seat's; a pane S3 refuses; a BASE blob (first 10 hex) not: PA `42776b6529`, PS `52bfb2737f`, PRM `08be59a6f9`, PSP `67e138a765`, PPS `73b7d94101`, PL `63e37c76d9`, SRM `b42d2a4ec5`, SFT `5cc9b1c15f`, PBT `2b59ac020e`, PST `66e347ae66`, PMT `4b18334358`, PCT `ba96f402cb`, KT `99126e09ef`, PRT `425f150bc6` (a moved blob after a moved main: re-print its WHY lines and the census, STOP q on any mismatch).

## THE WORK
0. FIRST line of `<briefs>/2026-12-11_B3035A_X455_STATUS.md`: `PROGRESS B3035A-X455: PENDING` within 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>`, the clock printed by `date` in the same command.
1. **Setup**: `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`, tools, owned list, `<lane>/gate/commit-message-x455.txt` (M1, a blank line, M2-M8, labels off; 543 bytes, sha256 `de41623beddf28d0`), its sha256 in STATUS; `python3 -I <lane>/clone.py '<clone>' seat`; `switch -c` at S2. **PRIOR WORK** (`gh api -X GET`): an open PR or branch on an owned path: STOP. Re-print every WHY pointer by `grep -n`/`awk NR==` (a mismatch: STOP q). dotnet only via `heavy.py` (`CI=true -p:NuGetAudit=false`, restore `--locked-mode`). Print the Total of Panel.Tests, Panel.Hub.Tests and Server.Tests; a 0: STOP. Every filtered run prints its Total; 0: STOP. Selectors: by class (`ShellFrameTests`, `PlaybookStyleTests`, `PhoneSignInPageTests`, `PanelPhoneMatchCellTests`, `PhoneLinkCellTests`, `PhoneLinkRouteCellTests`): print one test name of each from BASE first.
2. **Compile check:** build once with only the frozen T/H texts applied, then once per mutant's NEW text; a compile error is a STOP q, never your own fix (the drafter compiled nothing).
3. **Tests first** (as CELLS' red-first; seams of Rule 7). Red as predicted, else STOP. Then the product lines of Rules 1, 2, 5, 6, then K16; Rules 8-9. 0 warnings; Failed 0; Totals = Step 1's +0, +2, +6.
4. **Mutants** in the listed order; reds as predicted. Rule 8's word check by program (print per block: words before = after).
5. **Chain:** `git add` the owned paths; OWNED PATHS by program (plant `Hub/README.md`: fires; quarantine); lock files equal BASE; ONE whole run (`heavy.py`): `failed: 0` (red handling per DRAFTER rule: class 247, a Server.Tests cell ending at its 120 s bound with a CELL-WATCH `step start` line; class 204, a red ALONE of `ContextTests.N08`, `N14`, `ScanTests.S08`, `S11`, `WriteTests.W05` or Lab `Oxpd1WriteTests.V04` with `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch: RECORDED, not a STOP; any hosted red: STOP); `python3 -I build/repo_rules.py .` clean at S2's count.
6. **CHECKS:** `words.py` on the message and the added lines, exit 0; `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` over both 0 (control `_X455_` fires); non-ASCII added 0.
7. **Commit, push, hosted.** ONE commit `-F`; the repo's configured identity only (never `git -c user.*`, never `GIT_AUTHOR_*`/`GIT_COMMITTER_*`; print `git log --format='%h %ae | %ce'`, equal to the configured email); push; `python3 -I <lane>/hosted3.py <sha40> <lane>/logs --wait --total <T+8> --hardened-scan` plus `--rules --skipped-linux --skipped-windows --unit --floor --guard-linux --guard-windows`, each S2's value. **Main moved** (PA, A2, F land beside this lane): rebase (an owned conflict: STOP), Steps 1, 3, 5 again; `--total` = moved main's + 8, `--rules` moved main's. Hosted red: STOP, never re-run.
8. **CONTEXT:** ~70% no new step; ~75% stop at a safe boundary and write `<briefs>/2026-12-11_B3035A_X455_HANDOVER.md` (done / in hand / next / processes left / decisions), last line `HANDOVER B3035A-X455: next <step> | done <steps>`.
9. STATUS: PRIOR WORK, red-first, mutant reds, NOT RUN (device, browser render of the grey Cancel); FOR RECORDS at `<sha40>`: 466 met (Cancel disabled with the numbers; the aborted redeem caught; P15, P18, M16), 469, 463 (cell K15; the single read stays a code fact), 434 (F2 by `Look`; F5 answered at `SRM:877-879`), 496, 465, 471, 500, 497 met; **439 met at BASE with no change** (`SRM:324-327`, XS01-XS05). **LAST LINE:** `READY B3035A-X455: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## READ LIST, HEAVY, HOLDS
Whole: `<project>/CLAUDE.md`. `awk` ranges at BASE (each a ranged read): `PA` 1-50, `PS` 315-335, `PRM` 66-72, `PSP` 270-290, 364-372, `PPS` 30-45, 110-190, 255-275, 480-486, 655-730, 789-835, `PL` 100-160, 280-325, 350-380, `SRM` 318-328, 858-862, 874-880, `SFT` 1-20, 185-202, 221-245, `PBT` 335-345, `PST` 600-700, 765-859, `PMT` 1-82, 245-262, 384-432, 480-570, 610-665, `PCT` 1040-1140, 1249-1345, `KT` 1-60, 115-130, `PRT` 200-240, `src/Datasec.Suite.Server/Panel/UniversalPrintRoutes.cs` 90-100, `tests/Datasec.Suite.Server.Tests/PanelMailComposeCellTests.cs` 270-280, 335-360, `tests/Datasec.Suite.Server.Tests/PanelCellTests.cs` 640-656. HEAVY: this lane holds the one heavy slot; `heavy.py` queues, never a STOP; whole run last. No device, tenant, Azure, HP or human message; no Jira write; quarantine, never delete; no seat id in repo text. No history.md entry, even at wrap: STATUS only.

## Questions with defaults
Q1 an unpredicted red: (a) STOP q; (b) go on. Q2 a cell unwritable (M16's abort not observable at BASE, M18's fill): (a) STOP q naming it; (b) drop that cell, item stays open. Q3 T6 over 120: (a) keep it, as the neighbouring lines; (b) wrap. Q4 496 counts spent links until their entry drops, past Entra's own 10 minutes: (a) accept (the safe side); (b) STOP q.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (main sha40; hosted Total T; guard counts; skipped; unit/floor; rules count): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

READ-WHOLE-BY-TUESDAY: ____

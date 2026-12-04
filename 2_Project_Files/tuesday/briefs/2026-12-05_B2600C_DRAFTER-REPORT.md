STARTABLE: yes — owed 276 (all three findings) and owed 263's one code-side point (2) are OPEN at main eb63df22 (no PR since #128 touched either Mailflow folder); neither depends on the token-custody card's answer and neither stores, logs or relays a token; kit B2600C (seat X251) is frozen, stamp_check rc 0, ONE heavy slot.

# B2600C drafter report (lane C, seat X251, OXPd Mailflow library, sweep row OX7)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2600C_SEAT-X251_oxpd2-mailflow-reconcile-cancel-and-cells.md`
**64111 bytes** (sha256 `284d670ee845b42b7adc01379428d8abb73e85a2fe708111f3b401302d4e3de7`), sidecar `.measured` 161 lines (sha256 `8e031a46...f481`), `stamp_check.py <kit>` rc 0 (161 claims, 161 measured). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s390/d2600c/`.

**Reading total for the seat: about 165 KB** (kit 64; the project's CLAUDE.md 12; BACKLOG items 276 and 263 about 7; the source files and line ranges of READ WHOLE item 4 about 61, `wc -c` summed by program over the tarball; kit X216's named sections about 20 of its 89). Well inside one Opus window.

## BLUF
- ONE commit, 4 MODIFIED files, 0 added: `MailComposer.cs` (ONE `catch (OperationCanceledException) { created.MarkUnknown(); throw; }` in `SendSettledAsync`, plus three summaries), `MailComposeException.cs` (the `SendRefusedDraftDeleted` summary), the module `README.md` (5 edits), `ReconcileTests.cs` (cells R09-R12, two mailbox helpers, three steps, one `using`).
- 15 frozen edits applied by the drafter's `apply_x251.py` over BASE copies: `EDITS: 15 of 15 applied`. `checks_x251.py` 5 of 5 PASS; `--control` 6 of 6 FIRED. `words.py` clean over the 129 added lines (control 13 of 13). `mutants_c3.py --list`: `LIST: 5 mutants, 1 suites, 4 cells`, rc 0.
- 8 new cases. Mailflow executable `Total: 153` -> `161` (PREDICTED). Hosted total `4892` -> `4900`, rules `1112` unchanged (PREDICTED).
- One behaviour change. Its red proof is RP-A: at BASE's `MailComposer.cs`, R11's two rows are red and nothing else. 5 mutants, one per new cell, two on R12.
- **Not compiled by the drafter.** Step 4 compiles first, and a compile error is a STOP question.

## Items, re-measured at main `eb63df22d95734980b6fedaf5774f190c98e54c2` (GET commits/main 01:01; PR 174; 7 of 7 check-runs success; 0 open PRs)
Instrument: `gh api -X GET commits?path=` for both lane folders. The last commit under each is `43e854cb` (PR 128). Nothing from PRs 129 to 174 touched them. Control: the same query lists 5 earlier Mailflow commits back to `0ee3b091`.
- **276 F2 (a cancelled second send strands the reference): OPEN.** `SendSettledAsync` (`MailComposer.cs:273`) catches `GraphCallException` only (`:279`, `:294`). `ReconcileSendAsync` takes the mark at `:117` before it reads. `catch (OperationCanceledException)` occurs on 1 line of the file (`:137`, the read's). BUILT: D2 (re-arm), R11, `mCancelNotRearmed`, RP-A.
- **276 F3 (the summary reads wider than the rule): OPEN.** `MailComposeException.cs:15` reads "(a final status that is not a success and is not retried, or no token)". BUILT: D1.
- **276 F4 (cells for the second send and a throttled read): OPEN.** `R09_` to `R12_` occur 0 times (control `R08_` 1). No mailbox step cancels a send and no read step answers 429. BUILT: R09 (refusal), R10 (unknown, 3 rows), R11 (cancellation, 2 rows), R12 (throttle, 2 rows) and 4 mutants.
- **263 (2) (the README's earlier sentence does not name the 401 that stood): OPEN.** README `:82` names "no token" and no 401. BUILT: D4R1. Points (1) and (3) are "recorded with no action" by the review, and the records points belong to a records lane. Neither is built (Q-C3).
- **Found while reading, built as D4R0:** the README's opening paragraph (`:3` to `:10`) lists the compose calls without the reconcile and ends "Nothing else is built here yet." This is the B2598 M1 shape (a README contradicting itself across paragraphs). D4R0 names the reconcile (Q-C2).
- **Not in this lane, named in OUTSIDE THE FRAME:** owed 275 is the reconcile's send window (Major; needs a tenant measurement or a design choice). Owed 212 is the deviation register, which is not approved. Owed 254, 286, 300 and 312 are page and Server items.
- **Records lag (commission line 10):** none of the listed closed items (153, 155, 156, 157, 294, 298, 292, 308, 161, 310, 279, 281, 269, 270) is a Mailflow item. Instrument: the commits-by-path query above.

## Custody (card `datasec-oxpd-token-custody-1204`, read by `decision_queue.sh show` into scratch: status open, recommended a, ruling None)
- **Option a** (memory only, customer-held; the server still makes Graph calls): 276 and 263 matter as they stand. `MailComposer` is the server-side send any future compose route would use.
- **Option b** (tokens stay in the panel's browser; OXPd 2 panels only): the C# `MailComposer` would have no caller on OXPd 2, and the items would matter only as the rule a browser-side reconcile copies. They would still matter for any server-side caller that option b leaves (the M577 is excluded from b, so its fate is open).
- **Option c:** they matter as they stand.
- **No item depends on the answer.** The change adds no token path. The token source stays passed into each call and never kept (`MailComposer.cs:21`), and `MailComposeException`'s text stays built from the kind only. Nothing is HELD under the product owner's 14:35 token word.
- No caller of `MailComposer` exists at BASE. Instrument: `grep -rl -F MailComposer` over `src/`, which finds only `src/Datasec.Suite.Mailflow/` and a table row of the panel's Mailflow README. The Server's routes build `MailReader` only (`MailflowRoutes.cs:67`, `:127`).

## OWNS intersection
Checked by program, in two parts:
- **Against the commission table:** my four paths against X249's, X250's and X252's globs: 0, 0, 0 hits. The controls fired: a planted Server.Tests file hit X249 (1), a planted Panel root file hit X250 (1), a planted Server file hit X252 (1), and a planted `Panel/Apps/Mailflow` file hit X250 0 (`<d>/partition.txt`).
- **Against the kits on disk at finish (01:17):** B2600A (X249) owns ONE added file, `tests/Datasec.Suite.Server.Tests/PanelScanStartDeviceTests.cs`. Its only mention of my globs is its own partition sentence naming lane C. B2600B (X250) owns five root-panel and Panel.Tests files and none under my prefixes. Neither kit names any of my four files: 0 and 0, with a planted control of 1 (`<d>/partition-kits.txt`).
- **The B2600D kit was not on disk at finish,** so it was checked against the table's words only.
- **Shared behaviour:** the Server references Mailflow (`Datasec.Suite.Server.csproj:10`), so X249's and X252's Server builds compile my change. No public signature changes.
- **Other kits:** of the non-`.pre-` SEAT kits of 12-04 and 12-05, only X234's (landed as PR 164) names `Datasec.Suite.Mailflow`.

## D-decisions (Tuesday's as coordinator; each a Q)
D1 is the summary. D2 is the re-arm catch on the POST's try only: a cancellation during the DELETE after a refusal marks nothing, by C# catch semantics (DERIVED). D3 covers the three summaries, D4 the README's R0 to R4, and D5 the cells. All are written out in the kit's THE DECISIONS.

## Q-n (defaults, my recommendation = the default)
- **Q-C1 (STOP-CLASS):** close F2 by re-arming, to match the read's cancellation (`:137`, R08). The alternative is to name it in the Limits only. **Recommend re-arm.** It closes the asymmetry the review named, and a re-armed reference still sends only after a read that finds a draft.
- **Q-C2:** add the reconcile to the README opening (D4R0). Recommend yes.
- **Q-C3:** 263 point (2) only. Recommend yes. The rest stays with the records lane (R404).
- **Q-C4 (STOP-CLASS):** every Mailflow test red in the lane's tree is a STOP, outside RP-A's two predicted reds and the mutant runs.
- **Q-C5:** ONE G2 gate, under the G2 row "follow-ups whose mechanism a prior gate already measured" (PR 128's gate). The alternative is G1, if Tuesday treats a send path's duplicate risk as a G1 surface. **Recommend G2:** it is a library with no caller, one catch.
- **Q-C6:** READY by Step 0 + 120, push by Step 0 + 100 (about 60 minutes of heavy work, DERIVED). Use Step 0 + 150 if both slots are busy at launch.
- **Q-C7:** names `X251` / `b2600c-x251` / branch `b2600c/x251-mailflow-reconcile-cancel-and-cells` / pane `Datasec/OXPd2-X251`.

## Chain inputs (DRAFTER_RULES MEASURED LITERALS 4)
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | kit, Stamp S1-S8 | Tuesday's stamp |
| 1 | `<src>` + `heavy.py` (S8); origin; S2 numbers | drafter scratch; Tuesday; GitHub; stamp |
| 2 | files at BASE | Step 1 clone |
| 3 | `edits_x251.json`, `apply_x251.py` | `<src>` -> `<lane>/gate/` (Step 1) |
| 4 | built BASE; edited files; mutants json; empty `redproof/`, `keep-compile/` | Steps 1, 3 |
| 5 | compiled tree; mutants json; `keep/` made in Step 5 | Steps 3, 4 |
| 6 | green tree | Step 5 |
| 7 | staged tree; `checks_x251.py`; `words.py`; message file | Steps 6, 1, written before 7 |
| 8 | commit; origin/main; `hosted3.py`; S2 numbers | Steps 7, 1; stamp |
No step needs a file that a later step makes.

## Lessons from the day carried into the kit
- **B2598 M1** (a README contradicting itself across paragraphs) is the reason for D4R0, and the G2 brief asks for it.
- **The Step 7 `"""` false positive:** no verbatim or raw literal is added (K3 PASS on the draft).
- **REFLIST CENSUS:** not owed. No ProjectReference is added, and BLUF 1 says so.
- **The B-number scanner trap:** OXPd has no `b`+four-digit scanner in `build/` (instrument: `grep -rl -i 'scan1947|B-number'` over `build/` gave 0 files; that scanner is NexusAI's). K5 and `words.py` cover seat ids and B-numbers.
- **PRIOR-WORK STOP counts:** each is given with its exact command for Tuesday to re-run at the stamp.
- **HARD STOP sizing:** HEAVY is sized at about 60 minutes and cites X248's 13-minute actual against its 70 predicted.
- **The kit's OWN-name count:** Q-C7's count was reworded after this kit, its sidecar and this report began to hold `X251` (`ls briefs | grep -i -c X251` was 0 before writing, and 2 at 01:10).
- **ANSWER files of B259x:** none exist, so none applied.

## UNMEASURED / NEVER RUN
- The compile of every frozen line and every mutant.
- RP-A's two reds.
- The local Mailflow total (153 is DERIVED from 25 Facts + 128 InlineData).
- **Whether HttpClient surfaces the fake handler's `OperationCanceledException` to the layer as a caller cancellation for a POST.** R08 proves this for a GET at BASE by the same mechanism (RELAYED by source). R11 is the measurement.
- **Whether `Retry-After: 0` added by `TryAddWithoutValidation` reads as a 0-second wait.** By source it does (`RetryAfterGrammar.cs:37`, `:49` to `:62`, `:74` to `:75`). R12 is the measurement.
- **Whether any analyzer warns on the added code.** `TreatWarningsAsErrors` is true. The same catch shape compiles at `:137` today.
- How Microsoft Graph treats a cancelled send (unknown; no tenant).
- The B2600D kit's file list.

## Outside the fences (disclosure)
- **Reads outside the project:**
  - DRAFTER_RULES.
  - The commissions B2600, B2581 and B2561 (lane rules).
  - The sweep B2580 (rows OX7 to OX12, sections 6 to 8).
  - Kits B2593A whole and B2596 (headings and greps).
  - The verdicts B2594, B2595, B2598 and B2599 (finding tables).
  - The ledger `_ledger_laptop_datasec.md`, rows dated 2026-12-04 (four read in full).
  - Kit X216 (greps), `launch_when_cool.sh` (header).
  - `stamp_check.py` and `decision_queue.sh` (headers).
  - `model-routing.md` (G1, G2 and C2 rows), `models_latest.json`.
  - The B2600A and B2600B kits (partition sections only).
- **Reads in the project:** `BACKLOG.md` (items 263, 276, the Mailflow open-item first lines), `CLARIFICATIONS.md` (the PR 118 and PR 128 notes), `CLAUDE.md` (lines 7 and 82), `.tools` (listing and `heavy-slots`), `<repo>` (`rev-parse` only).
- **The OXPd main tarball** was extracted into scratch without `certificates`, `.key` and `.pem` paths. `Source_Documents/` and key folders were not opened.
- **Writes:** only the kit, its sidecar, this report and scratch files under `d2600c/`.
- **Commands not run:** no build, test, lock, Jira, mail, board, az, ssh, docker or host HTTP. GitHub was read by `gh api -X GET` under OXPd's GH_CONFIG_DIR only (including three job-log GETs for main's push run).
- **The card** was read once by `show` into scratch. No `list`.
- **Load at finish:** `1.39 1.41 1.49`.

LAST READ: Sat  5 Dec 2026 01:17:40 AEDT

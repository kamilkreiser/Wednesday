STARTABLE: YES - kit B2714C, seat X306, lane OXM2 (owed 375 only): 1 test file M, cell R17 (Theory, 2 rows), 3 frozen mutants, no product change, G2, one heavy slot; X304's landing is a rebase case (0 shared paths, by program)
READ LIST: about 158 KB = the kit (53.9 KB) + 103682 B of R2 to R12 by `readlist2714c.py` (under the commission's 220 KB)

# Drafter report B2714C (commission B2714, lane C; Tuesday s451, 2026-12-06)

- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2714C_SEAT-X306_oxpd2-mailflow-reconcile-min-age-row-375.md`. It has 447 lines, 0 non-ASCII bytes and 8 slots (S1 to S7 and the last line).
- **Sidecar:** `<kit>.measured`, 112 lines.
- **Scratch `<d>`:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s451/d2714c/`. The seat's tools are in `<d>/seat-tools/`.
- **Clock:** the first `date` printed `Sun  6 Dec 2026 12:38:35 AEDT`. The last read was at 12:52:49.
- **Seat id X306 was free:**
  - `ls briefs | grep -i -c x306` printed 0 (control x304: 3).
  - `B2714C` names: 0 before writing.
  - `Briefs/` in the project: `x306|b2714c` 0 (control `x303|b2706c` 3).
  - No target existed.

## Commission facts re-measured (12:39 to 12:52)
- **Main:** `d1092ee0e869ce6820fd746536c2cf9b2f173810` (GET 12:39:25 and again at 12:52:49), with parent `2bc821b2` and subject "(#213)". Check-runs: 7 of 7 `completed success`. Open PRs: 0. **This EQUALS the commission.**
- **Records pins (`shasum -a 256` of the live files):** CLARIFICATIONS `b44dd19a18af1692`, BACKLOG `f627ea7bec6e65a2`, history `63e355b0284dd3ec`. Each EQUALS R428's after-hash in the R428 STATUS, lines 96-98 (full sha256 `b44dd19a...d8bb`, `f627ea7b...d8af9`, `63e355b0...b26a`).
- **Highest records entries:** C-327 (`grep -n '^## C-32[4-8]'`: C-324 to C-327 only) and owed 385 (line 3006). So the next C-entry is C-328 and the next owed item is 386; this lane writes neither.
- **X304:** pane `%1659 Datasec/OXPd2-X304`. Its STATUS read `Steps 6-8 done; Step 9 (commit, MAIN MOVED) next` (12:45:58). `matching-refs/heads/b2702a` holds `x299` and `rb1` only; rb2 is not pushed yet (12:42:13).
- **BASE's push run 47591518309** (GET, its job logs): `total: 5226` on both legs; skipped 4 (linux) and 21 (windows); guards 48/46 and 49/47; `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1132 files)`.

## Sweep claims re-read at source (B2705 row Q1, MEASURED at d1092ee0)
- `MailComposer.cs:363` and `:370` read `created.MarkUnknownSend(_time.GetTimestamp());`: **holds**.
- `MailDraft.cs:193` reads `internal void MarkUnknownSend(long timestamp)`: **holds**.
- R10 is at `ReconcileTests.cs:353` and R11 at `:373`: **holds**.
- **Owned set** "`Mailflow/**` and its tests (21)": the tree holds 12 + 9 = 21 entries. No Mailflow file changed since PR 206: `compare 11a39c02...d1092ee0` lists 24 files, 0 of them matching `mailflow` (control `SharePointRoutes` 1).
- **374 is NOT in it:** honoured.

## Differences from the commission and the sweep (these come first)
1. **The sweep says "one ReconcileTests row shaped like R10". The kit makes R17 a Theory with TWO rows by default (Q-1).**
   - Row `notacted503` is the R10 shape. Row `cancel` is the R11 shape.
   - Why: owed 375's WHERE names BOTH restamp sites (`:363` and `:370`), and a Fact alone would leave a mutant at `:370` alive.
   - Alternative (Q-1): a Fact only. That gives total + 1 and drops `mCancelledSendKeepsStamp`.
2. **No product change at all**, so the form differs from B2706C:
   - There is no texts program and no AFTER hash.
   - The kit pins `MailComposer.cs`, `MailDraft.cs` and `ComposeFakes.cs` by their BASE hashes, and check (2) proves the staged Mailflow module is unchanged.
3. **The seat writes the cell, as in B2706C.** The drafter also gives a never-compiled prototype, `r17_prototype.txt` (36 lines). The seat may start from it (Q-3).
4. **The mutant suite lists EVERY cell of the Mailflow test project (56)**, not just the reconcile cells as X290's json did (9).
   - Because of that, a collateral red cannot DIFFER, and the expected `ReconcileTests.R17` must still be red.

## BLUF
- **The cell (R17), step by step:**
  1. First send unknown.
  2. Advance the full minimum age; the reconcile's own send ends unknown (503) or cancelled. The tuple is `(0, 2, 2, 0)`.
  3. Advance the minimum age less 1 s; the reconcile must end `SendOutcomeUnknown`, inner exception null, same reference, tuple `(0, 2, 3, 0)`.
  4. Advance 1 s; the result is `SentNow`, tuple `(1, 3, 5, 0)`.
  - All the tuples are DERIVED by tracing `ReconcileSendAsync`, `SendSettledAsync`, the mailbox scripts and `StepClock`, which starts at 1 day, so a first stamp is never 0.
- **Mutants (frozen, OLD once each):**
  - `mKeepFirstStamp` (gate B2688's m-1 mutant, as `_ = Interlocked.CompareExchange(ref _unknownSince, timestamp, 0L);`);
  - `mUnknownSendKeepsStamp` (`:363`);
  - `mCancelledSendKeepsStamp` (`:370`).
  - PREDICTED Failed counts: 2, 1 and 1. Each reds `ReconcileTests.R17`.
- **Predicted counts:**
  - Mailflow.Tests 168 -> 170 (168 RELAYED from X290 and counted at BASE: 29 `[Fact` + 139 `[InlineData`).
  - Hosted total 5226 -> 5228; rules 1132.
  - Local solution 5226 -> 5228 (5226 RELAYED from X303's rb-solution on the tree that landed).

## Item 13 (frozen rules against each other): pairs checked
1. **R1/check (2) (no `src/**` change) vs D1 and the mutants:** D1 is test-only. The mutants touch `src` only while applied, and Step 6 re-hashes the three pinned files. No exemption needed.
2. **Check (4) (no `-` line) vs D1's insertion point** (before BASE line 484): the prototype diff is `@@ -483,0 +484,36 @@`, with a `-` count of 0 (MEASURED). On a planted deletion, check (4) FAILED as it should.
3. **Check (5) (no `Task.Delay`/`Thread.Sleep`) vs the cell:** the cell moves `StepClock` and never waits. The prototype has 0 hits.
4. **Check (9) (no raw literal) vs the cell:** none (prototype 0).
5. **Check (10)'s name pattern vs D1's frozen name form `R17_<lower_snake>`:** the prototype gave `R17=1`.
6. **Check (6) and `words.py` seat-id patterns vs the label `R17` and the cell text:** no match (prototype 0; `words.py` clean). The controls `_B2714_` and `_X306_` FIRED.
7. **MATCH ("at least these, nothing outside") vs each row:** the suite holds all 56 cells, so no in-project collateral red can DIFFER. Each row expects R17.
8. **`mutants_c3.py`'s "a theory's rows count once" vs the two narrower rows,** which each red ONE row of R17: the label is still red, so they MATCH. The kit says this and asks for `Failed` to be printed per row.
9. **TreatWarningsAsErrors vs the frozen NEW texts:**
   - The discard `_ =` form is already in `src` (LabFiles.cs:448, Audit.cs:124).
   - `0L` avoids generic overload doubt.
   - The conditional reads the internal `long UnknownSince`; no nullable is involved.
   - NOT compiled. A compile fail is a STOP question (as B2706C's `mRootLocation` / ANSWER-1).
10. **`moved_x306.py` STOP list vs X304's six paths:** 0 hits; a planted `ReconcileTests.cs` FIRED (rc 1).

No exemption was written.

## Item 14 (each REFUSE read as the seat acts on a correctly stamped copy)
- **Unfilled slots:** worded "REFUSE when ... prints ANY number other than 0" (B2712A's inversion avoided).
  - Simulated stamped copy: count `0`, `STAMPED` 9, last line `READ-WHOLE-BY-TUESDAY: DONE ...`. So the REFUSE does not fire on a good stamp.
  - The unstamped kit prints 8.
- **"S4 names no answer for one of Q-1..Q-6":** a correct stamp answers all six.
- **Pane census:** a correct S3 lists the panes allowed beside the seat (X304, R429, X305 as live), so the REFUSE fires only on an unnamed OXPd pane.
- **`heavy-slots` not `2\n`:** MEASURED `2  \n` (od -c).
- **`<lane>` exists:** absent at drafting.
- **Branch `b2714c/x306*`:** 0.
- **Toolchain:** dotnet 10.0.404 and gitleaks 8.30.1, MEASURED.

None of these fires on the state as measured.

## Item 15 (the other live lane's paths by program; the security question)
- **X304's paths:** read by `compare 2bc821b2...48e49eb9` (GET), which gave 5 paths, plus `PanelDevices.cs` from kit B2712A Step 7. They were run through the kit's own STOP list (`moved_x306.py`): 0 hits, control fired.
  - Also over the 24 paths landed since PR 206: 0.
  - X305 (lane B) has no file list yet; its landing goes through `moved_x306.py` like any other (stated in the kit).
- **Security (item 11):** "who else can call this with a value they choose".
  - The lane adds no input surface.
  - `MailDraftRef` has an internal constructor, and the clock is injectable only through the internal constructor (`InternalsVisibleTo` names the test project only, csproj line 6).
  - No src caller of the reconcile exists (owed 374).
  - Written into the kit's REQUIRED SECTION.

## D-decisions (Tuesday's defaults)
- **D1:** R17 is added after R16, insertion only.
- **D2:** no product change.
- **D3:** records: 375 is ticked; 374 and 275 are untouched.

## Q-questions (6; none STOP-class)
- **Q-1:** R17's rows. Default: a Theory with `notacted503` and `cancel`. Alternative: a Fact only.
- **Q-2:** mutants. Default: three. Alternative: `mKeepFirstStamp` alone.
- **Q-3:** the prototype. Default: the seat may start from it.
- **Q-4:** a landing of X304 (or any other) first. Default: rebase when `moved_x306.py` passes.
- **Q-5:** G2 (the commission's gate; `model-routing.md:109`), Opus C2 (`:92`), round 1 of 2 (the earlier gate of this code is `GATE B2688-X290: GO WITH FINDINGS`), pane `Datasec/OXPd2-X306`. READY at Step 0 + 150; push by + 130.
- **Q-6:** records, as FOR RECORDS.

## Instruments
- `stamp_check --selftest`: `selftest: OK`.
- `stamp_check <kit>`: rc 0, `112 claims, 112 measured, 0 not measured`. The lines were filled by `<d>/tools/fill_sidecar.py` (B2706C's filler with this corpus; its parser was fixed to read `OK` lines with several spaces), with 17 hand lines in `<d>/hand.txt`.
- `checks_x306.py` on the drafter's staged prototype (BASE tree `37f933de`, R17 prototype inserted): `CHECKS: 10 of 10 PASS, 14 of 14 controls fired`. With a deleted landed line: `CHECK (4) FAIL`, `9 of 10`.
- `mutants_c3.py --list`: `LIST: 3 mutants, 1 suites, 56 cells`. `apply`/`undo` gave `equal True` 3 of 3. `gen_mutants.py` printed OLD-count 1 for each row, and the regenerated json is cmp-equal.
- `words.py --control`: `CONTROL FIRED: 13 of 13`. Over the prototype's added lines and a sample message: `WORDS: clean (2 files)`.
- `moved_x306.py`: X304 gives `MOVED: 6 changed paths, 0 on the STOP list` rc 0. Planted: `7 ..., 1 ...` rc 1.
- THE TOOLS: 10 sha256 values in the kit (the six common tools equal B2706C's).

## Chain inputs
| Step | Inputs | From |
|---|---|---|
| 0 | kit, S1-S7 | stamp |
| 1 | `<src>`, heavy.py, origin, S2 | drafter scratch; S7 |
| 2 | BASE files | Step 1 |
| 3 | prototype, json | Step 1 |
| 4 | cell written; built BASE; json; empty keep-compile | Steps 3, 1 |
| 5 | compiled tree | Step 4 |
| 6 | green tree; json; keep (made here) | Steps 5, 1 |
| 7 | tree after the mutants | Step 6 |
| 8 | staged tree; checks_x306.py, words.py; message (written first) | Steps 7, 1 |
| 9 | commit; origin/main; moved_x306.py; hosted3.py; S2 | Steps 8, 1 |

## UNMEASURED / PREDICTED / NEVER RUN
- **Nothing was built, compiled, tested or mutation-run.**
  - The R17 tuples and the three mutants' reds are DERIVED by tracing.
  - That the two narrow rows leave the 168 landed cells green is DERIVED from gate B2688's full mutant, which ran 168 with 0 failed.
- **Relayed counts:** Mailflow 168 (X290; it agrees with the attribute count) and the local solution 5226 (X303 rb-solution) are RELAYED.
- **X304's rb2 file list** is taken from its kit's Step 7 (rb2 was not pushed at 12:42). After X304 lands, main's total and rules will change (+33 and +2 by its kit's arithmetic, RELAYED). The kit tells the seat to read that main's own push run.
- **X305's file list:** UNMEASURED.

## Outside the fences: disclosure
- **Writes:**
  - the kit, its sidecar and this report;
  - scratch under `<d>`: `src/` (the tarball unpacked without key names), `ox.tar.gz`, `tarlist.txt`, `BACKLOG.md` (a copy), `hosted/` (job logs by GET), `seat-tools/`, `gen/`, `tools/`, `proto/` (`git init`/`add`/`write-tree` in MY scratch copy, no commit), and `facts.txt`, `readlist.txt`, `cmp206.txt`, `x304_*.txt`, `moved_*.out`, `mutants_list.out`, `gen_mutants.out`, `words_*.out`, `hand.txt`, `stamped_sim.md`.
- **Hooks refused two commands; neither ran:**
  - a `=====` echo separator;
  - a `git -C $L/clone init` whose path the hook read unexpanded as outside TUESDAY. It was re-run with the literal scratch path, and git write verbs ran only in `<d>/proto/lane/clone`.
- **Not done:** no `cd` typed. No write in `<project>` or `<repo>`. No decision_queue, no Jira, no build or test, no az, ssh or docker, no /tmp, no mail, no board.
- **Reads:**
  - GitHub by `gh api -X GET` under OXPd's GH_CONFIG_DIR (including job logs);
  - the live BACKLOG (copied by `cat >`), CLARIFICATIONS headings, the R428, X290, X303 and X304 STATUS files, kit B2712A (owned paths and Step 7/9 lines), gate B2688's VERDICT and evidence;
  - `tmux list-panes`, `heavy-slots`.

LAST READ: Sun  6 Dec 2026 12:52:49 AEDT

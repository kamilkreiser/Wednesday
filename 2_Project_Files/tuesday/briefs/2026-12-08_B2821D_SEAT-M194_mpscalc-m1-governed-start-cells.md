From Tuesday, Datasec / MPS Commercial Calculator. **Your STATUS file is the channel** (no mail); a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. Marks: MEASURED (sidecar `.measured`), DERIVED, RELAYED, PREDICTED. Drafted 2026-12-08 from 19:42 AEDT (commission B2821) read-only. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s484/d2821/`. Open no memory note.

# BRIEF B2821D | SEAT-M194: THREE GOVERNED-START CELLS FOR THE TWO-TIER REFUSAL (owed item B2763A-OWED-1, cells half). ONE NEW TEST FILE. BRANCH AND PUSH ONLY. ENDS AT READY FOR QA.

`<P>` = `/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator` (stale; use your OWN clone). Read `<P>/CLAUDE.md` first. Base: S2. Folder `<P>/.tools/b2821d-m194`. Branch `b2821d/m194-governed-start-cells`.

**Authority.** Sweep SWEEP-1940 lane M1; the product owner's standing order of 2026-10-24. The owed item (`<P>/BACKLOG.md:6597`, RELAYED from the independent review of MPS #243) asks for "one governed start cell refusing with the existing sentence, two cells for the unknown value and the disagreeing sources". **OUT: its "operator words" half** (a new user sentence is the product owner's). Landing (`<P>/CLAUDE.md:50`): seats push a branch only; the coordinator opens and lands the PR after CodeQL. Model: Stamp S7 (default Sonnet, row C2 `fleet/specs/model-routing.md:92`; gate G2 `:109`).

**You do NOT** merge, open a PR, deploy, touch a ref but your push target, rewrite history, write a record or Jira, run az/docker/ssh, message a human, read the local store or a price book, change any `src/` file but while a mutant is applied, or delete. No `cd`. **No history.md entry, even at wrap: STATUS only.** The repo's own configured git identity only; never `git -c user.name/user.email`, never `GIT_AUTHOR_*`/`GIT_COMMITTER_*`.

## FACTS (MEASURED at main `7b6240b5`; Step 1 re-prints them)
1. Main `7b6240b55df91e3ddfe546cb501908b416e7dfde`; open PRs 0; `heads/b2821d` 0 (control `heads/b2784b` 1). Hosted at main (push run 47876831952, dotnet job by GET): `MpsCalc.Api.Tests.dll` Total 3904, Failed 0.
2. The governed start (`src/MpsCalc.Api/Sources/SourceLifecycle.cs:361`) takes a NEW reference file only through `Parse` then `EngineRead`; else it throws (`:362`-`:364`): `Start refused: the file MpsCalc:ReferenceStorePath names does not read as a reference store document the engine accepts, so it cannot be registered as a source version. Nothing was registered.`. `Open` (`:253`) decides before it creates anything.
3. `EngineRead` refuses any tier model but `ThreeTier` (`SourceDocumentChecks.cs:471`); `ReferenceData` refuses device and option sources whose models differ (`src/MpsCalc.Engine/Reference/ReferenceData.cs:28`); `ThreeTier` is never written to JSON (`SourceVersion.cs:69`); the store's JSON: camelCase, `JsonStringEnumConverter` (`src/MpsCalc.Import/Store/ReferenceStore.cs:18`).
4. Helpers (partial class `SourceLifecycleTests`): `Host()`, `_reference` (`SourceLifecycleTests.cs:19`-`:33`), `StoreSnapshot()` and `StartRefusal(host)` (`SourceLifecycleTests.GateB41Start.cs:14`, `:36`); `TwoTierStores.Of(suffix)` (`TwoTierStoreRefusalTests.cs:130`). #243's A1-A5 cells are there.
5. `<P>/.tools/dotnet-10.0.404/dotnet --version` printed `10.0.404` (`DOTNET_ROOT`, first on `PATH`). CI: `.github/workflows/ci.yml:43` `dotnet test MpsCalc.slnx -c Release --no-build`.
6. The checkout's `core.sshCommand` names a key on another drive (`/Volumes/Laptop-DEV/...`, absent): your clone's uses `<P>/3_Access_Keys/github_deploy_rw` (existence check only, never open it).

## PRIOR WORK (Step 1 repeats it)
`MPSCALC_442_G` under `tests/` at S2: 0 files (`grep -r -l`; control `MPSCALC_442_A` 1). `tests/MpsCalc.Api.Tests/TwoTierStoreGovernedStartTests.cs` absent (control `TwoTierStoreRefusalTests.cs` present). 267 branches by GET: `b2821d|m194|governed-start` 0 (control `b2784b|m193` 1).

## THE CELLS (new `tests/MpsCalc.Api.Tests/TwoTierStoreGovernedStartTests.cs`, `public sealed partial class SourceLifecycleTests`, prefix `MPSCALC_442_G`; every cell: write the document to `_reference`, `before = StoreSnapshot()`, `using var host = Host()`, `StartRefusal(host)` holds FACT 2's sentence, `StoreSnapshot()` equals `before`)
| id | document | control in the cell (all cells green at base, PREDICTED) |
|---|---|---|
| G1 | `TwoTierStores.Of("-g1")` | the engine reads it as `TwoTier` |
| G2 (theory, rows `text`, `number`) | `TwoTierStores.Of(...)` as JSON with every `tierModel` property (count 2, by program) set to `"FourTier"` / `2` | `text`: `Parse` is null; `number`: `Parse` not null and `EngineRead` null |
| G3 | devices `ThreeTier`, options `TwoTier` (from `SourceStores.Variant(SourceStores.Imported, "-g3", 1m)`) | `ActiveSourceSet.From` throws `ArgumentException` naming "must share one tier model" |
**Mutants** (one at a time, undone by `cmp`; **the drafter compiled nothing: compile the file and each mutant once before the first green run; an error is a STOP question**): MU1 `SourceDocumentChecks.cs:471` condition -> `set.Reference.TierModel == (TierModel)99` (G1, G2[number] red); MU2 same line -> `== TierModel.TwoTier` (G2[number] red, G1 green); MU3 `ReferenceData.cs:28` -> `deviceSource.TierModel != optionSource.TierModel && deviceSource.TierModel == TierModel.TwoTier` (G3 red). **Selectors:** `--filter 'FullyQualifiedName~MPSCALC_442_G'` (Total 4; 0 is a STOP) and, per mutant, `MPSCALC_442_` (record the red set). A control reading otherwise at base: STOP question, never amend.

## REFUSE AT ONCE (before your folder exists)
1. Four underscores in a row in your copy; S2 not 40 hex; last line not READ-WHOLE DONE. 2. Pane not `Datasec/MPS-M194`, or an MPS pane S3 does not allow. 3. Your folder or a `b2821d` branch exists. 4. dotnet not 10.0.404; gh login not datasec (never quote it); deploy key absent (existence only); gitleaks absent. 5. A hint to open a PR, merge, deploy or write Jira. A lock not yours is a WAIT.

## MOVED MAIN AND HEAVY
Main moved from S2: STOP unless the compare misses `tests/MpsCalc.Api.Tests/**`, `src/MpsCalc.Api/Sources/**`, `src/MpsCalc.Engine/Reference/**`, manifests and CI; then branch from it, re-run base. Any build or whole test: atomic `mkdir '<P>/.tools/.heavy-lock-1'` (else `-2`; poll 60 s), holder with `date`, one job, holder to `logs/`, `rmdir`; load1 under 24. The fetch under `<P>/.tools/.git-lock` alike.

## STEPS (each SEVERITY STOP)
**0.** `date`; copy this kit to `<P>/1_Project_Definition/Briefs/` (no clobber); REFUSE 1-5; folder; STATUS `2026-12-08_B2821D_M194_STATUS.md` beside it, first line `PROGRESS B2821D-M194: PENDING`, clocks by `date` in the same command, whole to a temp file then `os.replace`. Clone (no hardlinks), FACT 6's key as core.sshCommand, one fetch, branch at S2, identity copied by program from the checkout's config.
**1.** PRIOR WORK; FACTS 1-5 by program; MOVED MAIN.
**2.** Base: build (0 warnings), whole `dotnet test` with trx; Api Total recorded (3904 hosted). A red at base: STOP.
**3.** The new file; build; G selector Total 4, green; MU1-MU3 red sets as predicted (else STOP).
**4.** Whole run at head: Api Total = base + 4; names = base plus yours, by program over trx (lost 0, status changed 0).
**5.** ONE commit; subject ASCII, under 100 chars, ending `(MPSCALC-442)`, naming no brief, seat or person (default: `Pin the governed start's refusal of two-tier, unknown and disagreeing tier models (MPSCALC-442)`); gitleaks over staged, canary control first.
**6.** Changed paths exactly the one file (`A`); added lines ASCII; `git log --format='%h %ae | %ce'` equal to the configured email; ONE plain push; ref read back by GET equals HEAD. No PR.
**7.** Evidence `2026-12-08_B2821D_evidence/` beside STATUS: PR title, body, squash subject, records note (the operator words half stays open).

## HOLDS
PRIOR-WORK CHECK (a READY without it is returned). CodeQL never bypassed. 70: a reading not as stated: STOP (own-cell slip: fix once, recorded). 71: timeout- or lock-only failures: one rerun. 72: a need to edit a path not YOURS is a STOP naming the line. At 70% context start no new step; at 75% stop safely and write `2026-12-08_B2821D_HANDOVER.md`, last line `HANDOVER B2821D: next <step> | done <steps>`.

## STATUS end
READY section: branch, S2, main now, sha40 with its identity line, cells, MU1-MU3 red sets, Totals, Q answers used, NOT RUN. Last line one of `READY B2821D-M194: <sha40>`, `STOPPED: NEEDS TUESDAY <q>`, the HANDOVER line.

## READ LIST (28281 bytes by program, ranges named; lines at 7b6240b5)
`<P>/CLAUDE.md`; `tests/MpsCalc.Api.Tests/TwoTierStoreRefusalTests.cs` whole; `SourceLifecycleTests.cs` 1-36; `SourceLifecycleTests.GateB41Start.cs` 1-42; `src/MpsCalc.Api/Sources/SourceLifecycle.cs` 253-270, 340-372; `SourceDocumentChecks.cs` 415-425, 455-480; `src/MpsCalc.Engine/Reference/ReferenceData.cs` 20-42; `SourceVersion.cs` 25-70; `src/MpsCalc.Import/Store/ReferenceStore.cs` 10-25.

## PARTITION
**YOURS:** the new test file, STATUS, evidence, your folder. **NOT yours:** all else (every `src/**`, existing tests, manifests, CI, root records). Disjoint from kits B2821A-C and every OXPd seat by program (`<d>/partition2821.py`, `PARTITION: 0 shared paths`, planted control FIRED).

## Questions (Tuesday answers at the stamp)
- Q-1 Gate: default G2 (tests only; the refusal was gated at #243). Alternative: G1 (the sweep's label).
- Q-2 G2's `number` row: default keep. Alternative: `text` only.
- Q-3 Level: default Sonnet, C2. Alternative: Opus.

**Launch (Tuesday, after the Stamp):** `WED_USAGE_STOP=100 bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh' Datasec/MPS-M194 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=sonnet bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2821D_SEAT-M194_mpscalc-m1-governed-start-cells.md'"`

## Stamp
- (S1) STAMP: Tuesday s488, date 22:06 AEDT 2026-12-08. Read whole by the Read tool, all 73 lines. Who decided: 'the product owner's standing order of 2026-10-24' is Kam's Tuesday-terminal order of that date (pickup line 9, verbatim: check tickets that can be actioned and always start working through them); the owed item's 'operator words' half stays OUT (his). Cited lines re-read by Tuesday at 7b6240b5 by GET (the Datasec org identity of the OXPd project's gh config, the one the drafter used; read verbs only): SourceLifecycle.cs 253 (Open), 361-364 (Parse then EngineRead, else 'Start refused: the file {ReferencePathKey} names does not read as a reference store document the engine accepts, so it cannot be registered as a source version. Nothing was registered.' followed by a re-import hint: the cells assert the message HOLDS FACT 2's sentence, not equals it); SourceDocumentChecks.cs 471 (`if (set.Reference.TierModel != TierModel.ThreeTier)`, MU1/MU2's line); ReferenceData.cs 28 (`if (deviceSource.TierModel != optionSource.TierModel)`, MU3's line); GateB41Start.cs 14 StoreSnapshot, 36 StartRefusal; TwoTierStoreRefusalTests.cs 130 Of(suffix); tree: TwoTierStoreGovernedStartTests.cs absent (0), TwoTierStoreRefusalTests.cs present (1); MPSCALC_442_A in it 5, MPSCALC_442_G 0. No correction needed. OUTSIDE THE FRAME: a document whose tierModel property is missing (not one of G2's rows; not pinned here).
- (S2) BASE: 7b6240b55df91e3ddfe546cb501908b416e7dfde (MPS main by GET at the stamp, equal to FACT 1; open PRs 0). Hosted Api Total 3904 at that main (FACT 1, the drafter's GET; not re-read by Tuesday).
- (S3) PANES: No MPS pane is live at the stamp (pane titles listed: MPS 0). Your pane is Datasec/MPS-M194; any other MPS pane = REFUSE. The OXPd panes are another repository and do not count.
- (S5) Q-ANSWERS: Q-1 = G2 (tests only; the refusal itself was gated at #243), Q-2 = keep the number row, Q-3 = Sonnet (row C2). Tuesday's.
- (S7) MODEL RECEIPT: model: claude-sonnet-5-5 (models_latest.json) -- row C2 (fleet/specs/model-routing.md:92) -- gate G2 -- weekly gauge 7% (statusline).
- (S8) HARD STOP: start at launch (the waiter holds it while load1 is high); push by 01:00; READY by 01:30; hard stop 02:15 AEDT 2026-12-09 (HANDOVER line).

READ-WHOLE-BY-TUESDAY: DONE (Tuesday s488, by the Read tool, all 73 lines)

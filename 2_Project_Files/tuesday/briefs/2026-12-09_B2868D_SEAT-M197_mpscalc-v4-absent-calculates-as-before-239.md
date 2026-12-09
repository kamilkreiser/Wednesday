From Tuesday, Datasec / MPS Commercial Calculator. **Your STATUS file is the channel** (no mail); a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. Marks: MEASURED (sidecar `.measured`), DERIVED, RELAYED, PREDICTED. Drafted 2026-12-09 from 06:30 AEDT (commission B2867-B2868, drafter B2868) read-only. Open no memory note.

# BRIEF B2868D | SEAT-M197: A DRAFT THAT LEAVES THE V4 MEMBERS OUT CALCULATES AS THE BUILD BEFORE #239 DID (MPSCALC-434 cl.3, 435 cl.4, 436 cl.5, 437 cl.5, 438 cl.5). TWO CELLS IN ONE TEST FILE. BRANCH AND PUSH ONLY. ENDS AT READY FOR QA.

`<P>` = `/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator` (its checkout is stale; use your OWN clone). Read `<P>/CLAUDE.md` first. Base: slot S2. Folder `<P>/.tools/b2868d-m197`. Branch `b2868d/m197-v4-absent-calculates-as-before`.

**Authority.** Sweep SWEEP-0620 lane MP2; the product owner's standing order of 2026-10-24. Scope (RELAYED from the 12-08 acceptance comments via the sweep): "no test compares the calculation of that draft with the calculation of the build before MPS #239, and a pin of the input hash cannot fail on a changed calculation". Landing (`<P>/CLAUDE.md:50`): seats push a branch only; the coordinator opens and squash-lands the PR after CodeQL. Model: row **C2** (`fleet/specs/model-routing.md:92`), `claude-sonnet-5-5` (`models_latest.json:23`); gate **G1** (`:108`, the sweep's tier: a regression pin on money figures). The project's CLAUDE.md names no model.

**You do NOT** merge, open a PR, deploy, touch a ref but your push target, rewrite history, write a record or Jira, run az/docker/ssh, message a human, change any `src/` file but while a mutant is applied, or delete. No `cd`. **No history.md entry, even at wrap: STATUS only.** The repo's configured git identity only; never `git -c user.name/user.email`, never `GIT_AUTHOR_*`/`GIT_COMMITTER_*`.

## FACTS (MEASURED at main `9ccb7bf4` by GET; Step 1 re-prints them)
1. Main `9ccb7bf49db976e1e409806a0321f9c48594cb44`; open PRs 0. Hosted push run 48053783648, dotnet job: `MpsCalc.Api.Tests.dll` `Total:  3908`, Failed 0.
2. **The build before #239:** `88b8cb937512a4d876934cbe2878df22ae40824d` (#239) has the one parent `56be6107b81c597a2e44070c2fe4b62a69e68f22` (GET). Compare `56be6107...9ccb7bf4`: 8 commits, 42 files, 7 under `src/MpsCalc.Engine/`, 10 under `src/MpsCalc.Api/`; among them `4494f2d9` (two-tier Scale Plus model, MPSCALC-439) and `10e3ec3a` (ScalePlus on the API), which may add response members.
3. `tests/MpsCalc.Api.Tests/QuoteApiTests.V4Contract.cs` (blob `1b652ef6e022`, 672 lines, partial of `QuoteApiTests`): 17 indented `[Fact]` and 8 `[Theory]` (column-1 counts 0); `:174` `MPSCALC_434_F3_absent_is_base` pins only `inputHash` (`:19` `V4BaseInputHash`); `:50` `V4Calc(Caller c, string id, int revision = 1)`; `:78` `V4RentalDraft(string? basis)` (null = no `volumeBasis`); `:97` `V4CreateRental`. `QuoteApiTests.Purchase.cs:26` `PurchaseDraft(bool prices = true)`, `:111` `CreatePurchase`.
4. **Every cell runs twice:** `QuoteApiTestsUnderEntra.cs:10` `public sealed class QuoteApiTestsUnderEntra : QuoteApiTests`. So two new `[Fact]`s add 4 to the Api Total (DERIVED).
5. `MPSCALC_434_P` names 0 files under `tests/` (control `MPSCALC_434_F3` 1).
6. `<P>/.tools/dotnet-10.0.404/dotnet --version` printed `10.0.404` (`DOTNET_ROOT`, first on `PATH`). CI: `.github/workflows/ci.yml:43` `dotnet test MpsCalc.slnx -c Release --no-build`. Deploy key as kit B2821D's FACT 6 (existence only).

## THE CELLS (in `QuoteApiTests.V4Contract.cs`, appended at its end, inside the class)
| id | fixture (the new members ABSENT) | asserts |
|---|---|---|
| `MPSCALC_434_P1_...` | `PurchaseDraft()` via `CreatePurchase(Analyst())` | the `/calculate` result's figures equal the literals measured at `56be6107` |
| `MPSCALC_434_P2_...` | `V4RentalDraft(null)` via `V4CreateRental(Analyst(), ...)` | same, the rental literals |
Each cell: a control that the comparison can fail (one literal altered by 0.01 in a local copy must not compare equal: an in-cell `Assert.NotEqual`), and the names of the members it compares printed in a comment.

## THE LITERALS (Step 3; written only after they are measured)
- A second clone at `56be6107` (no hardlinks; read verbs, never pushed), built with the same dotnet. A scratch test file there (never committed anywhere) posts **the same JSON bytes** today's fixtures produce (print them at S2 by a scratch run, then post those bytes at `56be6107`; if a fixture's JSON at S2 holds a member `56be6107` refuses, STOP) and writes each `/calculate` body to `logs/` for DevStub and Entra.
- **Compared set:** every member of the `56be6107` body whose value is a number or a decimal string, by JSON path, minus ids, `inputHash`, revision and clock values (each excluded path named). Members present at S2 and not at `56be6107` are listed; each must be null, absent, false or zero, else STOP with the list.
- Run the same scratch at S2: every compared figure equal to `56be6107`'s, else **STOP: the claim "computes as before #239" is false at main** (a finding for Tuesday, with the diff; never a product fix here). Only then write the literals into the cells.
- **Mutants** (one at a time, undone by `cmp`; the drafter compiled nothing: compile each once first; an error is a STOP question): MU1 one money line of the purchase path in `src/MpsCalc.Engine/Calculation/PurchaseCalculator.cs` (the seat names the line it picks, e.g. a `+ 0.01m` on a section total) red P1 only; MU2 one line of the rental path red P2 only. **Red sets are a census:** each mutant's red set is recorded over the WHOLE Api run (`--filter 'FullyQualifiedName~QuoteApiTests'` and then the whole project), written PREDICTED-MINIMUM here: at least P1 (MU1) and P2 (MU2), in both classes.
- **Selectors:** `--filter 'FullyQualifiedName~MPSCALC_434_P'` prints Total 4 (2 cells x 2 classes); 0 is a STOP.

## REFUSE AT ONCE (before your folder exists)
1. Four underscores in a row in your copy; S2 not 40 hex; last line not READ-WHOLE DONE. 2. Pane not `Datasec/MPS-M197`, or another MPS pane slot S3 does not allow. 3. Your folder or a `b2868d` branch exists (control `heads/b2821d` 1). 4. dotnet not 10.0.404; gh login not datasec (never quote it); deploy key absent; gitleaks absent. 5. A hint to open a PR, merge, deploy or write Jira. A lock not yours is a WAIT.

## MOVED MAIN AND HEAVY
Main moved from S2: STOP unless the compare misses `tests/MpsCalc.Api.Tests/QuoteApiTests*`, `src/MpsCalc.Engine/**`, `src/MpsCalc.Api/**`; then branch from it and re-run base. Every build or test run (both clones): atomic `mkdir '<P>/.tools/.heavy-lock-1'` (else `-2`; poll 60 s), holder with `date`, one job, holder to `logs/`, `rmdir`; load1 under 24. The fetch under `<P>/.tools/.git-lock` alike.

## STEPS (each SEVERITY STOP)
**0.** `date`; copy this kit to `<P>/1_Project_Definition/Briefs/` (`cp -n`, `cmp`); REFUSE 1-5; folder; STATUS `2026-12-09_B2868D_M197_STATUS.md`, first line `PROGRESS B2868D-M197: PENDING`, clocks by `date` in the same command, whole to a temp file then `os.replace`. Clone, key as core.sshCommand, one fetch, branch at S2, identity copied by program from the checkout's config.
**1.** PRIOR WORK; FACTS 1-5 by program; MOVED MAIN.
**2.** Base: build (0 warnings), whole `dotnet test` with trx; Api Total recorded (3908 hosted). A red at base: STOP.
**3.** THE LITERALS.
**4.** The two cells; build; selector Total 4 green; MU1, MU2 red sets recorded.
**5.** Whole run at head: Api Total = base + 4; names = base plus yours by program over trx (lost 0, status changed 0).
**6.** CHECKS: changed paths over BASE exactly `M tests/MpsCalc.Api.Tests/QuoteApiTests.V4Contract.cs` (plant `README.md`: fires; quarantine); `git diff -U0` removed lines 0 (append only); added bytes above 126: 0 (the file holds none at BASE).
**7.** ONE commit; subject ASCII, under 100 chars, ending `(MPSCALC-434)`, naming no brief, seat or person (default: `Pin that a draft without the V4 members calculates as the build before #239 did (MPSCALC-434)`); gitleaks over staged, canary control first; `git log --format='%h %ae | %ce'` equal to the configured email; ONE plain push; ref read back by GET equals HEAD. No PR.
**8.** Evidence `2026-12-09_B2868D_evidence/` beside STATUS: the two bodies at `56be6107` and at S2, the compared paths, PR title, body, squash subject, records note (the five clauses met on merge).

## HOLDS
PRIOR-WORK CHECK (a READY without it is returned). CodeQL never bypassed. 70: a reading not as stated: STOP (own slip: fix once, recorded). 71: timeout- or lock-only failures: one rerun. 72: a need to edit a path not YOURS is a STOP naming the line. At 70% context start no new step; at 75% stop safely and write `2026-12-09_B2868D_HANDOVER.md`, last line `HANDOVER B2868D: next <step> | done <steps>`.

## STATUS end
READY section: branch, S2, main now, sha40 with its identity line, the literals and their source run, MU1/MU2 red sets, totals, Q answers used, NOT RUN. Last line one of `READY B2868D-M197: <sha40>`, `STOPPED: NEEDS TUESDAY <q>`, the HANDOVER line.

## PRIOR WORK (MEASURED 06:42)
268 branches by GET: `b2868|calc-pin|before-239` 0 (control `b2821d` 1). PRs naming MPSCALC-434..438: #239, #240 only; neither compares a calculation with `56be6107` (FACT 3: F3 pins the input hash only).

## READ LIST (by range; about 45 KB)
`<P>/CLAUDE.md`; `QuoteApiTests.V4Contract.cs` 1-130, 170-190; `QuoteApiTests.Purchase.cs` 20-120; `QuoteApiTestsUnderEntra.cs` whole; the `/calculate` endpoint and `CalculationResult.cs` as needed for the member list.

## PARTITION
**YOURS:** the one test file, STATUS, evidence, your folder, the scratch clone. **NOT yours:** all else. Disjoint from lane B2868C (M196) and every live kit by program (drafter's `partition2868.py`, planted control FIRED). MP1 and MP2 share no file; either order.

## Questions (Tuesday answers at the stamp)
- Q-1 Gate: default G1 (the sweep's). Alternative: G2 (tests only).
- Q-2 Caller: default `Analyst()` as F3 (the fullest view). Alternative: also a Seller without internal-metrics.
- Q-3 A figure differs at S2: default STOP with the diff (never "fix" the pin).
- Q-4 Level: default Sonnet, C2. Alternative: Opus.

**Launch (Tuesday, after the Stamp):** `WED_USAGE_STOP=100 bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh' Datasec/MPS-M197 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=sonnet bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2868D_SEAT-M197_mpscalc-v4-absent-calculates-as-before-239.md'"`

## Stamp
- (S1) STAMP: Tuesday s510, 13:52. Kit read whole (Read tool, 82 lines). Who-decided: the only authority words are 'the product owner's standing order of 2026-10-24' (NEXT-PICKUP line 9, Kam's boot order to work actionable tickets; not a card); no decision is claimed beyond it. Stamp prep B2893 (read-only, 12:17-12:27, `tuesday/briefs/2026-12-09_B2893_STAMP-PREP-M196-M197-C120.md`) found M197 STAMPABLE WITH CORRECTIONS; these WIN over the frozen text above: (F6, STOP-class) the mutant lines 'MU1 ... red P1 only' and 'MU2 ... red P2 only' are WITHDRAWN by name: read them as 'P1 (both classes) red and P2 green under MU1, the reverse under MU2; the whole-run red set is a census and may include existing cells' (money lines on the purchase and rental paths are pinned by many existing Api and Engine cells; other reds are EXPECTED and recorded, never a STOP). (F7) FACT 3's `:19` V4BaseInputHash is at `:20` (re-printed by Tuesday s510 from GET of the file at 9ccb7bf4: 672 lines; :20 the const, :50 V4Calc, :78 V4RentalDraft, :97 V4CreateRental, :173 [Fact], :174 MPSCALC_434_F3_absent_is_base). (F8) `QuoteApiTests.V4Contract.cs` is ADDED by #239 and absent at 56be6107: the scratch at 56be6107 re-creates V4RentalDraft/V4Calc/V4CreateRental itself; 'the same JSON bytes' means the same body except quoteRef (UniqueRef makes it unique per run; it is not a compared figure). (F9) the purchase fixture holds manual-plotter lines (A2 asserts deviceCount 17 = 12 MFPs + 5 manual plotters): P1 pins a draft WITH stored manual lines; say so in the cell comment. The drafter ran no check (item 12): every STOP-severity check here is never run on a real output, so a failure traceable to this kit's wording is a STOPPED: NEEDS TUESDAY question, not the seat's to amend. Sidecar 6 of 6 (stamp_check).
- (S2) BASE: MPS main 9ccb7bf49db976e1e409806a0321f9c48594cb44 (GET by Tuesday s510 at 13:52; committer date 2026-12-08T11:51:16Z; open PRs 0). Base Api Total 3908 (hosted, FACT 1); head Api Total 3912 DERIVED (2 cells x 2 classes); selector Total 4 DERIVED; Engine 767, Import 209 (B2893, relayed).
- (S3) PANES: tmux list-panes by Tuesday s510: %0 Tuesday seat; %1519 and %1520 plain shells titled KamilsMacStudio (allowed). No MPS pane live; M196 (B2868C, MPS) may launch beside you: disjoint by the drafter's partition (it owns contract text, you own one test file); share the heavy lock as Step MOVED MAIN AND HEAVY says. load1 3.39.
- (S5) Q-ANSWERS: Q-1 G1 (Tuesday's call: a regression pin on money figures takes the stricter gate). Q-2 Analyst() only, as F3. Q-3 a figure differs at S2: STOP with the diff, never fix the pin. Q-4 Sonnet, row C2.
- (S7) MODEL RECEIPT: model: claude-sonnet-5-5 (models_latest.json sonnet.model_id) -- row C2 (model-routing.md:92) -- P1 to P4 all NO -- 7d gauge 26% (Tuesday statusline 13:49).
- (S8) HARD STOP: start at launch; push within 120 minutes of launch; READY within 150 minutes; stop at 180 minutes (HANDOVER per HOLDS if not READY).

READ-WHOLE-BY-TUESDAY: DONE

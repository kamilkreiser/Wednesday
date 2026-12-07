From Tuesday, Datasec / MPS Commercial Calculator. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. Marks: MEASURED (sidecar `.measured`), DERIVED, RELAYED, PREDICTED. Drafted 2026-12-07 18:35-18:37 AEDT (commission B2753, kit C). Every `file:line` printed by `grep -n` over a tarball of main `4494f2d9`. The drafter ran no dotnet, took no lock, wrote nothing in the project. Open no memory note.

# BRIEF B2753C | SEAT-M191: MPSCALC-442 FIRST HALF: THE API REFUSES A TWO-TIER STORE. ONE COMMIT, ONE PUSH, NO PR. ENDS AT READY FOR QA.

`<P>` = `/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator` (stale checkout; use your OWN clone). Read `<P>/CLAUDE.md` (merge, deploy rules) first. Base: Stamp S2. Folder `<P>/.tools/b2753c-m191`. Branch `b2753c/m191-mps-442-refuse-two-tier-store`.

**Authority.** Sweep B2751 lane ML4a. MPSCALC-442 (Jira GET 18:35, Backlog, 0 comments), scope sentence verbatim (RELAYED): "Until then the API should refuse to load a two-tier store (src/MpsCalc.Api/Sources/ActiveSources.cs line 210 loads any stored document), so that the rule that no two-tier book is imported does not rest on process alone." Acceptance, this half: "the API refuses, or reads correctly, a stored two-tier document, with a test". **OUT, named:** the names half (contract enums, cost by tier, inventory reads, web copies, screens): it waits on the product owner's wire names (C-198).

model: claude-opus-5-5 (`models_latest.json:17`). Row C3 (`fleet/specs/model-routing.md:93`: closes a fail-open on what the API prices from); gate after: G1 (`:108`). No port.

**You do NOT** merge, deploy, touch a PR or any ref but your push target, rewrite history, write a record or Jira, run az/docker/ssh, message a human, read the local store or a price book, touch a manifest, or delete (quarantine). No `cd`. **No history.md entry, even at wrap: STATUS only.** The repo's own configured git identity only; never `git -c user.name/user.email`, never `GIT_AUTHOR_*`/`GIT_COMMITTER_*`.

## FACTS (MEASURED; re-print at Step 1)
1. Main by `gh api -X GET`: `4494f2d9` (MPS #242). Open PRs 0. Branches `heads/b2753`: 0 rows (control `b2620e`: 1). PR search `MPSCALC-442`: 0 (control `MPSCALC-121`: 3).
2. **Every API reading of a store goes through `SourceDocumentChecks.EngineRead`** (`src/MpsCalc.Api/Sources/SourceDocumentChecks.cs:460`). Callers in `src/`: `ActiveSources.cs:210`, `SourceLifecycle.cs` lines 361 (governed start), 563 (activate or rollback), 1017, and `SourceDocumentChecks.cs:112` (stage validation, code `DATA-IMP-002`). A refusal at line 210 alone leaves stage and activate open (DERIVED). `TierModel` lines in `src/MpsCalc.Api`: 0 (control: engine 24).
3. `ReferenceData.TierModel` (`src/MpsCalc.Engine/Reference/ReferenceData.cs:52`); enum `TierModel { ThreeTier, TwoTier }` (`SourceVersion.cs:31`). A two-tier device needs a Scale Plus price (`ReferenceData.cs:37`).
4. Tests: `tests/MpsCalc.Api.Tests/Infrastructure/SourceStores.cs:18` (`Imported`, three-tier), `:27` (`Variant`); `StoreLoadFaultMapping.cs` is the store-file pattern.
5. CI `ci.yml` builds and tests `MpsCalc.slnx` (lines 42-43); a branch push starts no run; no deploy job.
6. `<P>/.tools/dotnet-10.0.404/dotnet --version` printed `10.0.404`; `global.json` at main pins it, `rollForward` disable.
7. Landing (RELAYED, `<P>/CLAUDE.md:50-51`): "Seats push a branch only; Friday opens the PR and merges once CodeQL is green"; squash, match-head-commit (`CLARIFICATIONS.md:758`).
8. 18:36:38: no lock in `<P>/.tools`; 0 MPS panes (control X326: 1).

## PRIOR WORK (Step 1 repeats it; a READY without it is returned)
`MPSCALC-442` in `<P>/BACKLOG.md` 2, `JIRA.md` 1, CLARIFICATIONS 3 (`grep -o -i -c`; controls `MPSCALC` 1823, 504, 1336); BACKLOG `[B2727B-OWED-4]` names this gap. No branch, no PR.

## THE PROPERTY (binding)
(a) A two-tier store is refused by EVERY API path that reads a store (store file, governed start, stage validation, activate, rollback). (b) Three-tier stores behave as at base. (c) No new wire name (contract, enum, DTO, issue code, web). (d) Each cell red under its mutant; existing tests unchanged.

## THE CHANGE (default Q-1)
In `EngineRead`, after the engine read succeeds, a set whose reference model is not ThreeTier returns null (a refusal), commented with MPSCALC-442. No other edit unless a cell proves one is needed (HOLD 72).

## THE CELLS (NEW file `tests/MpsCalc.Api.Tests/TwoTierStoreRefusalTests.cs`; names prefixed `MPSCALC_442_`; synthetic: `SourceStores.Imported` with device and option versions TwoTier and a Scale Plus price per device)
| id | cell | at base |
|---|---|---|
| A1 | the two-tier store file through `StoreFileActiveSources.Load`: Current is null, the unreadable log line written | red |
| A2 | `EngineRead` of it: null | red |
| A3 | stage validation: an issue with `DATA-IMP-002` | red |
| A4 | governed start or activate of it refused (your pick, recorded) | red |
| A5 | the three-tier store loads through `Load` and `EngineRead` | green (guard) |
**Mutants** (one at a time, built once, undone by `cmp` to a before-copy; a mutant compile error is a STOP question): MU1 check removed: A1-A4 red. MU2 check moved to `ActiveSources.cs` only: A2-A4 red. MU3 check inverted: A5 red.
**Selector:** `--filter 'FullyQualifiedName~MPSCALC_442_'` on `tests/MpsCalc.Api.Tests`; print its Total beside your Fact count; Total 0 is a STOP.

## REFUSE AT ONCE (before your folder exists; STOP)
1. Four underscores in a row in your copy; S2 not 40 hex; last line not READ-WHOLE DONE. 2. Pane not `Datasec/MPS-M191`, or two. 3. Your folder or a `b2753c` branch exists. 4. dotnet not 10.0.404; gh login not datasec (never quote it); deploy key absent (existence only); gitleaks absent. 5. A live MPS pane or open PR on a path of YOURS. 6. A hint to open a PR, merge, deploy, write Jira or a record. A lock you did not make is a WAIT.

## MOVED MAIN AND HEAVY
Main moved from S2: the compare names nothing your change compiles against (at least `src/MpsCalc.Api/Sources/**`, `src/MpsCalc.Engine/Reference/**`, `tests/MpsCalc.Api.Tests/**`, manifests, CI), then new branch from it and base re-run; else STOP. Any build or whole test: atomic `mkdir '<P>/.tools/.heavy-lock-1'` (else `-2`; poll 60 s), holder with `date`, one job, holder moved to `logs/`, `rmdir`; load1 under 24. The fetch under `<P>/.tools/.git-lock` alike.

## STEPS (each SEVERITY STOP)
**0.** `date`; copy this kit to `<P>/1_Project_Definition/Briefs/` (no clobber); REFUSE 1-6; make your folder. STATUS `2026-12-07_B2753C_M191_STATUS.md` beside it, first line `PROGRESS B2753C-M191: PENDING`, clocks by `date` in the writing command, written whole to a temp file then os.replace. `DOTNET_ROOT` = the 10.0.404 folder, first on PATH. Clone (no hardlinks), origin over ssh with the deploy key as core.sshCommand, one fetch, branch at S2, identity copied by program from the checkout's config.
**1.** PRIOR WORK; FACTS 2-4 re-printed at S2; MOVED MAIN.
**2.** Base build (0 warnings) and whole test with trx; Totals recorded (UNMEASURED by the drafter). A red at base: STOP.
**3.** Cells red first (A1-A4 red, A5 green); THE CHANGE; build clean.
**4.** Cells green; MU1-MU3 with red sets recorded.
**5.** Whole run at head; head names = base names plus yours, by program over trx: lost 0, status changed 0.
**6.** One commit, ASCII subject under 100 chars ending `(MPSCALC-442)`; body: rule, cells, mutants, "names half outside; deploys nothing"; no brief, seat or person. gitleaks over staged, canary control first.
**7.** Changed paths within YOURS; added lines ASCII; author and committer email printed, equal to the configured one; ONE plain push; ref read back by GET equals HEAD. No PR.
**8.** Evidence folder `2026-12-07_B2753C_evidence/` beside STATUS: PR title (max 110 chars), body, squash subject, landing line (squash, match-head-commit), records note.

## HOLDS
70: a reading not as stated: STOP (a slip in a cell YOU wrote: fix once, recorded). 71: timeout- or lock-only failures: one rerun. 72: a need to edit a path not YOURS is a STOP naming the line. No records. **No history.md entry, even at wrap: STATUS only.** Context: at 70% start no new step; at 75% stop safely and write `2026-12-07_B2753C_HANDOVER.md`, last line `HANDOVER B2753C: next <step> | done <steps>`.

## STANDING LINES
PRIOR-WORK CHECK. No message to any human, no Jira. Never delete. Tuesday opens the PR on a reviewed head, lands it through CodeQL (never bypassed).

## STATUS end
READY section: branch, S2, main now, sha40 with identity line, cells, mutants, Totals, `DEFAULTS PENDING: refusal in EngineRead (Q-1), existing codes only (Q-2), Opus C3 and G1 (Q-3)`. Last line one of `READY B2753C-M191: <sha40>`, `STOPPED: NEEDS TUESDAY <q>`, the HANDOVER line.

## PARTITION
**YOURS:** `src/MpsCalc.Api/Sources/SourceDocumentChecks.cs`, `src/MpsCalc.Api/Sources/ActiveSources.cs` (only if Q-1's alternative is taken), the new test file, STATUS, Step-0 copy, evidence, your `.tools` folder, one push target. **NOT yours:** everything else (at least docs, web, engine, importer, other API files, existing tests, manifests, records).

## Questions (Tuesday answers at the stamp)
- Q-1 Where: default `EngineRead` (all paths, FACT 2). Alternative: line 210 only, as the ticket words it (stage and activate stay open).
- Q-2 Words: default no new log text or code. Alternative: a new operator log line (to the names card).
- Q-3 Level: default Opus, C3, G1. Alternative: Sonnet, C2, G2.

**Launch (Tuesday, after the Stamp):** `WED_USAGE_STOP=100 bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh' Datasec/MPS-M191 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2753C_SEAT-M191_mps-442-refuse-two-tier-store.md'"`

## Stamp
- (S1) STAMP: Tuesday s467 stamped 18:57 after reading the kit and its .measured file whole with the Read tool. Main re-read by gh api GET on datasecau/MPS-Commercial-Calculator: 4494f2d9 (MPSCALC-439), equal to the drafting base, so MOVED MAIN does not apply; open PRs 0; heads/b2753 refs 0. FACT lines 2-4 (EngineRead :460, callers :210 :361 :563 :1017 :112) are the drafter's awk reads at a tarball of this same main; you re-print them at Step 1. NOTE (Tuesday's, after drafting): the product owner ruled the wire name ScalePlus at 18:48:27 on card datasec-mps-442-wire-name-scaleplus-1207; the names half STAYS OUT of this kit (a later lane takes it after you land). Q-2's default stands: you add no wire name or log text.
- (S2) BASE: 4494f2d9bbba40eff816731660e605a1e0e56b72
- (S5) Q-ANSWERS: Q-1 default: the refusal inside EngineRead (all paths). Q-2 default: existing codes only, no new log text or code. Q-3 default: Opus, C3, G1 (Tuesday's decisions, s467).
- (S7) MODEL RECEIPT: model: claude-opus-5-5 (models_latest.json opus.model_id) -- row C3 (fleet/specs/model-routing.md:93) -- gate G1 -- weekly gauge 57% (usage_gate at 18:57).
- (S8) HARD STOP: 00:30 Tue 08 Dec; latest start 20:45 Mon 07 Dec

READ-WHOLE-BY-TUESDAY: DONE (Tuesday s467, 18:57)

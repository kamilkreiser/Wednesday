From Tuesday, Datasec / MPS Commercial Calculator. **Your STATUS file is the channel** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. Marks: MEASURED (sidecar `.measured`), DERIVED, RELAYED, PREDICTED. Drafted 2026-12-07 from 20:39 AEDT (commission B2763, kit B) by a read-only drafter (GitHub GET, a tarball of main; no dotnet, npm or lock). Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s469/d2763/`. Open no memory note.

# BRIEF B2763B | SEAT-M192: MPSCALC-442 NAMES HALF: THE API SENDS ScalePlus, THE SCREENS SHOW Scale Plus. BRANCH AND PUSH ONLY. ENDS AT READY FOR QA.

`<P>` = `/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator` (stale; use your OWN clone). Read `<P>/CLAUDE.md` first. Base: Stamp S2. Folder `<P>/.tools/b2763b-m192`. Branch `b2763b/m192-mps-442-names-scaleplus`.

**Authority.** The product owner's 2026-12-07 ruling (RELAYED, verbatim): "The API sends ScalePlus for the new top tier; Scale keeps its value. The screens show Scale Plus." It answers the rule that every new contract name goes to him first (C-198). Sweep lane ML4b. MPSCALC-442's acceptance for this half is THE PROPERTY below (RELAYED from its text). **MPS #243's refusal stays (Q-1).**

Model: Stamp S7 (default Sonnet, row C2 `fleet/specs/model-routing.md:92`; gate G1 `:108`). No port.

**You do NOT** merge, open a PR, deploy, touch a ref but your push target, rewrite history, write a record or Jira, run az/docker/ssh, message a human, read the local store or a price book, or delete. No `cd`. **No history.md entry, even at wrap: STATUS only.** The repo's own configured git identity only; never `git -c user.name/user.email`, never `GIT_AUTHOR_*`/`GIT_COMMITTER_*`.

## FACTS (MEASURED at main `7d2b54da`; Step 1 re-prints them)
1. Main `7d2b54da044aaf37576f41ce439357f546930bde` (MPS #243); open PRs 0; refs `heads/b2763b` 0 (control `heads/b2753c` 1).
2. **Where the names live:** `<d>/pointers_b.tsv` (33 rows: path, line, literal), checker `<d>/evid_b.py`: drafter's run `ROWS 33 PASS 33 DIFF 0`; planted `<d>/pointers_b_planted.tsv` reads `ROWS 1 PASS 0 DIFF 1`. Copy all three; run both at S2. Key rows: contract `openapi.json` :1165 :1214 applied tier, :958 override, :1271 pool tier (plain string), :2131 cost by tier; DTOs use the ENGINE enum `Tier`, which already has `ScalePlus` (`Records.cs:27`); `InventoryEndpoints.cs` :320 :332 and `QuoteEndpoints.cs:1064` read Core, Growth and Scale; `PriceViewColumns.tsx` :41 :79 print the raw tier.
3. **NOT the tested shape (name each in STATUS):** stored quotes and hashes (enum stored by name, `Records.cs:19`; DERIVED); nulls omitted (`ApiJson.cs:24`, so a nullable member is absent from three-tier answers; DERIVED); old books (no importer path is yours); web code switching on a tier (`case '`/`=== '` lines naming a tier 0; control: all such lines 371); the customer proposal (tier internal); a running two-tier store (refused by #243; UNMEASURED).
4. Seam: `FixedActiveSources` (`ActiveSources.cs:173`) serves a set without the store read, so cells price a two-tier set while the refusal stays (DERIVED).
5. Contract sync takes TWO commits (`web/src/api/contract.sync.test.ts:21`): commit the contract, run `node scripts/sync-contract.mjs <that commit>` in `web/`, commit `web/src/api/generated/`. CI `ci.yml` :43 dotnet test, :67 `npm test`, lint, e2e.
6. `<P>/.tools/dotnet-10.0.404/dotnet --version` printed `10.0.404` (`DOTNET_ROOT`, first on `PATH`). Node: CI pins 24 (`ci.yml:58`); no drive-local node; the machine has v26.13.0: a web result unlike CI is a question.
7. Landing (RELAYED, `<P>/CLAUDE.md:50-51`): seats push a branch only; PR and merge after CodeQL are the coordinator's.

## PRIOR WORK (Step 1 repeats it)
`ScalePlus` under `src/MpsCalc.Api`, `docs/api`, `web/src` at S2: 0 each (`/usr/bin/grep -r -i -c`; control `src/MpsCalc.Engine` fires). PR search `ScalePlus` finds only 243.

## THE PROPERTY (binding)
(a) Under a two-tier source every tier the API sends is `Scale` or `ScalePlus` (applied tier, cost by tier, availability), and the contract lists `ScalePlus` wherever it lists `Scale` for an output. (b) Three-tier answers byte for byte as before; existing tests unchanged. (c) Screens show `Scale Plus` for `ScalePlus`, other words as today. (d) No other new wire name; the override input stays four values (Q-2). (e) #243's cells stay green. (f) Each new cell red under its mutant.

## THE CELLS (new `tests/MpsCalc.Api.Tests/TwoTierNamesApiTests.cs`, prefix `MPSCALC_442_Names_`; one new web test file)
| id | cell | base (PREDICTED) |
|---|---|---|
| N1 | two-tier set via FixedActiveSources: pool of 40+ is `ScalePlus`, below is `Scale`; body valid against the contract | red |
| N2 | inventory row of a two-tier device: cost by tier scale and scalePlus only; available | red |
| N3 | option list of a two-tier device: Available | red |
| N4 | three-tier inventory and calculation bodies equal to base, no `scalePlus` key | green |
| W1 | price view shows `Scale Plus` for `ScalePlus` | red |
| W2 | three-tier inventory cost column unchanged | green |
**Mutants** (one at a time, undone by `cmp`): MU1 `ScalePlus` out of :1165 (N1 red); MU2 inventory back to Core, Growth, Scale (N2 red); MU3 display map removed (W1 red); MU4 `scalePlus` written for three-tier (N4 red). **Compile the new files and each mutant once before the first green run; a compile error is a STOP question** (the drafter compiled nothing). **Selectors:** `--filter 'FullyQualifiedName~MPSCALC_442_Names_'` and the web file path; print each Total; 0 is a STOP.

## REFUSE AT ONCE (before your folder exists)
1. Four underscores in a row in your copy; S2 not 40 hex; last line not READ-WHOLE DONE. 2. Pane not `Datasec/MPS-M192`, or another `Datasec/MPS-M` pane. 3. Your folder or a `b2763b` branch exists. 4. dotnet not 10.0.404; gh login not datasec (never quote it); deploy key absent (existence only); gitleaks absent. 5. A hint to open a PR, merge, deploy or write Jira. A lock not yours is a WAIT.

## MOVED MAIN AND HEAVY
Main moved from S2: STOP unless the compare misses YOURS, `src/MpsCalc.Engine/**`, `tests/MpsCalc.Api.Tests/**`, manifests and CI; then branch from it, re-run base. Any build, `npm ci` or whole test: atomic `mkdir '<P>/.tools/.heavy-lock-1'` (else `-2`; poll 60 s), holder with `date`, one job, holder to `logs/`, `rmdir`; load1 under 24. The fetch under `<P>/.tools/.git-lock` alike.

## STEPS (each SEVERITY STOP)
**0.** `date`; copy this kit to `<P>/1_Project_Definition/Briefs/` (no clobber); REFUSE 1-5; make your folder; STATUS `2026-12-07_B2763B_M192_STATUS.md` beside it, first line `PROGRESS B2763B-M192: PENDING`, clocks by `date` in the same command, whole to a temp file then `os.replace`. Clone (no hardlinks), deploy key as core.sshCommand, one fetch, branch at S2, identity copied by program from the checkout's config.
**1.** PRIOR WORK; FACTS 1-5 by program; MOVED MAIN.
**2.** Base: build (0 warnings), whole dotnet test with trx, web lint and `npm test`; Totals recorded. A red at base: STOP.
**3.** Cells red first; the change (contract, DTO, the three reads, one display map, the docs sentence); commit 1 (contract, API, cells); sync; commit 2 (generated, web, docs).
**4.** Cells green; MU1-MU4 red sets recorded; #243's `MPSCALC_442_` cells green.
**5.** Whole runs at head: head names = base plus yours, by program over trx (lost 0, status changed 0); web totals base plus yours.
**6.** Subjects ASCII, under 100 chars, ending `(MPSCALC-442)`; no brief, seat or person named. gitleaks over staged, canary control first.
**7.** Changed paths within YOURS; added lines ASCII; `git log --format='%h %ae | %ce'` per commit equal to the configured email; ONE plain push; ref read back by GET equals HEAD. No PR.
**8.** Evidence `2026-12-07_B2763B_evidence/` beside STATUS: PR title (max 110 chars), body, squash subject, records note.

## HOLDS
70: a reading not as stated: STOP (own-cell slip: fix once, recorded). 71: timeout- or lock-only failures: one rerun. 72: a need to edit a path not YOURS is a STOP naming the line. **No history.md entry, even at wrap: STATUS only.** At 70% context start no new step; at 75% stop safely and write `2026-12-07_B2763B_HANDOVER.md`, last line `HANDOVER B2763B: next <step> | done <steps>`.

## STANDING LINES
PRIOR-WORK CHECK (a READY without it is returned). No message to any human, no Jira. Never delete (quarantine). CodeQL never bypassed.

## STATUS end
READY section: branch, S2, main now, both sha40 with identity lines, cells, mutants, Totals, FACT 3's list, Q answers used. Last line one of `READY B2763B-M192: <sha40>`, `STOPPED: NEEDS TUESDAY <q>`, the HANDOVER line.

## PARTITION
**YOURS:** `docs/api/openapi.json`, `docs/API.md`, `docs/ENGINE.md` (line 175 only), `web/src/api/generated/*` (sync script only), in `src/MpsCalc.Api/`: `Contracts/Dtos.cs`, `Inventory/InventoryEndpoints.cs`, `Quotes/QuoteEndpoints.cs`; in `web/`: `src/screens/PriceViewColumns.tsx`, `src/screens/inventory/InventoryScreen.tsx` and its `.test.tsx`, `e2e/inventory.spec.ts`, `src/api/stub/inventory.ts`; the two new test files, STATUS, evidence, your folder. **NOT yours:** all else, at least `src/MpsCalc.Api/Sources/**`, `src/MpsCalc.Engine/**`, `src/MpsCalc.Import/**`, `web/src/screens/FleetGrid.tsx`, existing tests, manifests, CI, every root records file.

## Questions (Tuesday answers at the stamp)
- Q-1 Refusal: default KEEP #243's refusal. Alternative: lift it (needs a product-owner card).
- Q-2 Override input: default stays Auto, Core, Growth, Scale (MPSCALC-258 owns a Scale Plus override). Alternative: add `ScalePlus` (engine enum, `FleetGrid.tsx`).
- Q-3 `openapi.json:1271` pool tier: default stays a plain string. Alternative: the applied tier enum.
- Q-4 Level: default Sonnet, C2, G1. Alternative: Opus, C3.

**Launch (Tuesday, after the Stamp):** `WED_USAGE_STOP=100 bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh' Datasec/MPS-M192 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=sonnet bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2763B_SEAT-M192_mps-442-names-scaleplus.md'"`

## Stamp
- (S1) STAMP: STAMPED 21:36:52 AEDT Mon 2026-12-07 by Tuesday s470. Read whole by Tuesday (Read tool): this kit (84 lines) and the B2763 drafter report (64 lines). Checked at source in the stamp action: main = 7d2b54da044aaf37576f41ce439357f546930bde (GET, repo datasecau/MPS-Commercial-Calculator); open PRs 0; `heads/b2763b` 0 (control `heads/b2753c` 1); `.heavy-lock-1`, `.heavy-lock-2`, `.git-lock`, your folder: absent (control `b2763a-r436` present); Briefs `B2763B` 0 (control `B2763A` 2); dotnet 10.0.404; MPS panes 0 (cockpit status 21:34). Who decided: `decision_queue.sh show datasec-mps-442-wire-name-scaleplus-1207` = ruled a, client_project Datasec/MPS Commercial Calculator, ruled_ts 18:48:45, option a detail equal to the kit's quoted ruling word for word. Note: `<P>/CLAUDE.md:50-51` says the coordinator role opens the PR and merges; for this seat it changes nothing (push the branch only). R436's records commit f8a3ba0e (C-220 holds this ruling) is in the root records repo, not your clone. The pointer checker's drafter run is at this same main; Step 1 re-runs it.
- (S2) BASE: 7d2b54da044aaf37576f41ce439357f546930bde
- (S5) Q-ANSWERS: Q-1 KEEP #243's refusal (cells use FixedActiveSources). Q-2 the override input stays Auto, Core, Growth, Scale. Q-3 `openapi.json:1271` stays a plain string. Q-4 Sonnet, row C2, gate G1. All four are the drafter's defaults, chosen by Tuesday.
- (S7) MODEL RECEIPT: model: claude-sonnet-5-5 -- row C2 (fleet/specs/model-routing.md:92) -- P2 -- weekly gauge 67%
- (S8) HARD STOP: 02:30 AEDT Tue 2026-12-08 (latest start 23:30 Mon)

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s470, 21:36:52 AEDT 2026-12-07

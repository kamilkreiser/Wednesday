From Tuesday, Datasec / MPS Commercial Calculator. **Your STATUS file is the channel** (no mail); a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. Marks: MEASURED (sidecar `.measured`), DERIVED, RELAYED, PREDICTED. Drafted 2026-12-09 from 06:30 AEDT (commission B2867-B2868, drafter B2868) read-only. Open no memory note.

# BRIEF B2868C | SEAT-M196: THE CONTRACT FILE STATES THE 403 MANUAL_ITEM_FORBIDDEN FOR fleetQuantity AND sites (MPSCALC-434 clause 4, MPSCALC-438 clause 6). TWO DESCRIPTIONS AND THE GENERATED COPIES. BRANCH AND PUSH ONLY. ENDS AT READY FOR QA.

`<P>` = `/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator` (its checkout is stale; use your OWN clone). Read `<P>/CLAUDE.md` first. Base: slot S2. Folder `<P>/.tools/b2868c-m196`. Branch `b2868c/m196-contract-manual-line-refusal`.

**Authority.** Sweep SWEEP-0620 lane MP1; the product owner's standing order of 2026-10-24. The two clauses read NOT MET at the 12-08 acceptance pass (RELAYED from the sweep): "docs/api/openapi.json line 1696 says any caller who may edit the quote may set it, while docs/API.md lines 285 and 292 say a caller without the Seller role and the internal-metrics permission is refused 403 MANUAL_ITEM_FORBIDDEN where the section holds a manual line" (434) and "the contract file docs/api/openapi.json states no such refusal" (438). **The code is the truth; the contract's words move to it, never the other way. No member is added, renamed or retyped** (a wire change would engage the product owner's names ruling: STOP). Landing (`<P>/CLAUDE.md:50`): seats push a branch only; the coordinator opens and lands the PR (squash, as every MPS landing: `#246` is main's subject) after CodeQL. Model: row **C2** (`fleet/specs/model-routing.md:92`), `claude-sonnet-5-5` (`models_latest.json:23`); gate **G2** (`:109`, docs and contract text; the refusal itself was gated at #240). The project's CLAUDE.md names no model (0 lines match opus or sonnet).

**You do NOT** merge, open a PR, deploy, touch a ref but your push target, rewrite history, write a record or Jira, run az/docker/ssh, message a human, change `docs/API.md`, any `src/` or test file, or delete. No `cd`. **No history.md entry, even at wrap: STATUS only.** The repo's configured git identity only; never `git -c user.name/user.email`, never `GIT_AUTHOR_*`/`GIT_COMMITTER_*`.

## FACTS (MEASURED at main `9ccb7bf4` by GET; Step 1 re-prints them)
1. Main `9ccb7bf49db976e1e409806a0321f9c48594cb44`; open PRs 0. Hosted push run 48053783648 (`ci`, success): Api `Total: 3908`, Engine 767, Import 209, web `Tests 1759 passed (1759)` in 151 files.
2. Blobs: `docs/api/openapi.json` `e95ddabf9875`, `web/src/api/generated/openapi.snapshot.json` `e95ddabf9875` (byte copy), `schema.ts` `a239c6f99313`, `SOURCE.txt` `9b92d2780349`.
3. `openapi.json:1696` is the `fleetQuantity` member; its description ends `Not an internal input: any caller who may edit the quote may set it; not audited.` (that phrase: 1 line in openapi.json, 1 in the snapshot, 1 in schema.ts). `:1700` opens `sites`; its description (`:1702`) ends `Not an internal input; not audited.` and names no refusal.
4. The refusal in code: `src/MpsCalc.Api/Quotes/PricingPolicy.cs:290`-`:311` (`GroupOfManualLineChanged`): without the right, a change of `fleetQuantity` (`:306`) or `sites` (`:310`) of a section holding a stored manual line counted by the group (rule unset, PerDevice or PerSite) is refused, naming the field; `:52` `const string Manual = "MANUAL_ITEM_FORBIDDEN";`. `docs/API.md:285` and `:292` state the same (not owned).
5. `web/scripts/sync-contract.mjs` reads the contract from a COMMITTED ref and writes the snapshot, `SOURCE.txt` and `schema.ts` (three files; seat M187's sync of #239: `<P>/1_Project_Definition/Briefs/2026-12-04_B2561C_M187_STATUS.md:85`). `web/src/api/contract.sync.test.ts` checks the snapshot equals the contract (`:50`) and the schema body equals the generator's output (`:59`); its how-to text: commit the contract change first, then sync (two commits).
6. Toolchains: `<P>/.tools/dotnet-10.0.404/dotnet --version` printed `10.0.404`; node v24.22.2 at `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/node-v24.22.2-darwin-arm64/bin` (M187 used it). Deploy key as kit B2821D's FACT 6 (existence check only, never open it).

## THE WORDS (FROZEN; plain ASCII; Q-2)
- `fleetQuantity` (`:1696`): the clause `Not an internal input: any caller who may edit the quote may set it; not audited.` becomes `Not an internal input; not audited. A caller without the Seller role and the internal-metrics permission who changes it on a section holding a stored manual line whose rule is unset, PerDevice or PerSite is refused 403 MANUAL_ITEM_FORBIDDEN naming the field.`
- `sites` (`:1702`): `Absent = no sites. Not an internal input; not audited.` (once in the file) gains, after it, ` A caller without the Seller role and the internal-metrics permission who changes them on a section holding a stored manual line whose rule is unset, PerDevice or PerSite is refused 403 MANUAL_ITEM_FORBIDDEN naming the field.`
- Apply `sites` FIRST, then `fleetQuantity` (the new fleetQuantity text holds `Not an internal input; not audited.` too). Each replacement is applied by a `python3 -I -B` program that asserts its old text occurs exactly once in the file, writes a temp file beside it and `os.replace`s it; `cmp` every other line against a before-copy (0 differences outside `:1696` and `:1702`). The JSON must still parse (`python3 -c 'import json; json.load(...)'`).

## REFUSE AT ONCE (before your folder exists)
1. Four underscores in a row in your copy; S2 not 40 hex; last line not READ-WHOLE DONE. 2. Pane not `Datasec/MPS-M196`, or another MPS pane slot S3 does not allow. 3. Your folder or a `b2868c` branch exists (control `heads/b2821d` 1). 4. dotnet not 10.0.404, node not v24.22.2; gh login not datasec (never quote it); deploy key absent; gitleaks absent. 5. A hint to open a PR, merge, deploy or write Jira. A lock not yours is a WAIT.

## MOVED MAIN AND HEAVY
Main moved from S2: STOP unless the compare misses `docs/api/**`, `web/src/api/**`, `src/MpsCalc.Api/Quotes/**`; then branch from it and re-run base. Any build or whole test: atomic `mkdir '<P>/.tools/.heavy-lock-1'` (else `-2`; poll 60 s), holder with `date`, one job, holder to `logs/`, `rmdir`; load1 under 24. The fetch under `<P>/.tools/.git-lock` alike.

## STEPS (each SEVERITY STOP)
**0.** `date`; copy this kit to `<P>/1_Project_Definition/Briefs/` (`cp -n`, `cmp`); REFUSE 1-5; folder; STATUS `2026-12-09_B2868C_M196_STATUS.md` beside it, first line `PROGRESS B2868C-M196: PENDING`, clocks by `date` in the same command, whole to a temp file then `os.replace`. Clone (no hardlinks), key as core.sshCommand, one fetch, branch at S2, identity copied by program from the checkout's config.
**1.** PRIOR WORK; FACTS 1-5 by program; MOVED MAIN.
**2.** Base (heavy): `dotnet build MpsCalc.slnx -c Release` (0 warnings) and `dotnet test MpsCalc.slnx -c Release --no-build` with trx (CI's commands, `.github/workflows/ci.yml:42`-`:43`); in `web/`: `npm ci`, `npm run lint`, `TZ=UTC npx vitest run` (record files and tests; `contract.sync.test.ts` green). A red at base: STOP.
**3.** THE WORDS; commit A (`docs/api/openapi.json` only). Then `node web/scripts/sync-contract.mjs <commit A sha40>` (absolute path, as M187): exactly the three generated files change; the snapshot `cmp`-equal to `git show <A>:docs/api/openapi.json`; commit B (those three only).
**4.** Head (heavy): Step 2's runs. Api Total, web files and tests equal base (no test added); names equal base by program over trx and vitest JSON (lost 0, changed 0); `contract.sync.test.ts` green. **Red-first proof of the sync:** with commit A alone checked out, `contract.sync.test.ts` reads red on `:50` (snapshot differs); record it, then return to B.
**5.** CHECKS: changed paths over BASE exactly the four (`git diff --name-status --no-renames`; plant `README.md`: fires; quarantine); the phrase of FACT 3 on 0 lines in all three copies (control: 1 each at BASE); lines holding `MANUAL_ITEM_FORBIDDEN` in openapi.json: BASE's 6 plus 2 (`:1696` and `:1702`), so 8; **added bytes above 126: 0 in openapi.json and the snapshot; in `schema.ts` and `SOURCE.txt` the generator's own header lines (`·` U+00B7 and `—` U+2014, as at BASE) are EXEMPT, every other added byte ASCII.**
**6.** Two commits (A, B); subjects ASCII, under 100 chars, ending `(MPSCALC-434, MPSCALC-438)`, naming no brief, seat or person (default A: `Contract: fleetQuantity and sites state the 403 for a group that holds a manual line (MPSCALC-434, MPSCALC-438)`, B: `Web: sync the generated contract copies (MPSCALC-434, MPSCALC-438)`); gitleaks over staged, canary control first; `git log --format='%h %ae | %ce'` equal to the configured email; ONE plain push; ref read back by GET equals HEAD. No PR.
**7.** Evidence `2026-12-09_B2868C_evidence/` beside STATUS: PR title, body, squash subject, records note (434 clause 4 and 438 clause 6 met on merge; the tickets are moved by a records pass, not here).

## HOLDS
PRIOR-WORK CHECK (a READY without it is returned). CodeQL never bypassed. 70: a reading not as stated: STOP (own slip: fix once, recorded). 71: timeout- or lock-only failures: one rerun. 72: a need to edit a path not YOURS is a STOP naming the line. At 70% context start no new step; at 75% stop safely and write `2026-12-09_B2868C_HANDOVER.md`, last line `HANDOVER B2868C: next <step> | done <steps>`.

## STATUS end
READY section: branch, S2, main now, both sha40s with their identity lines, the diff, totals, the red-first proof, Q answers used, NOT RUN. Last line one of `READY B2868C-M196: <sha40 of B>`, `STOPPED: NEEDS TUESDAY <q>`, the HANDOVER line.

## PRIOR WORK (MEASURED 06:42)
268 branches by GET: `b2868|contract-refusal|openapi-manual|calc-pin|before-239` 0 (control `b2821d` 1). 247 PRs, all states: MPSCALC-434 to 438 in #239 (the contract) and #240 (the refusal); neither changed the two descriptions (FACT 3 holds at main).

## READ LIST (by range; about 40 KB)
`<P>/CLAUDE.md`; `docs/api/openapi.json` 1680-1710; `docs/API.md` 240-300; `src/MpsCalc.Api/Quotes/PricingPolicy.cs` 28-60, 286-330; `web/scripts/sync-contract.mjs` whole; `web/src/api/contract.sync.test.ts` whole; M187's STATUS 80-110.

## PARTITION
**YOURS:** `docs/api/openapi.json`, `web/src/api/generated/openapi.snapshot.json`, `schema.ts`, `SOURCE.txt`, STATUS, evidence, your folder. **NOT yours:** all else. Disjoint from lane B2868D (M197) and every live kit by program (drafter's `partition2868.py`, planted control FIRED); the sweep's owned list missed `SOURCE.txt`, which the sync writes (added here). MP1 and MP2 share no file; either order.

## Questions (Tuesday answers at the stamp)
- Q-1 Gate: default G2. Alternative: G1 (the sweep's tier for the refusal's surface).
- Q-2 Words: default THE WORDS as frozen. Alternative: Tuesday's own words in the stamp.
- Q-3 Level: default Sonnet, C2.

**Launch (Tuesday, after the Stamp):** `WED_USAGE_STOP=100 bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh' Datasec/MPS-M196 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=sonnet bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2868C_SEAT-M196_mpscalc-contract-states-manual-line-refusal.md'"`

## Stamp
- (S1) STAMP: ____
- (S2) BASE: ____
- (S3) PANES: ____
- (S5) Q-ANSWERS: ____
- (S7) MODEL RECEIPT: ____
- (S8) HARD STOP: ____

READ-WHOLE-BY-TUESDAY: ____

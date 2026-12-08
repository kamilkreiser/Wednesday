From Tuesday (Datasec coordinator), Datasec / NexusAI. **Channel:** STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/1_Project_Definition/Briefs/2026-12-09_B2853D_STATUS.md` and its last line; Tuesday answers in `2026-12-09_B2853D_(ADDENDUM|ANSWER)-<n>_*.md` under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/`. Marks: MEASURED (sidecar `.measured`), DERIVED, RELAYED, PREDICTED, UNMEASURED. Drafted 2026-12-09 from 01:05 AEDT by drafter B2853 (read-only, no jest).

# BRIEF B2853D - SEAT-N232: NEXUSAI RD-1066, TWO TEST FILES STOP SHARING THE REPOSITORY'S DATA FOLDER; ONE COMMIT, NO PR, ENDS AT READY

## CONTEXT RULES
**The recipe is seat N226's run (RD-387, landed as PR 307):** STATUS `1_Project_Definition/Briefs/2026-12-08_B2831A_STATUS.md` and tools `.tools/b2831a/tools/` (read-only; copy, `2831` renamed `2853d` by program). `lane2831.sh` refuses a test file already in the tree; this lane edits two EXISTING files, so your copy replaces them in LN and restores BASE's bytes at a4. No memory note.

## IDENTITY AND AUTHORITY
- Pane `Datasec/NexusAI-N232`, `pwd -P` `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI`. Row **C2** (`fleet/specs/model-routing.md:92`), `claude-sonnet-5-5` (`models_latest.json:23`); gate **G2** (`:109`: tests and test infrastructure only), round 1 of 2.
- Sweep SWEEP-2240 lane N4. `CLAUDE.md:273` "**Tuesday can authorise:** merges"; `1_Project_Definition/CLARIFICATIONS.md:2067`: "Never squash, never rebase" (#306, #307 are merge commits). **Branch only, no PR:** Tuesday opens, gates and merges through CodeQL (never bypassed).

## THE TICKET (RELAYED from SWEEP-2240; Jira not read by the drafter)
RD-1066 (Task, created 2026-11-30 per HISTORY.md). Scope: "the bookkeeping test writes into a data folder of its own that it passes in, or the rd421 case pins its own data folder, with a run that holds the two files together". No product file changes.

## FACTS AT MAIN (MEASURED by GET at 01:06 to 01:12)
- main `c80d9b331786c23997bfb4b429dc63e2e05ffde0` (since the sweep's `2370e3b4`: PRs 306, 307, neither file touched); open PRs 0. Blobs: bookkeeping `69992dc12fe8`, rd421 `4fad267c8b9e`, `backend/jsonStorage.js` `84052ae02c1a`. Counts file: 7078 tests, 461 suites.
- `__tests__/data-dir-selection-bookkeeping.test.js:42` `LOCAL_APP_SETTINGS = path.join(__dirname, '..', 'data', 'settings.json')`; `:73` writes real settings there in `beforeAll`; `:76`-`:79` restore in `afterAll`; `:48`-`:53` the resolver runs in a spawned `node -e`.
- `__tests__/rd421-sentinel-machine-id-follows-store-dir.test.js:105` `JsonStorage.resolveDataDir()` with DATA_DIR unset; `:107` `expect(dir).toBe(c.homeData)`.
- `backend/jsonStorage.js:1022` Priority 5 is `path.join(__dirname, '../data')`, returned at `:1023`-`:1026` when it holds user configuration; Priority 4 (`:1009`-`:1018`) returns `$HOME/data` only when it holds configuration, else it is only the fallback.
- **The race (DERIVED from those lines):** while bookkeeping's `beforeAll` has written real settings into the repository's `data/`, rd421's `:105` returns the repository folder, not `c.homeData`, so `:107` is red. jest runs the two files in two workers at once.
- **Drafter's toy probe** (node v24.22.2, a two-line module, NOT the project): with `<T>/backend` a symlink, `node --preserve-symlinks` gives `__dirname/../data` = `<T>/data`; without the flag, the real folder's. Whether `jsonStorage.js` loads so (its requires, `node_modules`) is UNMEASURED.

## THE PROPERTY
While either file runs, nothing writes `data/settings.json` of the repository tree under test, OR rd421's resolve does not depend on that file: run together, both files are green every time; each file's own cells assert what they asserted at BASE.

## THE WORK (you write it; nothing frozen; Q-1 picks the side)
- **Default (a), bookkeeping side:** `resolveWith` runs the resolver from a temp tree `<T>` (mkdtemp) holding symlinks `backend` and `node_modules` to the tree's own, with `node --preserve-symlinks`; the fixture is `<T>/data/settings.json`; nothing is written under the repository. Step 3 measures that the spawned resolver loads and returns `<T>/data` for the real fixture; if not, use (b) under `## DEVIATIONS`.
- **(b), rd421 side:** the server-shape cell first writes user configuration into `c.homeData/settings.json`, so Priority 4 wins whatever `data/` holds; its HMAC asserts stay.
- **Cells:** keep every existing cell name and assertion; add at most one cell per file, each with a CONTROL.
- **Proof that can fail (the race), in the lane:** a **plant** run puts real settings in the lane tree's `data/settings.json` (what `:73` writes), runs rd421 alone, then removes it: at BASE the `:107` cell is red (PREDICTED), under (b) green. Under (a) the proof is a **watch**: a poller samples the tree's `data/settings.json` every 50 ms while bookkeeping runs alone: at BASE it appears (PREDICTED), at head never. Then **together**: both files in one jest call, `--maxWorkers=2`, 10 runs at head, 0 reds required; 10 at BASE, reds reported.
- **Mutants** (`mut2853d.tsv`, test-side, applied in LN only): MD1 under (a) restores `:42`'s repository path (watch fires); under (b) drops the planted user configuration (plant run red at `:107`).
- Before the first green run `node --check` each changed file; print each file's describe lines and one test name; a total of 0 is a STOP. The drafter compiled nothing.

## SCOPE
```OWNS-B2853D
+ __tests__/data-dir-selection-bookkeeping.test.js
+ __tests__/rd421-sentinel-machine-id-follows-store-dir.test.js
+ scripts/verify-expected-counts.json                        (project command ONLY)
+ .tools/b2853d/** and b2853d-nodot/**
+ 1_Project_Definition/Briefs/2026-12-09_B2853D_*
+ origin: ONE push creating refs/heads/b2853d/data-dir-race
```
PARTITION (drafter report, by program, control fired): disjoint from B2853A, B, C, from PR 307's and 306's files and from N226's OWNS; open PRs 0. The counts file is shared by all four B2853 lanes: ONE NexusAI seat at a time, and each starts on a main that holds the previous lane's merge (Q-2).

## STEPS (`K` = `.tools/b2853d`; trees `b2853d-nodot/lane` slot 3, `b2853d-nodot/vf` slot 9, PREDICTED by `worktreeSlot()` (`__tests__/helpers/test-server.js:90`; control b2831a 2, 7))
0. `date`; copy this kit to Briefs; refuse on a blank Stamp slot, another NexusAI pane or existing `.tools/b2853d`; read the recipe.
1. Clone, BASE, `npm ci` as the twin's Step 1 (node v24.22.2 first on PATH). BASE = origin/main by GET; if it moved off the HEADS AT LAUNCH sha: both test blobs unchanged, else STOP. Re-print each pointer above by `grep -n`.
2. Trees; wrappers from the twin's by program (diff in STATUS).
3. Measure option (a)'s spawned load once (plain node, no jest); author the two files, `mut2853d.tsv`, the plant and watch scripts; `node --check` each.
4. Lane (`session-tools/nexusai-lock.sh jest`, tag `b2853d-lane`): plant or watch at BASE red as predicted; green over both files and the neighbours (every `__tests__/data-dir-*` file at least); the 10-run together check; MD1 red exactly its set.
5. Counts in `vf` (`b2853d-linux-update`): VERDICT PASS, BASE's pair plus your added cells (suites unchanged).
6. ONE commit, plain ASCII, key RD-1066 only, no seat, kit, card, person or sha; underscore-aware names scan (`(?<![A-Za-z])<name>(?![a-z])`, control `_by_<name>_`); gitleaks staged. Plain verify (`b2853d-verify-plain`).
7. Local CodeQL (`.tools/b2831a/cq/runcq.sh` copied by program): `NEW high+ 0`; rc 1 or 2 is a STOP.
8. ONE push of the typed sha40 (no force), read back by GET. While running, last line `WORKING: B2853D <step> <clock from date>`.

## LOCK BUDGET (Tuesday's, from B2753B ANSWER-1)
At most FIVE jest acquisitions: lane, linux-update, verify-plain, plus two lane re-runs ONLY for a slip in your own cell (`## DEVIATIONS`). Never a sixth: ask.

## HOLDS
ONE NexusAI seat at a time (jest lock); Tuesday proposes the order D, B, A, C, smallest first (a proposal, not a rule). No deploy, PR, merge, Jira, mail or message to a human; never delete (quarantine); no force-push, amend, reset, rebase, squash, stash, cherry-pick; no `cd`; jest only inside an acquisition; never touch `slots-jest`, `MIN_TESTS`, `MIN_SUITES`, `VERIFY_EXPECTED_FILE`, `jest.config.js`, any `__tests__/helpers/` file or any product file. **No history.md entry, even at wrap: STATUS only.** The repo's configured git identity only (no `git -c user.*`, no `GIT_AUTHOR_`/`GIT_COMMITTER_`). STATUS whole to a temp file, then `os.replace`. Reds of other cells: kit B2724A's HOLD 72 (its line 112) only. At ~70% context start no new step; at ~75% stop safely and write `2026-12-09_B2853D_HANDOVER.md`, last line `HANDOVER B2853D: next <step> | done <steps>`.

## PRIOR WORK (MEASURED 01:10)
570 branches by GET: 0 match `rd-?1066` or `b2853` (control `b2831a` 1); PR search `"RD-1066"` 0 (control `"RD-387"` 1). The key appears at main only in HISTORY.md. A READY without PRIOR WORK is returned.

## READY
STATUS `## READY`: BASE, commit, parent, `git log --format='%h %ae | %ce'` (configured email), diff, the option taken, plant/watch and together counts, VERDICTs, CodeQL, PRIOR WORK, DEVIATIONS, FOR RECORDS (the 46 other test files that unset DATA_DIR were not reviewed for the same race), NOT TESTED (hosted runner order), Q answers. Last line `READY B2853D-N232: <commit sha40>`, or `STOPPED: NEEDS TUESDAY <one question>`.

## Questions
- Q-1 Side: default (a) the bookkeeping file stops writing the repository folder (it removes the writer for every file); (b) only if (a)'s load fails.
- Q-2 Sequence: default start only on a main holding the previous B2853 lane's merge (the counts file); else STOP.
- Q-3 Level: default Sonnet C2, G2 round 1 of 2.

## Stamp
- STAMP (Tuesday, time, what Tuesday read, Q-ANSWERS Q-1 to Q-3): Tuesday s494, Wed 2026-12-09 01:41:32 AEDT. Read whole (Read tool); by GET at c80d9b33: bookkeeping :42, :48-53, :73, :76-79; rd421 :105, :107; jsonStorage.js :1009-1026 printed and hold; NexusAI CLAUDE.md:273 (Tuesday authorises merges) and CLARIFICATIONS.md:2067 (never squash, never rebase) read. Model: routing row C2 Sonnet stands (lesson 2026-11-21 line 16: Opus or lower by the table; NexusAI CLAUDE.md names no model rule). Q-1 (a), with (b) under DEVIATIONS if Step 3 shows the spawned load fails. Q-2 (a): this is the FIRST B2853 lane, so it starts on main as it stands. Q-3 (a) Sonnet C2, G2 round 1 of 2.
- HEADS AT LAUNCH (main, both test blobs, refs/heads/b2853d, open PRs, NexusAI panes): main c80d9b331786c23997bfb4b429dc63e2e05ffde0; bookkeeping blob 69992dc12fe8, rd421 blob 4fad267c8b9e, jsonStorage.js 84052ae02c1a (GET at 01:41:13); matching-refs heads/b2853d 0 (control b2831a 1); open PRs 0; NexusAI panes 0 (cockpit.sh status, Datasec/NexusAI rows 0; the same listing holds OXPd2 rows).
- LAUNCH WINDOW (load1, seats beside you, latest start): load averages at stamp 9.55 9.29 6.01; beside you: OXPd seats only (X374, X375, X376, X378: another project, another lock); latest start 02:41 AEDT.
- HARD STOP (absolute AEDT): 2026-12-09 07:41.
Launch: `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/NexusAI-N232 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=sonnet WED_USAGE_STOP=100 bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2853D_SEAT-N232_nexusai-rd1066-data-dir-race.md'"`

READ-WHOLE-BY-TUESDAY: DONE

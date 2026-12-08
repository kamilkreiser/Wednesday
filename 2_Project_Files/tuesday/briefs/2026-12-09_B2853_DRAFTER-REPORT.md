STARTABLE: A (B2853A, N229, RD-1018) YES; B (B2853B, N230, RD-1024) YES; C (B2853C, N231, RD-1027) YES; D (B2853D, N232, RD-1066) YES. All four can start after Tuesday's Stamp, ONE at a time (jest lock). Tuesday's proposed order: D, B, A, C. Each starts on a main that holds the previous lane's merge, because all four rewrite `scripts/verify-expected-counts.json`. Drafter B2853, Wed 2026-12-09, about 01:05 to 01:25 AEDT.

## BLUF
- Four kits from SWEEP-2240 lanes N1 to N4. `stamp_check.py` exits 0 on all four (5, 31, 10 and 15 claims measured).
- main moved since the sweep: `2370e3b4` -> `c80d9b331786c23997bfb4b429dc63e2e05ffde0` (#306 HISTORY.md; #307 the RD-387 seed guard: `server.js` +1 -6, `seedDemoData.js`, the rd387 test, the counts file). Read by GET compare at 01:06. Open PRs: 0 at 01:06 and 01:19.
- **What moved:** PR 307 took 5 lines out of `server.js` above 5133.
  - N2: the route moved `:16041` -> `:16036`.
  - N3: the user-cost logs moved `:8773-8784` -> `:8768`, `:8772`, `:8779`.
  - Every other cited line is unchanged: `marketplaceJwt.js:90`, rd445 `:13`, `accessAudit.js:46-49`/`:48`, bookkeeping `:42`/`:73`/`:76-78`, rd421 `:107`.
- **N1 finding:** `jose` 6.1.3 is an ES module only (`"type": "module"`). jest's config transforms no `jose`, and no committed test loads it for real. My plain-node probe loads it and shows the gap the ticket names: a dropped `audience` option accepts a wrong-audience token. Whether jest 29 can `require` it in-process is UNMEASURED. Kit A makes that a one-cell trial inside the lane lock, with a spawned-node fallback (Q-2).
- Hosted counts at main's push: the `Build` run for c80d9b33 (48076362479) was still in progress at 01:19. The previous main's Build (04344b80, run 48064326416, logs zip by GET) printed `VERDICT: PASS — 7071/7071 tests passed across 460 suites`. The counts file at main reads 7078 / 461 (= 7071/460 + rd387's 7 cells and 1 suite). See the end line for the c80d9b33 result.

## Per kit
| Kit | Path (bytes) | Owned | Gate / model | Read list |
|---|---|---|---|---|
| A N229 RD-1018 | `2026-12-09_B2853A_SEAT-N229_nexusai-rd1018-real-jose-cell.md` (10700) | NEW `__tests__/rd1018-marketplace-jwt-real-library.test.js`; counts | G1 security (who-else answered: any webhook caller picks the Bearer); Opus row C3 `model-routing.md:93`, `claude-opus-5-5` (`models_latest.json:17`) | about 114 KB |
| B N230 RD-1024 | `..._B2853B_SEAT-N230_nexusai-rd1024-refused-caller-reads-nothing.md` (11029) | NEW `__tests__/rd1024-refused-caller-reads-nothing.test.js`; `backend/services/accessAudit.js` comment `:47-:48` only; counts | G1 (access control); Opus C3 | about 143 KB |
| C N231 RD-1027 | `..._B2853C_SEAT-N231_nexusai-rd1027-chat-class-check-reverts.md` (10676) | NEW `__tests__/rd1027-chat-class-check-reverts.test.js`; counts | G1 (endpoint text to users); Opus C3 | about 146 KB |
| D N232 RD-1066 | `..._B2853D_SEAT-N232_nexusai-rd1066-data-dir-race.md` (10521) | the two existing test files; counts | G2 test-infra; Sonnet row C2 `:92`, `claude-sonnet-5-5` (`:23`) | about 115 KB |

- **Read lists:** DERIVED from file sizes. Each includes about 84 KB of shared reading (NexusAI CLAUDE.md, the recipe STATUS, `.tools/b2831a/tools/`). B and C add estimated `server.js` ranges. All are under 250 KB, and no kit asks for `server.js` whole.
- **Seat numbers:** by grep of `tuesday/briefs/`:
  - The highest `SEAT-N` in file names is N228, and N227 was never issued.
  - Content greps for N229 to N232 hit 0 files each (control: N228 hit 3).
- **READY lines:** `READY B2853<L>-N2xx: <sha40>` and `HANDOVER B2853<L>: ...` match `status_watch.sh:56` `"READY B"[0-9]*` / `"HANDOVER B"[0-9]*` (a bash `case` test printed MATCH for both).
- **Stamp slots:** each kit has 4 slots plus READ-WHOLE (5 runs of four underscores), and its last line is `READ-WHOLE-BY-TUESDAY: ____`. There are 0 non-ASCII bytes in each.
- **Size:**
  - A, C and D are 0.5 to 0.7 KB over 10 KB, and B is 1.0 KB over, after three trimming passes.
  - The fixed parts are the launch line, the channel and the standing HOLDS. N226's stamped kit was 11.7 KB.
- **Worktree slots** are PREDICTED by recomputing `worktreeSlot()` in Python:
  - A: 10 / 17
  - B: 16 / 6
  - C: 12 / 8
  - D: 3 / 9
  - Control: b2831a gave 2 / 7 and b2784a gave 18 / 4, as N226's kit states.

## Premises re-measured (GET at c80d9b33; lines by awk/grep over the raw files; files unchanged since 2370e3b4 read by `git show` after a blob compare)
- **N1:**
  - `marketplaceJwt.js:28` is the require. `:41-:50` cache one key set per process (`_jwks`, first URL wins), so the kit tells the seat to isolate modules. `:78` takes `opts.audience/jwksUrl/allowIssuers`, `:90-:93` call `jwtVerify`, and `:95` is the issuer check.
  - rd445 has 20 cells (indented; 0 in column 1) and is the only `__tests__` file naming `jose`.
  - Probe (node v24.22.2, `jose` from `.tools/b2831a/wt/node_modules`, loopback RS256 key set): good ACCEPTED; wrong audience REJECTED `ERR_JWT_CLAIM_VALIDATION_FAILED`; wrong audience with no audience option ACCEPTED.
- **N2:**
  - `:16039` is the gate, then the read at `:16041`. The siblings are at `:16064`/`:16073` and `:16133`; the setup route is at `:17476`.
  - `adminGateRefuses` (`authEnforcement.js:634`, `:647`) refuses every role but `admin`.
  - `rd990` counts `path: requestPath(req),` (1) and `path: req.path` (0) in `accessAudit.js`, so kit B warns that the new comment must hold neither.
  - The third role defaults to `end_user` (`capabilities.js:117`, design only). `auditor` was dropped because it is a chat group noun (`server.js:8180` at 2370e3b4).
- **N3:**
  - `instanceof AiEndpointRedirectError` is on 6 lines: 1440 (helper), 7606, 7661, 9029, 9416, 9683.
  - rd1008's C1/C2 are source-text cells, so the kit requires each mutant to be killed by a BEHAVIOURAL cell of T1.
- **N4:**
  - The race was DERIVED from `jsonStorage.js:1022-1026` (Priority 5 returns the repository's `data/` when it holds configuration) and Priority 4 (`:1009-:1018`: `$HOME/data` is only a fallback).
  - 48 test files unset DATA_DIR; the other 46 are in the kit's FOR RECORDS, not in scope.
  - A toy probe showed that `node --preserve-symlinks` gives `__dirname/../data` under a symlinked temp tree. Whether the real `jsonStorage.js` loads that way is UNMEASURED.
- **PRIOR WORK** (GET 01:10): there are 570 branches.
  - 0 match `rd-?1018|1024|1027|1066` or `b2853` (control `b2831a` 1).
  - PR search for each key gives 0 (control `RD-387` 1).
  - At 2370e3b4 the keys appear only in HISTORY.md (creation records).

## Partition (by program)
`scratchpad/d2853/partition2853.py` compares the four lane sets with each other, with PR 307's files (the counts file excepted), PR 306's, N226's OWNS and N228's files. Open PRs: 0. It printed `PARTITION: 0 shared paths` (rc 0).
- **Control:** planting `__tests__/rd387-seed-guard.test.js` into C's set FIRED (`C-N231 vs PR307` and `vs N226-kit-OWNS`, `PARTITION: 2 shared paths`, rc 1).
- **Declared shared path:** `scripts/verify-expected-counts.json`, which all four lanes rewrite with the project command. It is handled by sequence, not by partition: Q "Sequence", default STOP unless main holds the previous lane's merge.
- No other NexusAI kit is live: N226 landed as #307 and N228 as #306, and B2831B was never issued.

## D-decisions (the drafter's)
- **D1** No Jira read. The commission allows only read verbs and GitHub GET in NexusAI, and the project's Jira helper opens `.env`. Scope sentences are RELAYED from SWEEP-2240 and marked so. Ticket blurbs were checked against HISTORY.md at 2370e3b4.
- **D2** Test-only lanes (A, C and B's cells) have no red-first. Each proof is a product mutant applied in the lane tree only. `PFS` is empty in A and C.
- **D3** N4 defaults to the bookkeeping side (option a). It removes the repository-folder writer for every file, and the ticket names it first. Option b (rd421 pins `c.homeData`) is the named fallback.
- **D4** N2's read counter defaults to a preload passed through `bootShape`'s `extraEnv`. It is measured first, and if the harness drops it the seat STOPs. No helper edit.
- **D5** Models follow the commission: Opus for the three G1 lanes, Sonnet for G2 (launch lines carry `BRIEF_SEAT_LEVEL` to match).

## Questions for Tuesday (defaults; none needs Kam)
- **A:** Q-1 Opus C3 G1; Q-2 in-process if the trial loads, else spawned node, and `jest.config.js` is OUT; Q-3 sequence.
- **B:** Q-1 Opus; Q-2 preload via `extraEnv`, else STOP; Q-3 third role `end_user`; Q-4 sequence.
- **C:** Q-1 Opus; Q-2 a check T1 cannot reach without a product change: STOP; Q-3 sequence.
- **D:** Q-1 option (a); Q-2 sequence; Q-3 Sonnet C2 G2.

## Step inputs (MEASURED LITERALS rule 4)
- Step 1 makes the clone and BASE. Step 2 makes the trees and wrappers from N226's existing tools. Step 3 authors the test, the mutant table, and for D the plant/watch scripts. Step 4 needs Step 3's files. Step 5 needs the committed-to-be tree. Step 6 needs Step 5's counts. Step 7 needs Step 6's commit. Step 8 needs Step 7's pass.
- No step needs a later step's file.

## NEVER RUN / UNMEASURED
- No jest, no lock, no build: no test or mutant text exists. Each kit tells the seat to `node --check` and to STOP on an error.
- Not measured:
  - jest loading `jose` in-process (A).
  - Whether `bootShape` keeps `NODE_OPTIONS` for the server child (B).
  - Whether a user store accepts `end_user` (B).
  - Which RD-1027 gap a cell added since 12-05 closed (C, Step 1).
  - `jsonStorage.js` under `--preserve-symlinks` (D).
  - The BASE reds of D's plant/watch (PREDICTED).
- Jira tickets were not read (D1). Panes were not read (no tmux or cockpit). The decision store was not read.

## Outside the fences
None. Writes:
- `tuesday/briefs/`: the four kits, four `.measured` sidecars and this report.
- The session scratchpad `/private/tmp/claude-501/s/510218113406/scratchpad/d2853/`: GET copies, the partition program, probes, and the trim helpers. The first sidecar skeletons were moved to `quarantine_init/`, not deleted.

No `cd`. No key or `.env` file was opened: GH_CONFIG_DIR was passed as a variable only. No Jira, card, mail or repository write. Git in NexusAI used read verbs only (`--no-optional-locks` show, grep, rev-parse, cat-file).

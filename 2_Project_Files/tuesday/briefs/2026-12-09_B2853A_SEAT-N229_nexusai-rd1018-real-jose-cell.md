From Tuesday (Datasec coordinator), Datasec / NexusAI. **Channel:** STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/1_Project_Definition/Briefs/2026-12-09_B2853A_STATUS.md` and its last line; Tuesday answers in `2026-12-09_B2853A_(ADDENDUM|ANSWER)-<n>_*.md` under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/`. Marks: MEASURED (sidecar `.measured`), DERIVED, RELAYED, PREDICTED, UNMEASURED. Drafted 2026-12-09 from 01:05 AEDT by drafter B2853 (read-only, no jest).

# BRIEF B2853A - SEAT-N229: NEXUSAI RD-1018, THE WEBHOOK TOKEN CHECK AGAINST THE REAL TOKEN LIBRARY AND A LOOPBACK KEY SET; ONE COMMIT, NO PR, ENDS AT READY

## CONTEXT RULES
**The recipe is seat N226's run (RD-387, landed as PR 307):** STATUS `1_Project_Definition/Briefs/2026-12-08_B2831A_STATUS.md` and tools `.tools/b2831a/tools/` (read-only; copy, `2831` renamed `2853a` by program). No product file: `PFS` is empty; every proof is a mutant of `backend/marketplaceJwt.js` in the lane tree only. No memory note.

## IDENTITY AND AUTHORITY
- Pane `Datasec/NexusAI-N229`, `pwd -P` `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI`. Row **C3** (`fleet/specs/model-routing.md:93`: a token-verification surface), `claude-opus-5-5` (`models_latest.json:17`); gate **G1** (`:108`), round 1 of 2.
- Sweep SWEEP-2240 lane N1. `CLAUDE.md:273` "**Tuesday can authorise:** merges"; `1_Project_Definition/CLARIFICATIONS.md:2067`: "Never squash, never rebase" (#306, #307 are merge commits). **Branch only, no PR:** Tuesday opens, gates and merges through CodeQL (never bypassed).

## THE TICKET (RELAYED from SWEEP-2240; Jira not read by the drafter)
RD-1018 (created 2026-11-20 per HISTORY.md: "a committed cell against the real token library for the webhook token check"). Scope: "a cell that loads the real library against a loopback key set is wanted": the committed cells mock `jose`, so a dropped audience option stays green.
**Who else can call this with a value they choose (DERIVED):** anyone who can reach the Marketplace webhook can send any Bearer string; the signer, issuer and audience of that token are the caller's choice. The cells pin which of those choices the real library refuses.

## FACTS AT MAIN (MEASURED by GET at 01:06 to 01:12)
- main `c80d9b331786c23997bfb4b429dc63e2e05ffde0`; open PRs 0. Blobs: `backend/marketplaceJwt.js` `8583d059c9b6`, rd445 test `43b10b5b752b`. Counts file: 7078 tests, 461 suites. The new test path is absent (control: rd445 present).
- `marketplaceJwt.js:28` `const { createRemoteJWKSet, jwtVerify } = require('jose');`; `:41`-`:50` `getJwks` caches ONE key set per process in `_jwks` (the first URL wins); `:78` `validateMarketplaceToken(bearer, opts = {})` takes `opts.audience`, `opts.jwksUrl`, `opts.allowIssuers`; `:90`-`:93` `jwtVerify(bearer, jwks, { audience, clockTolerance: '60s' })`; `:95` the issuer check; the default issuers (`:31`-`:36`) need a hex tenant id.
- `__tests__/rd445-marketplace-jwt-skip-flag.test.js:13` `jest.mock('jose', ...)`; its cells: 20 (`^[[:space:]]+test\(`). It is the only `__tests__` file naming `jose` (frame: `__tests__/` at the sweep's base plus the 5 files changed since).
- `jose` is 6.1.3 (`package.json:62`), `"type": "module"`, no `require` export condition; `jest.config.js` transforms only five other `node_modules` packages.
- **Drafter's plain-node probe** (node v24.22.2, NOT jest, `jose` from `.tools/b2831a/wt/node_modules`): `require('jose')` loads; a loopback `http` key set of one RS256 key: audience A checked as A ACCEPTED; audience B checked as A REJECTED `ERR_JWT_CLAIM_VALIDATION_FAILED`; B with no audience option ACCEPTED (the dropped-option mutant).
- **UNMEASURED: whether jest 29 can `require` this ES module in-process.** Step 3 measures it once (Q-2).

## THE PROPERTY
Through `validateMarketplaceToken` with the real library and a loopback key set: a token signed by the set's key, with the right audience, an allowed issuer and a live expiry is accepted and its payload returned; a wrong audience, a wrong signer (a key not in the set), an issuer outside the allowed set, an expired token and an `alg: none` token are each refused. A mutant that drops `audience` from `:91`, or the issuer check at `:95`, turns at least one committed cell red.

## THE WORK (you write it; nothing frozen)
- **T1** NEW `__tests__/rd1018-marketplace-jwt-real-library.test.js`. Keys made at run time (`generateKeyPair`), served by an `http` server on `127.0.0.1` port 0, passed as `opts.jwksUrl`; `jest.isolateModules` (or one child per run) so `_jwks` never carries a URL across cells. Cells (indented `test(`): **A1** good token accepted, payload `sub` returned; **D1** wrong audience refused; **D2** wrong signer refused; **D3** issuer outside the set refused; **D4** expired beyond 60 s refused; **D5** `alg: none` refused; **K1** CONTROL the key server was reached at least once; **K2** CONTROL the loaded `jwtVerify` is the library's own function (`jest.isMockFunction` false; no `jest.mock('jose'` in T1).
- **Where it runs (Q-2):** default in-process if Step 3's one-cell trial loads `jose`; else each case runs in a spawned plain `node` (as `__tests__/data-dir-selection-bookkeeping.test.js:48` does) and the cell reads its JSON answer.
- **Mutants** (`mut2853a.tsv`, in LN only): MA1 drops `audience,` at `:91` (red D1); MA2 makes `:95` always pass (red D3); MA3 widens `clockTolerance` to `'10y'` (red D4). Predicted red-first at BASE: none (tests only); each mutant red exactly its set.
- Before the first green run `node --check` T1 and each mutant; print T1's describe line and one test name; a total of 0 is a STOP. The drafter compiled nothing.
- **Neighbours:** rd445 and every file naming `marketplaceJwt` (by program; at least rd445, rd385).

## SCOPE
```OWNS-B2853A
+ __tests__/rd1018-marketplace-jwt-real-library.test.js     (NEW)
+ scripts/verify-expected-counts.json                        (project command ONLY)
+ .tools/b2853a/** and b2853a-nodot/**
+ 1_Project_Definition/Briefs/2026-12-09_B2853A_*
+ origin: ONE push creating refs/heads/b2853a/real-jose-cell
```
Not owned: `backend/marketplaceJwt.js`, `jest.config.js`, `package.json`. PARTITION (drafter report, by program, control fired): disjoint from B2853B, C, D, PR 307, PR 306, N226; open PRs 0. The counts file is shared by the four B2853 lanes (Q-3).

## STEPS (`K` = `.tools/b2853a`; trees `b2853a-nodot/lane` slot 10, `b2853a-nodot/vf` slot 17, PREDICTED by `worktreeSlot()` (`__tests__/helpers/test-server.js:90`; control b2831a 2, 7))
0. `date`; copy this kit to Briefs; refuse on a blank Stamp slot, another NexusAI pane or existing `.tools/b2853a`; read the recipe.
1. Clone, BASE, `npm ci` as the twin's Step 1 (node v24.22.2 first on PATH). BASE = origin/main by GET; if it moved: both blobs unchanged and T1 absent, else STOP. Re-print each pointer by `grep -n`.
2. Trees; wrappers from the twin's by program (diff in STATUS).
3. Author T1 and `mut2853a.tsv`; compile once. The in-process trial is the first part of Step 4's lane acquisition (one cell, `-t A1`, its Tests line printed), never a run outside the lock.
4. Lane (`session-tools/nexusai-lock.sh jest`, tag `b2853a-lane`): the trial; T1 green at BASE; green over T1 and neighbours; each mutant red exactly its set (read the failure message: a red from a load error is not a kill).
5. Counts in `vf` (`b2853a-linux-update`): VERDICT PASS, BASE's pair plus T1's cells and one suite.
6. ONE commit, plain ASCII, key RD-1018 only, no seat, kit, card, person or sha; underscore-aware names scan (`(?<![A-Za-z])<name>(?![a-z])`, control `_by_<name>_`); gitleaks staged (no key material is committed: keys are generated at run time). Plain verify (`b2853a-verify-plain`).
7. Local CodeQL (`.tools/b2831a/cq/runcq.sh` copied by program): `NEW high+ 0`; rc 1 or 2 is a STOP.
8. ONE push of the typed sha40 (no force), read back by GET. While running, last line `WORKING: B2853A <step> <clock from date>`.

## LOCK BUDGET (Tuesday's, from B2753B ANSWER-1)
At most FIVE jest acquisitions: lane, linux-update, verify-plain, plus two lane re-runs ONLY for a slip in your own cell, or ONE for the Q-2 fallback (`## DEVIATIONS`). Never a sixth: ask.

## HOLDS
ONE NexusAI seat at a time (jest lock); Tuesday proposes the order D, B, A, C (a proposal, not a rule). No request to any host but `127.0.0.1` (never Microsoft's key URL). No deploy, PR, merge, Jira, mail or message to a human; never delete (quarantine); no force-push, amend, reset, rebase, squash, stash, cherry-pick; no `cd`; jest only inside an acquisition; never touch `slots-jest`, `MIN_TESTS`, `MIN_SUITES`, `VERIFY_EXPECTED_FILE`. **No history.md entry, even at wrap: STATUS only.** The repo's configured git identity only (no `git -c user.*`, no `GIT_AUTHOR_`/`GIT_COMMITTER_`). STATUS whole to a temp file, then `os.replace`. Reds of other cells: kit B2724A's HOLD 72 (its line 112) only. At ~70% context start no new step; at ~75% stop safely and write `2026-12-09_B2853A_HANDOVER.md`, last line `HANDOVER B2853A: next <step> | done <steps>`.

## PRIOR WORK (MEASURED 01:10)
570 branches by GET: 0 match `rd-?1018` or `b2853` (control `b2831a` 1); PR search `"RD-1018"` 0 (control `"RD-387"` 1). At main the key is only in HISTORY.md. A READY without PRIOR WORK is returned.

## READY
STATUS `## READY`: BASE, commit, parent, `git log --format='%h %ae | %ce'` (configured email), diff, where T1 runs (Q-2) and why, VERDICTs, CodeQL, PRIOR WORK, DEVIATIONS, FOR RECORDS, NOT TESTED (Microsoft's real key set and tokens), Q answers. Last line `READY B2853A-N229: <commit sha40>`, or `STOPPED: NEEDS TUESDAY <one question>`.

## Questions
- Q-1 Level: default Opus C3, G1 round 1 of 2.
- Q-2 Where: default in-process if the trial loads; else a spawned plain node per case. A change to `jest.config.js` is OUT (a STOP question).
- Q-3 Sequence: default start only on a main holding the previous B2853 lane's merge (the counts file); else STOP.

## Stamp
- STAMP (Tuesday, time, what Tuesday read, Q-ANSWERS Q-1 to Q-3): Tuesday s505 at 09:05: kit read whole (Read tool, 80 lines). Read this session: NexusAI CLAUDE.md:273 (Tuesday can authorise merges) and CLARIFICATIONS.md:2067 (never squash, never rebase), both say what the kit says. Q-1 a: Opus C3, G1 round 1 of 2. Q-2 a: in-process if the one-cell trial loads jose, else a spawned plain node per case; jest.config.js stays OUT. Q-3 SATISFIED: main holds lane D (PR #308, 5891b7e0) and lane B (PR #309, abea680b) merges (compare c80d9b33...main by GET: ahead 4, behind 0), so A is next in the proposed order D, B, A, C.
- HEADS AT LAUNCH (main, both blobs, refs/heads/b2853a, open PRs, NexusAI panes): main abea680b7d285390d77687b6132cb97bfab71bfb (GET; MAIN GREEN 8 of 8 per s503's main_checks_wait). Since the kit's c80d9b33 the files changed are data-dir-selection-bookkeeping.test.js, rd1024-refused-caller-reads-nothing.test.js, backend/services/accessAudit.js and scripts/verify-expected-counts.json: both blobs UNCHANGED (marketplaceJwt.js 8583d059c9b6, rd445 43b10b5b752b, contents GET at abea680b) and T1 absent (404). Counts file at abea680b: tests 7084, suites 462 (the kit's 7078/461 is the drafting base; Step 5 reads BASE's pair itself). refs/heads/b2853a by matching-refs: 0 (b2853b and b2853d present, control). Open PRs 0. NexusAI panes 0 (tmux list-panes -a). .tools/b2853a absent (control b2831a 1).
- LAUNCH WINDOW (load1, seats beside you, latest start): load1 2.00 at stamp; seats beside: OXPd X388 (pane %2001, OXPd_2 only, its own heavy slot; no NexusAI file or lock); latest start 10:05 AEDT.
- HARD STOP (absolute AEDT): 2026-12-09 13:05 AEDT (write the HANDOVER by then if not READY).
Launch: `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/NexusAI-N229 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus WED_USAGE_STOP=100 bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2853A_SEAT-N229_nexusai-rd1018-real-jose-cell.md'"`

READ-WHOLE-BY-TUESDAY: DONE

From Tuesday (Datasec coordinator), Datasec / NexusAI. **Channel:** STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/1_Project_Definition/Briefs/2026-12-09_B2853B_STATUS.md` and its last line; Tuesday answers in `2026-12-09_B2853B_(ADDENDUM|ANSWER)-<n>_*.md` under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/`. Marks: MEASURED (sidecar `.measured`), DERIVED, RELAYED, PREDICTED, UNMEASURED. Drafted 2026-12-09 from 01:05 AEDT by drafter B2853 (read-only, no jest).

# BRIEF B2853B - SEAT-N230: NEXUSAI RD-1024, A REFUSED CALLER READS NO STORED SOURCE, A THIRD ROLE IS REFUSED, ONE STALE COMMENT; ONE COMMIT, NO PR, ENDS AT READY

## CONTEXT RULES
**The recipe is seat N226's run (RD-387, landed as PR 307):** STATUS `1_Project_Definition/Briefs/2026-12-08_B2831A_STATUS.md` and tools `.tools/b2831a/tools/` (read-only; copy, `2831` renamed `2853b` by program). Boot as `__tests__/rd1011-four-routes-administrator-only.test.js` (`inventory.bootShape`, fence ledger). No memory note.

## IDENTITY AND AUTHORITY
- Pane `Datasec/NexusAI-N230`, `pwd -P` `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI`. Row **C3** (`fleet/specs/model-routing.md:93`: an access-control surface), `claude-opus-5-5` (`models_latest.json:17`); gate **G1** (`:108`: security surface), round 1 of 2.
- Sweep SWEEP-2240 lane N2. `CLAUDE.md:273` "**Tuesday can authorise:** merges"; `1_Project_Definition/CLARIFICATIONS.md:2067`: "Never squash, never rebase" (#306, #307 are merge commits). **Branch only, no PR:** Tuesday opens, gates and merges through CodeQL (never bypassed).

## THE TICKET (RELAYED from SWEEP-2240; Jira not read by the drafter)
RD-1024 (RD-1011/RD-1012 residue). Scope: "no committed cell counts the stored-source read for a refused caller, none tests a role that is neither viewer nor admin, and a stale comment above pathnameOf (accessAudit.js line 48) says the full path as sent". Tests plus one comment; no behaviour change.
**Who else can call this with a value they choose (DERIVED):** any signed-in user of any role, and any caller with no session, can POST to the four routes with an `:id` of their choosing; the cells pin that none of them reads the stored source unless the gate admits them.

## FACTS AT MAIN (MEASURED by GET at 01:06 to 01:12)
- main `c80d9b331786c23997bfb4b429dc63e2e05ffde0`; open PRs 0. Blobs: `accessAudit.js` `935e87edadc4`, `server.js` `95ab5c9a9da4`, rd1011 test `2d1d6d0dfeff`. Counts file: 7078 tests, 461 suites. The new test path is absent (control: rd1011 present).
- **Moved since the sweep (PR 307 took 5 lines out above it):** `server.js:16036` `app.post('/api/data-sources/:id/test'` (the sweep read `:16041`). Its first statement is the gate `:16039`, the stored read `:16041` `jsonStorage.getDataSourceDecrypted(req.params.id)`. The siblings: describe-table `:16064` (read `:16073`), discover-tables `:16133`; the setup route is `POST /api/setup/data-sources/:id/test` (re-find by `grep -n`).
- `server.js:19193` `requireAdminFor`; `backend/services/authEnforcement.js:634` `adminGateRefuses` ends `return !(user && user.role === 'admin');` (`:647`), so any role other than `admin` is refused once sign-in is configured (DERIVED).
- rd1011 counts outbound connects through the fence ledger (`GET /__nx-ledger`), viewer only (`:75`, `:83`); `seedEnforced` seeds one administrator and one viewer.
- `accessAudit.js:48` reads `// full path as sent; the query string is never part of it.`; `:49`-`:51` are RD-1012's correction (only the pathname). `__tests__/rd990-audit-row-full-path.test.js:111`-`:112` counts `path: requestPath(req),` (1 at main) and `path: req.path` (0) in this file: the new comment must contain neither.

## THE PROPERTY
On each of the four routes, a caller the gate refuses (a viewer, a signed-in user whose role is neither `viewer` nor `admin`, no session) gets the gate's answer and the server reads the stored source 0 times and connects 0 times; an administrator reads it at least once (the control). The comment above `pathnameOf` says what RD-1012 made true.

## THE WORK (you write it; nothing frozen)
- **T1** NEW `__tests__/rd1024-refused-caller-reads-nothing.test.js`, booted as rd1011. Cells (indented `test(`): **R1** viewer, four routes: refused, reads 0, connects 0; **R2** a third role (default `end_user`, Q-3), four routes: 403, reads 0, connects 0; **R3** no session on the three routes rd1011's N1 covers: 401, reads 0; **K1** CONTROL administrator on `POST /api/data-sources/:id/test`: reads at least 1; **K2** CONTROL the open window: reads at least 1.
- **The read counter (Q-2):** default a counting preload handed to the server child through `bootShape`'s `extraEnv` (`scripts/role-capability-inventory.js:394`) as `NODE_OPTIONS=--require <abs path in the cell's temp dir>`, wrapping `getDataSourceDecrypted` and `getDataSource` and appending one line per call to a file in that temp dir. First measure that the child loads it (a canary line); if dropped, STOP: NEEDS TUESDAY.
- **The third role:** the cell's own seed (as `__tests__/helpers/roles-inventory-seed.js:26`, `addAuthorizedUser(email, name, role)`, store `jsonStorage.js:3981`), never a product or helper file; if the store refuses it, say how you wrote it.
- **C1** `backend/services/accessAudit.js:47`-`:48` only: the sentence says the pathname of the request target (RD-1012), not the full path as sent. Plain ASCII.
- **Mutants** (`mut2853b.tsv`, in LN only, never committed): MB1 moves `:16041`'s read above the gate on the first route (red R1, R2 on that route); MB2 makes the gate admit any role but `viewer` (red R2); MB3 drops the gate on the setup route (red R1, R3 on it). Predicted red-first at BASE: none (tests only); each mutant red exactly its set.
- Before the first green run `node --check` T1, the preload and each mutant; print T1's describe lines and one test name; a total of 0 is a STOP. The drafter compiled nothing.
- **Neighbours** by program (`data-sources/:id|requireAdminFor|accessAudit` in `__tests__/`): at least rd1011, rd1012, rd990.

## SCOPE
```OWNS-B2853B
+ __tests__/rd1024-refused-caller-reads-nothing.test.js     (NEW)
+ backend/services/accessAudit.js                            (the comment :47-:48 only)
+ scripts/verify-expected-counts.json                        (project command ONLY)
+ .tools/b2853b/** and b2853b-nodot/**
+ 1_Project_Definition/Briefs/2026-12-09_B2853B_*
+ origin: ONE push creating refs/heads/b2853b/refused-caller-reads-nothing
```
Not owned: `backend/server.js`, every `__tests__/helpers/` file, `scripts/role-capability-inventory.js`. PARTITION (drafter report, by program, control fired): disjoint from B2853A, C, D, PR 307, PR 306, N226; open PRs 0. The counts file is shared by the four B2853 lanes (Q-4).

## STEPS (`K` = `.tools/b2853b`; trees `b2853b-nodot/lane` slot 16, `b2853b-nodot/vf` slot 6, PREDICTED by `worktreeSlot()` (`__tests__/helpers/test-server.js:90`; control b2831a 2, 7))
0. `date`; copy this kit to Briefs; refuse on a blank Stamp slot, another NexusAI pane or existing `.tools/b2853b`; read the recipe.
1. Clone, BASE, `npm ci` as the twin's Step 1 (node v24.22.2 first on PATH). BASE = origin/main by GET; if it moved: the three blobs above unchanged and T1 absent, else STOP. Re-print each pointer by `grep -n`.
2. Trees; wrappers from the twin's by program (diff in STATUS).
3. Author T1, the preload, C1, `mut2853b.tsv`; compile once.
4. Lane (`session-tools/nexusai-lock.sh jest`, tag `b2853b-lane`): T1 green at BASE and at head; green over T1 and neighbours; each mutant red exactly its set.
5. Counts in `vf` (`b2853b-linux-update`): VERDICT PASS, BASE's pair plus T1's cells and one suite.
6. ONE commit, plain ASCII, key RD-1024 only, no seat, kit, card, person or sha; underscore-aware names scan (`(?<![A-Za-z])<name>(?![a-z])`, control `_by_<name>_`); gitleaks staged. Plain verify (`b2853b-verify-plain`).
7. Local CodeQL (`.tools/b2831a/cq/runcq.sh` copied by program): `NEW high+ 0`; rc 1 or 2 is a STOP.
8. ONE push of the typed sha40 (no force), read back by GET. While running, last line `WORKING: B2853B <step> <clock from date>`.

## LOCK BUDGET (Tuesday's, from B2753B ANSWER-1)
At most FIVE jest acquisitions: lane, linux-update, verify-plain, plus two lane re-runs ONLY for a slip in your own cell (`## DEVIATIONS`). Never a sixth: ask.

## HOLDS
ONE NexusAI seat at a time (jest lock); Tuesday proposes the order D, B, A, C (a proposal, not a rule). The two test routes share one limiter (rd1011 `:16`-`:17`: 5 requests per 10 minutes per address): plan your calls per server. No deploy, PR, merge, Jira, mail or message to a human; never delete (quarantine); no force-push, amend, reset, rebase, squash, stash, cherry-pick; no `cd`; jest only inside an acquisition; never touch `slots-jest`, `MIN_TESTS`, `MIN_SUITES`, `VERIFY_EXPECTED_FILE`. **No history.md entry, even at wrap: STATUS only.** The repo's configured git identity only (no `git -c user.*`, no `GIT_AUTHOR_`/`GIT_COMMITTER_`). STATUS whole to a temp file, then `os.replace`. Loopback only, made-up names. Reds of other cells: kit B2724A's HOLD 72 (its line 112) only. At ~70% context start no new step; at ~75% stop safely and write `2026-12-09_B2853B_HANDOVER.md`, last line `HANDOVER B2853B: next <step> | done <steps>`.

## PRIOR WORK (MEASURED 01:10)
570 branches by GET: 0 match `rd-?1024` or `b2853` (control `b2831a` 1); PR search `"RD-1024"` 0 (control `"RD-387"` 1). At main the key is only in HISTORY.md. A READY without PRIOR WORK is returned.

## READY
STATUS `## READY`: BASE, commit, parent, `git log --format='%h %ae | %ce'` (configured email), diff, the read counts per cell, VERDICTs, CodeQL, PRIOR WORK, DEVIATIONS, FOR RECORDS, NOT TESTED (hosted), Q answers. Last line `READY B2853B-N230: <commit sha40>`, or `STOPPED: NEEDS TUESDAY <one question>`.

## Questions
- Q-1 Level: default Opus C3, G1 round 1 of 2.
- Q-2 Read counter: default the preload through `extraEnv`; if dropped, STOP (no helper edit).
- Q-3 Third role: default `end_user` (`backend/services/capabilities.js:117`, design only; `:42` says the user store accepts only `admin` and `viewer`).
- Q-4 Sequence: default start only on a main holding the previous B2853 lane's merge (the counts file); else STOP.

## Stamp
- STAMP (Tuesday, time, what Tuesday read, Q-ANSWERS Q-1 to Q-4): Tuesday s499, 05:36 AEDT 2026-12-09 (stamp_brief.py clock). Read whole with the Read tool. Who-decided: CLAUDE.md:273 and CLARIFICATIONS.md:2067 are the project's own rules, quoted by the drafter (RELAYED). Every pointer re-printed by GET at main 5891b7e0: server.js:16036/:16039/:16041/:16064/:16073/:16133/:19193, the setup route at server.js:17476; authEnforcement.js:634/:647; accessAudit.js:47-:51; rd990 test :111-:112; role-capability-inventory.js:394; capabilities.js:42/:117; roles-inventory-seed.js:26; backend/jsonStorage.js:3981 (the store is backend/jsonStorage.js, not backend/services/); test-server.js:90; rd1011 :16-:17, :75, :83: all as the kit says. CORRECTION (wording, not behaviour): two of the four routes are GET, not POST (describe-table :16064 and discover-tables :16133 are app.get; rd1011:38 METHODS = POST, GET, GET, POST): 'can POST to the four routes' reads 'can call the four routes with their own methods'; use rd1011's METHODS. Q-1 Opus C3, G1 round 1 of 2. Q-2 the preload through extraEnv; dropped = STOP. Q-3 end_user. Q-4 holds: main 5891b7e0 holds lane D's merge (PR 308, N232; compare c80d9b33...5891b7e0 = 2 files, data-dir-selection-bookkeeping.test.js and scripts/verify-expected-counts.json). All four answers are the drafter's defaults, approved by Tuesday; nothing here is Kam's.
- HEADS AT LAUNCH (main, the three blobs, refs/heads/b2853b, open PRs, NexusAI panes): main 5891b7e039b09b0d38c80f6bf27a3f716a3d551e (GET at this stamp; GREEN 8 of 8 per s497/s498's main_checks_wait). Blobs unchanged from drafting: accessAudit.js 935e87edadc4, server.js 95ab5c9a9da4, rd1011 test 2d1d6d0dfeff (GET by Tuesday). T1 absent (404). matching-refs heads/b2853b 0 (control heads/b2853d 1). Open PRs 0. NexusAI panes: none. The counts file moved with lane D: measure BASE's pair at Step 5, never the drafter's 7078/461.
- LAUNCH WINDOW (load1, seats beside you, latest start): load1 2.03 at the stamp; beside you: OXPd seats X384 and X385 (another project, another lock; not yours); no NexusAI seat. Latest start 06:36 AEDT, else ask.
- HARD STOP (absolute AEDT): 2026-12-09 10:36 AEDT (date -v+5H at the stamp); context per HOLDS wins over the clock.
Launch: `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/NexusAI-N230 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus WED_USAGE_STOP=100 bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2853B_SEAT-N230_nexusai-rd1024-refused-caller-reads-nothing.md'"`

READ-WHOLE-BY-TUESDAY: DONE

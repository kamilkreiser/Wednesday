From Tuesday (Datasec coordinator), Datasec / NexusAI. **Channel:** STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/1_Project_Definition/Briefs/2026-12-08_B2831A_STATUS.md` and its last line; Tuesday answers in `2026-12-08_B2831A_(ADDENDUM|ANSWER)-<n>_*.md` under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/` (poll each step). Marks: MEASURED (sidecar `.measured`), DERIVED, RELAYED, PREDICTED, UNMEASURED. Drafted 2026-12-08 from 21:38 AEDT (drafter B2831), read-only: no jest, no lock.

# BRIEF B2831A - SEAT-N226: NEXUSAI RD-387, A NAMED IGNORED VALUE, A GUARDED WARNING, ONE SEED FOR TWO BOOTS; ONE COMMIT, NO PR, ENDS AT READY

## CONTEXT RULES
**The recipe is seat N225's run (RD-1084, landed as PR 305):** STATUS `1_Project_Definition/Briefs/2026-12-08_B2784A_STATUS.md` and tools `.tools/b2784a/tools/` (read-only; copy what you use, `2784` renamed `2831` by program; `lane2784.sh` passes absolute test paths). No memory note.

## IDENTITY AND AUTHORITY
- Pane `Datasec/NexusAI-N226`, `pwd -P` `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI`. Row **C2** (`fleet/specs/model-routing.md:92`), `claude-sonnet-5-5` (`models_latest.json:23`); gate **G1** (`:108`: it ships with demo deploys), round 1 of 2 (Q-1).
- Sweep SWEEP-1940 lane N1. `CLAUDE.md:273` "**Tuesday can authorise:** merges"; C-190 (`1_Project_Definition/CLARIFICATIONS.md:2062`) item 2 (`:2067`): "Never squash, never rebase". **Branch only, no PR:** Tuesday opens, gates, merges through CodeQL (never bypassed). `deploy-demo.yml` runs on every push to main (skipped on run 47901541459).

## THE TICKET (MEASURED: Jira GET of RD-387, 21:38:41; To Do, 0 comments)
Summary: "the new seed warning has no guard, near-miss SEED_DEMO_DATA values are still silent, and two concurrent boots double-seed". In scope, its three Minors: **F-1** assert the not-seeded warning itself; **F-2** a value present, non-empty, not exactly `true` or `false` is warned as ignored (what seeds is NOT widened); **F-3** `BEGIN IMMEDIATE`, then count and inserts in that one transaction. OUT: Polish F-4 (rd293 header), F-5 (log levels; contradicts F-1), F-6 (`scripts/qa-surface-up.sh`) (Q-2).
**Who sets the value (DERIVED):** only the server's environment; no request reaches it.

## FACTS AT MAIN (MEASURED by GET, 21:39:16 to 21:43:53)
- main `2370e3b4d995aca58cdeb1847482ab33485fcf22`, open PRs 0. Blobs: `seedDemoData.js` `a5fbba703412`, `server.js` `390ef48b2ffb`, counts `615075585dbb` (7071 tests, 460 suites). T1's path absent (`rd387` 0; control `rd293` 1).
- `server.js:25` require; `:5118` `seedRequested`; `:5120` the call; `:5125`-`:5130` the warning (`:5127` holds 1 U+2014); `:5132` the catch.
- `seedDemoData.js:90` the exact-`true` predicate; `:103`-`:107` COUNT outside any transaction; `:132` `BEGIN TRANSACTION`. `busy_?timeout` in `backend/`: 0 (control `new sqlite3.Database` 1).
- **Drafter's plain-node probe** (node v24.22.2, NOT jest): two `SimpleDatabase` connections on one file, seeder on both at once: 2890 rows, 1445 duplicate Job_IDs, both `seeded:true`, 3 of 3 runs; serially 1445 then `table not empty`. `1`, `TRUE`, `True`, `yes`, `true `, ` true`: 0 rows, 0 seeder lines; `false`, `''`, absent: the same.
- **Non-ASCII:** on 10 lines of `seedDemoData.js`; the commit check refuses it on ADDED lines: write `\u2014`.

## THE PROPERTY
A `SEED_DEMO_DATA` other than absent, `''`, `true` or `false` seeds nothing and logs one warn line naming the value. A requested seed that does not run logs `SEED_DEMO_DATA=true was set and the seeder did not run` with its reason, from code a cell reaches without a boot. Two seeders at once on one database: exactly 1445 rows, no reject, one `seeded:true`. Absent, `''`, `false` and a fresh `true` behave as at BASE.

## THE WORK (you write it; nothing frozen)
- **P1** `backend/seedDemoData.js`: the F-2 warning (text `SEED_DEMO_DATA='<value>' ignored - only the exact string 'true' seeds`, Q-4); the F-1 warning as an exported function; the F-3 transaction (Q-3). Every path that opens the transaction ends it.
- **P2** `backend/server.js` `:5118`-`:5130` only: call P1's function in place of the inline warning, same words.
- **T1** NEW `__tests__/rd387-seed-guard.test.js` (in-process as `rd774-risk-sql-templates.test.js:62`-`:81`; `jest.spyOn` on the logger; `mkdtemp` per cell). Cells (indented `test(`): **W1** populated, `true`: the not-run line with `table not empty`; **W2** the six near-miss values: 0 rows, the ignored line once each; **R1** two connections, one file, at once: 1445 rows, 0 duplicate Job_IDs, no reject, one `seeded:true`; **K1** CONTROL absent, `''`, `false`: 0 rows, 0 warn lines; **K2** CONTROL serial twice: 1445, then `table not empty`; **K3** CONTROL after a skip and a seed the connection runs `BEGIN IMMEDIATE`/`COMMIT`; **K4** CONTROL fresh `true`: 1445. Red-first PREDICTED exactly {W1, W2, R1}.
- **Mutants** (`mut2831.tsv`): M1 drops the ignored line (red W2); M2 the not-run line (red W1); M3 restores BASE's count-then-`BEGIN TRANSACTION` (red R1); M4 leaves the skip path's transaction open (red K3).
- Before the first green run, `node --check` each product file, T1 and each mutant (an error is a STOP question); print T1's describe line and one test name; a total of 0 is a STOP. Not compiled by the drafter.
- **Neighbours** by program at BASE (`SEED_DEMO_DATA|seedDemoData|Demo seed` in `__tests__/`): at least rd293, rd774; any other asserting a seeder line: prove the property or STOP.

## SCOPE
```OWNS-B2831A
+ backend/seedDemoData.js
+ backend/server.js                                          (the seed block :5118-:5133 only)
+ __tests__/rd387-seed-guard.test.js                         (NEW)
+ scripts/verify-expected-counts.json                        (project command ONLY)
+ .tools/b2831a/** and b2831a-nodot/**
+ 1_Project_Definition/Briefs/2026-12-08_B2831A_*
+ origin: ONE push creating refs/heads/b2831a/seed-guard
```
PARTITION (drafter report, by program, planted control): no live or queued kit owns these paths; no NexusAI pane at 21:41 (`tmux`).

## STEPS (`K` = `.tools/b2831a`; trees `b2831a-nodot/lane` slot 2, `b2831a-nodot/vf` slot 7, PREDICTED by `worktreeSlot()` (`__tests__/helpers/test-server.js:90`; controls b2784a 18, 4); LISTEN 0 on both bands at 21:41:36)
0. `date`; copy this kit to Briefs; refuse on a blank Stamp slot, another NexusAI pane or an existing `.tools/b2831a`; read the recipe.
1. Clone, BASE, `npm ci` as the twin's Step 1 (node v24.22.2 first on PATH). BASE = origin/main (expected `2370e3b4`); if moved: both product blobs unchanged and T1 absent, else STOP. Re-print each pointer by `grep -n`.
2. Trees; wrappers from the twin's by program (`diff` in STATUS).
3. Author P1, P2, T1, `reds2831.tsv`, `mut2831.tsv`; compile once.
4. Lane (`session-tools/nexusai-lock.sh jest`, tag `b2831a-lane`): red-first as predicted, green over T1 and neighbours, each mutant red exactly its set.
5. Counts in `vf` (`b2831a-linux-update`): VERDICT PASS, BASE's pair plus T1's cells and one suite.
6. ONE commit: plain ASCII, key RD-387 only, no seat, kit, card, person or sha; the twin's names scan, underscore-aware (`(?<![A-Za-z])<name>(?![a-z])`, control `_by_<name>_`); gitleaks staged. Plain verify (`b2831a-verify-plain`).
7. Local CodeQL as the twin's (`.tools/b2784a/cq/runcq.sh` copied by program): pass needs `NEW high+ 0`; rc 1 or 2 is a STOP.
8. ONE push of the typed sha40 (no force), read back by GET. Last line while running: `WORKING: B2831A <step> <clock from date>`.

## LOCK BUDGET (carried from the twin: Tuesday's ruling B2753B ANSWER-1, not the product owner's)
At most FIVE jest acquisitions: lane, linux-update, verify-plain, plus two lane re-runs ONLY for a slip in a cell you wrote (test-only by `git diff --stat`, else STOP; reds and mutant sets unchanged; under `## DEVIATIONS`). Never a sixth: ask.

## HOLDS
No deploy, PR, merge, Jira, mail or message to any human; never delete (quarantine); no force-push, amend, reset, rebase, squash, stash, cherry-pick; never `cd`; jest only inside an acquisition; never touch `slots-jest`, `MIN_TESTS`, `MIN_SUITES`, `VERIFY_EXPECTED_FILE`. **No history.md entry, even at wrap: STATUS only.** The repo's own configured git identity only; never `git -c user.name/user.email`, never `GIT_AUTHOR_`/`GIT_COMMITTER_`. STATUS whole to a temp file, then `os.replace`. Reds of other cells: kit B2724A's HOLD 72 (its line 112) only. At ~70% context start no new step; at ~75% stop safely, write `2026-12-08_B2831A_HANDOVER.md`, last line `HANDOVER B2831A: next <step> | done <steps>`.

## PRIOR WORK (MEASURED 21:41:41; re-read at Step 0)
568 branches: 1 matches `rd-?387|seed|b2831|n226` (`rd-293-local-seed-s55`) (control `b2784a` 1); PR search `RD-387` 0 (control `RD-1084` 1). **A READY without a PRIOR WORK section is returned.**

## READY
STATUS `## READY`: BASE, commit, parent, `git log --format='%h %ae | %ce'` (configured email), diff, VERDICTs, CodeQL, PRIOR WORK, DEVIATIONS, Candidates, FOR RECORDS (F-4 to F-6 left), NOT TESTED (two real boots, the demo), Q answers. Last line `READY B2831A-N226: <commit sha40>`, or `STOPPED: NEEDS TUESDAY <one question>`.

## Questions (Tuesday answers at the stamp)
- Q-1 Level: default Sonnet C2, G1 round 1 of 2. Else Opus C3.
- Q-2 Polish F-4, F-5, F-6 out (default: F-5 contradicts F-1; F-4 and F-6 touch paths no lane owns).
- Q-3 `SQLITE_BUSY` at `BEGIN IMMEDIATE`: default retry every 100 ms, at most 50 times, then `{seeded:false, reason:'database busy'}`; never a busy timeout on the shared connection. Else skip at once.
- Q-4 Text: default the ticket's words (ASCII hyphen).

## Stamp
- STAMPED: Tuesday s489, 22:47 AEDT 2026-12-08. Read whole by the Read tool (84 lines). Who decided: the Q answers below and the lock budget are Tuesday's (not the product owner's); the merge authority is NexusAI CLAUDE.md:273 (RELAYED by the drafter, not re-read by s489). The SWEEP-1940 partition worry against B2832A is closed: N228 (B2832A) has ended READY and wrote only CLARIFICATIONS.md, HISTORY.md (branch records/b2832a-history) and Jira; this kit owns neither file. **CORRECTION: Tuesday will land N228's history branch (one HISTORY.md commit, merge commit) while you run, so main may move off 2370e3b4 by that merge and one open PR may exist (records/b2832a-history): neither is a STOP; Step 1's 'if moved' rule applies (both product blobs unchanged and T1 absent).** Any other open PR or a main moved by a code change IS a STOP.
- HEADS AT LAUNCH: NexusAI main 2370e3b4d995aca58cdeb1847482ab33485fcf22 by GET at 22:47 AEDT 2026-12-08; open PRs 0; heads/b2831a 0; .tools/b2831a absent; Datasec/NexusAI-* panes 0 (control: Datasec/* panes 8); N228's pane closed by Tuesday (pane_close rc 0).
- Q-ANSWERS: Q-1 Sonnet C2, G1 round 1 of 2 (default). Q-2 F-4, F-5, F-6 OUT (default). Q-3 retry every 100 ms, at most 50 times, then {seeded:false, reason:'database busy'}; never a busy timeout on the shared connection (default). Q-4 the ticket's words, ASCII hyphen (default).
- LAUNCH WINDOW: launch now through the waiter (it holds while load1 is high); latest start 00:30 AEDT 2026-12-09.
- HARD STOP: push by 02:30; READY by 03:00; hard stop 03:30 AEDT 2026-12-09 (HANDOVER line).
Launch: `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/NexusAI-N226 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=sonnet WED_USAGE_STOP=100 bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2831A_SEAT-N226_nexusai-rd387-seed-guard.md'"`

READ-WHOLE-BY-TUESDAY: DONE (Tuesday s489, 22:47 AEDT 2026-12-08)

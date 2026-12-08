From Tuesday (Datasec coordinator), Datasec / NexusAI. **Channel:** STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/1_Project_Definition/Briefs/2026-12-09_B2853C_STATUS.md` and its last line; Tuesday answers in `2026-12-09_B2853C_(ADDENDUM|ANSWER)-<n>_*.md` under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/`. Marks: MEASURED (sidecar `.measured`), DERIVED, RELAYED, PREDICTED, UNMEASURED. Drafted 2026-12-09 from 01:05 AEDT by drafter B2853 (read-only, no jest).

# BRIEF B2853C - SEAT-N231: NEXUSAI RD-1027, A CELL FOR EACH OF THE FIVE ROUTE-SIDE CLASS CHECKS, THE POST FALLBACK ANSWER, THE USER-COST AND INSIGHTS PATHS; ONE COMMIT, NO PR, ENDS AT READY

## CONTEXT RULES
**The recipe is seat N226's run (RD-387, landed as PR 307):** STATUS `1_Project_Definition/Briefs/2026-12-08_B2831A_STATUS.md` and tools `.tools/b2831a/tools/` (read-only; copy, `2831` renamed `2853c` by program). No product file: `PFS` is empty; every proof is a mutant of `backend/server.js` in the lane tree only. Boot and stand-in endpoint as `__tests__/rd1008-hostile-endpoint-chat-routes.test.js` (`./helpers/rd395-server-harness`). No memory note.

## IDENTITY AND AUTHORITY
- Pane `Datasec/NexusAI-N231`, `pwd -P` `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI`. Row **C3** (`fleet/specs/model-routing.md:93`: what an AI endpoint may put in front of a user), `claude-opus-5-5` (`models_latest.json:17`); gate **G1** (`:108`), round 1 of 2.
- Sweep SWEEP-2240 lane N3. `CLAUDE.md:273` "**Tuesday can authorise:** merges"; `1_Project_Definition/CLARIFICATIONS.md:2067`: "Never squash, never rebase" (#306, #307 are merge commits). **Branch only, no PR:** Tuesday opens, gates and merges through CodeQL (never bypassed).

## THE TICKET (RELAYED from SWEEP-2240; Jira not read by the drafter)
RD-1027 (RD-1008 residue, created 2026-11-20 per HISTORY.md: "the three cells that no single reverted class check reaches"). Scope: "no committed cell turns red when only one of the five route-side class checks is reverted, none asserts the fallback answer on the POST chat routes, and none drives the user-cost or insights path". No behaviour change.
**Who else can call this with a value they choose (DERIVED):** the AI endpoint chooses its error status, code and text; any chat user chooses the question that picks the path. The cells pin that the endpoint's text reaches no answer on each path.

## FACTS AT MAIN (MEASURED by GET at 01:06 to 01:12)
- main `c80d9b331786c23997bfb4b429dc63e2e05ffde0`; open PRs 0. Blobs: `server.js` `95ab5c9a9da4`, `backend/llm/azureOpenAIAdapter.js` `287fd5814046`, rd1008 endpoint test `283940514ddf`, rd1008 hostile test `e05ade0961c3`. Counts file: 7078 tests, 461 suites. The new test path is absent (control: rd387 present).
- **The ticket's lines are stale; the sweep's moved by 5 (PR 307).** `instanceof AiEndpointRedirectError` is on 6 lines of `server.js`: `:1440` the helper `chatErrorText`; `:7606` and `:7661` the two text choices of `POST /api/chat` (`:7197`); `:9029`, `:9416`, `:9683` the three rethrows inside `analyzeQuery` (`:8800`). The five route-side checks are the last five (DERIVED from rd1008's header: helper, two text choices, three rethrows).
- `:7608` the POST fallback text `Sorry, I encountered an error processing your request. ...`; `:1438` `CHAT_ERROR_TEXT = 'Error processing chat message'`.
- User-cost: the handler at `:8760`, its log lines `:8768`, `:8772`, `:8779` (the sweep read `:8773`-`:8784`). Insights: `getCachedInsightsForAI` (`:5770`), called in `analyzeQuery` at `:8887` and `:8961`.
- `__tests__/rd1008-endpoint-error-code-is-not-trusted.test.js` C1 and C2 are SOURCE-TEXT cells (C2 expects 6 class checks): a revert of one check is red there by text, not by behaviour. rd1008-hostile H1 to H5 drive the two stream routes and `POST /api/chat`. Which gap a cell added since 12-05 closed: UNMEASURED (Step 1).

## THE PROPERTY
For each k in the five route-side checks, a reverted check k (the code-string compare it replaced, or `instanceof Error`) turns at least one BEHAVIOURAL cell of T1 red (a cell that boots the server or runs the route, not a source-text count). On `POST /api/chat` and `POST /api/chat/stream`, an endpoint error that is not the refusal class gives the route's fallback text and never the endpoint's text. A user-cost question and an insights-path question with a hostile endpoint give no endpoint text.

## THE WORK (you write it; nothing frozen)
- **T1** NEW `__tests__/rd1027-chat-class-check-reverts.test.js`, booted as rd1008-hostile with a stand-in endpoint answering 400 or 500 with the refusal code and a hostile text. Cells (indented `test(`): **K7606**, **K7661**, **K9029**, **K9416**, **K9683**, one per check (re-find each by `grep -n` at BASE; the cell names carry the route, not the line); **F1** POST `/api/chat` fallback text exact; **F2** POST `/api/chat/stream` fallback events; **U1** a user-cost question; **I1** an insights-path question; **C1** CONTROL each cell's stand-in was reached on the model path.
- **Mutants** (`mut2853c.tsv`, in LN only, never committed): MC1 to MC5 revert one check each to `X && X.code === 'AI_ENDPOINT_REDIRECT_REFUSED'` (predicted red: its own K cell; record every other red); MC6 to MC10 the same five as `X instanceof Error`. A mutant whose only reds are rd1008's C1/C2 has NOT been killed by T1: a STOP question if T1 cannot reach that check.
- Predicted red-first at BASE: none (tests only).
- Before the first green run `node --check` T1 and each mutant; print T1's describe lines and one test name; a total of 0 is a STOP. The drafter compiled nothing.
- **Neighbours** by program (`AiEndpointRedirectError|/api/chat|analyzeQuery` in `__tests__/`): at least the three rd1008 files.

## SCOPE
```OWNS-B2853C
+ __tests__/rd1027-chat-class-check-reverts.test.js         (NEW)
+ scripts/verify-expected-counts.json                        (project command ONLY)
+ .tools/b2853c/** and b2853c-nodot/**
+ 1_Project_Definition/Briefs/2026-12-09_B2853C_*
+ origin: ONE push creating refs/heads/b2853c/chat-class-check-reverts
```
Not owned: `backend/server.js`, the adapter, every `__tests__/helpers/` file. PARTITION (drafter report, by program, control fired): disjoint from B2853A, B, D, PR 307, PR 306, N226; open PRs 0. The counts file is shared by the four B2853 lanes (Q-3).

## STEPS (`K` = `.tools/b2853c`; trees `b2853c-nodot/lane` slot 12, `b2853c-nodot/vf` slot 8, PREDICTED by `worktreeSlot()` (`__tests__/helpers/test-server.js:90`; control b2831a 2, 7))
0. `date`; copy this kit to Briefs; refuse on a blank Stamp slot, another NexusAI pane or existing `.tools/b2853c`; read the recipe.
1. Clone, BASE, `npm ci` as the twin's Step 1 (node v24.22.2 first on PATH). BASE = origin/main by GET; if it moved: the four blobs unchanged and T1 absent, else STOP. Re-print each pointer by `grep -n`; read every `__tests__` file added since 2026-12-05 that names `/api/chat` and say which gap, if any, it closed.
2. Trees; wrappers from the twin's by program (diff in STATUS).
3. Author T1 and `mut2853c.tsv`; compile once.
4. Lane (`session-tools/nexusai-lock.sh jest`, tag `b2853c-lane`): T1 green at BASE; green over T1 and neighbours; each mutant red as its row says (read the failure message: a red from a load error or a time-out is not a kill).
5. Counts in `vf` (`b2853c-linux-update`): VERDICT PASS, BASE's pair plus T1's cells and one suite.
6. ONE commit, plain ASCII, key RD-1027 only, no seat, kit, card, person or sha; underscore-aware names scan (`(?<![A-Za-z])<name>(?![a-z])`, control `_by_<name>_`); gitleaks staged. Plain verify (`b2853c-verify-plain`).
7. Local CodeQL (`.tools/b2831a/cq/runcq.sh` copied by program): `NEW high+ 0`; rc 1 or 2 is a STOP.
8. ONE push of the typed sha40 (no force), read back by GET. While running, last line `WORKING: B2853C <step> <clock from date>`.

## LOCK BUDGET (Tuesday's, from B2753B ANSWER-1)
At most FIVE jest acquisitions: lane, linux-update, verify-plain, plus two lane re-runs ONLY for a slip in your own cell (under `## DEVIATIONS`). Ten mutants run inside the one lane acquisition. Never a sixth: ask.

## HOLDS
ONE NexusAI seat at a time (jest lock); Tuesday proposes the order D, B, A, C, this lane last (a proposal, not a rule). No request to any host but `127.0.0.1`; made-up key and names. No deploy, PR, merge, Jira, mail or message to a human; never delete (quarantine); no force-push, amend, reset, rebase, squash, stash, cherry-pick; no `cd`; jest only inside an acquisition; never touch `slots-jest`, `MIN_TESTS`, `MIN_SUITES`, `VERIFY_EXPECTED_FILE`. **No history.md entry, even at wrap: STATUS only.** The repo's configured git identity only (no `git -c user.*`, no `GIT_AUTHOR_`/`GIT_COMMITTER_`). STATUS whole to a temp file, then `os.replace`. Reds of other cells: kit B2724A's HOLD 72 (its line 112) only. At ~70% context start no new step; at ~75% stop safely and write `2026-12-09_B2853C_HANDOVER.md`, last line `HANDOVER B2853C: next <step> | done <steps>`.

## PRIOR WORK (MEASURED 01:10)
570 branches by GET: 0 match `rd-?1027` or `b2853` (control `b2831a` 1); PR search `"RD-1027"` 0 (control `"RD-387"` 1). At main the key is only in HISTORY.md. A READY without PRIOR WORK is returned.

## READY
STATUS `## READY`: BASE, commit, parent, `git log --format='%h %ae | %ce'` (configured email), diff, a mutant table (row, reds predicted, reds measured, the failure message), VERDICTs, CodeQL, PRIOR WORK, DEVIATIONS, FOR RECORDS, NOT TESTED (a real AI endpoint), Q answers. Last line `READY B2853C-N231: <commit sha40>`, or `STOPPED: NEEDS TUESDAY <one question>`.

## Questions
- Q-1 Level: default Opus C3, G1 round 1 of 2.
- Q-2 A check T1 cannot reach without a product change: default STOP and name it (no product edit in this lane).
- Q-3 Sequence: default start only on a main holding the previous B2853 lane's merge (the counts file); else STOP.

## Stamp
- STAMP (Tuesday, time, what Tuesday read, Q-ANSWERS Q-1 to Q-3): ____
- HEADS AT LAUNCH (main, the four blobs, refs/heads/b2853c, open PRs, NexusAI panes): ____
- LAUNCH WINDOW (load1, seats beside you, latest start): ____
- HARD STOP (absolute AEDT): ____
Launch: `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/NexusAI-N231 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus WED_USAGE_STOP=100 bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2853C_SEAT-N231_nexusai-rd1027-chat-class-check-reverts.md'"`

READ-WHOLE-BY-TUESDAY: ____

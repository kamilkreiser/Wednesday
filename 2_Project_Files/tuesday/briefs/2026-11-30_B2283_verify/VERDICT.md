GATE B2283: GO WITH FINDINGS
@ 21eee6d on main 29a0a1f

Tier G1 (Opus), round 1 of 2, one reader, read-only. Commission `tuesday/briefs/2026-11-30_B2283_GATE_COMMISSION.md`. Form: gates B2265 and B2275. Gate window 03:25 to 03:35 AEDT Mon 30 Nov 2026. Blocker 0, Major 0, Minor 2, Info 5. Tuesday may land the branch per landing.txt. Neither Minor is a landing condition. Both go to the records pass (FOR-RECORDS.md).

## Lane (re-measured with gh api -X GET under the NexusAI GH_CONFIG_DIR, 03:25:16 and 03:31)
- main = 29a0a1ff66e828ec3e29e2e1aabbc82ad2fef7bb (the merge commit of PR 272, parents 5a95a51d then 5a06c6b6). matching-refs/heads/b2252 has ONE row: refs/heads/b2252/l2-rd1010 at 21eee6dc4d46bb72c630f39695d7f7b340476f79 (control: matching-refs/heads/records length 58). Open pull request heads: [].
- compare main...21eee6dc: ahead 2, behind 0. Files: rd1010 test added 698/0, backend/server.js modified 23/0, counts file 3/3. Commit parents (gh): K 21eee6dc <- A 92545e52 <- 29a0a1ff.
- The gate has its own clone in scratch `fleet/state/s344/g2283/c`. It was made with `git clone --no-checkout --no-hardlinks` of the seat's clone, read-only, plus ONE fetch of the branch ref into `refs/g2283/k`. K's tree in that clone is 5b241429b820b3a57f3d88b14ae3e65a7f2d8633, the same as gh `commits/21eee6dc .commit.tree.sha`. Limit: the objects came from the seat's clone. The tie to origin is the tree sha equality.
- Identity: author email = committer email on A and K (by program, 46 bytes each; the address is not printed here).

## 1. The change, re-derived from main's server.js (my own derive.py, not check2252.py)
- base = `git show 29a0a1ff:backend/server.js` (blob 2ac5badf, 22871 lines). head = `git show 21eee6dc:backend/server.js` (blob 338ef5e1, equal to the lane's `a2 server blob after apply`, 22894 lines).
- difflib opcodes base->head: 0 non-insert opcodes, 23 inserted lines. Removing the 23 lines from head gives base exactly (`head minus inserted == base True`). So every read line, and every other line, is byte for byte main's.
- Each inserted line matches `^(\s*)if \(!isPlainRequestObject\(req\.body\)\) return res\.status\(400\)\.json\(\{...\}\); // RD-1010: ...$`. Its next line is base's frame read (the frame regex). Its indent equals the read's indent. Result: `bad 0` over 23.
- Positive control: a copy of head with one byte added to the login read and the last guard deleted prints `NONINSERT replace`, `inserted lines 21`, `head minus inserted == base False`, and lists 3102 and 22227 as unguarded. The checker can fail.
- Frame rows at base: 31. Rows with no guard: 3624, 7885, 14881, 21060 (guarded at base), 16921 (second read of ai-config, covered by the guard at 16893), 15565 (no-500), 7059 and 7194 (excluded). That is exactly the plan's set.
- Guard answers: every one is a constant object literal of string and boolean values. None interpolates a variable, error, path or request value, so a 400 leaks nothing. 15 answers are the route's own `{}` 400 text and 8 are `{ error: 'A JSON object body is required' }`, the same as plan.json. The guard returns before any write in its handler.
- **Middleware order (the 401/403 question).** `app.use(requireAuth)` sits at base line 2908, above every route registration, as do csrfProtection (1647) and auditMutationMiddleware (1653). So an unauthenticated caller on an enforced deployment is refused before any handler runs. I read each changed handler from its route line to its read:
  - The in-handler gates all sit ABOVE the guard: `requireAdminFor` on data-sources, models/switch, cost-centers, user-assignments, bulk, costs and printers; the `req.user.role !== 'admin'` check on PUT users/:email; `adminGateRefuses` on entra-config and ai-config; `aiGate.requireAiEnabled` route middleware on validate-quick-question.
  - Between each guard and the end of its handler, no 401/403 auth gate follows (my after.py). The only matches are the login route's credential 401s and the data-sources workspace allow-list 403. Both come after the read, as before.
  - **Measured:** I ran my own probe (below) with an enforced server and CSRF headers but NO session. It made 31 rows x 5 shapes (U1-U4, J0) = 155 requests: 155 of 155 answered 401 at base AND at head (pairs `{(401, 401): 155}`). No 401 or 403 became a 400.
- **Does any CHANGED route now refuse a request it used to serve?** For an object body, no. The N cells hold `{}` per mode (green), and the guard admits every plain object. For a JSON array, yes. See m-1 (measured).
- **The two exclusions are as stated.** POST /api/chat: `__tests__/rd1005-chat-message-not-text.test.js` cell E1 sends `application/vnd.api+json` to /api/chat and expects `status: 500` with the constant. A guard would turn it red. POST /api/validate-condition: registered with `validateInput` (validators.js line 264). Its `validateObject(body)` starts `Object.entries(obj)` (line 271), which throws on an undefined body before the handler runs. Census: both answer 500 for every U shape in all three modes. Both are unchanged at head (derive.py lists them as unguarded).

## 2. The census as evidence
- I copied census.jsonl (465 rows; 31 lines x 15 mode-shapes each), plan.json (sha256 259722072bfa..., equal to the seat's raw copy) and frame2252.json (sha256 593a293a..., equal to the kit's table) into scratch.
- I re-derived every plan decision from the census by my own rule (plancheck.py): excluded and second-read by line; guarded-at-base by line; no-500 when no U shape answered >= 500 in any mode; else change, with reached = the modes that answered >= 500. The answer is the first of admin, open, viewer whose J0 is 400 with no settings change and flat JSON, else the fixed text. Result: `change rows by my rule 23 mismatches 0`. The base statuses in plan.json equal the census for all 465 cells.
- Three routes read row by row:
  - Convicted U01 POST /api/auth/login (3102): U1-U4 answer 500 `Login failed. Please try again.` in open, admin and viewer; J0 answers 400 `Email and password are required` in all three; settings unchanged. Plan: change, reached admin/open/viewer, answerFrom admin.
  - no-500 POST /api/log-analytics/query (15565): U and J0 answer 400 `Log Analytics is not initialized` (open/admin) and 403 (viewer). See m-2.
  - Guarded-at-base POST /api/settings/business-hours (21060): 400 `Invalid business hours...` (open/admin) and 403 (viewer) in every shape.
- The generated file (blob 991caf2e, 698 lines, equal to the lane's a0 test blob):
  - Its ROWS array holds 23 U rows (U01..U23). Each one equals the plan's change row in answer, reached, guard, read, path and method, and its emptyBefore equals the census J0 per mode (`U rows checked 23 bad 0`).
  - STAYS holds S01..S05 = users add, chat/stream, setup/log-analytics, log-analytics/query, business-hours (4 guarded + 1 no-500).
  - Cells: U (status 400, the planned answer and settings unchanged, per reached mode x U1-U4); S (below 500, every mode x shape); N (the `{}` status per mode equals emptyBefore); C1 (each guard+read pair found as often as planned, the RD-1007 block text 1, the definition 1). U05 and U11 share a guard text but have different read lines, so they are distinct C1 keys.
- Mutant reds (seat's judge logs, read in STATUS and present in `.tools/b2252/logs/`):
  - red-first at BASE in both shapes: exactly C1 + U01..U23;
  - green in both shapes: 52 of 52;
  - b01 (skip U01): {C1, U01}. b02 (skip U12): {C1, U12}. b03 (skip U23): {C1, U23}.
  - Each `JUDGE red PASS`; after each, the server was reverted to blob 2ac5badf.
  - a3-green-linux.json: numTotalTests 52, numFailedTests 0, numTotalTestSuites 1 (read by me with python).

## 3. Counts
- Main's pair at 29a0a1ff: 6668 / 424. This is the committed file, and main's own push `Build` job 141393691922 log reads `VERDICT: PASS - 6668/6668 tests passed across 424 suites`, PASS lines 424, FAIL 0, EADDRINUSE 0 (control: `verdict` count 3).
- K's committed pair: 6720 / 425. The counts diff changes only `_updated`, `tests`, `suites`. 6720 - 6668 = 52 = the new file's numTotalTests (2*23 + 5 + 1); 425 - 424 = 1 suite.
- Seat's `verify-linux-update.log` (at A): `expectation` tests=6668 suites=424, then `Tests: 6720 passed`, `Test Suites: 425 passed`, `expectation UPDATED` tests=6720 suites=425, `VERDICT: PASS - 6720/6720 ... 425 suites`.
- Seat's `verify-plain.log` (at K): `expectation` tests=6720 suites=425 and the same VERDICT.
- Both logs: PASS lines 425, FAIL 0, EADDRINUSE 0. Each has one `PASS` line for rd1010, rd1005, rd1007 and rd1009.
- I did not re-run the whole suite (the seat's two logs are the evidence; the hosted build of the PR is the Linux leg).

## The gate's own measurement (jest, under the live lock)
- Lock `session-tools/nexusai-lock.sh`: sha256 46ee8841..., 572 lines, header lines 1-30 read. queue-jest held 0 tickets, no holder process (pgrep rc 1).
- Tag `g2283-probe`, acquired after 0s, held 03:29:05 to 03:29:10, `lock-wrapper rc=0`. NODE_OPTIONS unset.
- My own dot-free trees `fleet/state/s344/g2283/t/base` (29a0a1ff, blob 2ac5badf, slot 11) and `t/head` (21eee6dc, blob 338ef5e1, slot 17). Each has a node_modules symlink to the seat's clone (read-only use) and 0 dot-segments (control: the seat clone path reads 1). The bands were free before the run.
- The probe file (scratch `tools/g2283probe.test.js`, untracked in my trees only) boots one enforced server (seedEnforced plus aiEnabled) and sends:
  - an anonymous caller (CSRF headers, no session) x 31 frame rows x U1-U4, J0;
  - viewer and admin x 31 rows x a JSON array body `[]`.
- Result: 217 rows per tree, jest rc 0 at both trees, no 429, no null. Base vs head: anonymous 155/155 401 = 401. Exactly 9 rows differ, all of them array-body rows (m-1).

## Findings (round 1 of 2)
- **m-1 (Minor; the kit's named limit ii, now measured): a JSON array body is now refused on seven changed routes that served it.**
  - FOUND: base -> head, with an `application/json` `[]` body:
    - 200 -> 400, admin: POST /api/auth/entra-config (base `Entra ID configuration saved`), POST /api/setup/ai-config (base `success ... pending`, and it CHANGED settings.json; head changes nothing), POST /api/settings/cost-centers (base `{"success":true,"id":1}`), POST /api/settings/user-assignments, POST /api/settings/costs;
    - 404 -> 400: PUT /api/auth/users/:email (admin), POST /api/risk-conditions/:id/execute (admin and viewer).
    - Every other changed route answered an array the same at base and head.
  - TESTED: the probe above, base and head under the lock. I also read the product's own callers of these routes in `static/js` (first-run-setup.js 476, 3793 and 3849; settings.js 2769, 2888, 3224 and 3563; index.js 8774). Each sends `JSON.stringify` of an object literal or an object variable, never an array.
  - NOT TESTED: third-party API clients.
  - HOW: `isPlainRequestObject` refuses arrays, and the guard admits only plain objects. This is a tightening (an array save on ai-config was a write from a malformed body), not a regression of the product's own UI. The PR body names it.
- **m-2 (Minor): POST /api/log-analytics/query (base line 15565) is `no-500` only because the harness has no Log Analytics client.**
  - FOUND: the handler answers 400 `Log Analytics is not initialized` at base line 15558, above its read `const { query, limit = 20 } = req.body;`, whenever `azureLogAnalytics` is null. That is so in every census and cell boot. In a deployment where Log Analytics is initialised, an administrator's unparsed body reaches the read, which throws (by the same mechanism as the 23 convicted rows).
  - TESTED: read of the handler (base 15543-15565); census rows (400 in every U shape for open and admin, 403 for viewer).
  - NOT TESTED: a server with a Log Analytics client (no such stand-in in the harness).
  - Cell S04 holds only the uninitialised shape. Not a landing condition: the route is unchanged, and RD-1010 stays open for it (FOR-RECORDS).
- **i-1 (Info): no 401/403 became a 400.** This is the probe's 155/155 anonymous 401 at base and head, plus the order read in section 1. The census itself had no anonymous-enforced mode; the probe supplies it.
- **i-2 (Info; the seat's note b): 13 changed routes let a signed-in viewer reach the body read with no role check ahead of it.** They are login, verify-group, column-mapping (x2), setup/configure, setup/domain, setup/ai-model, validate-quick-question, user-assignments/batch, risk execute and the three learning routes. Before this change a viewer's unparsed body got 500; now it gets the constant 400. Pre-existing (RD-958 class). Nothing new is exposed.
- **i-3 (Info): the guard of the second POST /api/setup/column-mapping handler (base line 17842, `{ mapping }`) carries the FIRST handler's answer text** (`Invalid column mapping format` + details). That handler's own `{}` answer is `{ error: 'Invalid mapping configuration' }` (base line 17844). Express reaches only the handler at 15241, so no request can reach this guard today (C1 pins its text only). If the first handler is ever removed, this guard answers another handler's words.
- **i-4 (Info): commit A's message names only the POST /api/chat exclusion, not POST /api/validate-condition.** The PR body and FOR-RECORDS name both. Commit messages are never reworded (no amend).
- **i-5 (Info, not covered):**
  - real Linux (the hosted `build` of the PR is the first run);
  - the production setting (NODE_ENV production);
  - malformed JSON, JSON scalars, and bodies over the parser cap;
  - the out-of-frame read shapes.
  - I did not re-run the lane's cells or the whole suite: I lean on the seat's logs, read above.
  - Static scan of the diff's 713 non-empty added lines: 0 non-ASCII, 0 build, seat, card or person ids (the same regex counts 73 in the seat's STATUS: the control fires), 0 `.only`/`.skip`.

## Checks, code scanning, deploy (read 03:31)
- Last merged NexusAI PR is 272 (merged 2026-11-29T15:22:25Z, head 5a06c6b6, merge commit 29a0a1ff). Check-runs on its head: total 8, all completed/success, SEVEN distinct names: CodeQL, build, audit-production-deps x2, scan, Analyze (javascript-typescript), Analyze (actions), Analyze (python).
- On 21eee6dc so far: 1 check-run (audit-production-deps, success, from the push).
- Code scanning on main at 29a0a1ff: javascript-typescript 29 results, python 0, actions 0. Open alerts 22 (control: the state=fixed first page holds 100). 13 of them are in backend/server.js.
  - Three sit near guard lines: 224 and 225 (js/user-controlled-bypass, base 3104, the login `if (!email || !password)` two lines under the read) and 233 (same rule, base 16895, ai-config's `if (skipped)`).
  - The seat's local CodeQL (javascript-security-extended, rc 0) compares the (rule, file, primaryLocationLineHash) multiset: head 29, base 29, NEW 0, KEPT 0, GONE 0. So the move of these three by +1 / +9 lines did not change their identity. Landing.txt 4b is the check that can fail.
- Deploy demo (`.github/workflows/deploy-demo.yml` at K; the branch changes 0 paths under .github, package*.json and jest.config.js):
  - `on: push` to main, with paths-ignore `**.md`, `docs/**` and `tests/**`, plus workflow_dispatch. This merge touches `__tests__/**`, `backend/**` and `scripts/**`, so a run STARTS.
  - Both jobs need `vars.CI_DEPLOY_ENABLED == 'true'` (lines 53 and 91). Repository variables 0, organization variables 0, environment demo variables 0, environment dev variables 0. Environments: demo [required_reviewers], dev [].
  - Deploy demo at 29a0a1ff (run 46278052965): build skipped, deploy skipped.
- Main's push Build at 29a0a1ff (46278052901): success.

## Landing
MERGE COMMIT pinned to 21eee6dc4d46bb72c630f39695d7f7b340476f79, never squash, never rebase (C-190, CLARIFICATIONS.md line 2067). See landing.txt, pr-title.txt, pr-body.md and FOR-RECORDS.md.

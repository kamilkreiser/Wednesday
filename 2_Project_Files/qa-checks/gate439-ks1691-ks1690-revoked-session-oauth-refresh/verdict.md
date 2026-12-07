PR 2310: GO WITH NOTES (at head 46dd453b87d1fba3ef18a4fc2c215fdafda1d522; tier 1)

Gate 439 (tier 1, Opus `claude-opus-5-5`), 2026-12-07. Findings only: nothing fixed, pushed, posted, commented, mailed, merged, deployed, or written to Linear or GitHub. GitHub by GET only (as `kksecura`), plus a full clone in this lane. The head did NOT move (46dd453b... at both reads), and develop did not move either (efe2a42553e3...). ADDENDUM-1 (the CI finals) was read whole and is answered under Q11.

Host: macOS 27.2.1, zsh. Node v26.8.1, npm 11.19.0. There is NO Node 24 on the host (`/opt/homebrew/opt/node` is 26.8.1; no nvm). `type -a find` and `type -a grep` each give a shell function, then `/usr/bin/find` and `/usr/bin/grep`.
Docker: `docker info` gave rc 0 at the start (first line `Client:`) and rc 0 before this verdict (first line `Client:`). Redis ran as `g439-redis`, `redis:8-alpine` (server 8.10.3, image already local, so nothing was pulled), on 127.0.0.1 only. It was stopped with `--rm`; `docker ps -a --filter name=g439-` now lists nothing.

**Pins** (`date -u`, pasted):
- Start: `Mon  7 Dec 2026 09:45:27 UTC` (docker, gh login). PR read at `Mon  7 Dec 2026 09:45:50 UTC`.
- End: `Mon  7 Dec 2026 09:59:18 UTC`.
- Both reads: open, not merged, mergeable true, `unstable`, 2 commits, 17 files, +1252 -31, updated_at 2026-12-07T09:34:49Z. `commits/develop` = efe2a425... both times.
- Body: 6771 bytes (raw `jq -j`). `cmp` of the start and end reads gives rc 0. `cmp` with the builders' `pr_body.md` gives rc 0.
- Clone: full. `--is-shallow-repository` prints `false`. `remote.origin.promisor` is unset (rc 1; the local key list was printed and holds no promisor key). The fetched `refs/pull/2310/head` and `develop` equal the pins. The merge-base is efe2a425. Commits: 52a5a50a8 (KS-1691), then 46dd453b8 (KS-1690).

## BLUF
- **Both fixes hold at runtime on a real Redis.**
  - A revoke that lands mid-write stays revoked: 4/4 at head, and 3 failed / 1 passed against develop's `session.ts`.
  - A refresh against a revoked, expired, consumed or mid-consume-revoked origin is refused 400. Nothing is minted.
  - **25 concurrent redemptions of one token gave exactly one 200.** The KS-1690 cells were never run on a real Redis by anyone until this gate.
- **Every builder figure I re-ran reproduces:** 2487/2487 (171 files, 530 suites) at head; 2462/2462 (168 files, 522 suites) at base.
- **No Major.** Two Medium: the double-redemption guarantee and the Lua compare are guarded by no routinely-run cell (my mutants G1 and G2 pass all 179 unit cells). Two Low, several Notes. Playwright, k6 and Akto give NO result in CI, which is **NOT TESTED**; their causes are the same on develop's own head.

## FOUND (numbered findings)
**G439-2310-1 (Medium; a mutant the cells miss).**
- Where: `session.ts` `revokeSessionIfActive` (the consume, KS-1690).
- Mutant G1 replaces the consume's compare-and-set with `getSession` then `revokeSession` (not atomic):
  - All 179 cells of the 13 test files the PR adds or touches pass.
  - The builders' 4 real-Redis cells pass.
  - Only my planted real-Redis cells go red: P1 (25 concurrent redemptions mint more than one session, so a double redemption), P2, P3 and P6.
- So the property the `oauth.ts` comment claims ("only one of them consumes the origin and mints") is true at head (MEASURED: P1 gave 1×200 and 24×400; P6 gave exactly one `true` of 20). But no committed cell guards it.
- Smallest change: commit a concurrent-redemption cell. Either the planted P1/P6 in the real-Redis integration file, or a fake-store cell whose hook fires between the consume's GET and its EVAL (my P2 shape).
- Evidence: MEASURED AT RUNTIME (`_work/mutants.out`).

**G439-2310-2 (Medium; the core KS-1691 guarantee rests on a file nothing runs).**
- Mutant G2 deletes the compare from `WRITE_IF_UNCHANGED_SCRIPT`, so the script always writes. Mutant G8 makes it also write a missing key.
- Both pass all 179 unit cells, because every fake `eval` models the script in JavaScript. Only `integration/ks1691-...real-redis.integration.ts` catches them (G2: 3 failed; G8: R3 failed).
- That file runs only by hand, with `KS1691_TEST_REDIS_URL` set:
  - no workflow, no hook and no preflight leg names it (`grep` over `.github`, `.githooks` and the preflight finds 0; control: `package.json:45` `test:auth-integration`, a manual script);
  - `vitest.config.ts` does not include `*.integration.ts`.
- So a later edit to the script text would pass every gate.
- Smallest change: a preflight leg or CI job with a Redis service that runs that file. Otherwise, one honest line in the body saying the script guarantee is checked only by a manually run integration file.
- Evidence: MEASURED AT RUNTIME, plus READ ONLY for the runner search.

**G439-2310-3 (Low; C 62nd's untested 3-round read: now MEASURED, and it fails closed).**
- When `rewriteLiveSession` loses all 3 rounds, the grant answers 400 `Refresh token session is no longer active`, the jti is burned, and the origin stays LIVE. Measured by P3 on the real route and real Redis.
- How easily the 3 rounds are lost, by the number of concurrent `updateSessionActivity` touches on the same session (P7, function level, 40 trials each):

| Concurrent touches | Consume refused (of 40) |
|---|---|
| 1 | 0 |
| 2 | 0 |
| 3 | 19 |
| 4 | 18 |
| 5 | 25 |
| 10 | 37 |

  In every refused case the origin stayed live.
- At route level (P8; 1, 3 and 5 touches; 20 trials each) the refusals were 0 of 60, because the touches finished before the route reached its consume.
- Effect: an app that renews while 3 or more of its own requests are in flight at auth on the same session may be refused and must re-authorize. Not exploitable; availability only.
- Smallest change (optional): compare only `isActive` in Lua for the consume, or skip the denylist write when the consume loses on contention rather than on revocation.
- Evidence: MEASURED AT RUNTIME.

**G439-2310-4 (Low; a CI red not on these paths, not shown on develop because it does not run there).**
- `Dependency Audit` (job 146534223588, node v26.13.1) fails 7 `audit-locks` cases. The cause is in the log: `ERR_MODULE_NOT_FOUND: Cannot find package 'semver' imported from .../scripts/audit/audit-locks.mjs`. The job has no install.
- PR 2309 has the same develop base efe2a425. Its job 146525694181 shows the same cause, and its 7 failure names are byte-identical (`cmp` rc 0).
- The workflow (`Security Scanning`) has no run on develop pushes: the `actions/runs?head_sha=efe2a425` list holds only `pr` and `PR Security Gates`. So develop's own head cannot be shown.
- The PR touches no script, lock, `package.json` or workflow (`git diff --name-only` over those paths finds 0).
- Smallest change: none in this PR. Install before `audit:contract` in the job (KS-1148, per the builders).
- Evidence: READ ONLY (logs).

**G439-2310-5 (Low; a stale doc).**
- `services/auth/integration/README.md` step 2 runs `npm run test:auth-integration` with only `KS968_TEST_DATABASE_URL` set. The new file throws when `KS1691_TEST_REDIS_URL` is unset, so the documented command now fails. ks1848 already did the same, so this is precedent and not new in kind.
- Smallest change: name the variable in the README.
- Evidence: READ ONLY.

**Notes (do not block):**
- **N1.** CI's Schemathesis "success" is the spec-auth probe only: "Probed 327/327 … PASS". Its `auth-rate-limited` sweep stopped at the KS-955 precondition (super_admin login 401). The gate script checks only `spec-auth KS-380=success`. Develop's own head looks the same (job 146441751601). So there is no authenticated API result in CI.
- **N2.** The gateway (`api-gateway/src/middleware/auth.ts:734`) and originate (`originate/src/middleware/auth.ts:105`) fail OPEN when the session store is unreachable. During a Redis outage, a consumed origin's access token is still accepted there. This is the existing KS-257 design and is unchanged.
- **N3.** Residuals 2 and 3 are real and pre-existing; the change narrows them (see Q5).
- **N4.** There is a third field effect, listed under the field-effect heading below.

## TESTED / HOW (instrument and rc per question)
- **Q1 Shape.**
  - `git diff --name-only` sorted equals `pulls/2310/files` (cmp rc 0) and equals the builders' `pr2310_files.txt` (cmp rc 0).
  - Numstat equals the API's (cmp rc 0). Control: a perturbed copy differs (rc 1).
  - `--stat`: "17 files changed, 1252 insertions(+), 31 deletions(-)".
  - Nothing outside the claim: no lockfile, `package.json`, migration, workflow, compose, `packages/shared` or OpenAPI file. The lock and `package.json` sha256 are identical at base, head and the builders' clone.
  - I read the source diff whole. It does what the title and body say: a Lua CAS in `rewriteLiveSession` serves activity, rotate, extend and the new consume, and `revokeSession` stays unconditional. In the grant the order is: refuse a sessionless token, then `getSession`, then denylist write, then CAS consume, then `createSession`, then pair.
- **Q2 KS-1691.**
  - Re-derived from source: the script compares the WHOLE stored string and SETs with EX atomically. A missing key makes GET return false, which compares unequal, so 0. An inactive record is refused before the write. An expired or deleted key is re-read and the rewrite returns null.
  - Store error: `eval` throws and propagates. `authenticate` awaits `updateSessionActivity`, so a Redis that refuses EVAL would 500 every authenticated request at auth. The builders found no `rename-command`/ACL directives, and I confirmed that (git grep finds 0; control: `--requirepass` at `docker-compose.yml:224` and `docker-compose.production.yml:49`). No deployed Redis was read.
  - My mutants: G3 (inactive pre-check removed) gives 6 unit reds plus real reds. G4 (1 round) gives 2 unit reds. G9 (extend returns a session it never wrote) gives 2 unit reds. G2 and G8 are covered above.
  - Real Redis: 4/4 at head; 3 failed / 1 passed with base `session.ts` (R1, R2, R3 red). rc 0 and rc 1.
- **Q3 KS-1690.**
  - The origin check comes before any write. A refused presentation burns nothing: cells e and d, and P4 (expired origin, key present: 400, 0 denylist keys).
  - The consume comes after the denylist write and before `createSession`.
  - Double redemption at head: P1, 1 of 25 (rc 0).
- **Q4 Real Redis** (`g439-redis`).
  - Builders' file: 4/4 at head, and 3F/1P on base `session.ts`. Matches set A.
  - My planted file `_work/mut/.../integration/g439-ks1690-real-redis.integration.ts`, cells P0–P6: 7/7 at head (rc 0).
    - P0: after a renewal the origin is inactive, TTL ≤3600 and out of `user_sessions`, at both readers; the new session is live (TTL >3600).
    - P1 race, P2 CAS interleave, P3 three lost rounds, P4 expired origin, P5 contention (40 trials), P6 double consume.
- **Q5 Residuals.**
  - **1.** True: a replay hits the denylist first (400 "Refresh token revoked") and cannot name the descendant.
  - **2.** True and pre-existing: `revokeAllUserSessions` does SMEMBERS, then revokes each, then `del` the set. A `createSession` landing between those steps survives orphaned. Narrowed now, because a revoke landing before the consume makes it 400 (P2). By source, not raced.
  - **3.** True. Rotate now drops silently, so `/api/auth/refresh` returns 200 with a pair whose session is revoked; that pair is refused at every use. At develop the same race RESURRECTED the session (R2 red on base `session.ts`), so this is an improvement, not a regression.
  - **Note A** (consume throws: 500, jti burned) and **Note B** (jti-less token with the store flagged down: 400, was 500; cell f3b): true by source and cells.
  - **Authorization-code sibling:** real. The code grant (`oauth.ts:1006`) checks no session. It is unchanged, so not a regression.
  - **3-round read:** G439-2310-3.
  - **Not listed by the builders:** the contention figure (G-3) and the browser-cap eviction (below).
- **Q7 Whole suite.**
  - Head: 2487/2487, 171 files, 530 suites. Base: 2462/2462, 168 files, 522 suites. Both on Node v26.8.1, rc 0.
  - Route: `npm --prefix <auth> test -- run`. Install: APFS `cp -c -R` of the builders' `node_modules` (root, packages/shared, services/auth), whose locks are equal; `packages/shared` built offline with `tsc`. No registry fetch.
  - Node 24 vs 26: not run, and there is no Node 24 on the host. A difference could hide in `node:net`/http parsing used by the e2e cells, in ioredis behaviour, or in ESM resolution; the CI runner is 26.13.1. NOT TESTED.
- **Q8 False-pass hunt.** 10 mutants, one behaviour each, on a scratch copy. After each, sha256 was restored (session 02ad1a14…, oauth 5d6f1e13…; final check equal).
  - Caught by unit cells: G3, G4, G5 (route ignores the consume result: h route and h e2e red), G7 (srem dropped: g e2e red), G9, G10 (read-check removed: e, f2, d red).
  - Missed by all unit cells: G1, G2, G6 (consume TTL 24 h: only my P0 catches), G8.
  - `ks1150-code-grant-status-pin`: unchanged. Its refresh cell is refused at the user-status pin (`oauth.ts:1106-1110`), before the new check. The builders' reason holds.
  - The five extended mocks only add `getSession` and `revokeSessionIfActive` stubs. The real behaviour is covered in the separate e2e file (no `vi.mock` of session).
- **Q12 Facts.**
  - (a) Confirmed: `POST /apps` at `oauth.ts:1336`. `oauth_apps` (`migrations/038a_ks1054_core_tables_before_039.sql:48-62`) has no grant-type column.
  - (b) Confirmed: `sdk/python/secuura/auth.py:116-127`. `git grep '\.refresh_token('` over `*.py` finds 0; control: the `def` at line 116.
  - (c) Confirmed: `SESSION_EXPIRY_HOURS` (`session.ts:102`, default 24) is not set in compose, `env.example` or `deployment/` (0 hits; control: `REDIS_URL` 21 hits in `docker-compose.yml`).
  - Migrations and config: none. OpenAPI: no file changed; both refusals sit inside the declared 400.
  - Fragments: read. The claims match the code.
  - Body Test Evidence: every figure I re-ran matches: 2487/171/530, 2462/168/522, real Redis 4/4 and 3F/1P, the hook verdict text in `push.out`. I did not re-run lint, the ratchet, OpenAPI, the fragments gate or M3/M4: **NOT TESTED** by me.

## Q9–Q11 CI, hook, pre-merge (prominent items)
- **Q11, CI at head** (19 check rows via `check-runs`, read between 09:45:50 and 09:59:18 UTC; job logs fetched with `--allow-escape-sequences`):
  - **Playwright (failure):** "systemTest/oxlint is not installed". Develop's head has the same text (job 146441751830).
  - **k6 (failure):** "KS-955 precondition: 2 run account(s) cannot log in, so k6 was NOT started" (HTTP 401). Same on develop (146441751662).
  - **Akto (failure):** "REFUSED: config.aktoImageVersion 2.46.5 is behind the latest Akto pair 2.50.5 (KS-2266)". Develop's run says 2.50.3.
  - **Code Security Gates (failure):** "124 passed, 7 failed, 4 skipped (of 135)". The 7 FAILED names are identical on develop's own head (job 146439619095, push on efe2a425), including `ks1560_private_path_suites_link_jq.test.sh`.
  - **"build / Build + push platform images (fresh)":** success.
  - **So:** Playwright, k6 and Akto give NO result for this change: **NOT TESTED**, not a pass. Schemathesis: N1.
  - **Required checks:** the develop ruleset has deletion, non_fast_forward and pull_request (0 approvals), and no `required_status_checks`. Classic protection returns 404 "Branch not protected". Nothing is required.
- **Q10.** `pr-premerge-ack.yml` lines 54–75: when `ENFORCE` is unset it emits `::warning` and runs `exit 0`. The two "Pre-merge acknowledged" checks are NOT evidence.
  - Hook (from `push.out`): "PREFLIGHT INCOMPLETE — 13/16 legs ran, 3 SKIPPED. Nothing failed." That is not a pass.
  - Per `preflight.sh:5-37`, the skipped legs would cover: leg 3 spec-auth conformance (every bearer-authed op rejects an unauthenticated call; CI's Schemathesis job ran the equivalent, 327/327 PASS); leg 4 path resolvability (an authed probe for "Route … not found"); leg 8 served-spec consistency (`/api/docs/openapi.json` vs `.yaml`).
  - None of the three exercises sessions or refresh.
- **Q5-item 5, tickets:** the PR timeline shows one `linear[bot]` linkback comment at 2026-12-07T09:34:46Z (KS-1691) and two commits. The state moves themselves live in Linear: **NOT TESTED** (Linear was not licensed).

## SECOND FIELD EFFECT (NOT ON THE CARD)
**What happens.** A successful renewal marks the origin `isActive:false` with TTL 3600, and the record is then deleted. Measured by P0 on a real Redis through the real route: both readers report the origin dead immediately after the 200.

**Who refuses the old access token, and when.** With no grace period, from its next request:
- auth's `authenticate` (`middleware/authenticate.ts:154`, `validateSession`, then 401 "Session has been invalidated");
- the gateway (`api-gateway/src/middleware/auth.ts:734`, `isSessionActive`, then 401 `SESSION_INVALIDATED`), which fronts every routed API;
- originate (`originate/src/middleware/auth.ts:105`, the same).

A request the app already has in flight, or issues in parallel, with the old access token after the renewal answers 401. Before this change the old access token lived to its JWT expiry (`JWT_EXPIRES_IN` default `1h`, `jwt.ts:43`).

**Exceptions:**
- Gateway and originate accept it while the session store is unreachable (fail open, N2).
- A service reached directly, not through the gateway, does not check sessions.

**Python SDK** (`auth.py:116-127`, unused in the repo):
- `refresh_token()` sends no `client_secret`, so it is usable by public clients only.
- A 400 (origin older than 24 h, revoked, or consumed) raises `urllib.error.HTTPError` with no handling; the integrator must run `login_interactive()` again.
- An integrator who keeps the old access token after a refresh gets 401 at the gateway.

**A third effect, also not on the card (READ ONLY).** OAuth sessions are created in the `'browser'` cohort, with a cap of 10 and the oldest evicted (`oauth.ts:1006,1186`; `session.ts` `createSession`). When the user signs in on 10 newer browser sessions, the app's origin is evicted and the app must re-authorize before 24 h. Before this change eviction did not stop a refresh. The flow fragment mentions this; the PR body and the card do not.

## WHAT A DOCKER DAEMON WOULD HAVE ADDED
The daemon answered, so these are measured results, not projections:
- builders' real-Redis file: 4/4 at head, 3F/1P on base;
- planted KS-1690 cells: 7/7 at head;
- contention: P7/P8 above;
- mutants G1, G2, G6 and G8, which only the real-Redis cells catch.

**Still not run:** a booted auth service, gateway or stack; a live environment.

## NOT TESTED
- Playwright, k6 and Akto: no result in CI, and none run by me.
- Schemathesis authenticated sweep (N1).
- A booted service or local stack, and the hook's legs 3, 4 and 8.
- Node 24 (absent from the host).
- Lint, the type ratchet, OpenAPI, the fragments gate and audit legs 6/7 (not re-run).
- The builders' M0–M4 (my own G1–G10 were run instead).
- The Linear state moves.
- Any deployed database, env file or Redis (Kintsugi, demo-pk, production): no one has read them.
- Whether any OAuth app is registered anywhere.

## PROVENANCE
- PR 2310 pins, body, files | `gh api repos/Secuura/Distributed_Secuura/pulls/2310`, `/files` | read Mon  7 Dec 2026 09:45:50 UTC and 09:59:18 UTC
- Check runs, job logs (head and develop), PR 2309's Dependency Audit | GitHub API (GET) | read 2026-12-07 between 09:45:50 and 09:59:18 UTC
- Ruleset and protection | `rules/branches/develop`, `branches/develop/protection` (404) | read same window
- Builders' READY and STATUS; ADDENDUM-1 and its source mail | `/private/tmp/wed_newmail/batch_20261207T093912Z.txt`, `…095024Z.txt` (first message), read whole | read same window
- Owner's card | `/private/tmp/claude-501/s/287817449287/scratchpad/card_oauth.txt`, read whole | read same window
- Hook verdict | `5_Project_History/2026-12-07_seatC-62nd/push/push.out` (tail) | read same window
- Suites, mutants, real Redis | `_work/suite3_*.json`, `mutants.out`, `rr_*.out`, `g439_*.log` | measured 09:50–09:58 UTC

**First-attempt harness faults (declared):**
1. Hooks refused an unquoted `======`, a `git -C $C worktree` (the variable path was misread as outside), and a `$W/..` redirect. None ran.
2. Whole-suite run 1 used the WEDNESDAY root as cwd. Two cwd-relative files (ks1009, ks1467) failed at BOTH trees; that was a harness fault, not the product. Fixed by `npm --prefix … test`.
3. The copied root `node_modules` held an absolute self-symlink `node_modules/node_modules` into the builders' tree (`s-c60-a`). Node resolution READ the builders' installed packages during run 1, the stopped run 2 and the first planted-cell attempt. The links were moved with `mv -n` to `_work/quarantine/`. `find -newer` (maxdepth 4) shows no file written in the builders' `node_modules` since my copy. Every figure above comes from runs after the fix (`grep -c CODING suite3_head.out` = 0).
4. `npm exec` resolved the config against cwd; `-t` given twice; `console.log` intercepted. Each was re-run correctly.

**Writes outside the lane:**
- The Docker container `g439-redis`, created and removed.
- One scratch file under `/private/tmp/claude-501/s/952467783251/scratchpad/`.
- Nothing under `/Volumes/DevMASTER/!CODING/`: reads only, `cp -c` as the source, no git command there.

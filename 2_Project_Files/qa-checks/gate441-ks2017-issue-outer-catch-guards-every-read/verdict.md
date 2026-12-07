PR 2311: GO WITH NOTES (at head acddf534d975546ca49923e744f9890b12423255; tier 1)

Gate 441 (tier 1, claude-opus-5-5), 2026-12-07. Findings only. Nothing was fixed, pushed, posted, commented, mailed, merged or deployed, and nothing was written to Linear or GitHub. GitHub was read by GET only (as `kksecura`), plus one full clone into this lane. I ran no container. The head did NOT move, and develop did NOT move.

Host: macOS 27.2.1, zsh. Node v26.8.1 and npm 11.19.0 at `/opt/homebrew/bin/node`. **There is no Node 24 on the host**: the only Cellar entry is `node/26.8.1`, and there is no nvm, fnm, volta or asdf. `type -a find` gives a shell function, then `/usr/bin/find`; `grep` resolves the same way (`/usr/bin/grep`). `docker info` gave rc 0 at the start and rc 0 before this verdict (first line `Client:`; Server Version 29.7.2). I ran no container.

**Pins** (gh as `kksecura`), read at `Mon  7 Dec 2026 12:22:55 UTC` (before the first measurement) and at `Mon  7 Dec 2026 12:40:44 UTC` (before this verdict):
- PR 2311 was open, not merged, not draft, mergeable true, state unstable. Head acddf534…; base and `commits/develop` both a884cf7f…. 1 commit, 4 files, +99 -6, updated_at 2026-12-07T12:14:29Z.
- Body: 3689 bytes, sha256 bcb443e8…cdbcc. Read at both pins; `cmp` rc 0. `cmp` against the builder's `pr_body.md` also gave rc 0.
- Clone: full. `--is-shallow-repository` printed false. `remote.origin.promisor` is unset (rc 1); the key list was printed and holds no promisor key. The fetched refs equal the pins. The head's only parent is a884cf7f, which is also the merge-base; `rev-list --count` gives 1.

**BLUF.**
- **The change does what it says, and I measured it myself.** Every read of the thrown value in the catch is guarded. R3 to R7 get no answer at base and pass at head. 30 ordinary thrown values give the same status and body at base and head. With the real logger, in both formats, all 32 hostile values get an answer at head.
- **Every builder figure I could reach reproduces:** 253 suites, 3907 passed, 0 failed; the census counts 11, 8 and 8; lint 0 errors and 29 warnings; tsc 0 errors; docs-fragments OK; the filter mutant turns only R7 red.
- **Findings:** no Major. 1 Medium: a mutant survives the PR's own cells (G441-2311-1). 1 Low: body and comment wording is stale against CI. The rest are Notes. Node 24 and every live-stack check are NOT TESTED by me.

## FOUND
**G441-2311-1 (Medium; surviving mutant; MEASURED AT RUNTIME).**
- **Where:** `certifications.ts:1018` at head, the type filter.
- **The mutant (M6):** add `'bigint'` to the filter's allow-list. All 13 of the PR's cells still pass.
- **Only my cells notice:** H07 (`{code: 7n}`, real logger, development format) gets NO ANSWER. The logger throws "Do not know how to serialize a BigInt".
- **Cause:** none of the PR's cells sends a hostile non-Proxy field value (bigint, toJSON, getter) through the real logger. R7 covers only a revoked Proxy.
- **Smallest change:** add one cell next to R7 with `{ code: BigInt(7) }` and the real logger behind the mock, expecting 500 and `code: UNREADABLE`.
- **Why it does not block:** the product code is right. My H07 passes at head in both logger formats. The gap is in the test file only.

**G441-2311-2 (Low; stale wording; READ ONLY plus CI read).**
- **The claim:** the body ("NOT run: … Schemathesis, Akto, Playwright, k6") and comment draft line 7 say the four platform suites were not run.
- **What CI shows:** they have since run on this head. Schemathesis is a success. Playwright, Akto and k6 failed at the same step, with the same cause, as on develop's head (Q9 and Q10).
- **Also missing from the body:** the red Dependency Audit and Code Security Gates rows.
- **Smallest change:** one line in the body: "CI after push: Schemathesis green; Playwright, Akto, k6, Code Security Gates and Dependency Audit red, the same way as on develop a884cf7f (or a sibling PR at that base)."

**G441-2311-3 (Note).** The log output changes for a `name` or `code` that is not a primitive, and the body discloses this. I measured three such values. In O24 (`code` a bigint), O25 (`code` an object with `toString`) and O28 (`name` a String object), the log now reads `unreadable thrown value`, and the status is 500 at both base and head. The body says objects, symbols and bigints "were not run through the handler"; I ran them, and the filter explains each one.

**G441-2311-4 (Note).** The PR's R7 exercises only the jest default (`NODE_ENV=test`, which is the development printf format). The production `json()` format has no cell. My 16 hostile values in the production format (loaded with `isolateModules`) all get an answer at head, and the logger did not throw once.

**G441-2311-5 (Note).** The cheat fragment says a failed issue "always gets a response, whatever was thrown". For anything that throws, this holds by source and by 62 cells: every read is guarded, and the logger receives only a string plus primitives. A getter that never returns would hang the request. That is outside "throws", and I did not test it.

## TESTED / HOW (instrument and rc per question)
1. **Diff shape: PASS.** `git diff --name-only` and `--numstat` equal `pulls/2311/files` (diff rc 0). The control, a perturbed copy, differs (rc 1). `--stat` reads: test file 75 (+74 -1), `certifications.ts` 23 (+18 -5), the two fragments 2 and 5; "4 files changed, 99 insertions(+), 6 deletions(-)". `git diff --stat -- Blockchain/Dev/scripts .github` is empty. Lock files and `package.json` (root and originate) have the same sha256 at base and head. Both product hunks are inside the issue handler's outer catch (lines 1004 to 1080 at head).
2. **Red first: PASS on Node 26.8.1.**
   - At base, the head's test file gives: C1, C2, R1, R2, C3, C4, C5 and C6 pass; R3, R4, R5, R6 and R7 FAIL. Each red cell shows the thrown error as an unhandled rejection, plus `status toBe` receiving NO ANSWER. The traces point at base lines 1016 and 1018 and at `logger.ts:49`.
   - At head, 13 of 13 pass.
   - Node 24 is NOT TESTED by me. I read the builder's `node24_base.out` (5 failed, 8 passed) and `node24_head.out` (13 passed): READ ONLY.
3. **Regression: PASS.** My cell file `g441-gate-cells.test.ts` (sha256 efaa6725…) uses the PR's own harness. It ran on both trees, with rc 1 at base (23 cells red, all with no answer) and rc 0 at head.
   - **Ordinary values: 30 of 30 give the same status and the same full JSON body.** They cover Error; pg 23505 and 22P02; Prisma P2010 with `meta.code` 22001; a code inside the message (42804); P2024, ECONNRESET and 57P03; TimeoutError and AbortError (plain and DOMException); pool and "Connection terminated" messages; both FK branches; string, null, undefined, number and symbol; a numeric, boolean, bigint or object code; an undefined stack; AggregateError; and a secret-looking message.
   - **No new field or text appears in any head body.** I counted bodies containing "unreadable" or a stack frame: 0. The control is that O13's FK `detail` echoes the message at both base and head; that behaviour is older than this PR.
   - **Hostile values base did answer:** all 9 give the same status and body at head.
4. **Census from source: PASS, and it matches the builder.**
   - **Base (catch 1004–1067), 11 references.** Inside a try: 1008 ×3 (`instanceof`, `.message`, the bare value). Unguarded: 1016 `.name`, 1017 `.code`, 1018 `instanceof` and `.stack`, 1034 `.code`, and 1041 `.name` ×2. Then 1058 `extractPgCode(error)`, which wraps its own reads in try/catch (`pgErrors.ts:52-58`).
   - **Head (catch 1004–1080), 8 references.** 1008 ×3; 1023 `.name` and 1024 `.code` through `readThrown`; 1031 `instanceof` and `.stack` through `readThrown`; 1071 `extractPgCode`. **No read is left unguarded.**
   - The builder's "8 unguarded" counts the `extractPgCode` call site; the body says so.
5. **Mutants: 7 of mine.** Each was applied in the `g441-mut` copy, then restored, with the sha256 checked against 96029e19… every time. The red cells listed are the PR's own.
   - M1, `name` unguarded: R5 and R6 red.
   - M2, `stack` unguarded: R3, R4 and R5 red.
   - M3, the status check reads `error?.name` again: R5 red.
   - M4, `code` unguarded: R5 and R7 red.
   - M5, the status check reads `error?.code` again: R5 red.
   - M6, the filter admits bigint: **survives (13 of 13)**. Only my H07 kills it.
   - M7, try removed with the filter kept: R3, R4, R5 and R6 red.
   - Also the builder's own filter-removed mutant: only R7 red, 12 pass. Reproduced.
6. **False-pass hunt: no false pass found.**
   - R7 uses `jest.requireActual('../utils/logger')`. The base failure trace runs through the real `redactLogValue` (`logger.ts:49`), and M4 turns R7 red.
   - `issue()` turns a 3 s timeout into `'NO ANSWER'`, so a 500 from a throwing catch cannot pass for a 500 the handler sent. Express is 4.22.3, which does not catch async rejections; this was measured, because base got no answer.
   - R4 and R7 do not check the body, but they assert on the log line, which base never reaches.
   - Every guard has a cell that goes red when the guard is removed, except the bigint branch of the filter (G441-2311-1).
7. **The logger, bearing on this PR only: the claim stands as worded.** I ran 16 hostile values with the real logger behind the mock, in two formats: H01–H16 (revoked Proxy thrown; Proxy as `code`, `name` or `stack`; throwing toJSON; bigint; symbol; function; a throwing getter on `name`, `code` or `message`; a Proxy whose every trap throws; a 200 KB code).
   - **Head: 32 of 32 answered, and the logger threw 0 times.**
   - **Base: 23 of 32 got no answer.** The logger threw on a Proxy field and on toJSON in both formats, and on bigint in development format only.
8. **Whole originate suite at head: PASS, on Node 26.8.1 only.** `uptime` before the run: load 4.86 4.57 4.70. Result: 253 suites, 3907 passed, 0 failed, 0 pending (rc 0). The generate step ran first (rc 0, Prisma 7.8.0).
   - The whole suite on Node 24 is NOT TESTED.
   - **Accidental base run.** Base, with the new file, gave 252 suites passed, 1 failed, and 3902 passed with 5 failed, which is the five R cells. That fits the builder's 3898 before: 3907 − 13 + 4.
9. **Dependency Audit: not this PR's.**
   - **At the head:** it fails at step "Audit-contract suites (the gates' own validator)": 75 tests, 68 pass, 7 fail. The cause is `Cannot find package 'semver' imported from scripts/audit/audit-locks.mjs`. The audit gate itself printed "OK — no advisories outside the triaged baseline".
   - **No run on develop's own head exists.** The workflow (`security-scan.yml`) runs on `pull_request` only, and `runs?branch=develop` returns nothing.
   - **Sibling PR at the same base:** PR 2312 (base a884cf7f…, job 146630001343) fails at the same step with the same 7 test names (`diff` rc 0) and the same `semver` cause. All 15 listed runs of this workflow since 2026-11-29 fail.
   - **PR 2311 touches no `scripts/` or `.github`.** Classed as a Note, with that caveat.
10. **Pre-merge rows, the hook, and the other CI rows.**
    - **The two "Pre-merge acknowledged" rows prove nothing here.** `pr-premerge-ack.yml` is soft by default: it warns and passes unless `vars.ENFORCE_PREMERGE_ACK` is "true". Both boxes in the body are UNticked.
    - **No check is required.** Classic protection on develop: 404 "Branch not protected". Rules on develop: deletion, non_fast_forward and pull_request, with no required_status_checks.
    - **The two rows that were in progress at the first read** were both complete at my start, and unchanged at my second read (`diff` rc 0, 19 rows).
      - "build / Build + push platform images (fresh)": success.
      - "Code Security Gates", step "All shell test suites", at head: 125 passed, 6 failed, 4 skipped. At develop's head (job 146581174164): 124 passed, 7 failed, 4 skipped. The head's 6 failures are a subset of develop's 7; develop also fails ks1560.
    - **The three red platform suites fail the same way at head and on develop's head** (logs read):
      - Playwright, at "Quality gate — static".
      - Akto: "scan failed (outcome=skipped)" at boot.
      - k6: HTTP 401, accounts not seeded.
    - **Schemathesis is a success** at head and on develop.
    - **The hook (builder's run):** 13 of 16 legs ran, which is not a pass. The three skipped legs each need the stack on :6882:
      - Leg 3: spec-auth conformance (KS-375).
      - Leg 4: path resolvability through the gateway (KS-473).
      - Leg 8: the served spec agrees with the host spec (KS-656).
      The PR changes no route or spec, so these legs bear little on it, but they are NOT TESTED.
11. **The fragments and the body: true, apart from G441-2311-2.**
    - `docs-fragments.mjs check --root <head>`: rc 0, "OK". The two ADVISORY lines also appear at base (2 and 2).
    - Every figure was checked against my runs: 253 suites, 3898 and 3907 tests, 0 failed; 4 cells to 13; R3–R7 red at base and C3–C6 green at both; 0 errors and 29 warnings; tsc 0; and "unchanged status codes and bodies".
    - The Node 24 figures are READ ONLY, and the times (21.2 s and 24.3 s) were not reproduced; my run took 11.1 s.
    - Not reproduced by me: the logger throws for an object with an *enumerable* throwing getter (my H05 used a non-enumerable getter, and the logger did not throw).
12. **Facts for Wednesday.**
    - (a) I cannot read or change KS-2017's state on the board.
    - (b) Comment draft (1042 bytes, sha256 85570ed6…, matches). After a merge:
      - **Line 1 would be wrong:** "open and waiting for its QA gate: nothing is merged".
      - **Line 7 is already out of date:** CI ran the four platform suites (G441-2311-2).
      - **True, and they stay true:** line 3 (head and base), line 4 (my run covered the figures for Node 26 only), and lines 5, 6 and 8.
      - **Not checked by me:** "the two values QA gate 303 saw" in line 1 (I did not read gate 303).

## NOT TESTED
- Node 24 for anything (no Node 24 on the host, and no container allowed).
- A live stack.
- Hook legs 3, 4 and 8.
- Schemathesis, Akto, Playwright and k6 on my side; CI's runs are reported above.
- Kintsugi and demo.
- A getter that never returns.
- An enumerable throwing getter through the base logger.

## WHAT A DOCKER DAEMON WOULD HAVE ADDED
- A Node 24 run (`node:24-alpine`) of the 13 cells, my 62 cells and the whole suite.
- A built originate image with the handler serving real HTTP.
- A real Postgres, so that real pg and Prisma errors (FK, 22P02, pool exhaustion) are thrown into this catch instead of the stand-ins.
- The stack the hook's legs 3, 4 and 8 need.
All of these stay NOT TESTED.

## HARNESS FAULTS (first attempts)
1. **My first single-file run ran the whole suite, at base and then at head, one after the other.** The pattern `ks2017-issue-outer-catch` also matches the path of my lane. No `uptime` was printed immediately before; the last one was at 12:25. I kept the results as a side reading and used `--runTestsByPath` from then on.
2. **My cell file first failed to compile:** TS6133, an unused `UNREADABLE`. Fixed, then re-run.
3. **`gh api …/logs` refused to write output** because the logs hold escape sequences. Re-run with `--allow-escape-sequences`.
4. **A hook refused `git -C $R fetch`** with a variable path. Re-run with the literal path inside the lane.

## WRITES OUTSIDE THE LANE
None intended. These are possible side effects, and I did not verify them:
- npm logs under `~/.npm/_logs`, and the cache, which was read offline.
- The jest and ts-jest cache in the system temp directory.
- Prisma's engine cache under `~/.cache`.
- gh state under the named `GH_CONFIG_DIR` (I opened no file there).

My own writes stayed in the lane:
- The base worktree's KS-2017 test file was replaced with the head's version, on purpose.
- Mutants were made in `g441-mut`, and its cell file is untracked.
- The production-format logger created git-ignored `logs/` folders under originate in my worktrees.

## PROVENANCE
- Pins, body, files, check runs, job logs and rules | GitHub API as kksecura | read `Mon  7 Dec 2026 12:22:55 UTC` and `12:40:44 UTC`
- Dependency Audit, sibling PR 2312, job 146630001343 | GitHub API | read between `Mon  7 Dec 2026 12:36:46 UTC` and `12:40:44 UTC` (no own stamp)
- Census, mutants, cells, suite, lint, tsc and docs check | my clone `_work/g441-{base,head,mut}` | measured 12:26 to 12:40 UTC (`date -u` lines above)
- Builder's figures (Node 24, hook `push2.out`, census, comment draft) | `…/5_Project_History/2026-12-07_seatU-35th/`, read with cat, sed and grep only | read 2026-12-07

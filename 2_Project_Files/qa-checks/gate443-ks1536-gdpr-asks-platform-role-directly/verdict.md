PR 2313: GO WITH NOTES (at head 70a04d0ed6842d8357767aec82991f9d81b71fbe; tier 1)

Gate 443 (tier 1, claude-opus-5-5), findings only: nothing fixed, pushed, posted, commented, mailed, merged, deployed, or written to Linear or GitHub. GitHub by GET only, plus a full clone into this lane. Head and develop did NOT move between my two reads, so no STOP.

Host: macOS 27.2.1 (26B131), zsh. Node v26.8.1 and npm 11.19.0 at /opt/homebrew/bin/node. **No Node 24 on the host** (`/opt/homebrew/opt` has node, node@26, nodejs; no node@24; no ~/.nvm), so Node 24 is NOT TESTED. System `/usr/bin/grep` and `find`. Docker: `docker info` rc 0 at start and again before the verdict. First line `Client:`, server 29.7.2. The daemon was already running. I ran no container.

**Pins** (gh as `kksecura`): `Mon  7 Dec 2026 14:08:52 UTC` (first read) and `Mon  7 Dec 2026 14:26:59 UTC` (before the verdict).
- Both reads: PR 2313 open, not merged, not draft, mergeable true (state unstable). Head 70a04d0e…, base and `commits/develop` 9e21b3b3c20d…. 1 commit, 11 files, +126 -13, updated 2026-12-07T14:02:07Z.
- Body: raw `body` read twice, `cmp` rc 0. 7475 bytes, 7439 characters, sha256 418181255d954042…. **The 7439 versus 7475 gap is bytes against characters, not an edit.** The body is byte-identical to the builder's `pr_body.md` (`cmp` rc 0). It holds 7 non-ASCII characters, including the emoji, ı, ſ and the em dash.
- Clone: full. `--is-shallow-repository` prints false. `remote.origin.promisor` is unset (rc 1; I printed the key list and it has no promisor key). The fetched refs equal the pins. The head's only parent is 9e21b3b3, which is also the merge-base.

**BLUF.**
- **Nobody's access changes, by my own measurement.** My harness made 11,475 router observations at base and at head: 66 caller shapes × 2 kinds of caller × 5 subjects × 17 routes (one caller shape, "no caller", is sent once per subject and route). Base and head differ on 0 of them. My broken-pass control differs on 816, so the harness can see a change.
- Every figure the builder gave that I re-ran reproduces: 3907 of 3907, 3917 of 3917, the 5 red at base plus the tests, 103 of 103, and 1746 of 1747 at BOTH base and head. eslint and both tsc runs are clean. All 6 mutants are caught by the suite, and the harness sees the 5 that change behaviour.
- Five CI rows are red. Each fails with the same logged cause on develop's head 9e21b3b3c20d, and nothing in this PR reaches them. There is no Major and no Medium; the findings are 1 Low and Notes.

## ANY ACCESS DIFFERENCE AT ALL
**None found.** `g443-harness.test.ts` is my own file; I read the builder's probe and did not run it. It loads the real `routes/gdpr.ts`, the real `middleware/auth.ts` (`requireRole`, `hasAnyRole`, `requireSelfOrRole`) and the real `isPlatformRole`. It mocks only the token check, the GDPR service (each call recorded with its arguments), the users lookup and the logger.
- **Routes:** all 17, taken from source (`gdprRouter.<verb>(` at lines 286 to 725, one router).
- **Role claims, 66 in all:** the builder's 29, plus 37 of mine:
  - spaces: leading, trailing, tab and newline;
  - look-alikes: NUL, zero-width space, fullwidth, dotted İ, dotless ı, long ſ, Kelvin sign, Cyrillic А;
  - case mixes of SYSTEM_ADMIN and SUPER_ADMIN;
  - ORG_ADMIN variants;
  - wrong types: array, empty array, object, an object with a `toString` key, true, false, 0, -1, 1.5;
  - absent: the role key missing, `roles:['SYSTEM_ADMIN']` beside role USER, and no caller.
- **Callers:** one in an organisation and one with no users row.
- **Subjects:** self, same organisation, other organisation, a UUID with no users row, and a malformed id.

`rc 0` at both base and head. `g443-compare.py`: same key set, **0 of 11,475 differ**, comparing status, the service calls with their arguments, and the body. Routes answered 2xx, per subject (caller in an organisation; base equals head):

| Role claim | self | same org | other org | no user row | malformed |
|---|---|---|---|---|---|
| SYSTEM/SUPER_ADMIN, any ASCII case (12 spellings) | 15 | 15 | 15 | 15 | 11 |
| ORG_ADMIN | 13 | 13 | 3 | 3 | 3 |
| connector | 12 | 3 | 3 | 3 | 3 |
| every other claim, including all look-alikes and non-strings | 10 | 1 | 1 | 1 | 1 |

On the other-organisation subject, ORG_ADMIN's 3 are the routes with no subject: dsr/pending, deletion-log and PATCH dsr. The 1 for everyone else is GET /retention, which has no role gate. Status mix: 201 ×414, 200 ×2887, 403 ×7803, 404 ×316, 401 ×55.

**Control:** with line 201 broken, 816 observations differ, on exactly the 9 subject-bound routes and the 12 platform spellings. The builder's saved files agree with the builder: 1479 entries, 0 differing between base and head, 162 differing in its control. I read those files and did not re-run the probe.

**By source**, the old and new forms give the same answer. Old: `hasAnyRole(caller, GDPR_ADMIN_ROLES.filter(isPlatformRole))`, that is `['SYSTEM_ADMIN']` through `roleIsAllowed`. New: `isPlatformRole(caller?.role)`. Both are false for no caller and for a role that is not a string, and both fold ASCII only. Both files import the one `isPlatformRole` from `@secuura/shared` (gdpr.ts:24, auth.ts:11).

## NOT RUN BY THE BUILDER
Every item below is also **NOT TESTED** by me: a stack, container or live box; Schemathesis, Akto, Playwright and k6 run locally; Node 24 (not on the host). CI did run all four suites on this head (see ANY RED CHECK). I did not judge what CI's Schemathesis covered.

## THE HOOK
"13/16 legs ran, 3 SKIPPED" is **not a pass**, and the body does not call it one: it quotes "This is NOT a pass". From `.githooks/pre-push` and `scripts/preflight/preflight.sh`, the skipped legs are:
- **3 (line 347):** spec-auth conformance. Unauthenticated requests to bearer-authed operations must answer 401 or 403.
- **4 (line 369):** every path in the spec must route.
- **8 (line 553):** the served `/api/docs/openapi.json` must match the yaml.

All three need a stack, and none of them was run by anyone. The PR does not touch `authenticate` or any spec. Not run is not run: NOT TESTED.

## ANY RED CHECK
At my first read 19 rows; 4 suites were in progress. At my second read all were complete. Each red has its logged cause, compared with develop's head 9e21b3b3 (job logs by GET, `--allow-escape-sequences`, ANSI stripped).

| Check | Logged cause on 2313 | develop's head |
|---|---|---|
| **Dependency Audit** | The SCA gate itself says "OK — no advisories outside the triaged baseline". The red is the audit-contract step: `Cannot find package 'semver' imported from scripts/audit/audit-locks.mjs`. The job installs no dependencies (security-scan.yml, KS-230 comment). | The workflow runs only on pull_request, so develop's commit has no row. **Reproduced locally** in fresh base and head checkouts with no node_modules: `node scripts/audit/audit-locks.mjs` gives rc 1 with the same ERR_MODULE_NOT_FOUND 'semver' at both. It fails at link time, before any code or network. The PR changes nothing under .github, scripts or package files (`diff --stat` is empty). |
| Code Security Gates | 7 shell suites FAILED | The same 7, `diff` rc 0 (job 146649973501) |
| Akto suite (PR) | REFUSED: `aktoImageVersion 2.46.5 is behind … 2.50.8` | same line (1 hit each) |
| k6 smoke | KS-955 precondition: 2 run accounts get 401, so k6 was not started | same line |
| Playwright | `systemTest/oxlint is not installed` | same line |

Schemathesis suite: success. Required checks: develop has no branch protection (404 "Branch not protected"). Its rules are deletion, non_fast_forward and pull_request, with **no required status checks**.

**Pre-merge acknowledged (Akto, Schemathesis):** both boxes are **unticked**. The rows are green only because `ENFORCE_PREMERGE_ACK` is not true: each job log carries the `##[warning]` "not enforced yet" line (pr-premerge-ack.yml). They prove nothing about either suite.

## FOUND
- **G443-2313-1 (Low, PR body; READ ONLY plus CI GETs).**
  - **The claim:** "Platform suites — final check" says Schemathesis, Akto, Playwright and k6 were "not run".
  - **What CI shows:** all four have since run on this head. Schemathesis passed; Akto, k6 and Playwright are red for the infrastructure causes above, the same as on develop. "Test plan" holds an empty `- [ ]`.
  - **Smallest change:** add one line saying CI ran them, with those outcomes and causes, and delete the empty bullet.
  - **Why it does not block:** the line was true when written, and it does not affect access.
- **G443-2313-2 (Note, the six suites; MEASURED).**
  - All six stub `hasAnyRole: () => true`. At base they set no caller. **They pin NO admission.** Mutant (d) turned only their consent/check 500 cells red, not any admission cell.
  - The edit adds one line in each (comment plus stand-in). The `expect` lines are identical by program. Jest lists the same 71 cell names in base and head.
  - **Admission is pinned by** `ks1536-gdpr-platform-decision…` (34 cells), `ks2309-…`, `ks2310-ks2311-…` and `ks1536b`, as the mutants below show.
  - The +3 in ks1536 is a header comment ("NOW (KS-1536): …"), as the plan said.
- **G443-2313-3 (Note, mutants; MEASURED).**
  - Method: one mutant per copy, `g443-mutants.py`, with sha256 restored every time. Whole-suite red counts per mutant:
    - (a) the old derived form at 201: 5, all ks1536b. The harness sees 0 because the mutant is production-equivalent. Only ks1536b's mocked predicate can tell the two forms apart, which is what that file is for.
    - (a2) the platform list derived from a list without SYSTEM_ADMIN: 54. The harness sees 816.
    - (b) exact case: 33. The harness sees 680, on exactly 10 non-canonical spellings.
    - (c) ORG_ADMIN across organisations on POST /dsr: 13. The harness sees 6.
    - (d) platform dropped on GET /consent/check: 17. The harness sees 96.
  - **No mutant survives.**
- **G443-2313-4 (Note, KS-1701 wording; READ ONLY).**
  - **The body** says "the coordinator's reading is that it covers gdpr.ts". That presents it as Wednesday's reading, **not** the owner's ruling. It also says the card's own text names documents and certifications. I could not read the card: NOT TESTED.
  - **The code** at gdpr.ts:189 to 190 still cites the KS-1701 card for the fold "here". That claim was already at base (old lines 187 to 189).
  - **History:** base `roleIsAllowed` (auth.ts:145 to 149) folds any ASCII case. `7af256b71` (2026-11-24, KS-1701) is an ancestor of develop. Its parent `8c2c24d37074` mapped only `super_admin` and `SUPER_ADMIN` to SYSTEM_ADMIN. At base my harness admits all 12 case spellings (table above).
- **G443-2313-5 (Note, smoke-test; READ ONLY).**
  - `scripts/smoke-test.sh` lines 274 to 275 expect 200 from `dsr/pending` with the demo login.
  - The demo login is seeded as `ISSUER_ADMIN` (auth `userRepo.ts:1437`).
  - The route is `requireRole('SYSTEM_ADMIN','ORG_ADMIN')`, the same line 425 at base and head.
  - So the mismatch is pre-existing, and this PR does not change it.
- **G443-2313-6 (Note, packages/shared; MEASURED).**
  - Whole package, run with `npm --prefix … test`: base 1746 of 1747 and head 1746 of 1747. The one red is `wallet-signature.test.ts` "accepts a valid wallet signature over the message" on both. The PR touches no file in packages/shared.
- **G443-2313-7 (Note, HANDOVER.md; READ ONLY).** Line 6 ("NOTHING committed or pushed") is stale. Lines 33 to 47 supersede it, and line 44 says "Read this section first". Smallest change: put the WRAP section at the top.

## TESTED / HOW (instrument and rc)
- **Q1 diff shape:** the `--name-only` lists from git and from the API match (`diff` rc 0). numstat matches too (rc 0), and a perturbed copy differs (rc 1). `--stat` gives 11 files, +126 -13. The only product hunk is in gdpr.ts (shown below). The lock blob ec85eca3 and the lock sha256 122ed3d4… are the same at base and head. No package, lock, migration, workflow, compose or packages/shared path is touched (0 by an anchored grep; control 11).
- **Q4 removed line and call sites:**
  - Old line 191, `const GDPR_PLATFORM_ROLES = GDPR_ADMIN_ROLES.filter(isPlatformRole)`, became a comment.
  - At 196 and 201, `hasAnyRole(caller, GDPR_PLATFORM_ROLES)` became `isPlatformRole(caller?.role)`.
  - At head, `GDPR_PLATFORM_ROLES` occurs 0 times in originate/src. The positive control, base gdpr.ts, has 3. `GDPR_ADMIN_ROLES` is still used at 173, 365, 460, 511 and 522.
  - `GDPR_ADMIN_ROLES` is unchanged (`['SYSTEM_ADMIN','ORG_ADMIN']`), and so are its four `requireSelfOrRole` uses.
  - No role was reachable only through the derived list (proof by source in the access section).
- **Q5 order and refusals:** the hunk is only lines 178 to 204, so no handler moved. The harness compares status, every service and lookup call with its arguments in order, and the body (up to 400 characters, timestamps stripped). All are identical, so no refusal changed and nothing new leaks.
- **Q7:** base product with the head tests gives 3917, of which exactly 5 are red: the ks1536b S cells. Head: 10 of 10. Mutants are in G443-2313-3.
- **Q8 suites (uptime pasted before each; load 2.5 to 13; jest default workers, no starvation):**
  - originate whole suite: base 253 suites, 3907 of 3907; head 254 suites, 3917 of 3917 (rc 0 both).
  - Shared guards: 103 of 103 at both.
  - `tsc --noEmit` for tsconfig and tsconfig.test: rc 0 at both. A planted type error gives rc 2 for each config.
  - eslint on the touched .ts files: rc 0 at both. A planted `var`/`debugger` gives rc 1.
- **Q9 callers:** `git grep -i 'api/gdpr|/gdpr/'` at head over 6352 tracked files, excluding tests and docs, found 198 lines. The callers are:
  - `SystemHealth.tsx` lines 98, 99 and 128;
  - smoke-test.sh lines 272 and 274;
  - the gateway `proxy.ts` mount (`/api/gdpr` → originate, with `authenticateToken`);
  - comments in the gateway and shared code; e2e, e2e-v2, Schemathesis and Playwright tests.

  The connector routes (`/erasures`) are unchanged: connector gets 12, 3, 3, 3, 3 at both. A git grep over mobile, sdk and connectors returns rc 1 (zero hits); the same search does find the admin page. Every route's answer is identical, so no caller's answer differs. Blind spot: a path built from parts.
- **Q11 words:** the body and both fragments match what I measured, apart from G443-2313-1. The body does not claim the hook passed, and it names what was not run.

## NOT TESTED
- Node 24, a real Postgres, the real `authenticate` with a real token, a live stack, and Schemathesis, Akto, Playwright or k6 run locally.
- The KS-1701 card text and Linear: **I have no Linear access.**
- A caller path built from parts.
- The full `audit:contract` suite. I did not run it because its gate test runs `npm audit` against the registry; I ran only the link-time import.

## WHAT A DOCKER DAEMON WOULD HAVE ADDED
A daemon was up, but I ran no container, as the commission requires. Containers would have added:
- a real Postgres for the KS-2309 organisation lookup, in place of the mocked `$queryRaw`;
- a built originate image on Node 24;
- the real stack, so hook legs 3, 4 and 8 and a GDPR route exercise with real RS256 tokens through the gateway.

All of these stay NOT TESTED.

## HARNESS FAULTS AND WRITES OUTSIDE THE LANE
- **First-attempt faults:**
  - eslint with `-c` from a foreign cwd matched no config. I re-ran it without `-c`, with the control.
  - vitest with `--root` left 9 repo-walking guards unable to find the Dev root (1024 tests). I re-ran through `npm --prefix`, giving 1747.
  - A `'ks1536' in path` filter matched my own lane path. Re-run on basenames.
  - A grep that matched "Blockchain" as "lock". Re-run anchored.
- **Rule slips:** two commands discarded stderr (an `ls -d` ancestor check and a stray `node …package.json`). Neither carried any finding.
- **Writes outside the lane:**
  - `npm ci --offline` read and logged to ~/.npm;
  - jest and ts-jest cache under the system temporary folder;
  - the gh clone and fetch used gh's credential helper.
  - Nothing under !CODING; the builder's clone and record were read only.

## PROVENANCE
- PR, files, checks, develop, rules, job logs | api.github.com GET as kksecura | read Mon  7 Dec 2026 14:08:52 UTC and 14:26:59 UTC
- Builder's mails, HANDOVER, pr_body, probe JSON, gates.py, logs | /private/tmp/wed_newmail/, the record folder | read Mon  7 Dec 2026 14:09 UTC
- Every runtime figure | my lane `_work/g443-*` logs, JSON and scripts | made 14:11 to 14:27 UTC

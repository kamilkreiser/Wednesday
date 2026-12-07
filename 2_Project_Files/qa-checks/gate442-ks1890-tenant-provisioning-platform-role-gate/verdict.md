PR 2312: GO WITH NOTES (at head b710068941daaaa32804e548ec27337f3e62e4d2; tier 1)

Gate 442 (tier 1, claude-opus-5-5), 2026-12-07. Findings only. Nothing was fixed, pushed, posted, commented, mailed, merged, deployed, or written to Linear or GitHub. GitHub was read by GET as `kksecura` (`gh api user` printed `kksecura`), plus one full clone into this lane. The head and develop did not move.

Host: Darwin 27.2.0 arm64, zsh. Node v26.8.1 and npm 11.19.0 (Homebrew). There is no Node 24 on the host, so **Node 24 is NOT TESTED**. `type -a find` and `type -a grep` each show a shell function first, then `/usr/bin/find` and `/usr/bin/grep`. Docker: `docker info` gave rc 0 at the start and rc 0 before this verdict. Both times the first line was `Client:` and the server was 29.7.2. I ran no container.

**Pins.** Read twice:
- `Mon  7 Dec 2026 12:27:31 UTC`: PR open, not merged, not draft, mergeable true. Head b710068941da…, base and `commits/develop` both a884cf7f3765…. 1 commit, 12 files, +218 -8.
- `Mon  7 Dec 2026 12:38:26 UTC`: the same values.
- The body was read raw at both times and `cmp` gave rc 0. It is byte-equal to the builder's `pr_body_sent.md` (cmp 0).
- Clone: `--is-shallow-repository` printed false. `remote.origin.promisor` is unset (rc 1; the local key list was printed). Fetched `refs/pull/2312/head` = b7100689 and `develop` = a884cf7f. The merge-base is a884cf7f, with 1 commit between.

**BLUF.**
- The code does shape B and nothing wider. I built the table from source: 8 paths (7 routes plus an unrouted `/api` path) by 18 callers. 34 bypass shapes were refused. A provisioning connector gets `id` and `slug` only. Each check runs before any database statement.
- Every builder figure reproduces on my own clone: red 50/36, then 86/86; suite 117/117 then 203/203; tsc, eslint and the two TS2835 errors. The gateway proof's output is byte-identical (cmp 0), and its 502 control discriminates (at base it gives 201).
- **Findings: 0 Major, 2 Medium, 2 Low, Notes.** One mutant survives (G442-2312-1). One body claim is stronger than its evidence (G442-2312-2). The red Dependency Audit is explained: PR 2311 has the same base and shows the identical failure.

## FOUND

**G442-2312-1 (Medium; a surviving mutant).**
- **Mutant M7.** `user?.role === 'connector'` became `String(user?.role).toLowerCase() === 'connector'` (index.ts line 203, the gate). The PR's 86 cells still pass 86/86.
- **What is unguarded.** No cell pins the exact-case connector role, so a `Connector` or `CONNECTOR` token holding the scope could reach the list.
- **Today the code is narrower.** My probe shows `Connector`, `"connector "` and `["connector"]` are each refused with 403.
- Evidence: MEASURED AT RUNTIME (`_work/g442-mutants.out`).
- **Smallest change:** add one cell, "role `Connector` with `organizations:register` gets 403 on GET /api/tenants".
- **Does not block:** today's behaviour is correct, and only a future edit could open it.

**G442-2312-2 (Medium; a claim stronger than its evidence).**
- **The claim.** The PR body says: "Refusal shape: 403, `success: false`, `error.code: FORBIDDEN`".
- **What I measured.** A validly signed token whose `role` is an object with a `toString` key (`{toString:"SUPER_ADMIN"}` or `{toString:null}`) gets **500 INTERNAL_ERROR**, not 403. No statement ran, and the body is generic.
- **Where it comes from.** It is shared `requirePlatformRole`'s message template (`Role ${req.user.role}`, middleware/index.ts line 169), which throws. That code is unchanged by this PR; this route now reaches it.
- Evidence: MEASURED AT RUNTIME (`_work/g442-probe2-head.json`).
- **Why not Major:** the caller is still refused, and only a holder of the RS256 signing key can mint that token.
- **Smallest change:** qualify the body sentence ("…for every role the auth service issues"), and ticket the shared template separately (use `String(...)` guarded, or omit the role from the message).

**G442-2312-3 (Low; the words are narrower than the code).**
- The PR body and the flow fragment say the exception is a connector "holding `organizations:register`".
- `isProvisioningCapable` (shared scopes.ts line 210) also admits `*` and `organizations:*`. I measured both as 200, with id and slug only.
- This is the same set the gateway's `requireOrgProvisioner` admits (platform.ts lines 93 to 120), so it is not wider than shape B's "the principal Platform S uses to register organisations". A shape-B reader would still be surprised.
- Evidence: MEASURED AT RUNTIME.
- **Smallest change:** add "(wildcards `*` and `organizations:*` included, as at the gateway)" to the body and the fragment, plus a cell.

**G442-2312-4 (Low; pre-existing; the order of checks).**
- The JSON body is parsed before the token and before the role check: `boundedJson` is global, line 27.
- Malformed JSON gives 400 `Malformed request body` to an anonymous caller, an `ADMIN` and a connector alike. The result is identical at base.
- No database read and no zod or param parse happen before the check: every refusal I measured ran 0 statements, and `PATCH /api/tenants/not-a-uuid` gives 403 to a non-admin.
- This PR did not introduce it, and it reveals nothing about tenants.
- Evidence: MEASURED AT RUNTIME at both head and base.
- Smallest change: none in this PR. A board item could be filed if wanted.

**Notes (no weight):**
- **N1.** The connector's response is `{success, tenants:[{id,slug}], total}`. `total` is the row count. The connector sees every tenant whatever its status (archived included), with no status field. Base did the same with every column.
- **N2.** A refusal message echoes the caller's role claim (`Role <b>acme</b> is not authorized`, served as JSON). It names no tenant, count or field.
- **N3.** With duplicated `role` keys in a signed payload, the last one wins (JSON.parse): `ADMIN,SUPER_ADMIN` is admitted and `SUPER_ADMIN,ADMIN` is refused. Only the key holder can make such a token.
- **N4.** A connector's HEAD gets 403, which is narrower. `/API/tenants` gives 200, as Express's case-insensitive routing does.
- **N5.** The scopes `[null, "organizations:register"]` are admitted, because non-strings are filtered and the literal scope is present.

## TESTED (per question; instrument, rc)

1. **Diff shape: PASS.**
   - `git diff --name-only` equals `pulls/2312/files` (cmp 0), and numstat matches (cmp 0). Control: a perturbed copy differs (cmp 1).
   - `--stat`: "12 files changed, 218 insertions(+), 8 deletions(-)".
   - The only product hunks are in `index.ts`: the import, the gate at lines 192 to 206, and the list projection at lines 401 to 414.
   - No package, lock, migration, workflow, compose, gateway or `packages/shared` change. The three lock sha256 values are equal at base and head.
2. **Admission table at head: PASS** (rc 0, `_work/g442-probe-head.json`).
   - Routes from source: POST, GET /api/tenants; GET, PATCH and DELETE /api/tenants/:id; PATCH /api/tenants/:id/status; GET /api/audit-log; plus `/health`. That is 7 /api routes, and the gate covers every one (it is mounted on `/api`).
   - Roles OWNER, ISSUER_ADMIN, ISSUER_APPROVER, VERIFIER, ORG_ADMIN, ADMIN, ISSUER, platform_admin, PLATFORM_ADMIN and USER: 403 on all 8 paths. Connectors with no scope or empty scopes: 403. No credentials: 401.
   - SYSTEM_ADMIN and SUPER_ADMIN pass on all of them; the 400/404 results come from validation and the fake database.
   - A provisioning connector gets 200 on GET /api/tenants only and 403 on the other seven.
   - At base, the same probe admits every signed-in role on every route.
3. **Bypass shapes: PASS** (34 shapes).
   - Mixed case is admitted (designed: an ASCII fold).
   - Refused: leading or trailing space, U+0130, U+017F, NUL, ZWSP, array, object, number, boolean, null, a missing role, a `roles` claim, `x-user-role`/`x-role` headers (on an ADMIN token: 403; with no token: 401), `alg:none` (401), and scope substrings (`organizations:registered`, `xorganizations:register`, `…:x`, a leading space, upper case, a string instead of an array, and a `scope` singular claim).
4. **Connector exception: PASS.**
   - Fields for the connector: tenant `id,slug`; top level `success,tenants,total`.
   - Fields for an admin: `id,slug,name,status,db_name,db_host,db_port,secret_ish` (`secret_ish` was my extra column, and it did not leak).
   - The connector is refused on the other 6 routes and on the unrouted path. A connector without the scope is refused everywhere.
5. **Order of checks:** see G442-2312-4. Refusal bodies: `{"success":false,"error":{"code":"FORBIDDEN","message":"Role X is not authorized for this action"}}` for 403, and `UNAUTHORIZED "No token provided"` for 401. Neither names a tenant.
6. **Callers (READ ONLY):**
   - The only product caller is api-gateway `routes/platform.ts`. Its 7 proxies use `requireSuperAdmin` (= `isPlatformRole`) and forward the caller's bearer, so they admit the same set.
   - `register-connector`'s lookup (line 722) uses `requireOrgProvisioner` (`isPlatformRole`, or `connector` + `isProvisioningCapable`), which is exactly the exception.
   - `clone-to-tenant` (line 1101) sends no header, so the service answers 401 at both base and head (`jwtAuthenticate` is at line 190 on both), and the route says 404. `tenantId` comes from the body unencoded. The builder's note is true by source, and this PR does not change that outcome.
   - The compose healthcheck uses `/health`, which stays open. The other hits are gateway tests with stubs, and deploy and start scripts.
   - No real caller is newly refused.
7. **Gateway proof: REPRODUCED** (rc 0; output cmp 0 with the builder's `gateway_proof.txt`).
   - Real: the gateway's `authenticateToken`, `createPlatformRoutes`, the service, the shared auth, and RS256.
   - Faked: pg on both sides, and one HTTP stand-in for security (key validate, key mint) and auth (connector token).
   - The 502 is the gateway's fixed mapping of any non-OK upstream on the slug lookup (line 723). It proves the service refused a forwarded connector token that lacks the scope (0 statements). At base the same cell gives 201 (rc 1, "expected 201 to be 502"), so it discriminates.
   - Limit: it cannot tell an upstream 403 from a 401 or a 500.
8. **Eight edited tests: PASS.** 23 changed lines in total:
   - five `authenticate` stubs now set `req.user = {role:'SYSTEM_ADMIN'}`;
   - three `requirePlatformRole: () => () => undefined` mock lines;
   - comments.
   No `expect`, status or body line changed (my grep's only 2 hits were file-name headers).
9. **Red first and mutants.**
   - The new file against base product code: 50 failed, 36 passed (rc 1). At head: 86/86 (rc 0).
   - Mutants (scratch copy; sha256 restored after each, all True):
     - M1, DELETE skips the gate: 7 red.
     - M2, the exception widened to GET :id: 1 red.
     - M3, the full row to the connector: 1 red.
     - M4a, no case fold (shared): 14 red.
     - M4b, no string test (shared): 7 red.
     - M5, the scope check dropped: 1 red.
     - M6, the method check dropped: 1 red.
     - M8, the regex without `$`: 1 red.
     - **M7 survives** (G442-2312-1).
10. **Suites (one at a time, `uptime` pasted before each).**
    - Head: 14 files, 203/203, rc 0 (`23:30 … load averages: 6.85 6.39 5.29`).
    - Base: 13 files, 117/117, rc 0 (`23:31 … 6.34 6.29 5.27`).
    - tsc on src: 0 errors at both.
    - tsc with tests: 2 TS2835 at both (ks1544 at line 49 at base and line 51 at head, shifted by the two stub lines; ks497 at line 13). 13 and 14 test files in the program.
    - eslint: rc 0, 0 errors and 2 warnings (index.ts line 11 `createHash`, `randomBytes`) at both.
11. **Checks and hook.** Final state of the 19 rows at head, read at 12:38:26Z:
    - **Dependency Audit, red.** The gate itself printed "OK — no advisories outside the triaged baseline". The job failed on 7 self-tests: `Cannot find package 'semver'` imported from `scripts/audit/audit-locks.mjs`.
      - Same base: PR 2311 (base a884cf7f, run 47818001295) shows the identical signature (semver ×2, "fail 7", OK ×3), and so does PR run 47795695475.
      - The workflow triggers on `pull_request` only, so develop's head has no run of it.
      - Explained and not caused by this PR.
    - **Code Security Gates, red at head and at develop's head.** The same 7 shell suites failed at both: "124 passed, 7 failed, 4 skipped (of 135)".
    - **Playwright, red at both.** It stops at the lint step ("systemTest/oxlint is not installed") before any browser test, so it is NOT TESTED in substance.
    - **Akto, red at both** ("scan failed (outcome=skipped)").
    - **k6 smoke, red at both** (same annotation; I did not read the deeper cause).
    - **Schemathesis suite:** in progress at my start, success at the end (it also succeeded on develop).
    - **"Pre-merge acknowledged" ×2: green, but each carries the warning "pre-merge not acknowledged (not enforced yet)".** `ENFORCE_PREMERGE_ACK` is unset and the body has no boxes, so they prove nothing.
    - **Required checks:** none. Branch protection is 404 ("Branch not protected"). The develop ruleset holds only deletion, non_fast_forward, and pull_request with 0 approvals.
    - **Hook:** `push2.log` says "shell suites: 135 passed, 0 failed, 0 skipped" and "PREFLIGHT INCOMPLETE — 13/16 legs ran, 3 SKIPPED … This is NOT a pass." The three skipped legs would have covered:
      - leg 3, spec-auth conformance: unauthenticated requests to bearer ops must get 401/403 on the live stack;
      - leg 4, path resolvability: every spec'd path routes;
      - leg 8, served-spec consistency (`/api/docs` json against yaml).
      All three need a stack.
12. **Words.**
    - The body says the exception is "the coordinator's decision, told to Kam", not the owner's ruling.
    - Its figures all reproduce. "403 not 404" on an unrouted `/api` path is measured.
    - The fragments match the code, except for G442-2312-3. The flow fragment's "All seven routes now ask the shared platform check" is true.
    - The service OpenAPI (`tenant-provisioning.openapi.ts`) describes the gateway paths, which are unchanged and already list 403 with bearerAuth. It needs no change.

## NOT TESTED
- Any stack, container or live box. Schemathesis, Akto, Playwright and performance runs by me. The CI rows are reported above as read, and the builder ran none of them.
- Node 24 (not on the host).
- Real Postgres. The hook legs 3, 4 and 8.
- Whether Platform S sends `tenantSlug`: NOT MEASURED by anyone.
- The cause of k6's red in depth.
- A Dependency Audit run on develop's own head: it does not exist (pull_request trigger only).

## WHAT A DOCKER DAEMON WOULD HAVE ADDED
The daemon was up (29.7.2), but the commission allowed no container. A container would have added:
- a real Postgres behind the service (the real list query, archived rows, `total`);
- the built tenant-provisioning image run on Node 24;
- the real stack behind the gateway, which would allow the hook's legs 3, 4 and 8 and the four platform suites locally;
- the real auth service minting a connector token, and so whether a real provisioning key's JWT carries `scopes`.
All of these stay NOT TESTED.

## FACTS FOR WEDNESDAY (no verdict weight)
- (a) I have no Linear access.
- (b) Whether Platform S sends tenantSlug: NOT MEASURED, and it stays so.
- (c) Corrections for `HANDOVER.md`:
  - Its running-note line numbers ("gate after line 189; list projection at line 392") are pre-change. At head the gate is at lines 192 to 206 and the projection at lines 409 to 414.
  - It does not say that GitHub Actions runs do execute on this PR, and that Playwright, Akto, k6 and Code Security Gates are red on develop too.
  - A successor should know the gateway-proof harness writes to an absolute path in the record folder.

## HARNESS FAULTS (first attempt) AND WRITES
- My first eslint run used the wrong working folder (the flat config with `-c` resolves its patterns from the cwd). It gave 12 and 13 parse errors at base and head. I renamed those logs `*-WRONGCWD.log` and re-ran with cwd = `Blockchain/Dev` through python: rc 0 and 2 warnings, matching the builder.
- Writes outside this lane: none. Every clone, worktree, `node_modules`, `packages/shared/dist`, probe file and log is under `_work/`. Nothing was written under `!CODING`, and no script in the builder's folder was run (I read `gates.py` and the harness and ran my own copy).

## PROVENANCE
- PR 2312 pins, body, files and check runs | `gh api` as kksecura | read `Mon  7 Dec 2026 12:27:31 UTC` and `Mon  7 Dec 2026 12:38:26 UTC`
- Check runs, job logs and annotations at head, at develop a884cf7 and for PR 2311 | `gh api` | read `Mon  7 Dec 2026 12:36:08 UTC`
- Suites, red/green, probes, mutants, gateway proof, tsc, eslint | my clone `_work/g442-*` | read 12:30:51 to 12:35:07 UTC (`date -u` lines in the logs)
- Builder's claims (`gates.py`, harness, `push2.log`, `HANDOVER.md`, `pr_body*.md`, `gateway_proof.txt`) | `…/2026-12-07_seatC-63rd/` (cat only) | read `Mon  7 Dec 2026 12:27:31 UTC` onward

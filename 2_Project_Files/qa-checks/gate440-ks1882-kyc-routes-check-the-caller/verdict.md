PR 2309: GO WITH NOTES (at head 227c01f6f1aa50753c58721da68d6201f4a2d903; tier 1)

Gate 440 (tier 1, Opus `claude-opus-5-5`), 2026-12-07. Findings only: nothing was fixed, pushed, posted, merged, mailed or written to Linear or GitHub. GitHub was read by GET only, as `kksecura`; the clone is my own, in this lane. The head did NOT move. **develop moved during the gate**, from `efe2a425` to `902005bf8` (PR 2310, KS-1691). That commit touches 15 `services/auth` files and 2 fragments of its own, none of this PR's 10 paths (API compare: 1 ahead, 17 files). The PR object still says base `efe2a425`.

Host: macOS 27.2.1, zsh, Node v26.8.1, npm 11.19.0; **no Node 24 on the host**. `type -a find grep` gives a shell function, then `/usr/bin/*`. `docker info`: rc 0 at the start and rc 0 before this verdict; line 1 is `Client:` both times, and both carry a `Server:` block. **I ran no container.**

**Pins** (`date -u`, pasted):
- Start: `Mon  7 Dec 2026 10:07:12 UTC`. PR read at `Mon  7 Dec 2026 10:07:20 UTC`.
- End: `Mon  7 Dec 2026 10:29:58 UTC`. Compare at `Mon  7 Dec 2026 10:30:10 UTC`.
- Both reads: open, not merged, not draft, `unstable`; head `227c01f6f1aa…`, base `efe2a42553e3…`; 10 files, 6 commits, +858 −35.
- Body: 11730 bytes. `cmp` of the start and end reads: rc 0. `cmp` with the builders' `pr_body_after.md`: rc 0.
- Clone: full. Not shallow (`false`). `remote.origin.promisor` is unset (rc 1; the key list holds none). The fetched refs equal the pins; the merge-base is efe2a425. Commits: d5d08ab43, 7c6f60955, 668336108, 032c45301, ef04ed25c, 227c01f6f.

## BLUF
- **The ten routes admit exactly whom the READY says and refuse everyone else.** Measured: 17 roles × 11 routes. Unauthenticated, through the REAL shared `authenticate`, every route answers 401. No body shape bypasses `/issue` (18 shapes tried).
- **The builders' final-head figures reproduce on my clone:** 24 files and 318/318; 23 red at develop; R1 to R4 red at `ef04ed25c`; check:openapi, docs-fragments and tsc are OK. Of 23 mutants of my own, **3 survive** (Medium 1).
- **No Major.** One Medium, three Low, Notes. All five red CI checks fail the same way on develop's code. Playwright, k6 and Akto never reached testing: **NOT TESTED**.

## FOUND
**G440-2309-1 (Medium; mutants the cells miss).** `index.ts` at head, the checks at 952 (document), 1081 (selfie) and 1154 (complete).
- The code and the body say each refusal sits BEFORE the status check, the image check and the level checks. For complete the comment adds "so a refused caller learns neither the level nor what is missing".
- Each mutant below moves one check later, still before every write, and passes the whole suite (323/323):
  - G20: document's check after the status check;
  - G22: complete's check after the level checks;
  - G23: selfie's check after the image check.
- Every refused-caller cell seeds a `pending` BASIC row and sends a valid PNG, so none reaches those branches.
- The code at head is correct: my probe gave a non-subject on an `approved` row 403 (the subject got 400).
- Smallest change: three refused-caller cells, each expecting 403:
  - `/document` on an approved row;
  - `/complete` on a HIGH row with no document;
  - `/selfie` with a non-image.
- MEASURED AT RUNTIME (`_work/g440-mutruns/G20*`, `G22*`, `G23*`).

**G440-2309-2 (Low; the letter-case residual also reaches `/start`).** See its section. MEASURED AT RUNTIME.

**G440-2309-3 (Low; N1).** `callerAccess.ts` 26 to 29 says `platformMayRead` serves "the two READ routes only".
- At head it is `true` on six reads and on one write, `/issue`. The behaviour is unaffected: the flag only admits `isPlatformRole`. The `/issue` comment (`microsoft-verification.ts` 173 to 179) says so.
- Smallest change: rename the parameter, or fix the comment. READ ONLY.

**G440-2309-4 (Low; the body's wording).** The body's table says the callback is "unchanged (Microsoft, by its header key)".
- Measured: with no bearer the real `authenticate` answers 401 before the key is read (no `publicOps` on `app.use('/api', jwtAuthenticate())`). So Microsoft cannot reach it (F1).
- Not Major: the operative claim "unchanged" holds (the diff does not touch the callback), and the body's own "Not changed here" lists the callback's auth as a gap.
- Smallest change: "needs a Secuura token AND the key; see F1". MEASURED (`_work/g440-realauth-head.json`).

**Notes**
- N5: An unknown id gets 404 before 403 (an existence oracle). The ids are UUID v4, and this matches the KS-2166 GET /:id.
- N6: `/user/connector:<id>/sessions` lets a connector see its own empty list (200), since nothing can be stored under a non-GUID.
- N7, the field effect (READ ONLY):
  - The SDK's `startVerification` and `requestIssuance` (`sdk/javascript/src/modules/kyc.ts` 66 and 102) are now refused for connectors and non-subjects. `requestIssuance` sends no `userId`, so a non-admin gets 403, where develop gave 400. This confirms the card.
  - The issuer `MicrosoftVerification.tsx` posts `/start` with a prop `userId`; nothing outside its own test renders it.
  - The e2e spec posts `/issue` as `'issuer'` (`kyc-verification.api.spec.ts` 163), which is refused at head.
- N8: ESLint is **NOT reproduced**: both my attempts faulted, because the flat config resolves from the cwd and `cd` is forbidden here. tsc over `services/kyc` gives rc 0 with 0 lines.

## TESTED / HOW
1. **Diff shape.**
   - `git diff --name-only` against `pulls/2309/files`: `diff` rc 0. Numstat against the API: rc 0 (the perturbed control: rc 1).
   - `--stat`: "10 files changed, 858 insertions(+), 35 deletions(-)".
   - The root lock `122ed3d4…`, the kyc lock `1dd08f08…` and the `package.json` blobs are equal at base, head and the builders' clone.
   - Nothing outside `services/kyc`, the yaml and the two fragments.
2. **The ten routes.** MEASURED (`g440-planted-head.json`, `Q2.roles`); line numbers at head. P = SYSTEM_ADMIN or SUPER_ADMIN, in any ASCII case.

   | Route (line) | Subject | Other | P | Tenant admin¹ | Connector | No token² |
   |---|---|---|---|---|---|---|
   | POST /:id/document (952) | ok | 403 | 403 | 403 | 403 | 401 |
   | POST /:id/selfie (1081) | ok | 403 | 403 | 403 | 403 | 401 |
   | POST /:id/complete (1154) | ok | 403 | 403 | 403 | 403 | 401 |
   | GET /:id/result (1304) | 200 | 403 | 200 | 403 | 403 | 401 |
   | POST ms/start (71) | 201 | 403 | 403 | 403 | 403 | 401 |
   | GET ms/session/:id (131) | 200 | 403 | 200 | 403 | 403 | 401 |
   | GET ms/user/:id/sessions (152) | 200 | 403 | 200 | 403 | 403 | 401 |
   | POST ms/issue (180) | 201 | 403 | 201 | 403 | 403; own id 400 | 401 |
   | POST ms/simulate/:id (311) | 200 | 403 | 403 | 403 | 403 | 401 |
   | GET ms/result/:id (339) | 200 | 403 | 200 | 403 | 403 | 401 |

   ¹ Measured with ORG_ADMIN, ISSUER_ADMIN, TENANT_ADMIN, ADMIN, admin, platform_admin, PLATFORM_ADMIN, OWNER, USER, `"SYSTEM_ADMIN "`, `ſUPER_ADMIN` and `["SYSTEM_ADMIN"]`: all refused everywhere.
   ² The real `authenticate` answers 401; under the stand-in the same call gets 403.

   - This equals the READY's FIELD EFFECT.
   - Every user-id route in `services/kyc` is covered: four by KS-2166, review by KS-1845, the remaining ten by this PR.
   - The callback is untouched by the diff and protected by the JWT (401, measured) plus `callbackKeyMatches`.
3. **`/issue`: order and bypass.**
   - The check is at line 180, before the parse at 184. The cost to the owner: a non-admin with a missing or malformed `userId` gets 403, not 400.
   - MEASURED (`Q3.*`): a non-subject gets 403 and nothing is issued for every one of these:
     - duplicate keys: the last wins, and the check and the parse read the same `req.body`;
     - `__proto__`, with and without an own `userId` (the own key decides);
     - `constructor.prototype`, an object `userId`, an array body;
     - text/plain, urlencoded, no content type, `vnd.api+json`: the body is unparsed (a platform role gets 400);
     - a leading space, a full-width digit, a braced GUID;
     - `?userId=` in the query.
   - `charset=utf-8` JSON issues normally.
   - The check reads `req.body?.userId`, and the parse passes the same string through unchanged.
4. **The letter case.** See its section.
5. **The connector.** READ ONLY:
   - `jwt.ts:281` signs `userId: 'connector:<id>'`, `role: 'connector'`.
   - The gateway (`services/api-gateway/src/middleware/auth.ts` 619 to 666) drops the caller's bearer and forwards that JWT.
   - The shared `authenticate` (`packages/shared/src/middleware/index.ts` 88) sets `req.user` to the payload.
   - The stand-in cannot prove RS256/JWKS, or that a real token decodes to these fields: **NOT TESTED**.
6. **The helper move.** develop `index.ts` 1200 to 1228 against head `callerAccess.ts` 10 to 38, with the 3 `export ` stripped: `diff` rc 0. The builders' `moved_block.at-pin.txt` and `.after.txt`: `cmp` rc 0 each against my extract. N1 changes no behaviour.
7. **The whole suite at the head.** `uptime` load was 6.64. Node v26.8.1, vitest 4.1.12: rc 0, **24 files, 318/318**. Every path in my lane (`grep -c CODING` = 0).
8. **False-pass hunt.**
   - 23 mutants, one at a time over the whole suite, each restored by sha256 (all restored: True).
   - Killed (20):
     - nine checks deleted: G01–03, 05, 06, 08, 10, 13, 14 (the `/issue` deletion is the builders' M1, not re-run);
     - four platform flags set to false: G04, 07, 09, 11;
     - `/issue` checked after the parse: G12;
     - `checkSessionStatus` run before the check: G19;
     - the helper: no empty-caller guard (G15), a tenant admin passes (G16), a strict compare (G17), `toLowerCase` (G18), the platform role always passes (G21).
   - Survived: G20, G22, G23.
   - Red-first reproduced:
     - the 48-cell file at develop: 23 red, exactly the A cells, 25 green;
     - the 12-cell file against `ef04ed25c`'s router: R1 to R4 red on 403, 8 green.
   - The restore sha `6e55e16a8442…` matches the builders'.
   - Not re-run by me: U 32nd's 10 mutants and its 258/258.
9. **CI at the head.** 22 runs: 13 success, 4 skipped, 5 failure, all complete. Logs read with `--allow-escape-sequences`. Each failure set against develop:
   - **Dependency Audit** (146548771639): "Audit-contract suites", 75 / 68 / 7, all `audit-locks`; `Cannot find package 'semver'` (Node v26.13.1; the job runs no install).
     - develop has no run, because the workflow is `pull_request` only. On a fresh develop worktree with no `node_modules`, as on the runner, `npm run audit:contract` gives rc 1, 75 / 68 / 7, the **same 7 names** (`diff` rc 0) and the same cause.
     - PR 2310 at the same base fails identically.
   - **Code Security Gates** (146548770854, against develop 146439619095): the **same 7 FAILED shell suites**: `package_format_gate`, `ks949_main_seed_idempotence`, `ks2366_legacy_cert_anchor_repair`, `ks1560_private_path_suites_link_jq`, `ks1401_058_tenant_isolation_after_039`, `ks1231_settings_save_payload`, `blockchain_testing_target_base_follows_the_slot`.
   - **Playwright** (146552931446, against 146441751830): "systemTest/oxlint is not installed", so it never reached tests. Same at develop. **NOT TESTED.**
   - **k6** (146552931382, against 146441751662): "2 run account(s) cannot log in, so k6 was NOT started". Same at develop. **NOT TESTED.**
   - **Akto** (146552931458, against 146441751621): "REFUSED: config.aktoImageVersion 2.46.5 is behind the latest Akto pair", so the scan was skipped. Same at develop. **NOT TESTED.**
   - Schemathesis: success.
   - Required checks: none. Protection gives 404 "Branch not protected"; the develop rules are deletion, non_fast_forward and pull_request (0 approvals).
10. **Pre-merge and the hook.**
    - `pr-premerge-ack.yml` 54 to 104 warns and runs `exit 0` without `ENFORCE_PREMERGE_ACK`. Both ack checks are green with the boxes unticked: **not evidence**.
    - `push.out:4451` reads "PREFLIGHT INCOMPLETE — 13/16 legs ran, 3 SKIPPED. Nothing failed." (the builders' artifact). The skipped legs, per `preflight.sh` 11 to 36:
      - leg 3: spec-auth conformance against the live stack (KS-375), the one most relevant to these 403s;
      - leg 4: path resolvability through the gateway (KS-473);
      - leg 8: served-spec consistency (KS-656).
11. **OpenAPI, docs and the body.**
    - The one changed line is simulate's 403 (yaml 25773, `kyc.openapi.ts` 897). Production answers 404 (control cell), so F4 is fixed by 668336108.
    - All ten paths declare 403. `npm run check:openapi`: rc 0, "CHECK PASS". `docs-fragments.mjs check`: rc 0, with two ADVISORY lines about committed-page drift.
    - Body figures 318/318, 23 red, 4 red and the restore sha: reproduced. ESLint: not reproduced (N8). The wording: finding 4.
12. **F1 to F8.**
    - F1: real (401 without a JWT; the Entra client also posts to `/api/kyc/callback`). Unchanged.
    - F2: accepted; the diff only adds the check.
    - F3: real by reading (`verificationType`, `subjectId`).
    - F4: fixed.
    - F5: real. The subject's `/complete` on an `approved` row gives 200. This PR improves it: from anyone to the subject only.
    - F6: untouched (2 `.catch(() => {})`).
    - F7: real (`kyc.ts:89`).
    - F8: the touched routes without try/catch are complete, result, Microsoft session, simulate and Microsoft result. The added code cannot throw: non-strings are guarded, and `getSession` is a synchronous Map read in both clients (`microsoft-entra-client.ts:320`). Every refused path answered. **No new hang or crash.**

## NOT TESTED
- A stack, the gateway, a real RS256 or connector token, Postgres (mocked), the Entra client, a container build.
- Schemathesis, Akto, Playwright and k6: not run by me. Three of them never reached testing in CI.
- Node 24 (absent): a difference could hide in `fetch`, body parsing or zod's regexes.
- ESLint (N8); U 32nd's mutants; hook legs 3, 4 and 8.

## WHO 'AN ADMIN' IS IN THE CODE
- `isPlatformRole` = {SYSTEM_ADMIN, SUPER_ADMIN} (`keyRevokePolicy.ts:60`), after an ASCII-only fold; a non-string role is refused.
- It passes `/issue`, kyc result, Microsoft session, user sessions and Microsoft result. It does NOT pass start, simulate, document, selfie or complete.
- The schema's `UserRole` (`prisma/schema.prisma:645`) is OWNER, ISSUER_ADMIN, ISSUER_APPROVER, VERIFIER, ORG_ADMIN and SYSTEM_ADMIN. **SYSTEM_ADMIN is the only platform admin a real user can hold.**
- A tenant or organisation admin (ORG_ADMIN, ISSUER_ADMIN) is refused on all eleven routes measured, as are TENANT_ADMIN, ADMIN and `platform_admin`.
- The e2e spec imagines an issuer calling `/issue`.
- This is the coordinator's reading, which the builders built. The owner has not confirmed it, and I do not rule on it.

## THE LETTER-CASE RESIDUAL
**Measured** (`Q4`): the subject sends their own id in upper case.
- `/issue` gives 201, and so does **`/start`**. Both sessions are stored under the upper-case string.
- `user/<lower>/sessions` returns count 0. `user/<UPPER>/sessions` as the subject returns 200 with count 2. A platform role listing the lower-case id sees 0.
- Another user is refused (403) on `<UPPER>` sessions and on `/issue` naming UPPER.
- A principal whose own id is upper case reads a lower-case row (200).

**Reach:**
- No other person's record: user ids are Prisma `uuid()`, which is lower case.
- The sessions live in an in-memory `Map` only: no database row, no collation, no anchoring. The claims carry no `userId`.
- There is no revoke or per-person limit to evade.
- The cost is visibility: a listing by the canonical id misses these sessions.

**The same pattern elsewhere:** `/start` only. The kyc `/:id` routes key on initiate's folded row (KS-2189), and the `:sessionId` routes key on the session id.

**Severity:** Low (finding 2).

**Smallest change:** `.transform(asciiFoldedUserId)` on `userId` in `startVerificationSchema` and `issueCredentialSchema`, as KS-2189 did for initiate. Not ruled by the owner: reported, not ruled.

## WHAT A DOCKER DAEMON WOULD HAVE ADDED
The daemon was up, but no container was licensed. A real Postgres would test the kyc writes. A built image would test the build and the leg 3, 4 and 8 checks. A booted gateway would put a real token through RS256/JWKS. All three stay **NOT TESTED**. The per-route verdicts are in-process at the handler.

## PROVENANCE
- PR 2309 state, files and body | `GET pulls/2309`, `pulls/2309/files` as kksecura | read Mon  7 Dec 2026 10:07:20 UTC and 10:29:58 UTC
- develop moved to 902005bf8 | `GET compare/efe2a425...902005bf` | read Mon  7 Dec 2026 10:30:10 UTC
- Check-runs, the 9 job logs, PR 2310's job 146534223588, the rules | GitHub API GET | read from Mon  7 Dec 2026 10:25:02 UTC
- Hook verdict, moved blocks | `…seatU-34th/push/push.out:4451`, `…seatU-32nd/moved_block.*` | read 2026-12-07
- Runtime figures | `_work/g440-suite-head.*`, `g440-planted-head.json`, `g440-realauth-head.json`, `g440-mutruns/`, `g440-red48-develop.*`, `g440-red12-ef04.*`, `g440-auditcontract-develop-nomods.out` | made 2026-12-07 between 10:11 and 10:28 UTC

**Harness faults** (first attempts):
1. `git -C "$C"` was refused by the hook; rerun with literal paths.
2. A no-op `(cd …; :)` subshell sat beside the first suite run.
3. The job logs came back empty without `--allow-escape-sequences`; refetched.
4. ESLint, twice (N8).
5. `set -- $p` was refused under zsh; rerun in bash.
6. The copied root `node_modules` held an absolute self-symlink into `s-u32-a`. It was moved by `mv -n` to `_work/g440-quarantine/` before any run.

**Writes outside the lane:** none, except log copies in `/private/tmp/claude-501/s/825718279271/scratchpad/`. `!CODING/` was read only (`cp -c` used it as a source). `find -newer COMMISSION.md` in the builders' kyc folder lists nothing.

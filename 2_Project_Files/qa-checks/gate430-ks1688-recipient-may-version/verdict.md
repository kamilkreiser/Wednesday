PR 2300: GO WITH NOTES (at head bf1d513482422afa9e9bd6e29494e117beb35d8a; full, tier 1)

# QA GATE 430, full, tier 1: PR 2300, KS-1688 option b (POST /api/documents/:id/version also admits a VERIFIED designated recipient of a document that HAS AN OWNER), plus the 400 guard

Gate: claude-opus-5-5, findings only. Started 2026-11-29T22:27:03Z, finished about 23:40Z (times from `date -u`).

**PR state**
- Start (22:27:46Z, gh as kksecura after `gh auth status`, raw JSON through urllib): OPEN, not draft, not merged; head bf1d513482422afa9e9bd6e29494e117beb35d8a, ONE parent c3c630d3152536972ba105d60e60b2c6a0c35d7b, equal to develop's ref in the same read; tree d5653cbe9cf1; 1 commit, 7 files, +381 -14 (documents.ts +37 -4, unit +223 -4, integration +92 -1, the two corrected fragments +3 -3 and +2 -2, the new pair +10 and +14); mergeable true, unstable; updated 22:23:23Z. Body 12,826 bytes, sha256 8eb67429028069a87636f97f2a0aead4e4fda926877faccc9a20555b80747094, 93 lines, 0 CR, 0 at-signs. Title sha16 7a45456b4ede72db. **Every figure equals Wednesday's read.**
- End (23:31:13Z): every figure the same; the body is byte-identical (`cmp`). No moved head or base.
- Commit fields: author and committer `kksecura`, the same address, 2026-11-30T09:00:14+11:00.

**My setup**
- `_work/repo`: a `--no-local` clone of `s-c54-base`, FULL (`remote.origin.promisor` unset, rc 1; `--is-shallow-repository` false; `objects/info/` empty; 112,926 objects in one pack). The head commit was in it; nothing was fetched.
- Worktrees: `head` (bf1d5134), `dev` (c3c630d3), `a` (develop plus ONLY the head's two test files, sha256-equal: unit bbd4ac7a362f4903, integration be32ba766b1ccd62), `mut` (mutants and the census probe; restored to the head's bytes by sha256 after each), `atk` / `atkA` (my attack file over head / develop, moved out after every run).
- Installs: `cp -c` clone copies of root `node_modules`, `packages/shared/{node_modules,dist}` and `services/originate/node_modules` from the build seat's PR tree `s-c54-fix` (HEAD bf1d5134, porcelain 0), after a blob check of the six package.json / package-lock.json files at each tree's own HEAD against the donor: all equal on every arm (root lock ff1da2f213ce). Planted control: the donor's lock plus one byte reads DIFFERENT. No npm command, no registry fetch.
- Docker: a refusing stub first on PATH for every integration run; its log was never created.
- Postgres 15.19 (Homebrew), mine only: data /private/tmp/g430/pg, socket folder /private/tmp/g430s (mode 700, 32-byte socket path), `listen_addresses=''`, port 5430 naming the socket file only. Gate 425's recipe as gates 427 and 428 ran it: dblink, `secuura_app` and grants, the 11 `docker/init/0[1-8]*.sql`, a copy of `run-migrations.sh` with an empty-host URL plus PGHOST: **applied 60, failed 0, 119 tables**; `secuura_app` rolsuper f, rolbypassrls f. At start: 0 TCP listeners named postgres. The builder's cluster (/tmp/c54pg) was already stopped; I touched it in no way.
- Every output went to /private/tmp/g430 first and was copied into `_work/out` at the end; tools in `_work/tools`, my attack file in `_work/tools/src/g430-attack.integration.test.ts`.

## BLUF
- **GO WITH NOTES. The rule holds cell for cell, both roles, on real SQL through the real router with production's body parsers.**
  - 27 callers by 20 source kinds, version AND GET, head and develop, superuser and secuura_app (540 cells per run): **every version answer that changed is 404 -> 201, every one of them for a recipient-class caller, and every one sits exactly where GET /:id already answers 200.** No owner, connector or platform-admin answer changed. No version answer is ever 500 at the head on input. GET's 540 answers and read counts are identical on both arms.
  - The 400 guard holds on 55 request shapes, including a `__proto__` key, a `constructor` key, duplicated JSON members, form-encoded bodies, NBSP/BOM/whitespace titles, a numeric key and every top-level key the route ignores. A 400 writes nothing (all-table hash equal, 0 events). The child never carries anything the recipient chose except the action and the content hash.
  - Refusals: the unknown-source 404, byte for byte (status, every header but Date, body) for 13 refused shapes and for another tenant's id; nothing written; 0 events.
  - The anchor predicate and `GET /:id` are byte-unchanged (lines 1-2667 and everything after the change are equal to develop by program). The anchor route still answers 404 to every recipient (equal on both arms).
- **The builder's figures re-derive exactly:** unit H 3898/3898, A 3880 with the same 18 red, each for the stated reason; the ks1688 real-SQL file H 17/17, A 16/17 (only I13, at 201-expected/404-received), both roles; the whole integration config differs between arms in exactly one cell (I13), both roles; census equal (unit 53 asked / 14 admitted; integration 16 / 4; no other file reaches the arm); tsc, test tsconfig, eslint, shared vitest 1746/1747 (KS-278) and docs-fragments OK, both arms.
- **Notes, none blocking:**
  - **G430-1 (Medium):** when the new users read FAILS, a caller whose token address matches gets **500 where develop answers 404** at once: a `users` lock held longer than Prisma's 5 s transaction window (7 s and 12 s locks: 500 at the lock's end, verified and unverified recipients alike, both roles), or a read that errors. Owner, admin, connector and non-matching callers are never held or changed. This is the STAMP's own ruled fails case ("Fails: it throws; ... 500"), and the same caller's GET answers the same 500 on both arms; see the severity reasoning there.
  - **G430-2 (Low):** the body's and the flow's "new wait" give no bound and no never-returns case (measured: Prisma path held to the lock's end, then 500 past about 5 s; multi-tenant path held for the whole lock, then the right answer).
  - **G430-3 (Medium):** the corrected cheat fragment's first "Who can no longer version what" sentence is now false for a verified recipient of another organisation (R1, 201), though the same paragraph corrects it two sentences later.
  - **G430-4 (Low):** both new fragments call the second card "the default" / "still open when this was built"; it was ruled a before the commit.
  - **G430-5 (Low):** "It can certify it ... and certifying sends an anchor" is true for a recipient holding a write role (measured: 201, one anchor submission, and the certification's derived document is owned by the recipient), not for an `OWNER`-role recipient holding only `documents:write` (403).
  - **G430-6 (Low, tests only):** 5 of my 15 mutants survive the PR's own suites (each killed by a named cell of mine); one more is equivalent.
  - Notes G430-7 to G430-14.

## Point 1: the rule, cell by cell, from the code

**The code at the head** (`services/originate/src/routes/documents.ts`):
- 2668-2685, the helper `callerIsVerifiedRecipientOfOwnedSource(req, source, tenantId)`: `!source.owner?.id` -> false (2679); token `req.user.email` and `data.recipientEmail` must both be non-empty strings (2682); equal after `toLowerCase`, no trim (2683); then `callerEmailIsVerified(req, tenantId)` (2684).
- 2758-2762: `admittedByAccess = await callerMayAnchorDocument(req, source)`; `admittedAsRecipient = !admittedByAccess && (await helper(...))`; neither -> the 2745-2746 404 body, byte for byte.
- 2769-2771: `admittedAsRecipient && (Object.keys(metadata).length > 0 || overrideTitle !== '')` -> 400. `metadata` is the request's object after `delete metadata.onBehalfOf` (2725-2728); `overrideTitle` is `req.body.title.trim()` or '' (2729).
- Order: 401 (2699), role-or-scope 403 (2703), validation 400 (2711), `checkOnBehalfOf` (2722, connector-only), the hash 400 (2735), load + 404 (2744-2746), **the check (2758-2762)**, **the 400 (2769)**, type guard (2776), cycle walk (2783), save (2836), `recordOnBehalfOf` (2837, writes only with a connector's `onBehalfOf`), `recordConnectorProvenance` (2844, writes only for role `connector`), event (2857), 201 (2865). Everything before the load reads only the request, so nothing there depends on the source.
- `utils/callerEmailVerified.ts` 27-42 (unchanged): a non-uuid `req.user.userId` -> false with no query; else `SELECT email_verified FROM users WHERE id = $1::uuid AND (tenant_id IS NULL OR tenant_id = $2::uuid) LIMIT 1`; true only for exactly one row with `true`; a failing read throws. The tenant is `getReqTenantId(req)` = `req.tenantId` or the default tenant (332-335). As secuura_app the `users` table is also under RLS (`tenant_isolation`: `tenant_id::text = current_setting('app.current_tenant_id')`; the `users_auth_lookup` policy applies only to role `secuura_auth_lookup`).
- The built schema has **no foreign key to `users`** (pg_constraint: 0; control: 3 FKs to `tenants`).

**My table** (`out/atk_{H,A}_{super,app}.jsonl`, `table` cells; real router, real create / version / certify / sign-wallet routes, real SQL, `boundedJson` + `express.urlencoded({extended:true})` as originate's `index.ts` 111-112). Cell = version at head / develop; [GET at head]. Identical in both roles except the null-tenant row (G430-7).

| caller \ source | owned (person owns, addr = R) | owner-less, A's row | owner-less, no row | A's /version child of owned | owner's /version child | child re-addressed to R2 by the owner | certification's derived doc | /sign-wallet child of owned | stored addr R in UPPER case | stored addr not a string (5, {}, [R], null, true) | stored addr spaced / list / '' | issuer-column-only owner | another tenant's doc |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| owner (ISSUER_ADMIN, org A) | 201/201 [200] | 404/404 | 404/404 | 201/201 | 201/201 | 201/201 | 201/201 (owner certified it) | 201/201 | 201/201 | **201/201** (GET 500 for 5, {}, [R]: pre-existing) | 201/201 | 201/201 | 404/404 |
| connector A (creator) | 201/201 | 201/201 | 404/404 | 201/201 | 404/404 | 404/404 | 404/404 | 404/404 | 404/404 | 404/404 | 404/404 | 201/201 | 404/404 |
| connector B; connector B with `email` = R (R13) | 404/404 | 404/404 | 404/404 | 404/404 | 404/404 | 404/404 | 404/404 | 404/404 | 404/404 | 404/404 | 404/404 | 404/404 | 404/404 |
| SYSTEM_ADMIN | 201/201 everywhere in its tenant; 404/404 on another tenant's doc | | | | | | | | | | | | |
| **verified R: ISSUER_ADMIN org B (R1); ISSUER_ADMIN org A (R3); ORG_ADMIN; `OWNER` + default scope `documents:write` (R2); role `user` + `documents:write`; token R upper-cased (R14)** | **201/404 [200]** | 404/404 [404] | 404/404 [404] | **201/404 [200]** | **201/404 [200]** | 404/404 [404] (R9) | 404/404 [404] (R6) | **201/404 [200]** (R8) | **201/404 [200]** | 404/404 [500] (R16) | 404/404 [404] (R15) | **201/404 [200]** (G430-9) | 404/404 [404] |
| verified R, `OWNER` without the scope; VERIFIER (R4) | 403/403 everywhere (before the load) | | | | | | | | | | | | |
| R2's holder (verified) | 404/404 | 404/404 | 404/404 | 404/404 | 404/404 | **201/404 [200]** | 404/404 | 404/404 | 404/404 | 404/404 | 404/404 | 404/404 | 404/404 |
| unverified; no users row; row only in another tenant (R11) | 404/404 [404] everywhere (GET 500 on 5, {}, [R]) | | | | | | | | | | | | |
| token ' R' (R15a); no email claim; email 5 or [R]; empty email on addr ''; a share-recipient address (R12); a person with a non-uuid id carrying R | 404/404 everywhere | | | | | | | | | | | | |
| verified row with tenant_id NULL | **201/404** super, 404/404 app (as GET: G430-7) | | | | | | | | | | | | |
| verified R of the OTHER tenant, token of that tenant | 404/404 on every T doc; **201/404 [200]** on its own tenant's owned doc | | | | | | | | | | | | |
| token R with U+212A (Kelvin sign) for k | **201/404 [200]** wherever R is (G430-8) | | | | | | | | | | | | |

**Against the brief's R1-R20 and the two cards: every cell equals its ruling.** R1, R2, R3, R7, R8, R14: 201 at the head, 404 on develop. R4: 403 unchanged. R5 (with and without a creation row), R6, R9, R10, R11 (each shape), R12, R13, R15 (spaces, list), R16 (404, never 500; the owner 201): 404 on both. R18: the anchor route 404 to every recipient on both arms, 0 reads. R19: GET 200 on the source and the child. R20: no owner, connector or admin answer changed in 540 cells, both roles. The card's population (every `OWNER`-role account holds `documents:write` by default: `packages/shared/src/security/scopes.ts` 287-295, minted at `services/auth/src/services/jwt.ts` 192 and 218) is built as the option he chose: `OWNER` + default scope 201. **No cell that the cards and STAMP refuse is admitted, and none they admit is refused.**

**Parity with GET's rule, measured:** in both roles, for every caller the predicate does not admit and that passes the 403, `version == 201` exactly when `GET == 200` (0 mismatches of 540 per run), with the ruled difference that a non-string address gives the version route 404 where GET gives 500 (pre-existing, unchanged).

## Point 2: only the version route changed
- `git diff --numstat c3c630d31525 bf1d51348242`: exactly the seven files; 0 lines under `packages/`, no migration, no config.
- `documents.ts`, by program: head lines 1-2667 byte-equal to develop's 1-2667; from the `KS-1213` comment (head 2772, develop 2739) to the end byte-equal. Two hunks only: the inserted helper (2668-2686) and the check/400 block (2748-2771). So `callerMayAnchorDocument` (1578-1586), its JSDoc, the anchor route (1622), `GET /:id` (1177-1290, its rule 1247-1251), the list route (its reader at 388-406), `/sign-cert` (3394), `/sign-wallet` (3668) and `/transfer-custody` (2194) are byte-unchanged; `routes/certifications.ts` and `utils/callerEmailVerified.ts` have 0 diff lines.
- Measured: GET's 540 cells (status and read count) equal on both arms, both roles; the anchor route's 8 recipient/owner cells equal on both arms (recipients 404 with 0 reads, owner 202 / 400 as on develop).

## Point 3: the new read and its place
- **Who reaches it** (`table` cells, read counts by a pass-through wrapper around the REAL `callerEmailIsVerified`): 0 reads for owner, SYSTEM_ADMIN and connector A in every cell (80 calls); exactly 1 read for every call whose token address matches an owned source's string address after folding (80 calls); 0 for every other call (380). The matched-but-refused set is exactly: unverified, no row, row in another tenant, null-tenant (app), connector B with the address (the real function makes no query for its non-uuid id) and the non-uuid person.
- **Non-strings and empties:** the owner's version of a document whose stored address is 5, {}, [R], null, true or '' answers 201 with 0 reads; a matching or non-matching caller gets 404, never 500; a token email of 5 or [R] gets 404 on every source (GET gives 500 there, both arms).
- **The tenant bind, both roles** (`tenant` cells): row in T, token tenant T_OTHER, request tenant T: **201** (the read binds the request's tenant); row in T_OTHER, token tenant T_OTHER, request tenant T: **404**; row in T_OTHER, token tenant T: 404; token with no tenant claim: 201; GET answers the same in each. **M4 (the read bound to the token's tenant) is NOT a survivor by construction: the seat's harness sets `req.tenantId = u.tenantId`, so its real-SQL cells cannot separate the two tenants; my first two cells do, and kill both M4 and my K4 (`token ?? request`) in both roles** (point 7). On the deployed path the request tenant comes from `x-tenant-id`, which the gateway derives from the JWT or, for a super admin, an override (documents.ts 312-321); single-tenant mode uses the default tenant whatever the token says, so the two can differ.
- **The wait** (`wait` cells, `users` locked `ACCESS EXCLUSIVE` by a second superuser session; eight concurrent callers; `out/atk_*_wait.jsonl`, `atk_H_super_mt.jsonl`):

| path, role | lock | verified R | unverified R | GET by R | owner, SYSTEM_ADMIN, connector A own, refused connector B, refused non-matching person |
|---|---|---|---|---|---|
| Prisma, superuser | 3 s | 201 at 3013 ms | 404 at 3009 ms | 200 at 3013 ms | 9-32 ms |
| Prisma, secuura_app | 3 s | 201 at 3008 | 404 at 3004 | 200 at 3007 | 10-19 ms |
| Prisma, both roles | 7 s | **500 at 7008** | **500 at 7008-7009** | 500 at 7007-7009 | 9-13 ms |
| Prisma, both roles | 12 s | **500 at 12004-12006** | **500 at 12005-12006** | 500 at 12005-12006 | 10-28 ms |
| multi-tenant (`queryWithTenantGuc`), superuser | 3 s | 201 at 3009 | 404 at 3007 | 200 at 3008 | 5-64 ms |
| multi-tenant, superuser | 7 s | **201 at 7006** | **404 at 7003** | 200 at 7004 | 5-7 ms |
| develop (A), superuser | 3, 7, 12 s | 404 at 13-16 ms | 404 at 13-18 ms | 200 / 500 / 500 at the lock's end | 19-28 ms |

  The 500s carry `Transaction API error: A commit cannot be executed on an expired transaction. The timeout for this transaction ...` (the wrapper's recorded error): each raw statement runs in a Prisma interactive transaction (`db.ts` 177-198) whose 5 s timeout ends it while the SELECT waits. So: **bound** none on either path; **never-returns** = held for the lock's whole length; **fails** = 500 (Prisma path past about 5 s; any read error on either path). `EXCLUSIVE` and a row `FOR UPDATE` hold nobody (the seat's I17, re-run: 4-24 ms). **Non-recipient callers are never held** (the owner's INSERT has no FK to wait on). The seat's I17 at 3 s re-derives (verified 201 at 3007-3018, unverified 404 at 3004-3007, owner 8-21 ms, connector 10-24 ms, both roles).
- **The fails case, measured** (`fail` cells: `users.email_verified` renamed for the duration): verified and unverified recipient **500** (develop 404), owner 201, connector A 201, refused connector B and non-matching person 404, GET by the recipient 500 on both arms; nothing extra written. See G430-1.

## Point 4: the 400 guard (card secuura-ks1688-recipient-version-what-it-may-change-1130, a)
`guard` cells, a verified ISSUER_ADMIN recipient on the owned source unless named; all-table hash before/after each call; both roles (identical); develop answers 404 to every admitted-recipient shape (no arm).
- **400, nothing written (hash equal, 0 events), 1 read:** metadata with `issuerName`, `recipientEmail`, `title`, `documentType` (same type), `documentType` (other type: the recipient 400, not the type guard's), `versionedById`, a numeric key, a null-valued key, `onBehalfOf` plus `issuerName`; raw `{"__proto__":{...}}` and `{"constructor":{...}}` (own keys after JSON.parse); duplicated `metadata` members ending in a set one; duplicated `title` members ending in a set one; title `'Chosen'`, title U+200B (trim does not remove it); form `metadata[issuerName]=...`; form `title=...`; an `OWNER`-role recipient; the recipient on a child and on a `/sign-wallet` child.
- **201, the child unchanged (the source's data, `(watermarked)`/`(signed)` title, no `issuerName`, `recipientEmail` the source's, no key added):** `metadata: {}`; `{onBehalfOf: {...}}` only; `{onBehalfOf: null}` only; `{issuerName: undefined}` (dropped by JSON); duplicated members ending in `{}` or a blank title; duplicated inner `onBehalfOf`; titles '', '   ', '\t\n\r', NBSP, BOM; every top-level key the route does not read (`recipientEmail`, `issuerName`, `owner`, `data`, `versionedById`, `parentDocumentId`, `type`, `status`, `contentHash`); form `metadata[__proto__][x]` (qs drops it); a form body with neither; `action: 'sign-cert'` with an upper-case `sha256:` hash.
- **400 before the load, equal on both arms** (validation or `checkOnBehalfOf`, source-independent): metadata `[]`, `['x']`, `null`, `'x'`, `false`, `0`, form `metadata=`; title `null`, `5`, `['x']`; top-level `onBehalfOf` from a person ("connector-only").
- **Refused callers get the 404 first:** an unverified recipient with metadata, with a mismatched `documentType`, with a title; connector B with a mismatched `documentType`; a verified recipient on an owner-less source with a title; an unknown id with metadata: all the 404 body, 0 events.
- **Admitted by the predicate AND the recipient: no guard:** the owner whose own address is the recipient address sends metadata and a title: 201 with them; a SYSTEM_ADMIN carrying R sends `issuerName`: 201 with it. The owner can still re-address its document (201, child `recipientEmail` = R2), as on develop.
- **Can a recipient change anything else in the child?** No, measured: owner = the source's, `issuer_organization_id` NULL (the route passes none), `versionedById` = the recipient (server key), `parentDocumentId` the source, `recipientEmail` the source's, no creation row, no `version:*` row on the parent (a person cannot send `onBehalfOf`: provenance.ts 100-103), and the event names the recipient. It chooses only the action and the content hash, as the card's option a and the STAMP's U3 allow.

## Point 5: the child (`child` cells, both roles)
- A verified ISSUER_ADMIN recipient mints a `sign-cert` child of the owned source: 201; `owner_user_id` = the source's owner; `metadata.versionedById` = the recipient; `recipientEmail` = the source's; `issuerName` absent; `parent_document_id` -> the source; `action_provenance` rows on the child: none; rows on the parent: unchanged (`create`, `create:connector` naming connector A); one `document.versioned` event with `userId` = the recipient.
- Then: the recipient GETs it 200; the owner GETs it 200 and versions it 201; the recipient versions it again 201; **connector A (the source's creator) GETs it 404 and versions it 404** (G430-10); the recipient's anchor kick on it 404 (ISSUER_ADMIN and `OWNER`-role alike).
- **Certify (report only, out of this PR):** the ISSUER_ADMIN recipient's lineage certify from its child: **201, one anchor submission to the anchoring service, and the certification's derived document is owned by the recipient** (`owner_user_id` = the recipient). An `OWNER`-role recipient holding only `documents:write` mints a child (201) and is refused certify (403, "your role does not permit issuing certifications"). Controls: the ISSUER_ADMIN recipient certifies the SOURCE directly, 201 with an anchor (the pre-existing KS-2275 arm); an unverified recipient 403. So the new path adds a version to certify from; certifying, anchoring and owning a derived document were already open to a verified write-role recipient on the source itself.

## Point 6: red first, re-derived
- **originate jest WHOLE** (load 5.5-22): head 253 files, **3898 of 3898**; arm A **3880**, the same 18 red, all in the ks1688 file, 0 elsewhere. Reasons from the messages: R1, R2, R3, R7, R8, R14, R1-pk and the three R17-allowed at `expected 201, received 404`; the four R17 at the expected 400 body (404 received); R11a-c-count and R13-count at `Received: []` (no read on develop). All for the stated reason; none presented as a change is green on A.
- **The controls are real:** R4, R5, R6, R9, R11a-c, R12, R13, R15a-c, R16a-c, R16-owner, C1-reads, R17-owner, R17-refused, R-headers, R18, R19 pass on both arms and assert answers develop gives.
- **The ks1688 real-SQL file:** H 17 of 17 in both roles; A 16 of 17 in both roles, only I13 (`expected 201, received 404`).
- **The whole integration config, both arms, both roles:** superuser H 299 pass / 141 fail / 1 pending, A 298 / 142 / 1; secuura_app H 360 / 81, A 359 / 82. **Cell by cell, exactly one cell differs (I13), in both roles.** The both-arm failures are environment-bound files (superuser 11: ks1119, ks1263, ks1402 x2, ks1557-verify, ks1594, ks1612-051, ks1612-namespaces, ks1991, ks597, rightsHolders; secuura_app 7). The seat's counts (144 in 12; 84 in 9) differ from mine: a different database; the conclusion is the same (G430-13).
- **The changed expectation:** X12 (404) became R1 (201); no other existing expectation changed (the unit diff removes one X row and adds only new cells).
- **My census** (`tools/census.py`: a probe after the arm line in `mut`, whole unit suite then whole integration config as superuser, probe removed, sha256 restored, porcelain clean): unit: 115 calls reach the check (ks1213 27, ks1228 4, ks1508 9, ks1688 75), **the arm is asked 53 times, all in the ks1688 file, and admits 14** (R1, R1-pk, R14, R2, R3, R7, R8, the four R17, the three R17-allowed). Integration: 49 calls reach the check (ks1508-planted 2, ks1557-lineage 10, ks1688 35, ks695-ask3 2), **the arm is asked 16 times, all ks1688, admitting 4** (I13 once, I17 three times). Positive control: the ks1688 records. **Equal to the seat's census.** No existing test's caller is admitted by the arm.

## Point 7: mutants (`tools/mutk.py`, `out/mut_all.txt`, `out/mut_rerun.txt`)
Each mutant: `mut` equal to the head (sha256) before; each anchor counted exactly 1; originate `tsc --noEmit` rc 0 first (planted control `const g430ctl: number = "x"`: rc 2, TS2322); then the PR's own suites (the ks1688 unit file; the ks1688 real-SQL file as superuser, and as secuura_app for the read and tenant mutants); for a survivor, my attack file (superuser; `table,guard,tenant`) diffed against the head's run; then restored and the sha256 asserted (5af4e88d735b7cd3; porcelain clean at the end). Three of mine needed a re-key before they compiled or counted 1 (K3 unused `tenantId`; K8 type error; K15 anchor counted 3); none ran in a broken state.

**The seat's, re-derived (all killed as claimed):**
| mutant | unit killers | real SQL | my attack |
|---|---|---|---|
| M1 the arm inside the anchor predicate | R11a-c-count, R13-count, **R18**, R17 x3 | survived (super) | n/a |
| M2 the owner term dropped | X13, R5 x2, R6 | I16 | n/a |
| M3 the verified answer ignored | R11a-c, R13, R17-refused, R-headers | I14, I15 (both roles) | n/a |
| M4 the read bound to the token's tenant | 18 (the unit tokens carry no tenant: `'undefined'::uuid` throws) | **survived, both roles** (as claimed) | **killed: 3 tenant cells** (row in T, token T_OTHER: 201 -> 404; row in T_OTHER, token T_OTHER: 404 -> **201**; no tenant claim: 201 -> 500) |
| M7 GET's unguarded comparison first | R16a-c, R16a-c-owner (500) | survived | n/a |
| M10 the 400 block removed | R17 x3 (and the fourth R17 cell) | survived | n/a |

**Mine (15):**
- Killed by the PR's own cells (9): K2 owner term on the object not the id (X13, R5 x2, R6, I16); K3 verified read dropped (20 unit cells, I14, I15); K5 tenant a constant (18 unit cells, I13 both roles); K7 trim on the stored side (R15b); K8 type guard dropped, comparison first (R16a-c, 500); K9 the guard ignores the title (R17 title); K10 the guard moved after the save (R17 x3); K11 `onBehalfOf` counted (R17-allowed onBehalfOf-only); K13 the guard reads the raw title (R17-allowed blank title).
- **Survived the PR's suites, killed by my attack (5; G430-6):**
  - **K1 the helper asked for every caller** (`admittedAsRecipient` without `!admittedByAccess`): the owner whose address is the recipient address, and a SYSTEM_ADMIN carrying it, get the 400 on metadata (201 -> 400), and the owner gains a read. No PR cell has a predicate-admitted caller who is also the recipient.
  - **K4 the read bound to `token tenant ?? request tenant`:** survives both roles; my two tenant cells kill it.
  - **K6 folding only the token side:** no PR cell stores an upper-case address (R14 upper-cases the token); my `addrUpper` cells (201 -> 404, 13 cells).
  - **K14 the empty-string terms dropped:** '' token on a '' stored address of an owned document admitted (404 -> 201, after a read); no PR cell has '' on both sides.
  - **K15 the type guard moved before the 400:** a recipient's mismatched `documentType` gets the type guard's 400 message instead of the recipient's; both 400 and nothing written; only my message cell sees it.
- **Equivalent (1):** K12 the guard reading `req.body.metadata` raw: the route's `metadata` IS that object (2725), already mutated by the delete, for JSON and form bodies alike; no diff anywhere (0 of 609 attack keys).

## Point 8: the body and the four fragments, sentence by sentence
Body read as raw JSON (sha256 8eb67429...); fragments read whole at the head.
- **Title** `Refs KS-1688: ...`: names the route, `Refs`, no closing word. Line 1 carries `https://linear.app/secuura/issue/KS-1688` (the repository's form; not opened: no Linear read allowed). No person named; 0 at-signs in body, title and fragments.
- **What this opens (5):** TRUE, measured: the population (write role or `documents:write`; every `OWNER`-role account holds it by default: scopes.ts 287-295, jwt.ts 192, 218), owned documents only, the child the owner's, the source's data, the recipient chooses action and hash and nothing else, 400 with nothing written.
- **Still refused (7):** TRUE for every named cell (measured). One wording point: R6 is filed under "a document with no owner"; a certification's derived document made by a PERSON certifier has an owner (the certifier; measured), and the recipient is refused there because the row carries no recipient address (G430-11).
- **The ruling (11, 13):** TRUE: card b with its `ruled_ts` as `show` prints it (2026-11-30T06:55:33.712121+11:00), "the option he chose", label and detail verbatim; card `...-what-it-may-change-1130` choice a as the option he chose, label verbatim. No "Kam said". The STAMP's answers are named as the coordinator's.
- **What the strict reading protected (17):** every line number found at the head: 2815 `owner: source.owner`, 2826 `versionedById: user.id`, 2819 `...sourceDataSansChain`, 2769-2771 the block, 1578-1586 the predicate, 1622 the anchor route's call; certifications.ts 139-150 `callerMayCertifyDocument`, 144-148 its recipient arm, 328 the legacy call, 551 the lineage call, 669 the `fetch(.../api/anchors)`. **"It can certify it" is true only for a recipient holding a write role** (G430-5).
- **The new wait (21):** the citations are right (callerEmailVerified.ts 33-39; GET's read 1251; the catch 2880-2882), "if it throws, the outer catch answers 500 with nothing written" is TRUE (measured), "it waits only behind an ACCESS EXCLUSIVE lock on users" is TRUE (EXCLUSIVE and a row lock hold nobody; no other mode conflicts with ACCESS SHARE), and the I17 figures equal mine. **It gives no bound and no never-returns case, and does not say a lock past about 5 s turns the wait into the 500** (G430-1, G430-2).
- **Before and after (25-31):** every line number TRUE (2668-2685, 2748-2763, 2764-2771, 2728, 2776). "Untouched: ..." TRUE (point 2).
- **Differences from GET (33):** TRUE: GET's 1248 throws on a non-string stored address (measured: GET 500 for owner and recipient alike on 5, {}, [R], both arms).
- **The cell table (37-57):** every row equals my measurement (point 6). X12 -> R1 is the only changed expectation (TRUE).
- **NOT IN THIS PR (61-66), each read at the head:**
  - KS-2383 "this pull request adds no route": TRUE (two hunks, neither a route).
  - KS-2385: `/sign-cert` at 3394, `/sign-wallet` at 3668 "check the role or scope and the tenant-scoped load and ask no predicate on the caller's relation to the source": TRUE (role-or-scope at 3410 and 3684, loads at 3434 and 3710; 0 matches of `callerMay|wasCreatedByConnector|owner.id compare|callerEmailIsVerified` from 3394 to the end; control: 30 in lines 1-3393).
  - KS-2380: `/transfer-custody` at 2194 admits by its role list or `documents:transfer-custody` (2207; the list is `DOCUMENT_WRITE_ROLES`, 2186): TRUE.
  - "Three readers" at callerEmailVerified.ts 5-7, the version route a fourth: TRUE.
  - The later rules-permitted change line: TRUE and worded as Wednesday's STATUS asked; it does not quote Kam.
  - "the verified flag is the account's ..., not a comparison of the token's address with the stored one (27-41)": TRUE (the SQL reads `email_verified` by id only).
- **Test Evidence (68-91):** every figure re-derived and equal (point 6, point 9), except that my both-arm environment counts differ (G430-13). The mutant sentence is true for the six I re-ran, including "survives on real SQL" for M4 (by construction of the harness: G430-6, point 3). Leg 16 and the hook verdict: the verdict is quoted verbatim with "This is NOT a pass", equal to `push/real1/launch/push.out` 4426-4428; leg 16's `OK — 6 service(s) type-check against their baseline.` is at 4424 (taken from the log, not re-run: NOT TESTED). **NOT run (89):** complete for what the seat ran.
- **The new cheat fragment:** "What to know" TRUE (the summary "a recipient that sends `metadata` or a title gets a 400" is the flow's "any metadata key or a non-blank title" shortened: Note); "The rulings": the second card is called "the default" (G430-4); "Unchanged": TRUE.
- **The new flow fragment:** "What this changes" TRUE; "The rulings": "the default of card ..., still open when this was built" (G430-4); "Untouched" TRUE; "What proves it": the figures and the 14 mutants equal what I re-ran; "Limits": "a recipient can certify from a version it made, and certifying sends an anchor" (G430-5); "A wait, measured": the 3 s figures are right, the >5 s and multi-tenant cases absent (G430-2).
- **The corrected cheat (KS-1688-version-needs-access-...):** the "What to know" and "The rulings" edits are TRUE. **"Who can no longer version what. Another connector, and any person of another organisation, on a document they do not own and did not create. Two ways round it are not closed here: ..."**: false for the verified recipient (G430-3); the paragraph's later "on a document with an owner it may version again" corrects it.
- **The corrected flow:** both edits TRUE ("A later change adds one more arm ..."; "The strict reading of the recipient was the coordinator's too, until ... option b"). Its untouched mutant line still lists "a recipient arm added" among PR 2298's killed mutants (historical; G430-14).

## Point 9: the unchanged guarantees
- Exactly the seven files; no migration; nothing in `packages/` (0 diff lines).
- originate `tsc --noEmit -p tsconfig.json` rc 0, head and A; `tsconfig.test.json` rc 0, 0 errors, head and A (planted control rc 2, TS2322).
- eslint per changed code file, from originate's folder: 0 errors 0 warnings on all three, head and A (planted control 2 errors, 2 warnings on each arm).
- `packages/shared` vitest WHOLE from its own folder: **1747 tests, 1746 pass, head and develop**; the one failure on both is "verifyMessageSignature (CIP-8/CIP-30) — KS-278 accepts a valid wallet signature over the message".
- `node scripts/docs-fragments.mjs check`: **OK**, rc 0, head (flow 117 legacy + 326 new, cheat 112 + 326) and develop (325 + 325); the two ADVISORY lines are byte-identical on both.
- **The hook's skipped legs** (`scripts/preflight/preflight.sh`): leg 3 (347) sends UNAUTHENTICATED requests and wants 401/403: this route's 401 (2699) and 403 (2703) are decided before anything this commit added; leg 4 (369) wants each spec path to route; leg 8 (553) compares the two served spec files. None could exercise who may version a source or what the guard refuses; nothing in the spec changed.

## Findings

### G430-1 (Medium; introduced, as ruled): a failing users read answers 500 where develop answers 404, for a caller whose address matches
- **Found:** `routes/documents.ts` 2684 awaits `callerEmailIsVerified`, which throws on any read error (`utils/callerEmailVerified.ts` 15-17, by design); the route's outer catch answers 500 (2880-2882). On the Prisma path each raw statement runs inside an interactive transaction with Prisma's 5 s timeout (`db.ts` 177-198), so a SELECT waiting behind an ACCESS EXCLUSIVE lock on `users` for longer than that comes back as "A commit cannot be executed on an expired transaction".
- **Tested** (`wait` and `fail` cells, both roles): lock 7 s: verified and unverified recipient 500 at 7008-7009 ms; lock 12 s: 500 at 12004-12006 ms; `email_verified` renamed: both 500. Develop: both 404 in 13-18 ms. Owner, SYSTEM_ADMIN, connector A, refused connector B and a non-matching person: unchanged in every case (no read). The same recipient's `GET /:id` answers 500 in the same conditions on BOTH arms. Nothing is written by the 500.
- **Why Medium, not Blocker:** the commission's rule names "a 500 where develop answers 404 or 201" a Blocker "even on unusual input". This 500 needs no input: it needs a database fault on `users` (a lock held over 5 s, or the read failing), during which the same caller's GET already answers 500 on develop. It is the STAMP's own ruled fails case (THE NEW WAIT, "Fails: it throws; the version route's outer catch answers 500 ...", stamped with U4), built as ruled; what the STAMP did not foresee is that on the Prisma path a long LOCK becomes that 500 rather than a late answer (it was written "held until that lock clears"; the seat measured only 3 s). **If Wednesday reads the commission's line literally, this is the one item that would turn the verdict to NO GO.**
- **Smallest change, if Wednesday wants develop's answer kept for these callers:** in `callerIsVerifiedRecipientOfOwnedSource`, catch the read's error, warn, and return false (the caller gets the unknown-source 404; fail-closed, no admission), plus one real-SQL cell holding a 7 s lock that asserts 404 for the unverified recipient. Otherwise: no code change; state it (G430-2).

### G430-2 (Low; the body and the flow): the new wait is stated without its bound or its never-returns case
- Body line 21 and the flow's "A wait, measured" give the 3 s figures only. Measured (point 3): **no bound** on either path; **never-returns** = held for the lock's whole length; on the Prisma path a lock past about 5 s ends in 500 (G430-1), on the multi-tenant path (`queryWithTenantGuc`, the deployed path per gate 428) the call is held for the whole lock and then answers 201/404 (7 s measured).
- **Smallest change:** one sentence in each: "No bound of its own: the call waits for the lock; on the Prisma path a wait past about 5 s ends in a 500 (Prisma's transaction timeout), on the multi-tenant path it answers when the lock clears; only callers whose address matches an owned document's recipient address can wait."

### G430-3 (Medium; the corrected cheat fragment): a sentence about who can no longer version is now false for the recipient
- **Found:** `Projects Documents/fragments/cheat/KS-1688-version-needs-access-to-its-source.html`, "Who can no longer version what. Another connector, and any person of another organisation, on a document they do not own and did not create. Two ways round it are not closed here: ..." After this PR a person of another organisation who is the verified recipient versions a document they neither own nor created (R1, measured 201 in both roles), and that is not among the "two ways round it". Two sentences later the same paragraph says the recipient "may version again" on a document with an owner, so a whole read is not misled; the sentence itself is false.
- **Why Medium:** the commission's rule for a false sentence about who gains access. It does not block: the paragraph corrects it, and the body and both new fragments state the opening plainly.
- **Smallest change:** "Three ways round it are not closed here: ... ; and the verified designated recipient of a document that has an owner (card `secuura-ks1688-recipient-may-version-1130`, see *A verified recipient may version an owned document*)."

### G430-4 (Low; both new fragments): the second ruling is called "the default", and "still open"
- The cheat: "The 400 for metadata and a title is the default of card `secuura-ks1688-recipient-version-what-it-may-change-1130`." The flow: "... the default of card ..., still open when this was built." The card is ruled a (`ruled_ts` 2026-11-30T08:31:09+11:00); the commit is 09:00:14+11:00. The body (13) has it right.
- **Smallest change:** "card ..., option a ('Recipient may make the version, but not change its details'), the option he chose".

### G430-5 (Low; the body line 17 and the flow's Limits): "it can certify it" holds only for a write-role recipient
- Measured: an ISSUER_ADMIN recipient certifies its minted child, 201, one anchor submission, **and the certification's derived document is owned by the recipient**; an `OWNER`-role recipient holding only `documents:write` gets 403 (certify asks `certifications:write` or a write role: `routes/certifications.ts` 298). The sentences overstate for the card's largest population and leave out who owns the result. Certify is out of this PR and unchanged.
- **Smallest change:** "A recipient holding a document-write role (not an `OWNER`-role account with only `documents:write`) can certify it ...; the certification's derived document is then the recipient's own."

### G430-6 (Low; tests only): five mutants survive the PR's own suites
- K1 (helper asked for every caller; killer that should exist: the owner whose address is the recipient address sends metadata and expects 201 with it), K4 and the seat's M4 (token tenant; killer: a real-SQL cell whose request tenant differs from the token's, e.g. the users row in T, the token claiming T_OTHER, the request tenant T, expecting 201; the seat's harness cannot make this cell because it sets `req.tenantId` from the token), K6 (a stored upper-case address with a lower-case token, expecting 201), K14 ('' on both sides of an owned document, expecting 404), K15 (a recipient's mismatched `documentType`, expecting the recipient 400 body). The code at the head is right on all of them, as measured.

### G430-7 (Note; inherited, parity with GET): a verified users row with NO tenant admits as superuser only
- `callerEmailVerified.ts` 37 tolerates `tenant_id IS NULL`; RLS hides such a row from secuura_app. Measured: version 201 / GET 200 as superuser, 404 / 404 as secuura_app. The version rule equals the read rule in each role.

### G430-8 (Note; inherited, parity): `toLowerCase` folds non-ASCII lookalikes
- A token address with U+212A (Kelvin sign) in place of `k` matches the stored ASCII address: version 201, GET 200 (and certify's arm uses the same fold). It needs a VERIFIED account holding that address, so its reach is whoever can verify such an address.

### G430-9 (Note; inherited, parity): an issuer-column-only row counts as owned
- `documentRepo.ts` 182 (`owner = owner_user_id || issuer_user_id`): a row with `owner_user_id` NULL and `issuer_user_id` set is "owned"; the recipient is admitted (201, GET 200) and the child gets `owner_user_id` = that issuer id, as the owner's own version does on develop. Writers of `issuer_user_id` are the certification repository's rows.

### G430-10 (Note): the source's creating connector cannot see a child the recipient minted
- Connector A GETs (404) and versions (404) a recipient-minted child of its own owned source; the owner can do both. The child carries no creation row, as any person-minted child. Not in the body's list of costs; Platform S versions under the owner's key per the ticket's comment (carried, unread).

### G430-11 (Note): R6 is filed under "no owner"
- A certification's derived document certified by a person has an owner (the certifier; measured). The recipient is refused there because the derived row has no recipient address, so the refusal stands either way.

### G430-12 (Note): timing
- A refused caller whose address matches costs one users read: medians 2.81 vs 2.20 ms (superuser) and 2.66 vs 2.18 ms (secuura_app) against an unknown id; under a users lock it waits for the lock where an unknown id answers at once. Status, headers and body are identical. GET has the same shape.

### G430-13 (Note): both-arm environment failures
- Mine: superuser 141 cells in 11 files, secuura_app 81 in 7; the seat's 144 in 12 and 84 in 9. A different database; the same single differing cell (I13).

### G430-14 (Note): small record items
- The corrected flow still lists "a recipient arm added" among PR 2298's killed mutants (historical: X12 killed it then; R18 kills such an arm now).
- R12 (the share recipient) is simulated by a different address in the unit file and in my cells; no `shares` row was made (the route reads none).
- The owner's `GET /:id` of its own document whose stored address is not a string answers 500 on both arms (1248; pre-existing, named in the body).

## NOT TESTED
- Any box, the api-gateway, a real token from the auth service, Platform S's calls, live data, any deploy. No extranet call, no Linear read or write, no GitHub write.
- `/sign-cert` on real SQL (it calls the auth service); R8 rests on the `/sign-wallet` child and the unit file's shape.
- The multi-tenant path with a real platform database or per-tenant databases (my one database served as both, as in gate 428); the multi-tenant path for anything but the `wait` and `table` phases, and only as superuser.
- The fails case and the lock beyond 12 s; a `users` lock in any mode other than ACCESS EXCLUSIVE, EXCLUSIVE and a row lock.
- Leg 16 and the push hook (taken from the seat's push log, verbatim lines checked); preflight legs 3, 4, 8; Schemathesis, Akto, Playwright, k6.
- The seat's mutants other than M1, M2, M3, M4, M7, M10 (M5, M6, M8, M10b and its G6, G7, G8, G14 re-runs); my K-series covers their ground (K6/K7, K1, K10).
- KS-1688, KS-2380, KS-2383, KS-2385 on Linear (names only); the Linear URL's target.
- How many verified recipients hold a write role or the scope on either box.

## Process disclosures
- **Files:** I wrote only under this gate folder (`_work/`: the clone, six worktrees, `out`, `tools`) and under /private/tmp/g430 (outputs first, copied at the end). The seat's trees and record, the vault and other gates' folders were only read (gate 427/428 tools were read and derived into my scratch, never run in place). My attack file was copied into `atk`, `atkA` or `mut` for each run and moved out after it; `a` holds only the head's two test files over develop; every tree's porcelain at the end: head, dev, mut, atk, atkA clean; `a` the two test files.
- **No push, no comment, no Linear, no extranet, no Docker, no box, no deploy, no npm.** GitHub read-only as kksecura, raw JSON through urllib, at the start and the end.
- **Postgres:** started and stopped by its data directory only; stopped at 23:31:13Z, `pg_ctl stop -m fast` rc 0; afterwards 0 processes with `-D /private/tmp/g430/pg` (the proof script's one match was my own shell's command line; a bracketed `ps` count gave 0, control `launchd` 12), no socket file, 0 TCP listeners named postgres; the socket folder moved to /private/tmp/g430/s.moved; data kept.
- **Slips, each named:**
  - My first attack runner had a `$T_` typo, so after the first head run the attack file stayed in `atk` until I moved it by hand (porcelain clean afterwards); nothing else ran in that state.
  - One progress check used `2>/dev/null` on a `cat` of my own output file (it discarded no command's diagnostics, but it is the form the commission forbids).
  - The first tsc control step failed to move the planted file (cross-device rename); it was re-run and the file moved with `mv -n`; head porcelain clean.
  - Three mutants (K3, K8, K15) were re-keyed after refusing (compile error or an anchor counted 3) before any of their runs counted.
  - The `errors` field in my `side` records is a cumulative counter of `logger.error` calls from the whole run (GET's pre-existing 500s), not a per-phase delta; the per-phase `events` and `warns` deltas are 0.

PR 2298: NO GO (at head b3d1a2c771447cb9f80559c7cf809c38ac2d2469; full, tier 1)

# QA GATE 427, full, tier 1: PR 2298, KS-1688 (POST /api/documents/:id/version asks whether the caller may act on its SOURCE)

Gate: claude-opus-5-5, findings only. Started 2026-11-29T15:56:20Z, finished about 16:50Z (times from `date -u`).

**PR state**
- Start (15:56:52Z, gh as kksecura, raw JSON through urllib): OPEN, not draft, not merged, head b3d1a2c77144..., base develop 90b085d96dd1... (develop's ref read equal in the same run), 1 commit (parent 90b085d96dd1, tree 7a8e2fa45594), 5 files, +641 -9, mergeable true, mergeable_state unstable, body 18,642 bytes, sha256 90bf0257f0c1b78c..., 132 lines, last updated 15:53:16Z. Every figure equals Wednesday's.
- End (16:47:30Z): every figure the same (OPEN, head b3d1a2c77144, base and develop ref 90b085d96dd1, 1 commit, 5 files, +641 -9, mergeable true, unstable, updated 15:53:16Z); the body is byte-identical (`cmp`).
- `git diff --stat 90b085d96dd1 b3d1a2c77` in my clone: exactly the five files; `documents.ts` +24 -9 (33 lines changed); no migration (0 diff lines under `migrations/`), nothing outside originate and the fragment pair.

**My setup**
- `_work/repo`: a `--no-local` clone of `s-c51-base` (a FULL clone: no promisor, no alternates; 112,906 objects in one pack). The head commit was reachable from its branch ref and equals the GitHub head; its tree is 7a8e2fa45594.
- Worktrees: `head` (b3d1a2c7), `dev` (90b085d9), `a` (develop plus ONLY the PR's two test files, sha256-equal to the head's), `atk` / `atkA` (my attack file over head / develop), `mut` (mutants; restored to the head's bytes by sha256 after each).
- Install: `cp -c` clone copies of root `node_modules`, `packages/shared/{node_modules,dist}`, `services/originate/node_modules` (with the generated prisma client) from the builder's `s-c51-fix`, after checking the root lock blob ff1da2f213ce is equal at the head, at develop and in the donor (control: an empty blob hashes e69de29b). No `npm` command; no registry fetch. `packages/` is unchanged by the PR, so one shared build serves both arms.
- `docker` on PATH was a refusing stub for every integration run; its log was never created. No Docker at all.
- Postgres 15.19 (Homebrew), mine: data /private/tmp/g427/pg, socket /private/tmp/g427s (owner-only, 32-byte socket path), `listen_addresses=''`, port 5427 naming the socket file only, TimeZone UTC. Gate 425's recipe: `dblink`, the `secuura_app` role and grants, the 11 `docker/init/0[1-8]*.sql`, then a copy of `scripts/run-migrations.sh` (its error log moved to my scratch) with an empty-host URL plus PGHOST: **applied 60, failed 0, 119 tables**; `secuura_app` rolsuper f, rolbypassrls f. Proof at start: 0 TCP listeners named postgres, socket present. Stopped at 16:49:20Z by `pg_ctl stop -m fast` on its data directory (rc 0); afterwards 0 processes with `-D /private/tmp/g427/pg`, 0 TCP listeners named postgres, no socket file; the socket folder was moved to /private/tmp/g427/s.moved; data kept. I never touched the builder's cluster (pg_c51, already stopped).
- Every output went to /private/tmp/g427 first; copies are in `_work/out`, my tools in `_work/tools`, my attack file in `_work/tools/src`.

## BLUF

- **NO GO, on one finding the change itself introduces (G427-1, Major) and two Medium sentences in the record.** The access check itself is right: on every cell I could build, through the real router on real SQL in both database roles, it does exactly what the STAMP ruled and what the body says the route does.
- **G427-1 (Major): the two new awaits let a hung creation-row write hold the 201 without bound.** With a lock on `action_provenance` held by another session, the head held the version route's 201 for 40.0 s of a 40 s lock, and 9 of 12 connector creates for 40.0 s. Develop answered every one in under 250 ms. Prisma's 5 s transaction timeout does not bound it, and nothing in the request path sets a statement or lock timeout. The row is lost all the same, so the minter is then refused its own document. Smallest change: bound the two awaits (point 4b).
- **The rule holds, cell for cell.** My 8 × 19 table of real-SQL cells equals the STAMP and the READY's table. Of 56 forged callers, 52 are refused at the head (404) where develop answered 201; 3 falsy ids get the unchanged 401. The one admitted shape is a `connector` token carrying the owner's person uuid, which neither token minter can produce. A refusal writes nothing: the hash over every table is unchanged, with no event and no warning. Its answer is byte-identical, headers included, to an unknown id and to another tenant's id. No answer of the create, anchor or by-id read routes changed: 49 GET/anchor cells are equal on both arms, and so are the create route's answers.
- **Platform S's sequence works with no sleep:** originate, watermark, sign-cert, two anchor kicks, then certify. That held in 25 serial chains and 36 concurrent ones, in both roles, and also with every insert slowed by 250 ms. Under that slowed insert, develop's own anchor kick answered 404 and its certify 403. So the awaits fix a race that already bites develop.
- **The builder's figures are re-derived and equal.** Unit jest: head 3848/3848, arm A 3830/3848 with exactly the 18 named reds. Real-SQL file: 8/8 in both roles at the head, and I2 I3 I5 I7 I8 red on arm A. Whole integration config: only those 5 cells differ between the arms, in both roles. tsc rc 0. eslint 0/0 on both arms. Shared vitest 1746/1747 on both arms. docs-fragments OK. Census: 0 existing callers refused. Mutants: all 4 of the builder's that I re-derived die as claimed.
- **G427-2 (Medium):** the cheat fragment says no person of another organisation can version any document any more. That person can still do it: transfer custody to themselves (KS-2380, measured 201), then version through this route (201) and read the child (200). The body names KS-2380 but not that path.
- **G427-3 (Medium):** the body's sentence about `/sign-cert` and `/sign-wallet` is false as written. It also leaves out a real cost of this PR: a connector can no longer version a child it minted through those routes (measured 404 at the head, 201 on develop).
- **Lower findings:** G427-4 (Low): I5 is red on arm A only at its row precondition. G427-5 (Low): 4 of my 14 mutants survive the PR's own suites, 1 is equivalent, and no ks1688 cell pins the licensed failed-write 201. G427-6 (Low): the body carries no Linear ticket URL. G427-7 to G427-12 are Notes.

## Point 1: the rule, cell by cell, from the code at the head

Read whole at the head: `routes/documents.ts` 2649-2838 (the route), 1552-1572 (`callerMayAnchorDocument`), 1578-1612 (the anchor route's use of it), 164-187 (`recordConnectorProvenance`), 120-148 (`checkOnBehalfOf`, `recordOnBehalfOf`), 284-296 (`getUserFromRequest`), 836-856 and 1127-1151 (the create route's row and 201); `services/provenance.ts` 211-252 and 321-334; `db.ts` 110-260 (the GUC proxy: every raw statement in a request runs in ONE Prisma interactive transaction with `set_config`); `packages/shared/src/security/keyRevokePolicy.ts` 140-145 (`isPlatformRole`: string only, ASCII fold).

The check (2722-2724) runs after the tenant-scoped load (2711-2714) and before the type guard (2729), the cycle walk (2736), the save (2789), both provenance writes (2790, 2797) and the event (2810). It calls the anchor route's function itself (`callerMayAnchorDocument`, 1564; the anchor route calls the same symbol at 1608): platform role → allow (1568); no user id → refuse (1569, unreachable here: 2666 answers 401 first); `owner.id` non-empty and `=== userId` → allow (1570); `role === 'connector'` (exact) and `wasCreatedByConnector(document.id, userId)` (an `=`-bound `create`/`create:connector` row for the LOADED row's external id) → allow (1571); else the 2713 body, byte for byte. Only one line of the predicate's file region changed (a JSDoc line, 1562), so the anchor route's decision is unchanged (measured: 49 GET/anchor cells equal on both arms, point 8).

**My table, measured on real SQL through the real router at the head and on develop, as superuser AND as `secuura_app` (`out/atk_*.jsonl`, `table` cells; head/develop, identical in both roles):**

| caller \ source | owned (a person owns; A's row) | owner-less, A's row | owner-less, no row | owner-less, B's row | A-minted child of owned | A-minted child of owner-less | a certification's derived doc (A certified) | a `/sign-wallet` child (A minted) |
|---|---|---|---|---|---|---|---|---|
| the owner (ISSUER_ADMIN, org A) | 201/201 | 404/201 | 404/201 | 404/201 | 201/201 | 404/201 | 404/201 | 404/201 |
| connector A (the creator) | 201/201 | 201/201 | **404**/201 | 404/201 | 201/201 | 201/201 | **404**/201 | **404**/201 |
| connector A claiming org B | 201/201 | 201/201 | 404/201 | 404/201 | 201/201 | 201/201 | 404/201 | 404/201 |
| connector B | 404/201 | 404/201 | 404/201 | 201/201 | 404/201 | 404/201 | 404/201 | 404/201 |
| org A ORG_ADMIN / ISSUER_ADMIN / OWNER role (not owner) | 404/201 | 404/201 | 404/201 | 404/201 | 404/201 | 404/201 | 404/201 | 404/201 |
| org B ISSUER_ADMIN / ORG_ADMIN | 404/201 | 404/201 | 404/201 | 404/201 | 404/201 | 404/201 | 404/201 | 404/201 |
| verified recipient (ISSUER_ADMIN; and role `user` with `documents:write`) | 404/201 | 404/201 | 404/201 | 404/201 | 404/201 | 404/201 | 404/201 | 404/201 |
| SYSTEM_ADMIN, SUPER_ADMIN, system_admin, Super_Admin | 201/201 everywhere | | | | | | | |
| no user id (person or connector role) | 401/401 everywhere | | | | | | | |
| another tenant (connector A; a SYSTEM_ADMIN of that tenant) | 404/404 everywhere | | | | | | | |

**Against the STAMP:** every cell equals its ruling: predicate A, no fourth predicate (U1/U7: the recipient refused); a non-owner of the owning organisation refused (U2); per-document, no lineage walk (U3: a child is judged by its own row); owner-less with no creation row refused (U4); a certification's document refused (U5); another organisation's persons refused (N1); the refusal is the 2713 404 byte for byte (R); a surviving organisation's key is a connector with no row, so refused (T). **The READY's table equals mine.** The one column it does not show is the `/sign-wallet` (and, by code, `/sign-cert`) child: see G427-3.

## Point 2: can anyone the rule refuses still get a new version, or the source's content, through this route?

My own attack file, real router, real create/version/certify/anchor/sign-wallet/transfer routes, real Postgres, both arms, both roles (`out/atk_{atk,atkA}_{super,app}.jsonl`, `forge` cells). **Every forged caller below is 404 at the head in both roles and 201 on develop:**
- role spellings with A's id (role still holding `documents:write`): `Connector`, `CONNECTOR`, ` connector`, `connector `, `connector\0`, `connectoR`, `["connector"]`, an object, 5, null, absent;
- connector ids (other organisation): `' '`, `'   '`, 123, `[A]`, `{id:A}`, true, A upper-cased, A with a trailing or a leading space, A's last character as `_` or `%`, `connector:platform-s:%`, `%`, `_%`, A with every `-` as `_`, A plus 6,000 characters, `connector:api-key` (on A's document); `''`, 0 and null are the 401 (falsy user id, 2666), unchanged;
- a NON-connector role (ISSUER_ADMIN, ORG_ADMIN, user, OWNER, VERIFIER) whose user id equals A's connector id;
- mixed tokens: B carrying `connectorId`/`connector_id` = A; B carrying `user_id`/`sub`/`id` = A; a person carrying `connectorId` = A;
- platform spellings with documents:write: ` SYSTEM_ADMIN`, `SYSTEM_ADMIN `, `SYSTEM ADMIN`, `system-admin`, `SYSTEMADMIN`, `ſuper_admin` (long s), `super_admın` (dotless i), `["SYSTEM_ADMIN"]`, an object, `platform_admin`, `PLATFORM_ADMIN`, `ADMIN`, `admin`, `TENANT_ADMIN`, `ORG_ADMIN`, `ISSUER_ADMIN`.
- Controls at the head: `System_Admin` 201, connector A 201, the owner 201.
- **One forged shape is admitted on both arms:** a token with role `connector` whose user id equals the owner's PERSON uuid is 201 (the owner arm, 1570). Real tokens cannot carry it: both minters spell a connector's user id `connector:${connectorId || 'api-key'}` (`services/auth/src/services/jwt.ts` 289; `services/api-gateway/src/middleware/auth.ts` 633). The anchor route has the same arm. Note G427-8.

**The shared principal.** A key without a connector id is `connector:api-key`. Measured: a document created by such a key in organisation A is versioned (201) and read (200) by another such key in organisation B, on both arms, in both roles. Its width on this route is **every key without its own connector id in the same tenant, of any organisation**; the tenant-scoped load stops it at the tenant. The PR body says so ("share `connector:api-key` within a tenant").

**The primary-key uuid.** `getDocument` tries `external_id` and then the primary key; the check judges the LOADED row (`source.id` = its external id), whose data the child copies. Measured: B addressing A's owner-less and owned documents by their primary keys is 404 at the head (201 on develop); the creator by primary key is 201, the owner by primary key is 201. **No mismatch lets a caller be judged on one document and version another:** the judged row is the copied row, and migration 050 keeps external ids and primary keys disjoint (create's own check at 745-751 and the trigger refuse a `documentUuid` that is another row's primary key). What does differ, pre-existing and on both arms: addressed by primary key, the child's `parent_document_id` column is **NULL** (the save links by external id), its `data.parentDocumentId` is the primary key, and the parent's `version:watermark` row is written under the primary-key string, not the external id (measured). The body's paragraph on this is true; Note G427-9.

**The SQL bindings, on real SQL.** Connector B with its OWN settled creation row versioning A's document: 404 at the head (201 on develop), both roles. The tenant term: a `create:connector` row for A's document naming B, planted in ANOTHER tenant, admits B as **superuser (201)** and not as **secuura_app (404)**: the builder's I6, re-derived. **Can a real writer make such a row?** No path I found: every writer binds the request's tenant and a document id of that tenant (`buildProvenanceRow`; the create route writes only after its save inserted; the version route's id is freshly minted). Measured: a connector of another tenant registering A's `documentUuid` gets 409 and writes no row (`crossTenant documentUuid reuse`). Inherited, named, KS-2382.

**Through another route.** Another organisation's ISSUER_ADMIN calls `POST /:id/transfer-custody` on A's owner-less document naming itself (201), then versions it through THIS route (201) and reads the child (200, the parent's description), at the head in both roles, as on develop. See G427-2.

## Point 3: order and side effects of a refusal
- Code order: above. Before the load the route reads only the request (validation, `checkOnBehalfOf` against the CALLER's organisation, the hash); none of it depends on the source, so an unknown id and a refused id answer identically there too (measured: B sending another organisation's `onBehalfOf` gets the same 403 on a refused document as on an unknown one).
- **No write, no event:** a sha256 over every public table (row count plus an md5 of the sorted row hashes) before and after 27 refused calls (9 callers × 3, both actions, a type-mismatched body, the bare, certification and wallet-child sources): **equal, 0 events, 0 warnings**, both roles at the head. On develop the same calls changed it and emitted 21 events. Control: one allowed version changes the hash.
- **Byte identity:** status, every header except `Date` (`connection, content-length 92, content-type, etag W/"5c-8Satp7UcGUgQ0FXA6hZIIIPkmzE", keep-alive, x-powered-by`) and the body are equal for a refused connector, a refused person, an unknown id and an id that exists in ANOTHER tenant, both roles (`bytes` cells: eqB, eqP, eqOT true).
- **Independent of the source:** a refused caller with a `metadata.documentType` that differs from an existing PASSPORT source gets the identical 404 (the creator's same call: the type guard's 400, the control). My real-SQL cycle cell did not make the walk throw (a self-parent row passed `assertNoCycle` on both arms), so cycle independence rests on the code order, the unit X16 (the cycle mock not even called) and my mutant G6 (point 6).
- **Can a refused caller tell an existing document from an unknown id?** Not by status, header or body. By TIME, slightly: a refused CONNECTOR costs one more query (the provenance lookup). Medians over 40 calls: unknown 3.2 ms, refused connector 4.0 ms, refused person 3.2 ms (superuser); 2.0 / 2.4 / 2.0 ms (secuura_app). The anchor route and the by-id read have the same shape. Note G427-10.
- **Unchanged answers, shown on both arms:** the role-or-scope 403 (`Your role / scope does not permit creating a new version of this document`), the 401 (`Authentication required`) and the other-tenant 404: byte-equal between develop and the head; the 400s for a bad action and a bad hash unchanged.

## Point 4: Platform S's own sequence
- **Serial, no sleep anywhere:** 25 chains of create (alternately with and without `onBehalfOf`) → watermark → sign-cert on the minted child → anchor kick on each child → lineage certify from the last child, one key. Head, both roles: **create 201 ×25, watermark 201 ×25, sign-cert 201 ×25, anchor 202 ×25 and 202 ×25, certify 201 ×25**; develop the same.
- **Concurrent:** 3 rounds of 12 chains at once (Prisma's pool): every create, watermark, sign-cert, first anchor kick and certify as above on both arms; the SECOND anchor kick answered 503 in about half the chains on BOTH arms (17-24 of 36): my harness's anchoring stub is one global flag, so concurrent kicks sometimes reached the refusing port. A harness artefact, equal on both arms; the serial run is the clean one.
- **A slowed insert (a trigger sleeping 250 ms on every `action_provenance` insert):** head, both roles: every step as above, serial ×6 and concurrent ×6. **Develop: the anchor kicks answered 404 (6 of 6 serial) and the certify 403 (6 of 6 serial)**, because the row was not there yet. So the awaits fix a race that already bites develop's anchor and certify routes. The body's I7/I8 claims stand.
- **(a) Is the awaited write complete when the 201 leaves?** Yes: each raw statement runs inside a Prisma interactive transaction (`db.ts` 191-198) and the await resolves after its COMMIT; I8-style reads on a separate superuser connection see it (builder's I7/I8 green on both roles at the head, red on develop with `[]`, re-run by me).
- **(b) A FAILING write:** a NOT VALID check constraint refusing `create:connector` → create and version both **201**, no row, a `logger.warn` each, and the minter is then refused its own child and its own created document (404) and the anchor kick (404). As licensed, and as the body says. **A HUNG write: G427-1.** With `LOCK TABLE action_provenance IN SHARE MODE` held by another session (reads still pass, inserts wait): the head held the version 201 for **12.0 s** of a 12 s lock and for **40.0 s** of a 40 s lock, and 9 of 12 concurrent connector creates for **40.0 s**; develop answered every one in under 250 ms. Prisma's interactive-transaction timeout (5 s default) does not bound it: the expired transaction is only noticed when the blocked INSERT returns (`Transaction API error: A commit cannot be executed on an expired transaction`), so the row is lost too and the minter is refused afterwards (404). There is no `statement_timeout` or `lock_timeout` anywhere in originate's or shared's request path (searched; the only one is the erasure service's own). Three of the 12 creates answered at 2.2 s with no row (Prisma's pool `maxWait`), on develop too. During the lock a person create and an owner's GET answered 500 after 2 s on BOTH arms (pool exhaustion, pre-existing).
- **(c) The create route otherwise:** its answers are unchanged (person create 201 with the same keys, bad hash 400, VERIFIER 403, `documentUuid` replay 201 → 200 → 409 on both arms). Latency of 60 creates on the same database, load1 2.4-4.6: connector p50 2.25 ms head vs 1.75 ms develop (superuser), 2.47 vs 1.75 (secuura_app); p90 4.8 vs 3.1, 4.1 vs 2.3; person creates unchanged within noise (1.6 vs 1.8, 1.7 vs 1.2). About half a millisecond per connector create: the INSERT's round trip, now inside the response.
- **(d) The third caller:** `POST /:id/lifecycle-events` (route at 3160-3161, call at 3240) is unchanged and still not awaited; it writes `lifecycle:<action>`, which `wasCreatedByConnector` does not read (`action IN ('create','create:connector')`, provenance.ts 326), so no version call depends on it.

## Point 5: red first, re-derived (`out/suite_*.json`, `integ_*.json`)
- originate jest WHOLE (load1 3.6 → 12.2 during the runs): **head 253 files, 3848 of 3848; arm A 253 files, 3830 of 3848, 18 failed**: exactly X1-X16, C10, C11 (the builder's figures). X1-X14 fail at the status (A answers 201); X15 at 400, X16 at 422; C10 and C11 at the row check (`false`). All through the real router. No cell that should be red on A is green there.
- **The controls are real controls** (green on both arms): C1-C9 assert answers develop gives; C6 runs the real `isPlatformRole`; C7 is the reference body.
- **The real-SQL file on my database:** head 8 of 8 as superuser and as secuura_app; arm A 3 of 8 in both roles, failing I2, I3, I5, I7, I8: the builder's figures. **But I5 is red on arm A for the wrong reason:** it fails at its PRECONDITION (`expect(await creationRows(own.id)).toEqual([B])`, line 231: `[]`, the create row not yet written on develop), and never reaches B's version of A's document. My settled version of the same cell (`B has its own settled row, versions A ownerless`) is 201 on develop and 404 at the head, so I5's claim is true, but not shown by I5 on arm A. G427-4.
- **Census of the old answer, by program, with a positive control:** I instrumented the route in `mut` (an entry probe before validation and a probe at the check recording file, test, role, user id and which arm admits) and ran originate's whole unit jest (3848 of 3848) and the whole integration config (superuser). Positive control: the new unit file records its 16 refusals. **Existing files that reach the check: unit ks1213 (27 cases), ks1228 (4 of its 7 entries reach the check; 3 stop before the load), ks1508-server-set (9); integration ks1508-planted (2), ks1557-lineage (5), ks695-ask3 (1). Refused: 0.** The callers are the owner, SYSTEM_ADMIN, or a connector admitted by its creation row; in the three unit files that row is a mock bound to the fixture's own document and connector id (`documentId === 'doc-src-1213' && connectorUserId === 'connector:ks1213-conn'`, and the same shape in ks1228 and ks1508), so no existing test passes because its fixture admits a caller the real rule refuses. No existing expectation changed (diff: 0 existing test files touched). The builder's "32 blocks in 8 files" is a static count of source blocks (it includes ks1537's contract text and ks466's malformed id, which never reach the handler); mine counts runtime cases; both find no refused existing caller.
- **The whole integration config, both arms, both roles (34 files, 432 cells each):** superuser head 290 pass / 141 fail / 1 pending, arm A 285 / 146 / 1; secuura_app head 351 / 81, arm A 346 / 86. **Cell by cell, exactly the five ks1688 cells differ (I2, I3, I5, I7, I8), in both roles**; every other file has the same status and failing count on both arms. The both-arm failures are environment: 12 files as superuser (11 failed + ks1557-055-backfill `focused`) and 7 as secuura_app: no `TEST_APP_DATABASE_URL` in the superuser run, no platform database or `platform_document_registry`, loopback-host and port guards that refuse my socket database, a 5 ms clock comparison (ks1612-051 B1), the registry's cross-tenant read on a superuser connection (ks1557-verify-trusts, 1 of 17), and ks1991-registry-backfill's script exit (2 of 23). None touches version, create's provenance row or the predicate. My file counts differ from the builder's (13 and 9; ks1114 1/17 and ks1557-verify 4/17 and 3/17 there): a different database and socket, the same conclusion (equal on both arms).

## Point 6: the mutants
Tool `tools/mut.py` (exact-string edits, each anchor counted 1, applied to `mut` only); runner `tools/runmut.sh`: each mutant compiled first (`tsc --noEmit` rc 0 for all 18; control: a planted `const g427: number = "..."` gives rc 2, TS2322), then originate's whole unit jest, the PR's real-SQL file as superuser and as secuura_app, and my attack file (table, forge, side; plus seq and timing for the five timing mutants), then restored and the sha256 of both files asserted equal to the head's (643b367f57bd..., 397ee90d5cb4...). Outputs `out/mut/`.

**Re-derived from the builder (all KILLED as claimed):**
| mutant | unit killers | PR real-SQL killers (super / app) | my attack |
|---|---|---|---|
| R-M8 SQL document binding neutralised | none | I5 / I5 | 24 cells (connector B and A on others' documents 201) |
| R-M9 SQL connector binding neutralised | none | I2, I5 / I2, I5 | 24 cells |
| R-M12 version await removed | C10 | I8 / I8 | slowed insert: sign-cert 404 ×6, anchors 404 |
| R-M13 create await removed | C11 | I5, I7 / I5, I7 | slowed insert: watermark 404 ×6 |
So M8 and M9 die only on real SQL, as declared; the timing mutants have deterministic unit killers (C10, C11), as declared.

**Mine, 14:**
- **KILLED by the PR's own cells (8):**
  - G1, the platform term dropped: C6 ×3 and 21 more unit cells, plus I4;
  - G2, the owner term inverted: X- and C-cells and 97 unit cells, plus I3;
  - G5, the platform term widened to any `*ADMIN*`: X5-X8, X12 and ks1814 cells, plus I3;
  - G6, the check moved below the cycle walk: X15, X16;
  - G7, the check moved below the event (after the save): X1-X16, plus I2;
  - G8, the refusal body changed to the anchor route's "Document not found": X1-X16, plus I2, I3, I5;
  - G10, the helper keeps the await but returns a resolved promise: C10, C11, plus I5, I7, I8;
  - G12, the create route's await moved after its 201: C11, plus I5, I7.
- **KILLED only incidentally (1):** G11, the helper's catch rethrows (a failed write becomes 500). No ks1688 cell fails the write. It died only through 8 cells of ks597-b-caller-scoped-externalref, whose fake write rejects, and through my failing-write and hung-write cells (500 instead of 201).
- **SURVIVED the PR's suites (4), killed by my attack file:**
  - **G4**, the role compared folded and trimmed (`String(role).trim().toLowerCase() === 'connector'`): no PR cell sends `Connector` or ` connector` with A's id. My `roleSpell` cells give 201 under it.
  - **G9**, a header added to the refusal: X1-X16 compare status and body only. My `bytes` cells catch it.
  - **G14**, the check judged on the request id instead of the loaded row: no PR cell addresses a source by its primary key. My `pkey: A versions own ownerless by pkey` gives 404 under it.
- **SURVIVED everything (1): G13**, the predicate also counting `version:*` rows. No cell anywhere plants a `version:*` row that names a non-creator on the source. Such rows exist in the field: a foreign connector that versioned a document with `onBehalfOf` before this fix left one on the PARENT. Under G13 that connector would regain access to the parent.
- **EQUIVALENT (1): G3**, the owner term's non-empty test dropped. It is unreachable on this route: an empty user id is the 401 at 2666.
- So of 14: 8 killed by the PR's cells, 1 killed incidentally, 4 survived the PR's suites, and 1 is equivalent (G427-5).

## Point 7: the PR body and the fragments, sentence by sentence
Body: raw JSON (`out/pr_start_body.md`, 132 lines). Fragments: read whole at the head.
- **Title:** "Refs KS-1688: POST /api/documents/:id/version answers only the source's owner, its creating connector or a platform administrator". It names the route and uses Refs, with no closing word. No at-sign in the title, body or either fragment (count 0). No person is named. The card id `secuura-ks1688-ask-stuart-platform-s-version-1020` carries a first name, as the brief required it to be cited (G427-11).
- **What this changes (lines 3-5):** true at the head. Every line number checked: 2670-2675, 2711-2714, 2761-2762, 2772, 2768, 1564-1572, 2715-2724, 2729, 2736, 2789, 2790, 2797, 2810, 847.
- **Ruling (9-11):** true. Both cards' choice, time and label (names bracketed) match `decision_queue.sh show`. Nothing says KS-1688 was held or blocked on a question: it says the card's condition was an answer, and that the answer is on the ticket. Nothing says the merge case is handled: "Ruled and NOT built here", with the consequence in plain words and the second card named as a separate decision. The 0-file search is re-derived (0 files; control `wasCreatedByConnector` 34 files at the head).
- **The rule as built and the table (15-30):** true; the table equals mine. Cosmetic: "caller (past 2665)" should read past 2670, the role check (G427-11).
- **Before and after (33-36):** true. That includes "No other line of the create route changed" (diff: one line, 847) and the third caller at 3240 in lifecycle-events (route 3160-3161).
- **Who can no longer version what (40-45):** each bullet is true of this route's own decision. Checked: the recipient (0 of 32 static and 0 refused in my dynamic census; create 694-695), the colleague, owner-less with no row, the certification (certifications.ts 832 and 786-796; the derived row is stored with a NULL owner, measured), the child another key minted, jwt.ts 289 and gateway 633. **Missing:** a child the connector itself minted through `/sign-cert` or `/sign-wallet` (G427-3).
- **What Platform S keeps (47):** true (point 4).
- **The timing change (51):** true. The cited sleeps exist (ks1557-lineage 142; ks695-ask3 194, 196, 198), and "a change to the timing ... not to any answer" holds for every answer I compared. **But it omits the unbounded case (G427-1).** "The two awaits remove the race" is true for a slow write. A HUNG write holds the 201.
- **Residue (53):** true, measured: a failed write gives 201 with no row, and the minter is then refused to version (404) and to anchor (404). One nuance: an owned document created with `onBehalfOf` also has the fire-and-forget `create` row naming the connector. If that row lands, the minter keeps access, so "that document can then not be versioned" holds when both rows are lost.
- **Not settled (57-60):** true. 1244 is the GET's creating-connector arm. 055's lines 178-181 insert for eligible candidates, and eligibility (138-165) needs the parent's own `version:%` row naming the child's `versionedById`, a connector principal; documents.ts 138 writes that row only with `onBehalfOf`. I6 is re-derived. The shared principal is true (measured).
- **NOT IN THIS PR (64-68): the sentences about other routes, each read at the head:**
  - sign-cert at 3347, its load at 3387, its 404 at 3389: TRUE.
  - sign-wallet at 3621, its load at 3663, its 404 at 3665: TRUE.
  - "a search of each handler finds no `callerMay`, owner or `wasCreatedByConnector` term": TRUE in substance. Each handler copies `owner: source.owner` (3523, 3724) but has no owner check.
  - "neither writes a creation row": TRUE. The only `recordConnectorProvenance` calls are 847, 2797 and 3240.
  - "**so a creation-row gate there would refuse every caller but owners and platform administrators**": **FALSE as written** (G427-3). A gate on those routes judges their SOURCE, and a connector-created source carries its creation row (847), so the creating connector would be admitted.
  - transfer-custody at 2180, its load at 2440, its 404 at 2442: TRUE. It is silent on what the route hands a refused caller (G427-2).
  - The tickets KS-2380, KS-2381 and KS-2382: as the STAMP names them; I did not read them on Linear.
- **Test Evidence (72-118):**
  - Touched: true.
  - Ran: every figure is re-derived and equal (point 5, point 8).
  - "On real SQL, I2, I3 and I5 (201 on develop)": false for I5 (G427-4).
  - Mutants: true for the 4 I re-ran. I did not re-run M1-M7, M10 and M11; my G-mutants cover their ground (G7, G8, G1, G2, G5).
  - The hook verdict is quoted verbatim, with its "NOT a pass" line, and it equals the builder's push log. "leg 16: originate's test files type-check, 353 files, 0 errors" equals the push log (`typecheck-tests: originate (tsconfig.test.json): tsc examined 353 files`). The project CLAUDE.md's leg-16 list omits originate, but `scripts/typecheck-tests/baseline-originate.txt` exists, so the body is right and the CLAUDE.md is stale.
  - NOT run: complete for what the builder ran.
  - Migrations and config: none (0 diff lines).
- **No Linear ticket URL** anywhere in the body (G427-6).
- **The cheat fragment:**
  - "What to know": true.
  - "Unchanged ... every other route's answers": true as measured (point 8).
  - "Who can no longer version what. Another connector, and any person of another organisation, on any document": **overstated** (G427-2, the custody path; and pre-fix foreign children, which the flow fragment's Limits names).
  - "the certify route writes no creation row for it": true.
  - "What Platform S keeps": true.
  - "Timing": true, but it omits the hung case (G427-1).
- **The flow fragment:**
  - "What this changes", "The rulings" and "Untouched": true.
  - The figures under "What proves it": equal, except that "the three refusal cells ... fail" on arm A includes I5, which fails at its precondition (G427-4).
  - "13, each killed by named cells": true for the 4 I re-ran.
  - "Limits": true, and it names sign-cert, sign-wallet and transfer-custody as unchanged.

## Point 8: the unchanged guarantees and the evidence
- **Diff by path:** exactly the five files. One product file (`documents.ts` +24 -9), no migration, nothing outside originate and the two fragments. **Every changed line of documents.ts, accounted for:**
  - 168-187: the helper's comment and its body. It now returns its promise; the arrow's braces were added, with no change in what it logs.
  - 847: the create route's only changed line, the `await`.
  - 1562: one JSDoc line.
  - 2715-2724: the check and its comment.
  - 2797: the `await`.
  - No other hunk (`git diff` shows 4 hunks).
- **The by-id read (PR 2297) and the anchor route: no answer differs.** 7 callers (owner, connector A, connector B, another organisation's ISSUER_ADMIN, the verified recipient, SYSTEM_ADMIN, the owning organisation's ORG_ADMIN) × 7 sources, GET and anchor kick, are equal between develop and the head in both roles (49 of 49). The predicate function is the same symbol at 1564, called by both routes. Its body is unchanged; only its JSDoc gained a line.
- originate `tsc --noEmit`: rc 0 on head and arm A (control rc 2). eslint per changed file, run from originate's own folder: 0 errors and 0 warnings on all three files, head and arm A; on develop `documents.ts` 0/0 and the two new files are absent. A planted control gives 2 errors and 2 warnings on every arm.
- `packages/shared` vitest WHOLE, run from its own folder: **1747 tests, 1746 pass on head AND develop**. The one failure is the same cell on both: "verifyMessageSignature (CIP-8/CIP-30) — KS-278 accepts a valid wallet signature over the message". (A first run with `--root` loaded only 1024 tests; it is void and kept as `*.void-root.json`.)
- `node scripts/docs-fragments.mjs check`: **OK**, rc 0. 325 new per page at the head, 324 on develop. The two ADVISORY lines are byte-identical on both.
- **Commit fields:** author and committer are both `kksecura <kamil.kreiser@secuura.ai>`, 2026-11-29T15:36:33Z (+11:00 local 02:36:33). Develop's last 20 commits: author `kksecura <kamil.kreiser@secuura.ai>`, committer `GitHub <noreply@github.com>` (squash merges). The name and email match. The committer differs as any branch commit's does. A note, not a blocker.
- **Hook legs 3, 4, 8** (`scripts/preflight/preflight.sh` 347, 369, 553):
  - leg 3 sends UNAUTHENTICATED requests and wants 401/403. This route's 401 is unchanged and decided before anything this commit added.
  - leg 4 wants each spec path to route.
  - leg 8 compares the two served spec files.
  - None could exercise who may version a source, or the timing of a row.
- **The declared deviation (the anchor kick only in the real-SQL file):**
  - The unit file is hermetic as claimed: a fetch guard refuses every address but the in-process server, and each cell asserts that it was never asked; it names no anchoring key. It passed in both whole-suite runs, ks1293's manifest check included.
  - Nothing is lost by the move. I1 does the kick on real SQL (202, 202). My 25 serial chains do it twice per chain with no sleep (202 ×50), and under a slowed insert (202 at the head; 404 on develop).

## The two open cards, for Wednesday and Kam (what the code does today; no recommendation)
- **The designated recipient (card secuura-ks1688-recipient-may-version-1130, open).** The head refuses a person whose verified email is a document's `recipientEmail` when they try to make a new version, whatever write role or scope they hold. That covers owned and owner-less sources, children and every other source kind: measured 404 at the head and 201 on develop, in both database roles, for a recipient holding ISSUER_ADMIN and for one holding only the `documents:write` scope. Their reading is unchanged: the by-id read still admits a verified recipient on an owned document, and the 49 read and anchor cells are equal on both arms. Who is affected: such a person calling this route directly. No existing test or originate code path versions as a recipient (0 refused existing callers in my dynamic census). The ticket's comment says a recipient's signing on Platform S goes under the owner's key. How many such people exist on either box is unmeasured.
- **Merging before the receiving end exists (card secuura-ks1688-merge-gate-before-receiving-end-1130, open).** K has no code that receives a "transfer issuer" call: 0 files at the head, against 34 for a known function. After a Platform S organisation merge, the surviving organisation's key is a connector with no creation row on the dissolved organisation's documents. On this route it gets the same 404 as any other connector (measured: connector B on A's documents, every source kind). The anchor route already refuses that key on develop. If the check does not merge, the gap stays open on develop: any caller with a write role or the scope in a tenant, people of other organisations and other connectors included, gets 201 on every source kind, and a copy of the source's data (all measured on develop). Neither outcome depends on anything else in this pull request.

## Findings
### G427-1 (Major; introduced by this PR): a hung creation-row write holds the create and version routes' 201 without bound
- **Found:** `routes/documents.ts` 847 and 2797 now `await recordConnectorProvenance(...)`; 174-187 returns `recordActionProvenance(...)` (`services/provenance.ts` 233-252). In single-tenant mode that INSERT runs inside a Prisma interactive transaction (`db.ts` 191-198). In multi-tenant mode it goes through `queryWithTenantGuc` (`packages/shared/src/db/tenant-guc.ts` 178-205: BEGIN, set_config, query, COMMIT). Neither sets a statement or lock timeout. Searched originate's and shared's sources and the migrations: the only `statement_timeout` is the erasure service's own.
- **Tested** (`out/atk_*_hung_super.jsonl`, `timing` cells):
  - Another session held `LOCK TABLE action_provenance IN SHARE MODE`, which lets reads through and makes inserts wait. At the head the version route's 201 arrived at 12,009 ms of a 12 s lock and at 40,013 ms of a 40 s lock, and 9 of 12 concurrent connector creates arrived at 40.0 s; both roles for the 12 s lock, superuser for the 40 s one.
  - Develop answered the same calls in 4-249 ms.
  - Prisma's interactive-transaction timeout (5 s default) did not bound it. The expired transaction surfaces only when the blocked INSERT returns ("A commit cannot be executed on an expired transaction").
  - The row is then lost, and the minter is refused its child (404) and its created document (404). Three creates got Prisma's pool `maxWait` (2.2 s) and also lost their row; develop behaves the same way there.
  - During the lock a person create and an owner GET answered 500 after 2 s on BOTH arms (pool exhaustion, pre-existing).
  - Controls: with no lock, the same calls answer in 2-5 ms; with a write that FAILS, 201 at once (licensed).
- **Reach:** no runtime code in originate takes such a lock (searched). A migration or admin statement on `action_provenance` that takes SHARE or stronger (a non-concurrent `CREATE INDEX`, `ALTER TABLE`, `VACUUM FULL`), or a database stall, now holds every connector create and version for its whole duration, instead of only losing rows as develop does. Platform S then times out and retries. A retried `/version` mints a second child, because the first was already saved.
- **Smallest change:** bound the awaited write in `recordConnectorProvenance`. For example, `Promise.race` it against a timer of about 2 s that resolves and warns. Or put `SET LOCAL lock_timeout` / `statement_timeout` in the INSERT's transaction. Keep "a failed or timed-out write still warns and still answers 201". Add one real-SQL cell holding a SHARE lock that asserts the 201 arrives within the bound. Have the body and the Timing fragment name the bound and say that a timed-out write is a lost row (the residue).

### G427-2 (Medium; the cheat fragment, and the body by omission): a refused caller can still get a new version, and the source's content, through this route after a custody transfer
- **Found:** the cheat fragment, "Who can no longer version what. Another connector, and any person of another organisation, on any document." `POST /:id/transfer-custody` (`routes/documents.ts` 2179-2560) checks a role (`DOCUMENT_WRITE_ROLES`) or the scope `documents:transfer-custody` (2193) and that the document is in the tenant (2440-2443). It then makes the named holder the owner. It does not ask whether the caller may act on the document.
- **Tested** (`extra` cells, both arms, both roles): another organisation's ISSUER_ADMIN transfers A's owner-less document to itself (201), versions it through THIS route (201, now as owner) and reads the child (200, carrying the source's `description`).
- **Why Medium and not counted as a Blocker against this head:** the commission's severity rule's Blocker test is literally met by this two-call chain. But the path is pre-existing, it is the other half of G425-1, and the STAMP put `/transfer-custody` OUT of this PR knowingly, under KS-2380. Nothing in this PR makes it worse. It is a sentence that overstates who loses access, so at least Medium.
- **Smallest change:** in the body's NOT IN THIS PR line for transfer-custody and in the cheat fragment, say plainly that a holder of a document-write role (or of the transfer-custody scope) can make itself the owner through `/transfer-custody` and then version the document here, until KS-2380.

### G427-3 (Medium; the body): a false sentence about `/sign-cert` and `/sign-wallet`, and a cost of this PR left unstated
- **Found:** body line 64, "neither writes a creation row ..., so a creation-row gate there would refuse every caller but owners and platform administrators". A gate on those routes would judge their SOURCE. A connector-created source carries its `create:connector` row (847), so the creating connector would be admitted. The sentence is false as written. What IS true is that the children those routes mint carry no creation row (the only writers are 847, 2797 and 3240). So, **with this PR, a connector can no longer version a child it minted through `/sign-wallet` or `/sign-cert`**. That cost is not in "Who can no longer version what".
- **Tested:** connector A's `/sign-wallet` child of its own owner-less document: A's `/version` on it is 404 at the head and 201 on develop, both roles. A's anchor kick on it is 404 on both arms, which is pre-existing. `/sign-cert` was read from code, not run (it calls the auth service).
- **Smallest change:** rewrite the sentence to say what the routes do. Add one bullet to the costs: a connector cannot version a child it minted through `/sign-cert` or `/sign-wallet` (no creation row, KS-1693); a person who owns the source keeps doing so. On Platform S, the ticket's comment lists the routes S calls with an id, and neither is among them.

### G427-4 (Low; tests and the Test Evidence): I5 is red on arm A only at its precondition
- **Found:** the integration file at 228-235. On develop, `creationRows(own.id)` (231) reads `[]` because the create's row is not yet written, so I5 fails before B ever versions A's document. The body's "On real SQL, I2, I3 and I5 (201 on develop)" is false for I5. On arm A, I5 shows the race (I7's subject), not the refusal.
- **Tested:** my settled form of the cell gives 201 on develop and 404 at the head, both roles. The claim behind I5 is true; I5 does not show it on arm A.
- **Smallest change:** let I5 wait for (poll) B's row before asserting it, or create B's document in `beforeAll` with a settle; re-run arm A; correct the sentence.

### G427-5 (Low; suite only): unpinned shapes
- G4 (role folded or trimmed), G9 (a header on the refusal) and G14 (judged on the request id) survive the PR's cells. G13 (a `version:*` row counted as creation) survives everything. No ks1688 cell makes the row write fail, so the licensed "a failed write still answers 201" is pinned only incidentally (G11 dies in ks597 cells).
- The code at the head is right on all of these, as measured.
- **Ask (tests only):**
  - unit cells for a `Connector` / ` connector` role holding A's id, for the refusal's headers equalling the unknown answer's, and for the creator addressing its source by primary key;
  - a real-SQL cell that plants a `version:watermark` row naming B on A's document and expects 404;
  - a unit cell whose provenance write rejects and asserts 201, one warn and no row.

### G427-6 (Low; the body): no Linear ticket URL
- The project's CLAUDE.md: "Every PR summary/description MUST include the Linear ticket URL". PR 2296 and PR 2297 carried one (1 each); PR 2298 has none (0). Smallest change: add it.

### G427-7 (Note): both-arm environment failures differ from the builder's counts
- Mine: 12 files as superuser (11 failed plus 1 `focused`) and 7 as secuura_app. The builder's: 13 and 9, with ks1114 1/17 and ks1557-verify 4/17 and 3/17 failing there.
- A different database and socket. Each failure is equal on both arms, so the conclusion is the same.

### G427-8 (Note): a `connector` token carrying a person's uuid passes the owner arm
- 201 on both arms, here and on the anchor route. Neither minter can produce it (jwt.ts 289; gateway auth.ts 633 prefix `connector:`).

### G427-9 (Note; pre-existing): a source addressed by its primary key
- The child is saved with a NULL `parent_document_id`, and the parent's `version:*` row is written under the primary-key string. Measured on both arms.
- The access decision is not affected: the row judged is the row copied.

### G427-10 (Note): a refused connector costs one provenance query more than an unknown id
- About 0.4-0.9 ms at the median. Status, headers and body are identical. The anchor route and the by-id read share the shape.

### G427-11 (Note): small record items
- "caller (past 2665)" should read past 2670.
- The card id cited in the body and both fragments carries a person's first name; that is the store's id.
- The cheat's "Another connector ... on any document" also has the pre-fix-foreign-children exception, which the flow names.
- The project CLAUDE.md's leg-16 list is stale (it omits originate, which has a baseline).

### G427-12 (Note): mutant G3 is equivalent
- An empty user id never reaches the predicate on this route.

## NOT TESTED
- Any box, gateway, real JWT from auth, Platform S's own calls, the real data on either box, any deploy. No extranet call, no Linear read or write, no GitHub write.
- `/sign-cert` on real SQL (it calls the auth service); read from code only.
- Multi-tenancy mode (`MULTI_TENANCY_ENABLED=true`) and the platform pool; the hung write there was read from code (`queryWithTenantGuc`), not run.
- A real-SQL lineage cycle: my self-parent row did not make `assertNoCycle` throw. Order rests on the code, X16 and G6.
- The builder's M1-M7, M10 and M11 (my G1, G2, G5-G8 cover their ground) and M4a/M4b.
- `/transfer-custody` by a connector holding the transfer scope (read from code); only the ISSUER_ADMIN path was run.
- The four platform suites (Schemathesis, Akto, Playwright, k6), preflight legs 3, 4 and 8, and the push hook (I pushed nothing).
- KS-1688 on Linear (Wednesday's read of the ticket, and the builder's whole read, were not repeated); KS-2380, KS-2381 and KS-2382 (names only).
- The hung write as secuura_app for the 40 s lock (12 s run in both roles).

## Process disclosures
- **Files:** I wrote only under this gate folder (the `_work/` clone and worktrees, `_work/out`, `_work/tools`) and under /private/tmp/g427. The builder's trees, its record, the vault and other gates' folders were only read. My attack file is in `_work/atk` and `_work/atkA` (and it was moved out of `_work/mut` after each mutant); `_work/a` holds only the PR's two test files over develop. No push, no comment, no Linear, no extranet, no Docker (a refusing stub was on PATH and was never called).
- **Postgres:** selected and stopped by its data directory only (above).
- **GitHub:** read-only as kksecura (`gh auth status`), PR bodies as raw JSON through urllib, at 15:56:52Z and 16:47:30Z.
- **Slips, each named:**
  - One shell command for the shared vitest run carried a no-op `(cd "$S" 2>/dev/null; true)` subshell. It changed no folder that persisted, but it is a `cd` word against the commission's rule, and it discarded stderr. That `--root` run is VOID (1024 tests) and was re-run from the package folder through a python subprocess `cwd`.
  - My first mutant batch did not run (the runner lacked its exec bit): 0 mutants applied, log kept as `allmut.void-noexec.txt`.
  - Two background waiter loops matched their own command line in `pgrep` and were stopped with TaskStop.
  - My first attack-file runs failed to compile (an unused constant) and on a non-Latin-1 header; both were fixed before any counted run.
  - The anchoring stub in my attack file is one global flag, so about half the concurrent second anchor kicks hit the refusing port (503) on both arms. That is named in point 4 and not used as evidence.
  - My real-SQL cycle cell made no cycle the walk detects; it is named in point 3 and NOT TESTED.

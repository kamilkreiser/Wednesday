PR 2297: NO GO (at head 6c4e93b4b95776216ac9a9c15eac04bdf2699253; full, tier 1)

# QA GATE 425, full, tier 1: PR 2297, KS-1695 gap 2 (who may open a document that has no recorded owner)

Gate: claude-opus-5-5, findings only. Started 2026-11-29T11:33:15Z, finished about 12:15Z (times from `date -u`).

**PR state**
- Start (11:34:03Z, gh as kksecura, raw JSON through urllib): OPEN, not draft, not merged, head 6c4e93b4b957…, base develop 5e6f287b591a… (develop's ref read equal in the same run), 1 commit, 7 files, +552 -4, mergeable true, body 15266 characters (15275 bytes, sha16 16ca5b337aee2755, 159 lines), last updated 11:23:15Z.
- End (12:10:25Z): every figure the same; the body is byte-identical (`cmp`).
- The commit's parent is develop's tip 5e6f287b591a; its tree is 6b23baefff6f (the builder's figure). `git diff --stat 5e6f287b591a 6c4e93b4b957` lists exactly the seven files: one product file (`routes/documents.ts` +16), four originate test files, the two fragments. No migration, nothing outside originate and the fragment pair.

**My setup**
- `_work/repo`: a `--no-local` clone of the builder's `s-c49-base`; the head object was in it (reachable from its branch ref) and equals the GitHub head. Worktrees: `head` (6c4e93b4), `dev` (5e6f287b), `a` (develop plus the PR's four test files; the two it replaces kept at /private/tmp/g425/armA_orig), `mut` (mutants), `atk` and `atkA` (my own real-SQL attack file on head and on develop).
- Install: `cp -c` clone copies of root `node_modules`, `packages/shared/{node_modules,dist}` and `services/originate/node_modules` (with the generated prisma client) from the builder's `s-c49-fix`, after checking the root lock blob ff1da2f213ce is equal in the head, develop and the donor (sha256 7518b1db… equal). The `@secuura/*` links are relative, so each tree uses its own sources. No `npm` command ran; no registry fetch.
- Every run: `docker` on PATH was a recording stub that refuses; its log was never created, so nothing called it. No Docker at all.
- Postgres 15.19 (Homebrew), my own: data /private/tmp/g425/pg, socket /private/tmp/g425/s (34-byte socket path), `listen_addresses=''`, TimeZone UTC, trust auth on the owner-only socket. Stopped at 12:10:29Z by `pg_ctl stop` (rc 0); no process on that data directory afterwards; socket folder moved to s.moved. A first attempt (dblink, below) was stopped and moved aside as pg.try1.
- Every output went to /private/tmp/g425/out first; copies are in `_work/out` and my tools in `_work/tools`.

## BLUF

- **NO GO, on one finding that this PR did not create.** The 16 lines do what the PR says, cell for cell, on every forged caller I could build (65 of them, through the real router on real SQL). But two WRITE routes that load a document without any reader check let the very callers the ruled option refuses read an owner-less document through this route anyway (**G425-1, Blocker by the severity rule**):
  - **another connector** with `documents:write` calls `POST /api/documents/<id>/version` on the owner-less document, receives a child that carries the parent's whole `data` blob (title, description, the parent's `data.contentHash`, recipient email…) and a `create:connector` row naming itself, then reads the child through `GET /api/documents/:id`: **200, parent's description and hash, measured on real SQL at the head** (secuura_app and superuser);
  - **an ISSUER_ADMIN or ORG_ADMIN person** (or a connector holding `documents:transfer-custody`) calls `POST /api/documents/<id>/transfer-custody` naming itself, becomes the owner, then reads it: **201, then 200, measured at the head**.
  Both routes behave the same on develop, and both also defeat the cloak on OWNED documents (read from code). They are outside Wednesday's S2 scope ("no change to who can WRITE"), so the next step is a scope decision, not just a build (see G425-1).
- **Everything the code itself claims holds.** My table from the code equals the READY's and the option text in every cell, with U1 and U2 as declared. No owned-row answer differs between develop and the head. A refused reader causes no reconcile, no creation-provenance read, no users read and no write (whole-database hash, with a write as control), and its 404 is byte-identical to an unknown id **and** to another tenant's id, headers included (only `Date` differs).
- **The four integration cells the builder could not run: RUN, with no Docker** (point 6). The stack's init SQL plus all 60 migrations into ONE database gives the schema they expect. Head: 4 of 4, as superuser and as secuura_app. Arm A: I2 and I3 red (200), I1 and I4 green, on both roles. The whole integration suite on that database: 424 cells on each arm, 299/301 pass, and exactly I2 and I3 differ.
- **The builder's figures re-derived and confirmed:** develop 251 files 3770/3770; arm A 252 files 3796/3819 with exactly the 23 named reds, each red because develop answers 200; head 3819/3819; 27 controls green on A; tsc rc 0; eslint 0/0 on both arms (a planted control fires: 2 errors); shared vitest 1746/1747, the same KS-278 wallet-signature cell on develop; docs-fragments `OK` with byte-identical ADVISORY lines.
- **Other findings:** G425-2 (Medium): the body and both fragments say the list hides owner-less rows from everyone but platform administrators; it lists them to a verified designated recipient and to a token with no userId (measured). G425-3 (Low): five of my 17 mutants survive the unit suite, two of them dropping a binding of the provenance SQL. G425-4 (Low): the provenance predicate has no tenant term; a row in another tenant admits when originate connects as an RLS-bypassing owner (measured). G425-5 to G425-7: Notes.

## Point 1: the rule, cell by cell, from the code at the head

Read: `routes/documents.ts` 1159-1318 whole at the head; `isPlatformRole` (`packages/shared/src/security/keyRevokePolicy.ts` 140-145); `wasCreatedByConnector` (`services/provenance.ts` 321-334); `documentRepo.ts` 170-200 (`owner.id = owner_user_id || issuer_user_id || ''`); `middleware/auth.ts` 82-136; db.ts's raw-SQL proxy 178-205 (the provenance query runs under the request's tenant GUC).

The new block (1255-1261) runs only when `!document.owner?.id && !isAdmin`. Inside it the caller is admitted only if `userRole === 'connector'` (exact string), `typeof userId === 'string' && userId.length > 0`, and `wasCreatedByConnector(document.id, userId)`: `SELECT 1 FROM action_provenance WHERE document_id = $1 AND action IN ('create', 'create:connector') AND connector_id = $2 LIMIT 1`, parameter-bound equality (no LIKE), no tenant term (RLS supplies it on a secuura_app connection), errors swallowed to false.

| caller (head) | A: owner-less, creation row names it | B: names another connector | C: no creation row | D: owned | changed vs develop? |
|---|---|---|---|---|---|
| creating connector (role exactly `connector`) | ALLOW | (is "another connector") | **REFUSE** | ALLOW (1240) | C changed |
| another connector | **REFUSE** | **REFUSE** | **REFUSE** | REFUSE | A, B, C changed |
| connector role spelled otherwise (`Connector`, ` connector`, array…) holding A's id | **REFUSE** | **REFUSE** | **REFUSE** | REFUSE unless owner (1240 is exact too) | A, B, C changed |
| platform admin (`isPlatformRole`: SYSTEM_ADMIN / SUPER_ADMIN, any ASCII case, string only) | ALLOW | ALLOW | ALLOW | ALLOW | none |
| ORG_ADMIN, ISSUER_ADMIN, ADMIN, platform_admin, TENANT_ADMIN, any other role | **REFUSE** | **REFUSE** | **REFUSE** | owner only | A, B, C changed |
| ordinary user, same or other organisation | **REFUSE** | **REFUSE** | **REFUSE** | owner only | A, B, C changed |
| verified designated recipient | **REFUSE**, no users read | **REFUSE** | **REFUSE** | ALLOW | A, B, C changed |
| signed token with no userId (any non-platform role, connector included) | **REFUSE** | **REFUSE** | **REFUSE** | 200 (U3, unchanged) | A, B, C changed |
| anonymous | 401 | 401 | 401 | 401 | none |
| another tenant (non-admin) | 404 at the tenant-scoped lookup | 404 | 404 | 404 | none |
| platform admin via the registry fallback (1190-1218) | ALLOW | ALLOW | ALLOW | ALLOW | none; a non-admin never reaches it (`isAdmin` gate, and my `mix:creator-from-other-tenant-token` cell: 404 on both arms) |

**Against the option text** ("Only the connector that created a record, plus platform administrators, can open these records. No person in the tenant can, administrators included, unless they are a platform administrator"): every cell matches, with the two declared cases: a connector-issued certification row or certify-minted child has no creation row, so its issuer is refused (U1, strict as STAMPed); keys without a connector id share `connector:api-key` (U2, measured: a row naming `connector:api-key` admits any such key, `plant:shared-principal-other-key` 200). One undeclared, harmless shape: two creation rows naming different connectors admit both (`plant:second-creation-row-B`, planted; no writer makes that). **The READY's table equals mine.** The exceptions are the write-route paths of G425-1, which are not in this block.

**Column D whole.** The block is skipped whenever `document.owner?.id` is truthy, and the diff adds nothing else to the route, so no owned-row answer can differ. Measured: K5's seven callers green on both arms; my dynamic probe (below) shows no other test reaches the block.

## Point 2: can anyone the rule refuses still read through this route? (`tools`: g425-attack.integration.test.ts; outputs `out/atk_*.jsonl`, `out/atk_table.txt`)

My own file, real router, real create route, real Postgres, run on the head (`atk`) and on develop (`atkA`), each as superuser and as secuura_app; repeated once, every status identical. All of these are **404 at the head on both roles and 200 on develop**:
- connector ids: `''`, `' '`, `%`, `_%`, `connector:platform-s:%`, A's id with its last character as `_`, A's id upper-cased, with a trailing space, with a leading space, with a NUL appended (Postgres errors, the predicate answers false), and non-strings: 123, `[A]`, `{id:A}`, true, null, absent;
- role spellings with A's id: `Connector`, `CONNECTOR`, ` connector`, `connector `, `["connector"]`, an object;
- platform spellings with a person: ` SYSTEM_ADMIN`, `SYSTEM_ADMIN `, `SYSTEM ADMIN`, `system-admin`, `SYSTEMADMIN`, `ſuper_admin` (long s), `super_admın` (dotless i), `["SYSTEM_ADMIN"]`, an object, 5, absent, `platform_admin`, `PLATFORM_ADMIN`, `Platform_Admin`, `ADMIN`, `admin`, `ORG_ADMIN`, `org_admin`, `ISSUER_ADMIN`, `TENANT_ADMIN`, `OWNER`, `user`;
- mixed identities: a person role with A's id as userId; ISSUER_ADMIN with A's id; a person carrying `connectorId`/`connector_id` = A; a connector carrying a person's uuid; connector B carrying `user_id`, `sub`, `connectorId` and `id` = A;
- planted rows: B owns a different document only; a row for A's id with action `certify`, `version:watermark`, `CREATE`, `create `, `Create:Connector`, `create:connector `, `lifecycle:create`, `anchor`; an empty `connector_id` row read with an empty id.
- Controls: `System_Admin` 200 (any ASCII case, as the rule says); the creator and SYSTEM_ADMIN 200 on both arms.
- A 100,000-character id answered 431 on both arms (Node's header limit in my harness): it never reached the route. Not a finding.

**The provenance lookup.** It binds the document id and the caller id by `=`; wildcards are inert (measured above). It binds the tenant only through RLS: a creation row for A's document id planted in ANOTHER tenant naming B admits B as superuser (200) and is refused as secuura_app (404) (G425-4). An action other than the two is never admitted. A throw answers false (N12 and my NUL cell) and **is not logged** (`provenance.ts` 331-333: `catch { return false; }`) (G425-6).

## Point 3: order and side effects
- Code order at the head: cloak 1232-1245, new block 1255-1261, reconcile 1268, `getCreationProvenance` 1281. A refused non-connector makes one `getDocument` (the same call an unknown id makes) and nothing else; a refused connector adds the one provenance query the rule needs. `callerEmailIsVerified` runs only when `cloaked`, which is false for these rows (N5: 0 users reads).
- Mutants of mine moving the block below the reconcile (G9) or below `getCreationProvenance` (G11), or dropping its `return` (G8): each KILLED by N11 (G8 by 24 cells).
- **No write:** a sha256 over every public table (row count plus md5 of rows) before and after 20 refused reads (ISSUER_ADMIN, connector B, empty id, platform_admin): unchanged on both roles; a create afterwards changes it (control).
- **Byte identity, headers included:** for a refused person and a refused connector, the 404's status, every header except `Date` (`connection, content-length, content-type, etag, keep-alive, x-powered-by`) and body equal those for an unknown id and for an id in another tenant (`bytes:*` cells, true on both roles at the head). Nothing in the response tells a refused reader that an owner-less document exists. Timing is not measured: a refused connector costs one more query than an unknown id.

## Point 4: red first, re-derived (`out/jest_dev.json`, `jest_a.json`, `jest_head.json`; load1 5 to 15)
- develop: 251 files, 3770 of 3770. Arm A: 252 files, 3796 of 3819, 23 failed. Head: 252 files, 3819 of 3819. Each figure equals the READY.
- The 23 on A are exactly N1, N2, N3 ×4, N4 ×4, N5 ×2, N6, N7 ×2, N8a, N8b, N9, N10, N11, N12, N13 and ks2275 R6. Each fails at its status line with "Expected 404, Received 200" (N10 at its `toEqual`, because develop answers 200). All are behavioural through the real router. All 27 K cells pass on A. No cell that should be red on A is green there.
- **The controls are real controls:** K1/K2/K3/K5/K7/K8 assert answers develop gives; K4 is killed by M4/G5-type mutants; K6 goes through the real `authenticate`.
- **Census of the old answer, by program with a positive control:** I instrumented the head's block in `mut` with a probe that records the test file and name on every owner-less read reaching it, then ran originate's whole jest (3819 of 3819). Only two files reach it: the new unit file (all its owner-less cells) and **ks2275 R6** (the positive control). No other unit test reads an owner-less document through this route, so none passes because its fixture misses the block. On the integration side, the whole suite on both arms differs in exactly I2 and I3.

## Point 5: mutants
- **M6, re-derived.** Writers of `action_provenance`: originate's `buildProvenanceRow` (`connectorId || null`, 218), anchoring's flat-anchor writer (`action: 'anchor'`, `connectorId || null`), migration 055 (`connector_id = metadata->>'versionedById'`, only where it is `LIKE 'connector:%'`), and the GDPR updates, which blank email, display name and hash only. No code path writes an empty `connector_id`; a restore restores what these wrote. **M6 is equivalent against every writer in the repository, and the body's sentence is true** (it says "no originate writer"; no writer outside originate makes one either).
- **Mine, 17 (`tools/mut425.py`; each compiled first with tsc rc 0; the two files' sha256 asserted after each; `out/mut425*.json`):**
  - **12 KILLED:**
    - G5 admin term dropped: K3 ×12, K8;
    - G7 refusal body message changed: N10;
    - G8 refusal without `return`: 24 cells;
    - G9 block after the reconcile: N11; G11 block after the creation read: N11;
    - G12 action list narrowed to `create:connector`: K1, K2, K5 creating-connector;
    - G13 action list widened to `LIKE 'create%'`: K1, K2, K5 (by the fake's shape check, not by semantics);
    - G16 the catch answers true: N12;
    - G17 `rows.length >= 0`: N6, N7 ×2, K5 another-connector;
    - G18 the two arguments swapped: K1, K2;
    - G20 the block skipped when there is no userId: N8a, N8b, N9;
    - G23 owner test narrowed to `=== undefined`: 22 cells.
  - **5 SURVIVED** (G425-3):
    - **G14** the SQL's document binding neutralised (`WHERE $1::text IS NOT NULL`): survives the unit suite AND the four integration cells (one document only). It would admit a connector to every owner-less document of its tenant once it has created any document.
    - **G15** the connector binding neutralised: survives the unit suite (the fake filters by the bound values whatever the SQL says); **killed only by integration I2**, which the builder never ran.
    - **G1** `typeof userId === 'string'` replaced by `!!userId`: no cell sends a non-string id (my real-SQL array, object, number cells are still refused, so this is a missing pin, not a hole).
    - **G3** role compare folded and trimmed: no cell with `Connector` or ` connector`.
    - **G22** a header added to the refusal: N10 compares status and body only.
- The builder's 11 were not re-run (NOT TESTED); M7 and M8b's ground is covered by my G9/G11 and G7.

## Point 6: the four cells the builder could not run: RUN (`out/integ_i4_*.json`)
- **What gives the schema, without Docker:** compose mounts `docker/init` (14 entries) and `docker/init-platform` into the postgres image, then runs `scripts/run-migrations.sh`. The integration files INSERT INTO `tenants` on `TEST_DATABASE_URL`, so they expect ONE database holding the tenant schema and `tenants`: run-migrations with no `PLATFORM_DATABASE_URL` sends `003_platform_tenancy.sql` to that database.
- **What I built:** database `secuura1`: `dblink`, the 11 `docker/init/0[1-8]*.sql` files in order, the `secuura_app` grants of `01-create-app-role.sh` (role made LOGIN with no password, socket trust), then the repo's `run-migrations.sh` (a copy with its error log moved from /tmp/migrate-err.log to my out folder, 3 lines; empty-host URL plus PGHOST, as the builder found): **applied 60, failed 0**, 119 tables. (A first database `secuura` built the compose way, with a platform database, gave 60 of 60 too but no `tenants`, so the cells failed at their first INSERT: that layout is not what these files expect.) Deviation: `00-create-platform-db.sql`'s `dblink_exec` needs a role named after the OS user; I created the database directly.
- **Results:**

  | cell | head, superuser | head, secuura_app | arm A, superuser | arm A, secuura_app |
  |---|---|---|---|---|
  | I1 creator 200 (control) | pass | pass | pass | pass |
  | I2 another connector 404 | pass | pass | **FAIL 200** | **FAIL 200** |
  | I3 ISSUER_ADMIN person 404 | pass | pass | **FAIL 200** | **FAIL 200** |
  | I4 SYSTEM_ADMIN 200 (control) | pass | pass | pass | pass |

- **Do they prove their titles?** Yes: I1 asserts the row is owner-less and carries exactly one `create:connector` row naming the creator; I2/I3 are red on develop for the stated reason. They do not cover a creation row on another document (G14 survives them) or in another tenant.
- **Whole integration suite on this database (superuser, no TEST_APP_DATABASE_URL, as the builder ran it):** 33 files, 424 cells on each arm; arm A 299 pass, 124 fail, 1 pending; head 301, 122, 1. Cell by cell, exactly I2 and I3 differ (`out/integW_*.json`). 26 of 33 files pass at least one cell (the builder's bare cluster: 18). The remaining failures need `TEST_APP_DATABASE_URL` or the platform pool, and fail identically on both arms. The builder's "0 cells differ" was true of its cluster only because the new file failed whole there.

## Point 7: the PR body and the fragments, sentence by sentence
- **Ruling, rule as built, the table, Before and after:** true at the head (my point 1). The line numbers 1232, 1247-1261, 1268, 1281 are the head's; 1190-1218 too.
- **"Who can no longer read what":** each bullet describes the route's own decision truly, but as a statement of who can no longer READ it overclaims: another connector and ISSUER_ADMIN/ORG_ADMIN persons can still read through the write routes of G425-1. The certification sentence is true (certifications.ts 786-795: only a `certify` row, only with onBehalfOf; 797-830: the minted child's owner is the issuer id, no provenance row of any kind; the issuer keeps the certification route). The shared-identity sentence is true (my `plant:shared-principal-other-key` 200; `jwt.ts` 289 not re-read by me). "Nothing changes ... for the list (it already hid these rows)" is **false** (G425-2).
- **The counts:** the 20 October figures equal the second card's bluf (Kintsugi 31/19/10/9; demo 207/105/57/48) and are quoted as that day's with "so the cost is on the record" from its default text. The 24-of-36 recount is history.md line 14406 as it stood before the builder's own entry (now 14423); **the "(12 with, 12 without)" split is not on that line**: it is in Wednesday's daily note 2026-10-20 line 367. The 055 applies (7 rows Kintsugi 20 Oct, 31 rows demo 21 Oct) are on lines 14388 and 14337 of the pre-entry file (G425-7). Nothing was recounted.
- **Test Evidence:** every "Ran" figure re-derived and equal (BLUF). "NOT run: the new integration file's four cells" is true of the builder's run; they run on the stack's schema (point 6). The hook verdict is quoted with its "This is NOT a pass" line.
- **NOT IN THIS PR, five sibling read paths:** each exists at develop's lines given (documents.ts 3258 GET lifecycle-events, 1308 sign/request, 3783 sig-json on the public router; anchors.ts 149; verification.ts 1124, verificationV2.ts 448), with no owner, creator or platform check in its handler (counted 0 in the 70 lines after each; verificationV2's 2 hits are SELECT columns). They serve owned rows too. **A sixth and more** (G425-1, G425-5): `/version` and `/transfer-custody` (writes that hand the content back through this route), the list (to recipients and no-userId tokens), and `POST /api/documents` replay of a known `documentUuid` with its hash (200 with id, uuid, type, status, contentHash, txHash, createdAt to another connector; another hash 409).
- **The S6 comment (head lines 381-387):** each clause true. `routes/adminConfig.ts:60` at 88933d5c7 (2026-10-20 15:07 +1100, the comment's own commit) is `SUPER_ADMIN_ROLES = ['super_admin', 'SUPER_ADMIN', 'SYSTEM_ADMIN', 'platform_admin']`; cfb6c1573 (2026-11-08, "one platform role list without platform_admin") removes it (its parent holds it at 60, the commit 0); at develop the only non-comment uses in originate's source are `db.ts` 193 and 415 (169 and 372 are comments; auth.ts 141, adminConfig.ts 66-67, gdpr.ts 187/190, signatories.ts 63 are comments). The decision id and choice match the queue. Known and accepted: the cell title at line 368 still says "ruled by Wednesday".
- **The fragments:** the cheat's "the document list (it already hid these rows)" and the flow's "the list" under Untouched carry G425-2. The flow's "A real-SQL file proves the predicate ..." was written before any run of that file; it is true now by my run (G425-7). "22 new cells and ks2275's R6 are red, and the 27 controls are green" is true.

## Point 8: guarantees and evidence
- Diff by path, parent, tree: above. Originate `tsc --noEmit` rc 0 on head and arm A (control: my first G1 mutant failed tsc with TS2345). eslint on the five code/test files: 0 errors, 0 warnings on head and on develop (two files absent there); a planted file gives 2 errors, 1 warning. `packages/shared` vitest: 1747 tests, 1746 pass on head AND develop; the one failure is the same cell on both (`wallet-signature.test.ts`, "KS-278 accepts a valid wallet signature over the message", expected false to be true). docs-fragments: `OK`, 324 new per page on head, 323 on develop; the 2 ADVISORY lines are byte-identical.
- **Commit author:** author and committer are both `kksecura <kamil.kreiser@secuura.ai>`, 2026-11-29T11:05:46Z. Develop's last 40 commits (the squash merges) carry author `kksecura <kamil.kreiser@secuura.ai>`, committer GitHub. The lane's earlier branch commits (PR 2296's four, read in gate 424's clone) carry `Kam Kreiser <kamil.kreiser@secuura.ai>` as both. So the email matches everything; the NAME matches develop's squash commits and differs from earlier branch commits. A note for Wednesday, not a blocker.
- **Hook legs 3, 4, 8** (`scripts/preflight/`): 3 fires UNAUTHENTICATED requests and wants 401/403 (unchanged by this commit); 4 wants each spec path routed, and treats a business 404 ("Document not found") as a pass; 8 compares the two served spec files. None could have exercised who reads an owner-less document.

## The two open cases, for Wednesday and Kam (what the code does today; no recommendation)
- **Certification rows.** When a connector issues a certification, the service records the issuer in the certification's own fields and writes no creation record for the certification's document, nor any provenance row for the child document it mints. So, on the general documents route, the issuing connector is refused its own connector-issued certification where the holder is not a uuid, and every child a certify call minted. It still reads the certification through the certification route, which admits the issuer. A certification whose holder is a person's uuid is an owned document and is unchanged (its issuing connector was already refused there before this PR). Whether Platform S reads certifications through the documents route is not measured.
- **The shared connector identity.** Every key minted without its own connector id acts as `connector:api-key` in its tenant, so any such key opens every owner-less document any of them created in that tenant: measured on real SQL. It stops at the tenant on a secuura_app connection; across tenants it is held only by row-level security (G425-4). How many live keys lack an id is not measured.

## Findings

### G425-1 (Blocker by the severity rule; PRE-EXISTING; outside the PR's ruled scope): two write routes let refused callers read an owner-less document through this route
- **Found** (head file:lines): `POST /:id/version` (`routes/documents.ts` 2649-2822) checks only role-or-scope (`isAllowedByRoleOrScope`, 2665) and that the source exists in the tenant (2706-2709). It copies the source's whole `data` except `blockchain` into the child (2746-2770), saves it with the source's owner (owner-less stays owner-less), and writes `create:connector` naming the CALLER on the child (2782). Its 201 also echoes the parent's title. `POST /:id/transfer-custody` (2174-2560) checks role-or-scope (`DOCUMENT_WRITE_ROLES` = ISSUER_ADMIN, ORG_ADMIN, SYSTEM_ADMIN, SUPER_ADMIN, or scope `documents:transfer-custody`) (2188), loads the document (2435) and checks that the new holder is a user of the tenant, and then sets `owner_user_id` (2538-2542). Neither asks whether the caller may read the source.
- **Tested** (`out/atk_*.jsonl`, `w:*` cells, head and develop, superuser and secuura_app, identical on every run):
  - connector B: `/version` on A's owner-less document 201; B's GET of the child **200**, with the child's `data.description` and `data.contentHash` equal to the parent's; owner `''`;
  - ISSUER_ADMIN person U_B: `/transfer-custody` of A's owner-less document to U_B **201**; U_B's GET **200** (the document is now U_B's);
  - connector B with the transfer scope: `/transfer-custody` 201;
  - controls: at the head the same callers' direct GET is 404; a person who mints a version cannot read the child (404 at head, 200 on develop).
- **Why the rule makes it a Blocker:** the option text refuses other connectors and every non-platform person; both read the owner-less document's content through `GET /api/documents/:id`. It is not new: develop allows it, and it defeats the owned-row cloak as well (read from code: an owned source's child is owned by the same person, and B reads it through the 1240 arm because B's `create:connector` row names it; transfer-custody needs no ownership). This PR makes nothing worse, and it closes the direct read. But a merge would present the ruled rule as delivered while any same-tenant writer can still read an owner-less document in two calls.
- **Smallest change that answers it (Wednesday's call first, because S2 ruled "no change to who can WRITE"):**
  - (a) In scope: before any write, `/version` and `/transfer-custody` ask the same reader decision for the source (the 16 lines plus the owned-row cloak, as `callerMayAnchorDocument` (1559-1567) already does for `/anchor`) and answer the cloak's 404. Cells: B's version of A's owner-less document 404 and no row written; U_B's transfer 404 and the owner unchanged; the creator and a platform admin still 201.
  - (b) Out of scope by a ruling: the PR body's "Who can no longer read what" and NOT IN THIS PR, and both fragments, name both routes and what they hand back, and Wednesday files them. With (b) and G425-2 corrected, I would expect this head's code to pass as GO WITH NOTES.

### G425-2 (Medium; in the PR body and both fragments): "the list already hides owner-less rows" is false
- **Found:** `routes/documents.ts` 377-390 (head 377): the filter is skipped when there is no userId, and it keeps a row whose `recipientEmail` matches a verified caller (`ownArm || (verified && emailMatches)`), with no owner-less exclusion.
- **Tested** (`list:*`, both arms, both roles): an owner-less document created by connector A with `recipientEmail` = U_B's verified address is LISTED to U_B (id, title, type, status, contentHash), while its GET is 404 at the head. A token with no userId lists it too. An ordinary person and the creating connector do not see it (the list has no creator arm).
- **The sentences:** body line 45 ("Nothing changes ... for the list (it already hid these rows)") and line 144 ("The list already hides owner-less rows from everyone but platform administrators"); cheat fragment "the document list (it already hid these rows)"; flow fragment "Untouched ... the list". The body's own line 147 already admits the no-userId case, so the two lines contradict each other.
- **Smallest change:** say that the list still shows owner-less rows to a verified designated recipient and to a token with no userId, in both places in the body and in both fragments, and add it to the follow-up ticket. No code change.

### G425-3 (Low; suite only): five survivors; the SQL's two bindings are not pinned by the unit file
- **Found:** G14 and G15 above. The unit fake answers from the bound VALUES and ignores what the SQL does with them, so the document and connector bindings are pinned only by real SQL. I2 (now runnable) kills G15; nothing kills G14. Also G1, G3 and G22.
- **Ask (later round, tests only):** one integration cell where connector B has created its own document and reads A's (kills G14); one unit cell each for a non-string id, a `Connector` role and the refusal's headers (G1, G3, G22). My attack file already holds the shapes.
- **Why it does not block on its own:** the code at the head is right on all of them (measured on real SQL).

### G425-4 (Low; PRE-EXISTING predicate, newly relied on): the provenance lookup has no tenant term
- **Found:** `services/provenance.ts` 323-329 binds document and connector only. On secuura_app, FORCE RLS on `action_provenance` (migration 041) binds the tenant; on a connection that bypasses RLS, it does not. The repo itself says Azure can run originate as the owner where the app-role secret is absent (`routes/documents.ts` 2350-2358).
- **Tested:** a row (tenant T2, A's document id, `create:connector`, B) admits B in tenant T as superuser (200) and is refused as secuura_app (404).
- **Reach:** `documents.external_id` is unique across tenants and migration 050 keeps ids disjoint, so no writer makes such a row for a live document; the shared principal `connector:api-key` has the same spelling in every tenant. Migration 055 added a tenant term for exactly this reason (its Gate BU1 N6 comment).
- **Smallest change:** a tenant term in the predicate (a follow-up; it also serves the 1240 arm and the certify paths).

### G425-5 (Note): further paths that serve an owner-less document's metadata (all pre-existing, all serve owned rows too)
- `POST /api/documents` replay of a known `documentUuid` with the same hash: 200 with id, documentUuid, type, status, contentHash, txHash, createdAt to another connector; another hash 409 (an existence answer). `/version`'s 201 echoes the parent's title; `/version` on an unknown id is 404 (existence). For the follow-up ticket beside the five.

### G425-6 (Note): the predicate's swallowed error leaves no log
- `provenance.ts` 331-333. During a database fault, every creating connector's read of its owner-less documents becomes a 404 with no log line saying why. The body's "answers false" is true; it is silent.

### G425-7 (Note): small record items
- The "(12 with, 12 without)" split is cited to history.md line 14406, which holds only "24 of 36"; the split is in Wednesday's daily note 2026-10-20 line 367. The history line numbers are pre-entry (now +17).
- Sibling paths are cited at develop's lines (3258, 1308, 3783), the new block at the head's.
- The flow fragment's "A real-SQL file proves the predicate" predates any run; my run makes it true.
- The commit's author NAME differs from the lane's earlier branch commits (above).
- The builder's DECLARED.md says arm A had "five test files"; the PR has four test files.

## NOT TESTED
- Any box, gateway, real JWT from auth, Platform S's calls, the real owner-less rows, any deploy. No extranet call; no Linear; no GitHub write.
- Timing of a refused read against an unknown id.
- The builder's own 11 mutants (I re-derived M6's equivalence by reading every writer and ran 17 of my own instead).
- `/version` and `/transfer-custody` on an OWNED document (read from code only); `sign-cert` and `sign-wallet`, which also mint children (read in passing, not run).
- The integration suite with `TEST_APP_DATABASE_URL` for files other than the new one and my attack file; multi-tenancy mode (`MULTI_TENANCY_ENABLED=true`) and the registry fallback on real SQL (K8 covers it in the unit file).
- `services/auth`'s token minting (jwt.ts 289) and how many keys lack a connector id.
- Preflight hook legs and the push hook (I pushed nothing).

## Process disclosures
- **Files:** I wrote only under this gate folder (`_work/` clone and worktrees) and /private/tmp/g425. The builder's trees and REC, the vault and gates 422-424's folders were read only. My attack file sits in `_work/atk` and `_work/atkA` only; `_work/a` holds the PR's four test files over develop.
- **Postgres:** selected and stopped by data directory only (pg_ctl rc 0 at 12:10:29Z); the first attempt's data directory is kept as pg.try1, stopped.
- **Slips:** my first G1 mutant did not compile (TS2345) and was re-made; my first integration run hit the compose-shaped database without `tenants` and was re-run on the single-database layout; two background waiters matched their own command line in `pgrep` and were stopped with TaskStop. A `docker` stub was on PATH for every run and was never called.

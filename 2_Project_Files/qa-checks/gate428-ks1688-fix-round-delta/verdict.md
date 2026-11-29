PR 2298: GO WITH NOTES (at head 26c79467e23e528caf19b52cea981250bb64ed32; delta, tier 1)

# QA GATE 428, delta, tier 1: PR 2298, KS-1688, the one fix round after gate 427

Gate: claude-opus-5-5, findings only. Started 2026-11-29T18:32:52Z, finished about 19:50Z (times from `date -u`).

## BLUF
- **GO WITH NOTES.** The round answers G427-1, the Major: the bound holds. Under gate 427's own lock, held for the full 12 s and 40 s, the head answered every connector version at 2007-2008 ms. Every create answered within 2.02 s of its own start, in both roles. The gated head held the same calls to the lock's end (11.7 s, 39.7 s). A write slowed to 1.8 s is still waited for. Platform S's whole sequence answers exactly as on the gated head, serial and concurrent, under a 250 ms insert, and under 24 concurrent chains.
- **Nothing gate 427 found sound broke.**
  - The `documents.ts` delta is one changed line (177) and 14 inserted lines (187-200). Every other line is byte-identical to the gated head (proved by program, 3,678 lines after the shift).
  - The access rule gives gate 427's table cell for cell in both roles (279 cells).
  - A refusal still writes nothing and is byte-identical, headers included, to an unknown id.
  - GET, anchor and create answers equal develop's (52 of 52).
- **The seat's figures are re-derived and equal.**
  - Unit: 3856/3856; arm A 3833 (23 red); arm B 3855 (C12).
  - Real SQL: 12/12; arm A 4/12; arm B 11/12, both roles.
  - Whole integration config: only I9 differs between arm B and the head, in both roles.
  - tsc, eslint, shared vitest (1746/1747) and docs-fragments are all as claimed.
- **The mutants:** every mutant the round claims is killed by the PR's own cells: MB1-MB7, M12, M13 and gate 427's five survivors (G4→C16, G9→C17, G11→C15, G13→I12, G14→C18). Of my eight on the changed lines, five die; two survive (Low); one is equivalent.
- **The body's renumber is right:** 34 moved numbers text-checked with 0 mismatches, and 50 citations each found at the cited line. Every sentence about another route is true at the head, with one exception (G428-1).
- **The two cut-off claims are now measured.** The Prisma 5 s window: a 4.5 s lock lands the row, a 5.5 s lock loses it. The multi-tenant path: I ran it on my own database, and a cut-off row lands whenever the lock clears.
- **Notes, none blocking:**
  - **G428-1 (Medium):** the custody sentence in the body and both fragments covers more callers than the path admits. A connector cannot make itself the owner (measured 400). A person holding only the transfer scope becomes the owner but is then refused (403).
  - **G428-2 (Medium):** in multi-tenant mode, with 13 connector calls pending under a lock, the head's creates answered at 7.2 s. Develop answered 4 of 12 at 5.2 s; the gated head answered at 10-12 s. The extra 5 s is the pre-existing awaited registry write (KS-1991) waiting for a pool connection the cut-off INSERTs hold.
  - **G428-3 (Low):** the flow fragment counts C12 and I9 among develop's red-first cells.
  - **G428-4 (Low):** two of my mutants on the bound survive.
  - Notes G428-5 to G428-9.

## Gate 427's findings
- **G427-1 (Major): MET.**
  - Head, both roles, lock held 12.0 s and 40.0 s: the version answered 201 at 2007-2008 ms. The 12 creates answered at 2209-2223 ms; they start at +200 ms. There was one bound warn per call, and no 201 ever waited for the lock.
  - Red arm, the gated head: 9 of 12 creates and the version answered at the lock's end, as gate 427 measured.
  - I9 five of five green at 2006-2011 ms, alternating roles.
  - Slow but finishing writes are still waited for: 250 ms and 1.8 s.
  - The cell asserts its ceiling as a literal (3000 ms). It is not timing-fragile: C12 five of five green at load 13-15.
  - Residual on the multi-tenant path: G428-2.
- **G427-2 (Medium): MET WITH A NOTE (G428-1).**
  - The custody path is now named in the body (70), the cheat and the flow, with KS-2380. Its route numbers are right.
  - The sentence's subject is wider than what holds. That errs toward overstating the exposure.
- **G427-3 (Medium): MET.**
  - The false sentence is rewritten true: every number at 3360-3760 was found, and no `callerMay`, `wasCreatedByConnector` or provenance writer exists from 3360 to the end of the file.
  - The cost bullet (48) and both fragments name the sign-cert / sign-wallet child. It was re-measured: connector A on its own `/sign-wallet` child gets 404 at the head, both roles.
- **G427-4 (Low): MET.**
  - On arm A, I5 now fails at line 252, the refusal (201 received), in both roles.
  - The body says so with that line number.
- **G427-5 (Low): MET.** All five asked-for cells exist and each kills its mutant on the PR's own suites alone:
  - C16 kills G4;
  - C17 kills G9;
  - C18 kills G14;
  - I12 kills G13, both roles;
  - C15 kills G11 and MB7, and pins the licensed "a rejecting write still answers 201".
- **G427-6 (Low): MET WITH A NOTE (G428-7).**
  - Line 1 carries `https://linear.app/secuura/issue/KS-1688`, the repository's own form (2,048 pull requests carry `linear.app/secuura/issue/...`, PR 2297 and 2296 among them).
  - That it opens KS-1688 is unconfirmed: no Linear read was allowed.

## Setup and PR state
**PR state**
- Start (18:33:36Z, gh as kksecura after `gh auth status`, raw JSON through urllib): OPEN, not draft, not merged; head 26c79467e23e528caf19b52cea981250bb64ed32; base develop 90b085d96dd17ab4434e4fe0c2d653c259e74bcf, develop's ref read equal in the same run; 2 commits (b3d1a2c77144 with parent 90b085d96dd1; 26c79467e23e with ONE parent b3d1a2c77144, tree fd29c8214ae6); 5 files, +821 -9; mergeable true, unstable; updated 18:30:15Z. **Body: 26,523 bytes, 162 lines, sha256 d7bdb017fe209275774c88d24c3d6fb8184368bf945d3b17eff1097dbcca3c1d**: the NEW body Wednesday licensed. The OLD body (gate 427's saved copy) hashes to 90bf0257f0c1b78c... as stated. Every figure equals Wednesday's read.
- End: see the line at the end of this verdict.
- `git diff --stat b3d1a2c77 26c79467e` in my clone: exactly the five paths, +192 -12 (`documents.ts` +15 -1, unit file +78 -4, integration file +93 -1, cheat +2 -2, flow +4 -4); develop to head: the same five, +821 -9.

**My setup**
- `_work/repo`: a `--no-local` clone of `s-c52-base`. It is a FULL clone (no promisor, no alternates file; 112,924 objects in one pack). The new head's object was already in it (reachable from `origin/feature/ks-1688-security-post-apidocumentsidversion-has-no`), so nothing was fetched from GitHub.
- Worktrees: `head` (26c79467), `a` (develop 90b085d9 plus ONLY the head's two test files, sha256-equal: unit 8209bd687614f375, integration a8aa9b9e3deaa392), `b` (the gated head b3d1a2c7 plus those same two files), `mut` (mutants, restored by sha256), `atk` / `atkB` / `atkA` (my attack file over head / gated head / develop).
- Installs: `cp -c` clone copies of root `node_modules`, `packages/shared/{node_modules,dist}` and `services/originate/node_modules` from the fix seat's `s-c52-fix`, into each tree, after a blob-equality check of the six package.json / package-lock.json files at each tree's own HEAD against the donor (root lock ff1da2f213ce equal on every arm) with a planted control (the donor's lock plus one byte reads DIFFERENT). No `npm` command, no registry fetch.
- Docker: a refusing stub first on PATH for every integration run; it was never called (no log file created). No Docker at all.
- Postgres 15.19 (Homebrew), mine alone: data /private/tmp/g428/pg, socket folder /private/tmp/g428s (mode 700, 32-byte socket path), `listen_addresses=''`, port 5428 naming the socket file only. Gate 425's recipe as gate 427 ran it: dblink, `secuura_app` and grants, the 11 `docker/init/0[1-8]*.sql`, then a copy of `run-migrations.sh` with an empty-host URL plus PGHOST: **applied 60, failed 0, 119 tables**; `secuura_app` rolsuper f, rolbypassrls f. Proof at start: 0 TCP listeners named postgres, socket present, one process with `-D /private/tmp/g428/pg`. Before I started, no `postgres -D` process existed (the fix seat's cluster was already down); I touched no other cluster.
- Every run's output went to /private/tmp/g428 first and was copied into `_work/out` at the end; my tools are in `_work/tools`, my attack file in `_work/tools/src`.

## Point 1: the delta is what it says
- **Paths:** `git diff --numstat b3d1a2c77 26c79467e`: exactly the five paths, nothing else (`documents.ts` 15/1, unit 78/4, integration 93/1, cheat 2/2, flow 4/4). No migration, nothing in `services/provenance.ts`, `db.ts` or `packages/`.
- **`documents.ts`, every changed line, by program over the two files (3863 and 3877 lines):**
  - lines 1-176 byte-equal;
  - line 177: `  return recordActionProvenance({` became `  const write = recordActionProvenance({` (the one changed line);
  - lines 178-186 byte-equal (the write's own `.catch` and its `record failed` warn at 185 unchanged);
  - head 187-200: the 14 inserted lines (a 4-line comment, `const boundMs = 2000;`, the timer, its warn at 195, `resolve()`, `timer.unref()`, `return Promise.race([write, bound]).finally(() => clearTimeout(timer));`);
  - gated 187-3863 == head 201-3877, byte for byte (3,678 lines).
  So the predicate (`callerMayAnchorDocument`, head 1578-1586), the check (head 2736-2738, after its comment 2729-2735), its placement (after the load 2725, before the type guard 2743), and both awaits (861, 2811) are byte-identical to the gated head apart from the +14 shift. `git diff` shows two hunks, both inside the helper.
- **The access rule, re-proved at the new head on real SQL in both roles** (my attack file = gate 427's, re-pointed, through the real router): see the RULE paragraph below. What I carry from gate 427 by blob equality instead of re-running: `services/provenance.ts` (blob unchanged since develop; sha256 397ee90d5cb4 in my mutant tree), `packages/shared` (unchanged), and every `documents.ts` line outside the helper (the equality above).
- **RULE: the access rule re-proved, head, real SQL, both roles** (`out/atk_rule_*.jsonl`; my attack file is gate 427's, re-pointed). The `table`, `forge`, `side` and `extra` phases at the head were compared cell by cell with gate 427's own outputs at the gated head (`gate427.../_work/out/atk_atk_{super,app}.jsonl`).
  - Superuser: 279 cells on each side; secuura_app: 279 on each side. **Every status is equal.** The only key differences are 16 forged-id names that embed each run's random connector uuid; all 16 are 404 on both sides.
  - That covers the 8x19 table, the 52 forged callers (refused 404), the admitted owner-uuid shape (G427-8), the shared `connector:api-key` principal, the primary-key cells and the tenant-term cell (superuser 201, secuura_app 404, as before).
  - **A refusal writes nothing:** the hash over every table is equal across 27 refused calls, with 0 events and 0 warns. Control: an allowed version changes the hash.
  - **Byte identity:** eqB, eqP and eqOT are all true. The 404's status, every header but Date (content-length 92, the same etag `W/"5c-8Satp7UcGUgQ0FXA6hZIIIPkmzE"`) and the body are equal for a refused connector, a refused person, an unknown id and another tenant's id, in both roles.
  - Cycle and type-mismatch refusals are equal to the unknown answer.
  - **Answers unchanged against develop:** my develop arm (`atkA`) and the head agree on 52 of 52 GET, anchor and create cells (7 callers x 7 sources, GET and anchor kick; the create answers; the create replay), in both roles.
  - **What I carry from gate 427 without re-running:** the census of existing callers, the unit X cells' reasons on arm A (re-observed in point 3 anyway), and gate 427's G1-G14 mutants other than the five re-run here. The lines those depend on are byte-identical (point 1).

## Point 2: G427-1, the bound (my attack file, real router, real SQL; `out/atk_*.jsonl`)
Code at the head (174-200): the write keeps its own `.catch` (184-186, warn 185); a timer of 2000 ms resolves after its own warn (195); `Promise.race([write, bound]).finally(() => clearTimeout(timer))`; the timer is `unref()`ed. The write's promise can never reject (its catch), the timer's never rejects, so the race never rejects.

- **(a) Gate 427's own measurement, with ITS lock** (a second superuser session, `BEGIN; LOCK TABLE action_provenance IN SHARE MODE`), one version of A's owner-less document at t0 and 12 concurrent connector creates at t0+200 ms, the lock held for the whole stated length (load1 3.6-4.6):
  | arm, role | lock | version 201 at | 12 creates 201 at | bound warns per call | rows after release | minter after |
  |---|---|---|---|---|---|---|
  | head, superuser | 12.0 s | 2007 ms | 2211-2217 ms (12 of 12) | 1 each (13 calls) | none | 404 x13 |
  | head, secuura_app | 12.0 s | 2007 ms | 2209-2218 ms | 1 each | none | 404 x13 |
  | head, superuser | 40.0 s | 2008 ms | 2212-2223 ms | 1 each | none | 404 x13 |
  | head, secuura_app | 40.0 s | 2007 ms | 2210-2220 ms | 1 each | none | 404 x13 |
  | gated head, superuser | 11.7 s | 11720 ms | 9 at 11715-11724 ms, 3 at 2236-2237 ms | 0 | none | 404 x13 |
  | gated head, secuura_app | 11.7 s | 11720 ms | 9 at 11715-11724, 3 at 2235-2236 | 0 | none | 404 x13 |
  | gated head, superuser | 39.7 s | 39709 ms | 9 at 39709-39714, 3 at 2250-2251 | 0 | none | 404 x13 |
  | gated head, secuura_app | 39.7 s | 39711 ms | 9 at 39715-39723, 3 at 2247 | 0 | none | 404 x13 |
  | develop, superuser | 5.7 s (released early, see below) | 15 ms | 218-234 ms | 0 | none | 201 x13 (develop has no source check) |
  The red arm reproduces gate 427 exactly (9 of 12 at the lock's end, 3 at Prisma's `maxWait`); the head answers every call within 2.24 s of t0 (2.02 s of its own start) in both roles at both lock lengths. **G427-1 is answered.** (An earlier head run of the same phase released the lock at 5.7 s once all answers were in, a harness flaw of mine; it is superseded by the full-length runs above and named in the disclosures.)
- **(b) A slow-but-finishing write is still waited for.**
  - Gate 427's 250 ms trigger, the whole Platform S sequence (create, watermark, sign-cert, both anchor kicks, the lineage certify), no sleep, head vs gated head, both roles: serial 25 (every step 201/202, x25, both arms both roles), concurrent 3x12 (create, watermark, sign-cert, first anchor, certify all 201/202 x36 on both arms; the second anchor kick 503 in 13-20 of 36 on BOTH arms: gate 427's global-flag stub artefact), slowed serial 6 and concurrent 6 (every step 201/202 on both arms; one 503 second kick on each arm in one role, the same artefact). **Every answer as at the gated head.**
  - My heavier version (24 concurrent chains, 250 ms trigger, so 48 slowed inserts on a 10-connection pool): head and gated head, every create, watermark, sign-cert and certify 201 (x24), 0 bound warns; develop: 4 anchor kicks 404 and 4 certifies 403 (the race the awaits close). So ordinary pool queueing at this load did not push a 250 ms write past the bound.
  - **A write slowed to 1.8 s** (trigger `pg_sleep(1.8)`), serial x3 and concurrent x4, both roles: each create 201 at 1805-1819 ms with its row present at the 201; the minter's immediate version 201 at about 1.81 s with ITS row present; the sign-cert sent at once 201; **0 bound warns. Waited for.**
  - **A write slowed to 2.3 s**, both roles: each create 201 at 2003-2011 ms with **no row at the 201**, a bound warn each (14 = 14 calls); the minter's version sent at once: **404** (3 serial, 4 concurrent); after the row landed (2.3 s), the same version: **201**. On the gated head the same calls answered 201 at 2306-2315 ms with the row present and the minter's next call 201. So a caller sees: 201 at 2 s, then its own next call on that document refused until the late row lands. That is exactly the body's named residue ("a write that has not finished when the bound runs out ... Until that row exists, the document's own minter is refused when it versions it (404)"), and the refusal is the ordinary unknown-source 404, not a new refusal class. It is the cost of the ruled bound (write between 2 s and Prisma's 5 s), now measured.
- **(c) The timer.**
  - Cleared on every path, by code: write resolves -> race settles -> `finally` clears; write rejects -> its own catch turns it into a resolve -> same; timer wins -> `clearTimeout` on a fired timer, a no-op. `unref()` means it cannot keep the process alive; on the two awaited calls it cannot fire after the response, because the route continues only after `finally` ran.
  - Measured: 100 connector creates + 100 versions (200 x 201, slowest pair 19 ms), then 2.6 s of waiting: **0 bound warns, 0 failed warns**, both roles. C14 passes at the head (5 of 5 runs, below).
  - Timer wins, then the write FAILS: a 3 s lock; before releasing it the locker adds a NOT VALID check refusing `create:connector`, so both cut-off INSERTs fail at about 3.1 s: 201s at 2008-2013 ms; **exactly one bound warn and one `record failed` warn per call, never two of either**; no row; both roles. The same at 8 s (I9's own print: one bound warn at about 2 s, one `record failed` at about 8 s per call, the Prisma expiry). Two log lines per such call is the design the brief's shape R described ("a SECOND warn fires then"); Note G428-6.
  - A write failing INSIDE the bound: 201 at 4-27 ms, one `record failed` each, 0 bound warns after 2.6 s.
  - Unhandled rejections: none in any ordering above. The detector is jest's own: a planted `Promise.reject` fails the running cell with the planted message (control, with and without `--unhandled-rejections=strict`); every non-control cell of every phase passed at the head.
- **(d) The cut-off write.**
  - Re-derived from the PR's own I9 and I10 at the head (both roles): 8 s lock: no row, the minter then 404 and 404; 3.5 s lock: both rows landed after the 201, the minter then 201 and 201. The seat's figures stand.
  - **The 5 s window, measured** (my `window` phase, both roles): a 4.5 s lock: 201s at 2005-2008 ms, both rows landed, minter 201 and 201, no failure warn; a 5.5 s lock: 201s at 2005-2007 ms, **no row, minter 404 and 404, and the late failure reads "Transaction API error: A commit cannot be executed on an expired transaction. The timeout for this transaction was 5000"**. So the body's "on the Prisma path it lands if it commits inside Prisma's 5 s transaction window and is lost after it" is now measured, not only read (4.5 s lands, 5.5 s lost).
  - **The multi-tenant path:** see MT below.
- **(e) Pool pressure.** Prisma's adapter here is `PrismaPg` over a `pg.Pool` with the default `max` 10 (the prisma adapter-pg package, `new Pool(this.config)`; pg-pool default).
  - During gate 427's lock with 13 connector calls in flight, a person create and an owner GET answered **500 after 2.0 s on head, gated head and develop alike** (2003-2008 ms, every run above): unchanged, pre-existing.
  - Counting, under the lock, sequential connector creates each followed by an owner GET: **the GET first fails (500 at 2002 ms) after the 10th create, at the head AND on develop**; the 11th create is itself 500 on both. Each pending cut-off INSERT holds one connection until the lock clears, on both arms (develop's fire-and-forget write holds it the same way). Same count; the round did not make pool exhaustion worse. The head only takes 2 s per connector create to get there (develop 2-5 ms).
  - On the gated head the same count could not be made: its first create never answered while the lock was held (the cell timed out at 240 s): G427-1 itself.
- **(f) The third caller** (`POST /:id/lifecycle-events`, 3254, not awaited): under a 4 s lock the route still answered 201 in 10 ms (develop 10 ms), the `lifecycle:rename` row landed after the lock, and the head logged **one `connector provenance record timed out` warn at 2 s for a write nobody waited for** (develop: none). With no lock: 201 in 7 ms and no bound warn after 2.6 s. No answer changes; a misleading log line under a slow database (Note G428-5).
- **MT: the multi-tenant path, run on my database.**
  - How: `MULTI_TENANCY_ENABLED=true` and `PLATFORM_DATABASE_URL` pointed at my own database. There is no platform cluster: `TenantPoolManager.refreshConfigs` read `tenants` and `tenant_config` there ("Loaded 4 tenant configs"; "Multi-tenancy enabled — using TenantPoolManager", from the log). Every statement of the route then runs through `queryWithTenantGuc` on a `pg.Pool` of 10 with `connectionTimeoutMillis` 5000 (shared `tenant-pool-manager.ts` 168-173). `platform_document_registry` does not exist here, so the registry INSERT fails and is logged by `registerCrossTenantAwaited`'s own catch; the create still answers.
  - **The PR's own file in this mode, head, both roles:** 11 of 12. **I9 fails at its rows assertion (line 341): both cut-off rows LANDED after the 8 s lock**, where the Prisma path loses them. I10 printed 201s at 2007-2015 ms, rows landed, and the minter then got 201. The body names this path as NOT run for I9-I11 and says these cells are single-tenant, so this failure contradicts nothing in it.
  - **My `window` cells, head, superuser:** locks of 4.5, 5.5, 8 and 12 s. Each 201 came at 2008-2045 ms with one bound warn. **The rows landed after every lock and the minter then got 201 every time**; no failure warn. The gated head with an 8 s lock: 201s at 8006 and 8013 ms.
  - **So the body's sentence is supported, now by measurement as well as by code:** on the multi-tenant path "nothing ends it, so it lands when the database lets it, or never".
  - **Pool pressure in this mode:** gate 427's lock, 12 s, 13 connector calls, superuser:
    | arm | version | 12 creates | person create, owner GET |
    |---|---|---|---|
    | head | 201 at 2013 ms | 12 of 12 at 7234-7249 ms | 500, 500 at 5.0 s |
    | develop | 201 at 7 ms | 8 at 236-243 ms, 4 at 5241 ms | 500, 500 at 5.0 s |
    | gated head | 201 at 12022 ms | 3 at 10240 ms, 9 at 12028-12036 ms | 500, 500 at 5.0 s |
    See G428-2.

## Point 3: the new cells and their arms (A = develop + the head's two test files; B = the gated head + those files; head)
- **originate jest WHOLE** (unit config; load1 6-17 during the runs): **head 253 files, 3856 of 3856; arm A 3833 of 3856 (23 failed); arm B 3855 of 3856 (1 failed)**. Cell by cell against the head: arm A differs in exactly 23 cells, all in the ks1688 file (X1-X16, C10, C11, C12, C13, C16 x2, C17); arm B differs in exactly one, C12; **0 cells outside the ks1688 file differ on either arm**. The seat's figures, re-derived and equal.
  - Why each is red on A, from the failure messages: X1-X14 and both C16 at the status (201 where 404 is expected); X15 and X16 at the status (A answers the type guard's 400 / the cycle's 422 where the check must answer 404 first); C17 at the headers and body (content-length 335 against 92); C10, C11 and **C13 at the row check (`false`): the right reason**; **C12 at its floor (`>= 1950`, received 4 ms): NOT evidence, as the body says**. On B: C12 by `TimeoutError: The operation was aborted due to timeout` (the 4.5 s fetch abort): the first head never answered a write that never settles: the right reason.
- **The real-SQL file on my database, both roles: head 12 of 12; arm A 4 of 12 (I2, I3, I5, I7, I8, I9, I11, I12 fail); arm B 11 of 12 (I9 fails).** Equal to the seat's figures. Failure points, from the messages:
  - **I5 on A fails at line 252, the refusal (`status 404` expected, `201` received), in both roles: G427-4 is answered**; its precondition (the polled own row) now passes on develop.
  - I2 (226), I3 (233), I12 (288) at the refusal (201); I7 (279), I8 (271) and **I11 (305) at the rows (`[]`): the right reason** (I11 is red on develop because the row is absent at the 201 under a 250 ms insert).
  - **I9 on A fails at line 339, the bound-warn assertion, after its timing assertion (337) passed: develop's 201s came at 24-33 ms. NOT evidence, as the body says.** On B, I9 fails at 337 (the 3000 ms ceiling) with 201s at 8005-8007 ms, in both roles: the right reason.
  - At the head, I9's printed 201s: 2010 and 2013 ms (superuser), 2008 and 2011 ms (secuura_app); one bound warn per call at 2006-2010 ms, before its 201; the cut-off writes then failed at 8004-8005 ms (`record failed`, one per call); no row; the minter then 404 and 404. I10 (3.5 s lock): 201s at 2011-2015 ms, the lock released at 3501-3502 ms, **both rows landed and the minter then got 201 and 201, in both roles**. On B, I10's 201s came at 3504-3507 ms (the lock's end).
- **The bound cells five times each** (load1 13-15 for the unit runs, 4-7 for the real-SQL runs, `uptime` per run in `out/five/` and `batch2.txt`): C12 passed 5 of 5 (2044-2123 ms), C13 5 of 5, C14 5 of 5 (2205-2208 ms), C15 5 of 5. The whole real-SQL file passed 5 of 5, alternating superuser / secuura_app, with I9's 201s at 2006-2011 ms. (A first set filtered to I9-I11 was VOID: it skipped the cell that creates the owner-less source, so its version answered 404. Kept in `out/five_void/`.) Not timing-fragile here.
- **Do the cells assert the bound against a literal?** Yes: 1950 and 3000 in C12, 3000 in I9, never the code's constant. MB2 (20 s) dies. The ceiling is 1 s above the bound, though (K7, G428-4).

## Point 4: the mutants (`tools/mut428.py`, `tools/runmut428.sh`, `out/mut/`, `out/killers.txt`)
Each mutant was an exact-string edit with its anchor counted once, applied in `mut` only. It was compiled first (originate `tsc --noEmit` rc 0 for all 22; planted control `const g428ctl: number = "x"` gives rc 2, TS2322, and the test tsconfig also rc 2). Then **the PR's own suites alone** ran: the ks1688 unit file, and the ks1688 real-SQL file as superuser and as secuura_app; my attack file is not in `mut`. Afterwards the tree was restored and both files' sha256 asserted equal to the head's (daa31617a61b..., 397ee90d5cb4...).

| mutant | unit killers | real SQL super / app |
|---|---|---|
| MB1 the bound removed (`return write`) | C12 | I9 / I9 |
| MB2 the bound 20000 ms | C12 | I9 / I9 |
| MB3 the timer path rejects | C12 | I9, I10 / I9, I10 |
| MB4 the timer never resolves | C12 | I9 / I9 |
| MB5 the bound 100 ms | C12, C13 | I11 / I11 |
| MB6 the timer not cleared | C12, C14 | I9 / I9 |
| MB7 the write's own catch removed | C15 | none |
| M12 the version await removed | C10, C12, C13 | I8, I9, I11 / same |
| M13 the create await removed | C11, C12, C13 | I7, I9, I11 / same |
| G4 role folded and trimmed | C16 x2 | none |
| G9 a header on the refusal | C17 | none |
| G11 the helper's catch rethrows | C15 | none |
| G13 `version:*` rows counted | none | I12 / I12 |
| G14 judged on the request id | C18 | none |
| **mine** K1 the timer always wins (race on `write.then(() => bound)`) | C14 | none |
| K2 the timer rejects with an Error | C12 | I9, I10 / I9, I10 |
| K3 the bound read from an env var, none when unset | C12 | I9 / I9 |
| K4 `clearTimeout` on the wrong handle | C12, C14 | I9 / I9 |
| K5 the bound warning removed | C12 | I9 / I9 |
| **K6 the write's catch moved onto the race** | **none: SURVIVED** | none |
| **K7 the bound 2900 ms** | **none: SURVIVED** | none |
| K8 `timer.unref()` removed | none: equivalent (no cell can see it; `--forceExit`) | none |

- All the round's claims hold: MB1-MB7, M12 and M13 each die with the killers the body names (plus extra killers). Gate 427's G4, G9, G11, G13 and G14 each die to the named new cell.
- **K6 survives** (G428-4). With the catch on the race, a write that fails BEFORE the bound still warns. A cut-off write that fails AFTER the bound is swallowed by the race's internal handler: no `record failed` line, and no unhandled rejection either. No cell asserts the late failure's warn; I9 records it and asserts nothing about it.
- **K7 survives** (G428-4). Both ceilings are the literal 3000 (C12 `toBeLessThanOrEqual(3000)`, I9 `<= 3000`), so any bound up to about 2.95 s passes. A constant cannot move the ceiling (MB2 dies), but the cells pin "no more than about 3 s", not 2 s.

## Point 5: the body and the fragments
Body read as raw JSON at sha256 d7bdb017fe20... (162 lines); fragments read whole at the head.
- **(a) The renumber, by program** (`scripts/renum.py`, `scripts/cite.py`, outputs in `_work/out`):
  - Old body (gate 427's saved raw copy, sha256 90bf0257...) and new body aligned line by line. On every changed line whose numbers changed one for one, each changed `documents.ts` number is old + 14 with old >= 187, and the gated file's line `old` is byte-equal to the head's line `old + 14`: **34 such moves, 0 text mismatches**. The two that are not +14 are the deliberate T3 fix ("past 2665" -> "past 2684", the role-or-scope 403 at head 2684-2689, gated 2670-2675). Numbers left unchanged on unchanged lines are either below 187 (138, 165-173, 174, 185) or not `documents.ts` lines (201, 404, years, other files).
  - Every `documents.ts` number in the NEW body, including the 26 the text changes wrote, checked against the head file with the cited thing found at the cited line (50 checks, each a pattern on the cited range): 5 (2684-2689 the 403, 2725-2728 load and 404, 2775-2776 the `blockchain` destructure, 2786 the spread, 2782 `owner: source.owner`), 7 (1578-1586, 2729-2738, 2743, 2750, 2803, 2804, 2811, 2824, 861, 174-201), 21/34 (2684), 23 (2782), 31 (2679-2682 the 401), 32/34 (2727), 37 (2729-2738), 38 (165-173, 185, 187-200, 195), 39 (861, 2811, 3254 lifecycle-events), 40 (1576 JSDoc), 44 (708-709, 2786-2788), 48 (3537, 3738), 56 (187-200), 58 (185, 195), 63 (1258 the GET's creating-connector arm, 138 the `onBehalfOf` guard), 69 (3360-3361, 3377, 3401, 3403, 3634-3635, 3651, 3677, 3679, 3537, 3738, 3560, 3760, 861, 2811, 3254), 70 (2193-2194, 2207, 2186, 2454, 2456, 2556-2562), 150 (2743, 2750, 2803, 2804, 2811, 2824), 154 (2784, 2804). **All found at the cited line. None wrong.**
  - Other files' citations (certifications.ts 832, 786-796, 536-538; provenance.ts 321-334; jwt.ts 289; gateway auth.ts 633; ks1557 142; ks695 194, 196, 198; services.bicep 818; migration 055 178-181): none of those files changed in this round and none of those numbers moved in the body. Correct.
  - The body's "the round inserted 14 lines after line 186, so every line from 187 on moved by +14" (line 9): true (point 1).
- **(b) Each sentence gate 427 found false or incomplete, as rewritten:**
  - **G427-2, body 70 (NOT IN THIS PR) and the cheat's "Who can no longer version what":** the route numbers are right and "asks nothing about the caller's relationship to the document" is true (read: no `callerMay`, owner or organisation comparison in 2193-2600). The path is now named, in both places, with KS-2380. **But the sentence's subject is wider than what holds** (G428-1): body 70 "a caller holding a document-write role or that scope can name itself the new holder, become the owner, and then version"; the cheat "a holder of a document-write role or of the `documents:transfer-custody` scope can make itself the owner ... and then version here". Measured at the head (superuser, `custody` cells): another organisation's `ISSUER_ADMIN` names itself: transfer 201, version 201 (true); **connector B holding the transfer scope and `documents:write` names its own principal: transfer 400 `newHolderId must be a valid UUID`, version 404** (a connector cannot make itself the owner: its user id is `connector:...`, never a uuid, 2258 and the email path both resolve to a `users` row); **a person (role `user`) holding ONLY `documents:transfer-custody` names itself: transfer 201 (it becomes the owner), version 403** (the version route's own role-or-scope check, 2684); the same person with `documents:write` too: 201, 201. `connector` is not a document-write role (`DOCUMENT_WRITE_ROLES = ['ISSUER_ADMIN','ORG_ADMIN','SYSTEM_ADMIN','SUPER_ADMIN']`, middleware/documentWriteRoles.ts 37), so the only scope holders it fits are persons who hold the write scope as well.
  - **G427-3** (body 69, the new cost bullet 48, both fragments): true (point 5d). Re-measured: connector A on its own `/sign-wallet` child 404 at the head, both roles.
  - **G427-4** (body 89): "I5 now waits for B's own row, so it fails at its refusal, the integration file's line 252": true (measured, both roles).
  - **G427-6** (body 1): the address form is the repository's own (2,048 PRs); unconfirmed for this ticket (Note G428-7).
  - **G427-11** (body 21/34): "caller (past 2684)" and "Today every cell past 2684": 2684 is the role-or-scope check (`isAllowedByRoleOrScope(req, ALLOWED_VERSION_ROLES, ...)`, 2684-2689): right. The 401 at 2679-2682 (body 31): right. The cheat's exception for pre-fix foreign children is now named ("a version a foreign connector minted before this change still carries a creation row naming it"): true.
- **(c) The NEW sentences about the bound and the residue:**
  - Body 7, "also **await** their `create:connector` row before the 201, for at most 2 s (`recordConnectorProvenance`, documents.ts 174-201); past the bound the 201 goes out without it": true (point 2a: every 201 within 2.02 s of its own start under a 12 s and a 40 s lock; 2.3 s write: 201 at 2.0 s without the row).
  - Body 38, "It waits at most 2 s (187-200): past it, a warn (195) and the caller answers 201": true.
  - Body 56 (Timing): "The wait is bounded at 2 s (documents.ts 187-200)": true. The gate's figures (40.0 s, nine of twelve, under 250 ms on develop) are gate 427's, quoted right. "With the bound, the same lock gives each 201 within 2.1 s (2008 to 2014 ms) (I9, both database roles)": true of I9's 8 s lock (my I9 runs: 2008-2013 ms; 5 more runs below); "the same lock" means the same kind of lock (gate 427's was 12 s and 40 s), and I measured those too: 2007-2008 ms for the version, creates 2.01-2.02 s after their own start. "a write slowed by 250 ms is still waited for (I11, C13)": true (both green, five of five; and my 1.8 s write).
  - Body 58 (Residue): every clause true and now measured, including the Prisma 5 s window (4.5 s lands, 5.5 s lost) and the minter's 404 until the row exists (2.3 s write: 404, then 201). The multi-tenant clause carries "(read from code, not run)"; I ran it (MT below) and it holds. It does not say the bound makes a cut-off write harmless: it says the minter is refused until the row exists.
  - Cheat Timing (line 9): true; "a cut-off write may land later or never": true (measured both).
  - Flow line 2 ", for at most 2 s": true. Flow "What proves it": the figures (23 change cells, 14 controls, 3856, 3833, 12 of 12, four refusal cells, three timing cells and the lock cell, "on the first head only the lock cell fails ... at 8 s", 7 more mutants) equal my measurements; but see G428-2 on how C12 and I9 are presented there.
  - Flow Limits (new sentences): the custody sentence has G428-1's width; the sign-cert/sign-wallet sentence is true.
- **(e) Test Evidence:**
  - Every figure re-derived and equal: 253 files 3856/3856, A 3833 (23), B 3855 (C12); unit file 37/37, 14/37, 36/37; real-SQL 12/12, 4/12, 11/12 both roles; the whole config differing only in I9 in both roles (mine: superuser B 293/142/1, head 294/141/1; secuura_app B 354/82, head 355/81: different database counts, the same single differing cell; 12 / 7 both-arm non-passing files here against the seat's 13 / 9, as with gate 427's G427-7); tsc rc 0 on head, A, B and the test tsconfig on head; eslint 0/0 x3 x3; shared vitest 1746 of 1747 (KS-278); docs-fragments OK with the same summary and identical ADVISORY lines on the head and the gated head.
  - Both hook verdicts are quoted verbatim with "This is NOT a pass", each labelled by push (first push b3d1a2c77144, this round's 26c79467e23e), and both equal the push logs. The refused first push is stated as a fact (17:53:32Z to 18:08:29Z, leg 16, nothing landed), and the record bears it out (point 6).
  - NOT run names the multi-tenant path for the bound and "Platform S's own HTTP timeout against the 2 s bound": complete for what the seat ran.
- **(f)** Nothing says or implies that KS-1688 was held on a question (body 13 states the card's condition and that the answer is on the ticket); nothing says the organisation-merge case is handled ("Ruled and NOT built here"); nothing says the bound makes a cut-off write harmless. No person is named (body 13 brackets the two names; the card id carries a first name, the store's id, as gate 427 noted). At-signs: 0 in the body and in both fragments; CR 0.
- **(d) Every sentence about ANOTHER route, read at the new head:**
  - `/sign-cert` (body 69; documents.ts 3360-3361): role-or-scope check 3377 (`isAllowedByRoleOrScope(req, ALLOWED_VERSION_ROLES, 'documents:write')`), load 3401, unknown 404 at 3403, `owner: source.owner` 3537, save 3560: **TRUE**.
  - `/sign-wallet` (body 69; 3634-3635): check 3651, load 3677, 404 at 3679, `owner: source.owner` 3738, save 3760: **TRUE**.
  - "neither handler has a `callerMay`, owner or `wasCreatedByConnector` term": **TRUE** (0 matches for `callerMay|wasCreatedByConnector|owner.id|Provenance` from line 3360 to the end of the file, which holds only these two routes after 3360; control: 63 matches in lines 1-3359). They copy `source.owner` but never compare it.
  - "Neither writes a provenance row ... this file's only `recordConnectorProvenance` calls are 861, 2811 and 3254": **TRUE** (grep: calls at 861, 2811, 3254 only; the other provenance writers are `recordOnBehalfOf` at 2574, 2804, 3023, 3127 and the create route's own `recordActionProvenance` at 845, none in either sign route).
  - "A creation-row gate on those routes would judge their SOURCE, which for a connector-created source carries its row (861), so it would admit the creating connector there too": TRUE as reasoning from code (gate 427's G427-3 finding); it describes a gate that does not exist, and says so.
  - The cost bullet (body 48): "Such a child carries the source's owner (3537, 3738)": TRUE. "QA gate 427 measured it for `sign-wallet` (404 at the first head, 201 on develop, both database roles)": TRUE as a quote of gate 427 (verdict 217); re-measured at the new head (see RULE: connector A on its own `/sign-wallet` child: 404 in both roles). "`sign-cert` was read from code": TRUE. The last sentence is gate 427's line 218, attributed as the gate's reading: TRUE as a quotation.
  - `/transfer-custody` (body 70; 2193-2194): check 2207 on `ALLOWED_TRANSFER_CUSTODY_ROLES` (2186, `= DOCUMENT_WRITE_ROLES`) or the `documents:transfer-custody` scope; load 2454; 404 at 2456; owner set at 2556-2562 (`UPDATE documents SET owner_user_id = ${resolvedHolderId}::uuid`); no `callerMay`, owner or organisation comparison anywhere in 2193-2600: the numbers and "asks nothing about the caller's relationship to the document" are **TRUE**. "So a caller holding a document-write role or that scope can name itself the new holder, become the owner, and then version ...": see G428-1.
  - The lifecycle-events sentence (body 39: "The third caller, 3254 in `POST /:id/lifecycle-events`, does not wait"): **TRUE** (3254 is a bare call, no `await`); the route at 3170-3171.
  - "`GET /api/documents/:id` (documents.ts 1258)" (body 63): 1258 is `const isCreatingConnector = userRole === 'connector' && await wasCreatedByConnector(...)`: TRUE.
  - `services.bicep` 818 (body 58): `{ name: 'MULTI_TENANCY_ENABLED', value: 'true' }` inside `resource originateService` (752-753, container `originate`, image 794): TRUE.

## Point 6: the guarantees
- originate `tsc --noEmit`: rc 0 on the head, arm A and arm B; the test tsconfig rc 0 on the head (planted control: rc 2, TS2322, on both configs). eslint per changed file, run from originate's folder: 0 errors 0 warnings on all three files on all three arms (planted control: 2 errors, 2 warnings on each arm). `packages/shared` vitest WHOLE, run from its folder: 1747 tests, 1746 pass, the one failure the KS-278 wallet-signature cell (packages/ is byte-identical on every arm: 0 diff lines). `node scripts/docs-fragments.mjs check`: OK on the head and on the gated head, the same summary (flow 117 legacy + 325 new, cheat 112 legacy + 325 new), ADVISORY lines identical.
- **Commit fields:** 26c79467e and b3d1a2c77 both have author and committer `kksecura` with the same address (sha256 of `author|committer` addresses equal, f7818ed7a8845b0d, for both); dates 2026-11-30T04:52:27+11:00 and 02:36:33+11:00. GitHub's commit list (my PR read) shows the same names and addresses for both.
- **The refused first push and the second push (the seat's record, read-only):** `push/real_1/status.txt`: driver started 17:53:12Z with `expect=26c79467e23e528caf19b52cea981250bb64ed32 old_origin_head=b3d1a2c77144...`; `push.out` line 4437 "PREFLIGHT FAILED on leg(s) 16 - fix the above before pushing. (13/16 legs ran)", line 4439 "error: failed to push some refs"; `push.rc` 1; `lsremote.txt` after: origin still at b3d1a2c77144. `push/real_2/status.txt`: started 18:11:30Z with the SAME `expect=26c79467e23e...`; `push.out` 4426 "PREFLIGHT INCOMPLETE — 13/16 legs ran, 3 SKIPPED. Nothing failed.", 4430 `b3d1a2c77..26c79467e  feature/... -> feature/...`; `push.rc` 0; `lsremote.txt` 26c79467e23e. So the commit pushed the second time is byte for byte the commit refused the first time (one sha, `b3d1a2c77..26c79467e` is a plain fast-forward), and the hook ran in full both times (leg 16's six per-member lines are in real_2's `push.out`, 4420-4425).
- **Nothing bypassed:** no `--no-verify`, `SKIP_PREFLIGHT` or `HUSKY` anywhere in the seat's push kit (searched `tools/existing/`, `launch_driver_c52_existing.py`, `push_run_c52.sh`); the pushlock refuses to push unless `core.hooksPath` is `.githooks` and `.githooks/pre-push` is executable (`pushlock_c52_existing.sh` 109-110), and pushes with plain `git push origin refs/heads/<br>:refs/heads/<br>` (233). The remedy between the pushes was clone copies of 24 services' `node_modules` into the pushing tree (DECLARED.md), not a code change: the sha did not change.

## New findings
### G428-1 (Medium; the body and both fragments): the custody sentence covers more callers than can use the path
- **Found:**
  - Body line 70 (NOT IN THIS PR): "So a caller holding a document-write role or that scope can name itself the new holder, become the owner, and then version the document through this route as its owner and read the child."
  - Cheat line 7: "a holder of a document-write role or of the <code>documents:transfer-custody</code> scope can make itself the owner through <code>POST /api/documents/:id/transfer-custody</code> and then version here".
  - Flow Limits: "A holder of a document-write role or of the transfer-custody scope can still make itself the owner through <code>/transfer-custody</code> and then version here (KS-2380)."
- **Tested** (head, superuser, the `custody` cells; each on a fresh owner-less document connector A created):
  - Another organisation's `ISSUER_ADMIN` naming itself: transfer 201, version 201. This is gate 427's path, and it is true.
  - **Connector B holding `documents:transfer-custody` and `documents:write`, naming its own principal: transfer 400 (`newHolderId must be a valid UUID`), version 404.**
  - **A person (role `user`) holding ONLY `documents:transfer-custody`, naming itself: transfer 201 (it becomes the owner), version 403.**
  - The same kind of person holding both scopes: 201, 201.
- **Why:**
  - `documents.ts` 2258 refuses a non-uuid `newHolderId`, and the email path resolves a `users` row, so a connector principal (`connector:...`) can never become the owner.
  - `connector` is not a document-write role (`DOCUMENT_WRITE_ROLES = ['ISSUER_ADMIN','ORG_ADMIN','SYSTEM_ADMIN','SUPER_ADMIN']`, `middleware/documentWriteRoles.ts` 37).
  - The version route still asks for a write role or `documents:write` (2684).
- **Severity:** Medium under the commission's rule, because the sentence misstates who keeps access. It does not block. The error runs toward overstating the exposure: it tells a reader that connectors and scope-only holders keep a way round, so nobody is told they are safe when they are not. The path that does exist (a person with a write role or both scopes) is stated.
- **Smallest change** (text only, the three places): "a person holding a document-write role, or both the `documents:transfer-custody` and `documents:write` scopes, can name itself the new holder ...; a connector cannot (its id is not a user id: 400 at 2258)".

### G428-2 (Medium; the multi-tenant path, the deployed one): under pool pressure a create's 201 waits the bound AND the pool's 5 s connection timeout
- **Found:**
  - The create route awaits the bounded row write (861) and then the pre-existing awaited registry write (`registerCrossTenantAwaited`, 866-869).
  - In multi-tenant mode the registry write first runs a `queryWithTenantGuc` SELECT on the tenant pool (`routes/verification.ts` 778-784). An unknown tenant falls back to the default pool: 10 connections, `connectionTimeoutMillis` 5000.
  - Each cut-off INSERT keeps its connection until the lock clears (`queryWithTenantGuc` has no timeout).
  - So once ten writes are pending, every create's registry SELECT waits 5 s and fails. The failure is caught and logged, and the create answers 201 at about 2 s + 5 s.
- **Tested** (MT table in point 2; gate 427's lock, 12 s, 13 connector calls, superuser):
  - Head: the version answered at 2013 ms; **all 12 creates at 7234-7249 ms**.
  - Develop: 8 creates at about 240 ms and 4 at 5241 ms.
  - Gated head: 10.2-12.0 s.
  - Person create and owner GET: 500 at 5.0 s on all three arms.
  - On the single-tenant path the tests run, the same load gives 2.21-2.22 s at the head: there is no registry SELECT there (`registerInPlatformRegistry` returns at `verification.ts` 776).
- **Why Medium and not Major:**
  - The commission's Major test is a 201 held beyond about 3 s on the path the tests run. On that path the head answers within 2.24 s.
  - On the deployed path the hold is bounded (7.2 s, by pg's connection timeout), not the lock's length as in G427-1.
  - Develop already holds 4 of the same 12 creates for 5.2 s.
  - The extra 5 s is the awaited registry write that the seat's S6 reading named, and that Wednesday is already routing as a ticket.
  - The round does make that path's worst case 2 s longer and spreads it from 4 creates to all 12. The body's "for at most 2 s" is true of the row's wait but not of the 201 on this path, and its NOT run line names the path, so no sentence is false.
- **Smallest change:**
  - None needed in this pull request.
  - Add this measurement to the S6 ticket: bound or reorder the registry await, and size the default pool against pending cut-off writes.
  - Optionally add one Residue clause: "on the multi-tenant path a create may also wait up to the pool's 5 s connection timeout when many cut-off writes are pending".

### G428-3 (Low; the flow fragment): C12 and I9 are presented as red-first cells on develop
- **Found:** the flow, "Red first, then green":
  - "on develop plus the new test files, the 23 change cells are red (... one finds that the 201 does not wait at all for a write that never settles)";
  - "on develop plus the file, the four refusal cells, the three timing cells and the lock cell fail".
- The body (89) and Wednesday's answer call C12 and I9 on arm A NOT evidence. Their red arm is the first head, which the flow names in the next clause.
- The facts are stated truly: C12 fails on develop at its floor (4 ms); I9 fails on develop at the bound-warn line (201s at 24-33 ms). But the fragment counts them with the change cells.
- **Smallest change:** "the 21 change cells are red ...; C12 and the lock cell also fail there, only because develop does not wait at all; their red arm is the first head".

### G428-4 (Low; tests only): two of my mutants on the changed lines survive the PR's suites
- **K6:** the write's catch moved onto the race. A cut-off write's late failure is then logged by nobody. Killer that should exist: I9, asserting one `record failed` warn per call after the lock (it already prints them).
- **K7:** the bound 2900 ms. Killer that should exist: C12 and I9, with a ceiling nearer 2000 (for example 2500 ms; my five C12 runs at load 13-15 took 2044-2123 ms).
- The code at the head is right on both.

### G428-5 (Note): the lifecycle-events route now logs a bound warning for a write nobody waits for
- Under a 4 s lock, `POST /:id/lifecycle-events` answered 201 in 10 ms, as on develop. The head then logged one `connector provenance record timed out` at 2 s; the row landed after the lock.
- No answer changes. The log line suggests the caller waited when it did not. Smallest change: none needed; or pass a flag so the third caller does not arm the timer.

### G428-6 (Note): a cut-off write that later fails logs two lines per call
- The bound's warn (195) at 2 s, then the write's `record failed` (185) when it fails. Measured: exactly one of each per call (3 s lock with a failing check; 8 s lock with the Prisma expiry).
- This is the design brief §A described ("a SECOND warn fires then"); the body's Residue names both lines. A log consumer counting warns per call should know.

### G428-7 (Note): the Linear address is the repository's form, unconfirmed for KS-1688
- See G427-6. No Linear read was made.

### G428-8 (Note): small text items
- Body 56: "the same lock gives each 201 within 2.1 s (2008 to 2014 ms) (I9 ...)" quotes I9's 8 s lock, while gate 427's figures in the same sentence are 12 s and 40 s locks. Mine at 12 s and 40 s are 2007-2008 ms (version) and 2.01-2.02 s after start (creates), so the claim holds for those too.
- Body 34 "(its comment 165-173)": 165 is inside the JSDoc, not its start. This is the seat's own listed imprecision, from the first head.
- The project CLAUDE.md's "Leg 16 gates ... (the script's default list)" omits originate, which leg 16 now checks (push log). This is gate 427's G427-11, still stale.

### G428-9 (Note): both-arm environment failures in my database
- Whole config, files not passing on BOTH arms: 12 as superuser (one of them `focused`) and 7 as secuura_app. The seat had 13 and 9. The same single differing cell (I9). A different database and socket, as G427-7.

## NOT TESTED
- Any box, gateway, real JWT from auth, Platform S's own calls and its HTTP timeout against the 2 s bound, the real data on either box, any deploy. No extranet call, no Linear read or write, no GitHub write.
- The multi-tenant path with a real platform database, per-tenant databases (`PROVISION_PER_TENANT_DB`) or the platform registry table. My multi-tenant runs used my one database as both platform and tenant database, with no `platform_document_registry`. The registry INSERT therefore always failed and was logged, which a real platform does not do. Only superuser was run there for the attack cells; the PR's own file ran in both roles.
- The pool count (point 2e) on the gated head (its first create never answered under the lock); the pool count in secuura_app (superuser only); my `life`, `custody`, `pool` and `seqload` cells in secuura_app (except `seqload` at the head).
- `/sign-cert` on real SQL (it calls the auth service; read from code); `/transfer-custody` beyond the four callers in G428-1.
- The four platform suites, preflight legs 3, 4 and 8, and the push hook (I pushed nothing). Leg 16 is taken from the seat's push log.
- The whole integration config on arm A (the seat did not run it either; gate 427's run covers the first head).
- Gate 427's mutants G1-G3, G5-G8, G10 and G12, and the builder's M1-M11, at this head. The lines they mutate are byte-identical to the gated head's (point 1), where gate 427 ran them.
- KS-1688, KS-1693, KS-2380, KS-2381 and KS-2382 on Linear (names only).

## The PR at the end
- 19:45:34Z, gh as kksecura, raw JSON through urllib: OPEN, not draft, not merged; head 26c79467e23e528caf19b52cea981250bb64ed32; base and develop's ref 90b085d96dd1; 2 commits, 5 files, +821 -9; mergeable true, unstable; updated 18:30:15Z (unchanged). **The body is byte-identical to the start's (`cmp`), sha256 d7bdb017fe20....**
- Postgres stopped at 19:45:34Z: `pg_ctl stop -m fast` on /private/tmp/g428/pg, rc 0. Afterwards: 0 TCP listeners named postgres, no socket file, 0 processes with `-D /private/tmp/g428/pg` (the proof script's one "match" was my own shell's command line). Socket folder moved to /private/tmp/g428/s.moved; data kept.

## Process disclosures
- **Files:** I wrote only under this gate folder (`_work/`: the clone, seven worktrees, `out`, `tools`) and under /private/tmp/g428 (outputs first, copied at the end). The fix seat's trees, its record, the vault and gate 427's folder were only read (gate 427's tools were copied into /private/tmp/g428/tools, never run in place). My attack file lives in `atk`, `atkB`, `atkA` only; `a` and `b` hold only the head's two test files over develop / the gated head; `mut` was restored to the head's bytes by sha256 after every mutant.
- **No push, no comment, no Linear, no extranet, no Docker** (a refusing stub was first on PATH and its log was never created), no box, no deploy. GitHub read-only as kksecura (`gh auth status`), PR bodies as raw JSON through urllib, at the start and the end; plus one read of five other PR bodies and two GitHub searches for the Linear address form.
- **Postgres:** started and stopped by its data directory only (above and at the end).
- **Slips, each named:**
  - My first shared-vitest launch pointed at `packages/shared/node_modules/.bin/vitest`, which does not exist (the binary is hoisted to the root); it ran nothing (FileNotFoundError) and is kept as `vitest_run.void-wrongbin.txt`. The counted run used the root binary from the package folder.
  - My attack file first failed to compile (an unused parameter, TS6133); fixed before any counted run.
  - The `process.on('unhandledRejection')` listener I put in the attack file is BLIND inside jest: its planted positive control was not recorded by it. Jest itself fails the running cell on an unhandled rejection (the same planted control failed its cell with the planted message, with and without `--unhandled-rejections=strict`), so "no unhandled rejection" below rests on every non-control cell passing, not on that listener.
  - My first `lock` phase released the lock as soon as every answer was in. At the head that was at 5.7 s, not the stated 12 s or 40 s (on develop too). I fixed the phase and re-ran the head for the full 12 s and 40 s; those runs are the ones reported. The early runs are kept as `atk_lock{12,40}_head_*`.
  - My `pool` cell on the gated head could not end: its first create never answered while the lock was held, so the lock was released only when jest's --forceExit killed the run (240 s cell timeout, 60 s afterAll timeout). The next run (develop) was clean.
  - The fix seat's G13 run touched provenance.ts in its own tree; mine did the same in `mut` and restored it by sha256.

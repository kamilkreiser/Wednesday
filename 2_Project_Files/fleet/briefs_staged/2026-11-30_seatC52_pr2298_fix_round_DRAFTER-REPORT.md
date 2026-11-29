# DRAFTER-REPORT: Seat C 52nd brief (PR 2298 fix round after gate 427), 2026-11-30

Read whole: gate 427 verdict (280 lines); C51 brief with STAMP, plan, both answers, READY lines 1-80; C51 HANDOVER (36) and DECLARED (53); C50 brief with STAMP, HANDOVER, DECLARED, two answers; C50 tool headers. Code at b3d1a2c771447cb9f80559c7cf809c38ac2d2469 in worktrees/s-c51-fix (rev-parse equal, porcelain 0, diffstat = the five files +641 -9). Ordinals: 'seat c 52nd' 0, 'seat c 51st' 1.

## (1) Commission facts measured wrong, overstated or unverifiable
- C1. "every raw statement of a request runs in ONE interactive transaction": WRONG by code. db.ts 178-199 wraps EACH raw call in its own `target.$transaction`; db.ts 375-377: "Under a scope it runs EACH raw call in its own transaction". (Gate line 33 is ambiguous; its line 85 says per statement.) So a transaction-scoped timeout on the INSERT cuts no other statement of the request.
- C2. "the existing C10, C11 ... a 250 ms slowed insert must still land": C10/C11 slow the mocked write by 60 ms (UNIT 28-31, 309-310). The 250 ms is the gate's attack-file trigger (attack file 335-336), not a PR cell. New cells I11 and C13 cover it.
- C3. "the row lost all the same" holds only on the single-tenant Prisma path the gate ran. Deployed originate sets MULTI_TENANCY_ENABLED true (services.bicep 818, originate container); that path (queryWithTenantGuc, tenant-guc.ts 178-205) has no transaction timeout, so a hung write commits when the lock clears (code reading; gate NOT TESTED line 262). So "a timed-out write is a lost row" is true for shape L, not for shape R.
- C4. "pool's maxWait about 2.2 s": it is Prisma's interactive-transaction maxWait (db.ts 354 names it; default 2000 carried, Prisma docs not read), single-tenant only. The pg pool path waits up to connectionTimeoutMillis 5000 (tenant-pool-manager.ts 172).
- C5. "red-first on arm A for every new cell": impossible for the bound cells (develop never waits: I9, I10, C12 answer fast there). Their red arm is B (the gated head). C15 (failed write) and C18 (pkey) are green on both arms (mutant killers). The brief says so per cell.
- C6. G427-5's pkey cell as a unit cell: the unit getDocument mock reads by stored id only (UNIT 39-40); feasible with a pk alias in the store. Headers cell: UNIT's post() returns no headers (206-212); needs extending.
- C7. Shape L cannot be built inside the closed file list: the INSERT's transaction is not reachable from documents.ts (a separate set_config through prisma is its own transaction). It needs provenance.ts, db.ts or packages/shared.
- C8. C50's body tool cannot be reused as is: it REFUSES a PREFLIGHT line (edit_pr_body_c50.py header 5-6 and assert at about line 24) because C50's push was fragment-only; this round changes Blockchain/Dev, so the hook will print PREFLIGHT (C51's push: 904 s, 13/16). C50's tree also had no node_modules; this round needs a full install.
- C9. "sign-cert and sign-wallet about 3347 to 3730": sign-wallet runs to at least 3764 (its 201). Cosmetic.
- C10. "past 2665": two body occurrences (lines 17, 30); line 27's "2665-2668" is the 401 and correct; the role check is 2670. None in the fragments.
- C11. Linear URL form is on disk (C49 drafts/pr_body.md line 1; W81 evidence pr2296_body_after.md line 9): `Linear: https://linear.app/secuura/issue/KS-1695`. No live read needed; KS-1688's URL by the same form is an inference, not verified.
- C12. Saved body: drafts/pr_body.md is 18,643 bytes WITH a trailing newline; 18,642 and sha16 90bf0257f0c1b78c without; 132 lines. Equal to the commission's figures. Only 16 hex of the sha256 are known; the seat gives the full one.
- C13. Unverifiable by me: KS-1693 as "nearest ticket" (carried from the body); Prisma's defaults; Platform S's timeout; which boxes deploy from services.bicep.
- Confirmed: both open cards choice None; org-merge card ruled a with no delivered line; build card ruled a with the quoted label and detail; I5 at INTEG 228-235 (precondition at 231); I7 256-262, I8 246-254; C51 HANDOVER 36 lines, DECLARED 53.

## (2) F1: the two shapes in this code
- Shape R (race in recordConnectorProvenance, documents.ts 174-187 only). Pending INSERT after the timer wins: keeps running; its .catch is attached, so no unhandled rejection. Pool connection: held until the INSERT returns (Prisma tx connection, or pg client until COMMIT/ROLLBACK), the same hold develop's fire-and-forget has. Late commit: YES possible, single-tenant inside Prisma's 5 s window, multi-tenant whenever the lock clears (unbounded); past 5 s single-tenant the commit fails and a second warn fires. Other statements: untouched. Multi-tenant: works unchanged. Normal-write cost: one setTimeout/clearTimeout, no round trip. Bounds pool wait and commit stalls too. 3240 (lifecycle-events, not awaited) gains a harmless timer.
- Shape L (transaction-scoped lock_timeout/statement_timeout). Needs provenance.ts (e.g. withTenant, db.ts 323-364) or db.ts/shared; in the proxy for all calls it would cut every slow statement. Pending insert: none; errors, rolls back, releases the connection at once, one warn, no late row. Does NOT bound Prisma maxWait (2 s), pg connect (5 s) or a COMMIT stall (erasure 259-260 names that limit). Other statements: not cut if in the INSERT's own transaction. Cost: one extra round trip per connector write; two more files.
- Recommendation: shape R, BOUND 2000 ms (= Prisma maxWait default; about 400x the gate's p90 create; 8x the 250 ms slowed insert; under the 5 s window). Cost named: residue text must say "may land later or never", not "lost". Put to Wednesday as STAMP F1.
- Cell design traps written into the brief: I9 lock 8 s (past the 5 s window) via a second superuser Client and SHARE lock, released in finally; tests assert a LITERAL ceiling (else the 10x mutant moves the ceiling with the constant); "one warn" = one bound warn before the 201 (a later expired-transaction warn is recorded); INTEG has no logger mock (needs jest.spyOn); --runInBand for whole-config runs (C51 already does).

## (3) Text proposals, verdict line, code line
- T1 Linear URL: verdict 233-234; form from C49 body line 1.
- T2 round header: no single line (summary of findings).
- T3 past 2665 -> 2670: verdict 133, 251; documents.ts 2670 (role check), 2665-2668 (401).
- T4/T5/T6 bound and residue: verdict 207 (smallest change), 200-205; documents.ts 174-187, 847, 2797; db.ts 191-198, 354; tenant-guc.ts 187-193; services.bicep 818.
- T7 sign routes rewrite: verdict 145, 216; documents.ts 3346-3347, 3363, 3387-3389, 3523, 3546; 3620-3621, 3637, 3663-3665, 3724, 3746; recordConnectorProvenance calls only 847, 2797, 3240; no provenance writer in 3346-3780.
- T8 sign-route child cost: verdict 216-218 (sign-wallet measured both roles; sign-cert code only); owner copied 3523, 3724.
- T9 I5 sentence: verdict 151, 221.
- T10 transfer-custody: verdict 146, 210-213; documents.ts 2172 (roles = DOCUMENT_WRITE_ROLES), 2193, 2440-2442, 2542-2548; connector path not run by the gate (265).
- F-T1 cheat line 7: verdict 160, 213, 253; F-T2 cheat line 9: 163, 207; F-T3 flow line 2: 207; F-T4 flow line 12: 146, 213, 218; F-T5 figures: 166.

## (4) Push and body-edit kit
- C51's kit refuses this round: pushlock_c51_newbranch_v3.sh 78 ("origin already holds ... NEW branch only"); commit_c51.sh 10 ("already carries a commit past the base").
- C50's existing-branch kit (derived from W81): push_run_c50.sh (tree gates: one commit on OLD origin head, paths in list, develop ancestor; develop equals BASE by gh api else STOP; census own PR as control, any other PR a STOP), launch_driver_c50_existing.py (refuses differing head, origin not at OLD_ORIGIN_HEAD, reused OUTDIR, empty paths; OVL_IGNORE_PRS = own PR), existing/pushlock_c50_existing.sh (one plain fast-forward of an existing branch; queue and lock; refuses running hook, load1 >= 16, changed state; exit 5 refused, 6 cannot say; gatetest stops before push), develop_gate.sh, overlap_gate.sh, pr_census_c50.py; commit_c50.sh (HEAD = gated head, rev-list = 1, staged = list, author equal to the gated commit's else STOP).
- edit_pr_body_c50.py: live sha16 assert, counted edits, PATCH, byte-strict read-back, expected new sha256 guard; REFUSES a PREFLIGHT hook line: must be hand-derived this round.

## (5) Not read
- Bodies of C50's pushlock, launch driver, develop_gate, overlap_gate beyond headers and refusal lines; .githooks/pre-push; C51's pg_c51.py and mk_base/mk_deps bodies; KS-1688 and the KS-1693/2380/2381/2382 tickets (no Linear call); live PR 2298 and develop state (no GitHub call); Prisma docs; Platform S code. EXPIRING-GRANTS row 46 located only (not needed by this round).

## (6) Sizes
- Brief: 179 lines, 45,478 bytes (wc). This report: 47 lines, about 8.8 KB (wc before this line's edit: 47 lines, 8,792 bytes).

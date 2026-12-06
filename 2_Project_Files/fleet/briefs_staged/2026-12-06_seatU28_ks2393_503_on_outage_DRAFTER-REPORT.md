# DRAFTER REPORT: Seat U 28th brief, KS-2393 (read 2026-12-06, develop bbd71d94a72b54a31612754c03d490e05cd3a727, tree not truncated, 7115 entries)

## Measured wrong, stale or overstated

C1. The card's "database is down" is overstated. At the tip, a database that dies MID-LIFE already answers 503: the flag stays up, the read throws, and `answerScopeReadFailure` (index.ts 1257) classifies it (ks1585 and ks2032 integration cells pin it). The 403 occurs only when the availability flag is false: a BOOT RACE (DATABASE_URL set, db.ts still retrying; the flag is set false only by probeDb, db.ts 123 to 126) or MEMORY-ONLY (no DATABASE_URL). index.ts comment lines 366 to 368 says so. The card and KS-2393 say "no database or in a boot race" and do not separate these.

C2. The card's "the check answers 'not live' and the request is refused 403" hides the heart of the build: `isLiveAdmin` cannot tell "not live" from "could not ask" (adminScope.ts 58 returns false for flag down, no tenant, no user, non-UUID alike). The discriminator is NOT in adminScope.ts but already exists in index.ts: `databaseExpected()` (line 2027) and `databaseNotReadyError()` (line 384), added by KS-2074 for the write side. The mint 403 (line 1458) comes before the KS-2074 503 at the save, so for an ADMIN the 403 wins. The brief's edit uses them.

C3. Line numbers: lines 53 to 55 are right at the tip (the 403 sentence; the whole block is 47 to 56). KS-2393's own description says "lines 54 to 58" at develop 013afdf5ed42: stale. The card's KS-1952 line "verification.ts line 840" is stale: the tip has the connector 503 at routes/verification.ts 745 to 747 and the document-type 503 at 833 to 835.

C4. KS-1952 has no Retry-After and no special code: body is `{ success:false, error:{ code:'SERVICE_UNAVAILABLE', message } }`. The security service already uses the identical shape (11 hits of SERVICE_UNAVAILABLE in index.ts; zero Retry-After in index.ts and verification.ts, each search had a control that hit).

C5. The commission said KS-937 holds "four paths" under s-c57-*; Seat C 59th's HANDOVER.md and the directory listing show FIVE trees: s-c57-fix, -base, -a, -mut, -t, all under /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees. The brief names five.

C6. The card says the check applies to "tenant-level" mint and revoke and "the organisation path to match". Both paths sit in the same try block per route, so ONE statement per route covers all four cases. No other caller of either function exists in the security service's index.ts (grep, control hit). Callers in OTHER packages: unverified (code search was not used, per the commission).

C7. The package has no lint script (scripts: dev, build, test, test:watch, test:coverage, test:integration). The commission's "package lint" has no target I could name; brief item 7 tells the seat to find the repo's lint and name it in the plan mail.

C8. Linear: KS-2393 is Backlog, no assignee, no comments, no labels, one subscriber (kamil.kreiser at the secuura.ai domain, also creator). KS-2032 is In Progress, assigned to that same account, one comment (2026-11-06, PR 2066 ready for gate; it already says "With no database or in a boot race it reads 403, not 503"), one subscriber, PR 2066 attached; the comment mentions ORG_ADMIN and ISSUER_ADMIN keep minting after demotion (KS-2063).

## Existing tests pinning the old answer (census)
- Pins the outage 403: ks2032-tenant-level-liveness-read.test.ts D1 (lines 174 to 179). But the stub sets no DATABASE_URL and vitest.config.ts forces `DATABASE_URL: ''`, so under the recommended rule D1 is memory-only and stays 403 unchanged; its TITLE ("no database at all") becomes ambiguous.
- No existing cell drives flag-down WITH DATABASE_URL set at the ADMIN mint or revoke; so the new cells are the red-then-green proof.
- ks1533, ks764, ks578: memory-only or pure policy; unaffected. ks2074: platform roles only, unaffected.
- Not run by me: no test was executed; the census is by reading and search only.

## Unverified sentences in the brief
- Fact 3: "no other caller in index.ts" is searched; callers elsewhere unverified.
- Fact 6: that every no-database file is memory-only was read for ks2032, ks1533, ks764, ks742 (zero DATABASE_URL hits); ks578 and ks1370/ks888 not read in full. The "integration cells pin 503 for a cut-off app role" is from the grep lines 285 to 298 (ks1585) and 334 (ks2032), not run.
- Step 2's edit: the exact placement (first statement in the try) and that `isInfrastructureDbError` then answers 503 for code DB_NOT_READY are read (line 1229), not executed. The stale-flag window (DB reachable, flag false up to 30 s, db.ts DB_RETRY_MAX_MS) would also answer 503: accepted cost, as KS-2074 states.
- Step 3: a revoke cell needs the key present in memory; with the key absent and flag down the route already answers 503 (index.ts 1689 to 1695). Read, not run.
- Step 6: that the one subscriber is a person other than the board account: unverified. I could not establish whether this Linear account is the board account or Kam; the brief defaults to sending the text to Wednesday first.
- ordinal counts (28th 0, 27th 1) were re-run by me: measured.
- "PR title / hook / gate tier 1" lines are the commission's, not independently checked.

## Open decisions for Wednesday (recommended default)
1. Memory-only (no DATABASE_URL, flag down): keep 403 (default, matches KS-1377/KS-2074 and D1). Alternative: 503 for memory-only too, which would turn every no-database test file red and is not a "retry shortly" state.
2. 503 body and message: reuse the existing `answerScopeReadFailure` text ("Admin access could not be read, so no key was issued" / "...so the key was not revoked"), no Retry-After (default; matches KS-1952 and KS-2074).
3. Where the guard sits: in each route's try block (default, no circular import), versus making adminScope.ts functions throw (needs databaseExpected moved out of index.ts).
4. Whether the organisation-path wording "as the organisation path is" (adminScope.ts line 55) and the header comment lines 11 to 12 are rewritten: default, rewrite 53 to 55 only; leave the function-level contract (returns false/empty) unchanged.
5. Lint command for the package: unknown, left to the seat.
6. KS-2393 comment: default is text to Wednesday first.

## Size
Brief byte count: see the `wc -c` line in my final reply (re-measured after the last edit; was 9595 before the final one-line edit).

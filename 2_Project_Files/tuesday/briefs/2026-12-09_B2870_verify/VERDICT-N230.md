# VERDICT B2870 - G1 gate of N230 (B2853B, RD-1024), round 1 of 2

Gate: Opus claude-opus-5-5, read-only, 2026-12-09. Subject 5891b7e0..f91dbe8a24668b5c52bd761f7d8c606c412daa10, datasecau/Reporting_Dashboard_Au.

**Verdict.** The branch does what the kit ordered: one new test file that refuses viewer, end_user and no-session callers on the four connect routes with 0 counted reads and 0 connects, one comment-only change, and counts that match both raw VERDICT lines; every mutant kill is a real assertion failure. No Blocker or Major. Two Minor findings: the read counter covers only the two methods the kit named, so a read through `getAllDataSources` would go uncounted. R3 is held by the sign-in middleware, not by the route gate, and no mutant ever turned it red.

## Findings

- **F-1 Minor. The counter misses one store read path.** File: `__tests__/rd1024-refused-caller-reads-nothing.test.js` (PRELOAD_SOURCE, about :45-:70). Store: `backend/jsonStorage.js:4168` `getAllDataSources()` and `:4177` `getActiveDataSources()`.
  - The preload wraps only `getDataSourceDecrypted` and `getDataSource`, which is the kit's Q-2 default. Both reach the file through `getAllDataSources`, which is not wrapped.
  - The hole: a product change that reads the source before the gate stays green on all 5 cells. For example, `(await jsonStorage.getAllDataSources()).find(...)` above `requireAdminFor`, or a direct `readFile(dataSourcesFile)`. The gate would still answer 403, no connect happens, and the counter counts 0.
  - The cells also never check the 403 body, so the property is pinned at the store for two named methods, not for every read.
  - Who it hurts: whoever relies on "reads nothing" as a guard against a future refactor.
  - How I know: I read the preload and jsonStorage.js:4168-4285 at f91dbe8a. Only one class defines `getDataSourceDecrypted` in backend/ (git grep), so the wrap does land on the right class.
  - Fix, optional: also wrap `getAllDataSources`. Its calls during the settle window would need the same quiet-window discipline.
- **F-2 Minor/Info. R3 is never shown red, and it tests a different layer.** File: `server.js:2727-2734`.
  - The sign-in middleware answers a request with no session 401 before any handler runs. R3's 0 reads therefore pin the middleware, not the four gates.
  - The lane killed R1, R2 and R2 again, never R3. The STATUS D-3 explanation is correct by code.
  - Reading the code shows R3 can still fail: drop the middleware and `requireAdminFor` answers 403 for user undefined, which breaks the 401 assertion. That failure was never measured.
  - R3 also leaves out POST /api/data-sources/:id/test with no session. The kit ordered that, for the limiter budget.
- **F-3 Info.** `accessAudit.js:45` still reads "the full path of the request". The STATUS lists this under FOR RECORDS, and it is outside C1's ordered :47-:48.

## Answers

1. **Who can call the four routes.** Methods are POST, GET, GET, POST (rd1011:38, and T1 uses the same METHODS).
   - Callers: any signed-in user of any role, a caller with no session, and a session whose user is not in the store (the middleware sets role `viewer`, server.js:2790-2796).
   - `adminGateRefuses` ends `return !(user && user.role === 'admin')` (authEnforcement.js:647). Once sign-in is configured, every role other than exactly `admin` is refused, including any role outside the design list and case variants. Reading the code closes the STATUS NOT TESTED "roles beyond end_user".
   - Cells:
     - Viewer: R1, 4 routes.
     - end_user: R2, 4 routes; the stored role is asserted.
     - No session: R3, 3 routes.
   - Each cell asserts status, then reads 0 counted at the store's prototype methods (not at the response), then connects 0 from the fence ledger.
   - Hole: F-1.
2. **accessAudit.js +2 -2.**
   - The change touches only comment lines :47-:48 and is plain ASCII. No code line changed.
   - `path: requestPath(req),` still appears exactly once, and `path: req.path` 0 times (base also has 1).
   - No test or script under `__tests__` or `scripts` matches the old or the new wording. Control: the old phrase is found at base in accessAudit.js:48.
   - Nothing in the diff is outside what the kit ordered: 3 paths, all owned.
3. **Can each new test fail?** Lane run 2 (05:47:22-05:48:18). All 24 judge lines PASS. T1 is green at BASE and at head. The neighbours plus T1 come to 350 tests in 20 suites (my sum of the judge counts is 350).
   - MB1 turned R1 and R2 red on a toEqual diff: reads 2, expected 0.
   - MB2 turned R2 red: 200/2/1, 200/2/3, and so on, against 403/0/0.
   - MB3 turned R1 and R2 red on the setup route: 200/2/1.
   - All of these are assertion diffs, with no time-outs or load errors. Each mutant's do and undo blob hashes are logged, and a4 restored the BASE blobs with porcelain 0.
   - Run 1 used the pre-edit bytes (T1 00eec646, accessAudit 9892e2eb). Diffing it against run 2 shows only those two blobs and the clock lines differ.
   - Run 1 proves the earlier bytes passed the same judges. It says nothing about the committed bytes. Run 2 does: T1 1fdc5bb9 and accessAudit b7da2640, which equal the commit's blobs by GET.
   - K1, K2 and R3 were never turned red (F-2).
4. **Counts.**
   - The file says 7084 tests in 462 suites. Both raw logs end `Tests: 7084 passed, 7084 total` and `Test Suites: 462 passed, 462 total`, with `VERDICT: PASS - 7084/7084 tests passed across 462 suites (jest exit 0)` in both verify-plain.log and verify-linux-update.log.
   - The base pair was 7079/461, so the change is +5 tests and +1 suite, which is T1.
   - No existing test was changed, because the diff touches no existing test file. No skipped or pending tests appear in the totals.
5. **CodeQL.**
   - cq.out names base=5891b7e0 and head=f91dbe8a. The trees/ folder holds both shas, and cq.rc says rc=0.
   - Results: 29 at head and 29 at base. KEPT 0, NEW 0, GONE 0, high+ 0, and the verdict JSON is empty.
   - The wrapper differs from B2853D's only in T, base and head (runcq.diff). Its lock release uses `mv -n` to the quarantine. This is noted, and harmless here.
6. **Secrets, names, B-numbers, seat ids.** None found.
   - Scan over the commit's message and diff: no person name, client email, B-number, seat id or sha-like string.
   - The GUIDs are made up and the secret is `rd1024-made-up-value`.
   - The author is the repository's configured noreply identity.
   - gitleaks found no leaks in the range, and its control fired with 1 leak.
7. **PRIOR WORK.** True.
   - Branches by GET: 572. 1 matches `rd-?1024|b2853b`, and that match is this branch, pushed after the seat's count of 571. Control `b2831a`: 1.
   - PR search `"RD-1024"`: 0. Control `"RD-387"`: 1.
   - At base, `RD-1024` appears only in HISTORY.md (git grep).
   - Ref = f91dbe8a and main = 5891b7e0 by GET. Compare main...f91dbe8a: ahead 1, behind 0, merge base 5891b7e0, 3 files, +219/-0, +2/-2, +3/-3. Open PRs: 0.
   - NOT TESTED: the roles beyond end_user are closed by code (answer 1). Hosted CI and CodeQL stay open, and need the PR.

## FOUND / TESTED / HOW
- FOUND: F-1 Minor, F-2 Minor/Info, F-3 Info. No Blocker or Major.
- TESTED (by reading): the commit diff, server.js four routes plus the middleware plus requireAdminFor, authEnforcement:634-647, jsonStorage data-source methods, all lane, judge and run1 logs, both verify logs, cq outputs, gitleaks outputs, and GitHub compare, ref, PRs, branches and search by GET.
- NOT TESTED: no jest or whole suite was run (whole suite: NOT RUN), no mutant was run by me, and no hosted check was run.
- HOW: git read verbs on .tools/b2853b/wt and the two nodot trees (all porcelain 0, HEADs f91dbe8a and 5891b7e0), plus gh GET. Scratch is in fleet/state/g2870/.

GATE B2870-N230: GO WITH FINDINGS

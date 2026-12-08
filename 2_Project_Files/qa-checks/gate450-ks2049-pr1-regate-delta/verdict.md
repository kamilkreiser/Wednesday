PR 2318: GO WITH NOTES (at head 82a2f2c0a24c654ee1fa1411fd2c0b62fac30f7a; tier 1)

Gate 450 (tier 1, claude-opus-5-5), 2026-12-08, second check round, delta only. Findings only: nothing fixed, pushed, posted, mailed, merged, deployed or written to Linear or GitHub; GitHub was read by GET as `kksecura`. **Scope:** this GO means gate 448's seven findings are answered at this head, gate 448's other results are carried and nothing in the delta disturbs them. It does NOT rule on the two disclosed effects. Those stay on Kam's open card, and per HOLDS nothing merges before he answers it. Neither the head nor develop moved during the gate.

**Pins.** First read `Tue  8 Dec 2026 03:08:07 UTC`; before this verdict `Tue  8 Dec 2026 03:26:22 UTC`.
- At both reads: open, not merged, not draft, mergeable true, unstable. Head 82a2f2c0, 12 commits, 17 files, +762 -49. Develop 2ce4a5aa.
- Body: 8688 bytes, sha256 62f2549e…ca19 (equals the pin and `pr_body_readback.md`); read three times, `cmp` rc 0.

**BLUF.**
- All seven gate 448 findings are CLOSED, each measured. G448-2318-2 I measured in-process: transfer's real `readDocumentOwner` → the gateway's real proxy route and auth → originate's real provenance and tenant resolver. A tenant-B token is read in tenant B. The same read sent straight to originate reads the default tenant.
- No Major. One Medium: both docs fragments still call the e2e fixture "written". Two Lows: surviving owner-read mutants that still refuse. Notes.
- The builder's suite and mutant figures reproduce (668/25, 29, 21+8, 639/24, the cell sets). Their bicep compile, ruff, check:openapi and originate generate I did not re-run. No red at the head is green on the control head or on develop.

## GATE 448'S FINDINGS, ONE LINE EACH (verdict line numbers counted by me: 19, 30, 44, 49, 56, 58, 63, the same as the drafter's)
- **-1 (l.19) CLOSED.** `transfer.test.ts:1189-1194` opens with `openAsOwner` and reads as the owner. New cell `ks2049…test.ts:344` (G8) reads history[0] and the stored opener. D1 reddens G8 and the history cell; D2 reddens G8; D3 reddens G8 and 16 inheritance cells. Only simple is pinned per type (Note 1).
- **-2 (l.30) CLOSED.** `documentOwner.ts:31` reads `SECUURA_API_URL` (default `http://api-gateway:8080`), routed by `proxy.ts:657-661` (auth, scopes, proxy to originate). `auth.ts:771` sets `x-tenant-id` from the verified token, and `proxy.ts:292-294` vouches to originate only. Chain probe C1: tenant B, `vouched`. This needs GATEWAY_VOUCH_SECRET set (Note 2).
- **-3 (l.44) CLOSED.** Body line 4: the e2e file "is NOT changed (a held patch is in the builder's record, not in this PR)". The fragments were not fixed (G450-2318-1).
- **-4 (l.49) CLOSED.** `documentOwner.ts:44` refuses on 403 and 404 only. My real-server sweep of 25 statuses: 403 and 404 give `refused`; every other 4xx tried (400-451), every 5xx, 201, 204 and 206 give `failed`.
- **-5 (l.56) CLOSED.** R17 (`:258`) uses two real servers. M10 now reddens R17. My 301, 302, 303, 307 and 308 each gave `failed`, and the second server got 0 requests.
- **-6 (l.58) CLOSED.** `services.bicep:1954` names the gateway app (597; external ingress, port 8080). `docker-compose.yml:1378` names `api-gateway:8080` (service 411, the same network). The bicep compile is NOT TESTED.
- **-7 (l.63) CLOSED.** Body line 5 adds "any gateway path" and hook legs 3, 4 and 8. The false acknowledgement-box sentence is gone (0 matches).

## FOUND
**G450-2318-1 (Medium; a fragment clause with no code in this PR). READ ONLY.**
- The cheat fragment (line 5, unchanged this round) says "the e2e and Python fixtures (written, NOT RUN)". The flow fragment (line 9, X6, rewritten in c3) says "the e2e and Python fixtures, written and NOT RUN".
- `tests/api/transfer.api.spec.ts` is not among the 17 files, which is G448-2318-3's fact. The body was corrected; the fragments, which ship in the PR, were not.
- Why it does not block: this is docs text. It does not touch the authorization surface. The body, which is the PR's record, states the fact truly.
- Smallest change, in both fragments: "the Python fixture, written and NOT RUN; tests/api/transfer.api.spec.ts is not changed by this PR". Best made before merge, since a merge is already held on Kam's card.

**G450-2318-2 (Low; surviving non-equivalent mutants of the owner read's status split). MEASURED AT RUNTIME.**
- MD409, MD410 and MD451 (each adds one status to `refused` at `documentOwner.ts:44`) survive all 668 cells. My real-server cells kill each one.
- Not Major: under each mutant the opening is still refused (403, 0 rows, 0 notices), never admitted. The statuses gate 448 named (400, 401, 408, 429) are each pinned by R15. Gate 448 graded the whole class Medium; three leftover statuses are narrower.
- Smallest change: widen R15's `it.each` (`:239`) to [400, 401, 402, 405, 408, 409, 410, 422, 429, 451, 201, 204].

**G450-2318-3 (Low; surviving mutant MT: the timeout raised from 5000 to 600000 ms). MEASURED AT RUNTIME.**
- MT survives all 668 cells. My E5 cell (a real hanging server; `failed` at 5003 ms) kills it.
- This is gate 448's Note ("R14 pins only that a signal exists"), carried. Not Major: the read still fails closed; only the wait changes.
- Smallest change: one cell with a real hanging local server that expects `failed` in under 7 s.

**Notes (not blocking, each with the reason).**
1. D3a, D3c, D1a and D1c (opener or history[0] wrong for sale only, or corporate only) survive. The door has one write path for all three types (`index.ts:582-620`), so each mutant needs a type branch the code lacks. G448-2318-1's named fix is in.
2. The tenant goes through only when GATEWAY_VOUCH_SECRET is set at both the gateway and originate. Chain probe C8, both unset: `unconfigured`, default tenant, a tenant-B owner gets 404 and the opening 403.
   - bicep sets the secret on both (706, 846). Compose defaults it to empty (452, 610), so a stack without the secret refuses non-default-tenant owners.
   - This is the platform's KS-1032 fail-closed rule, the same for every gateway read, not this PR's. Body line 25 leaves the condition out.
3. When `ENABLE_MOCK_ENDPOINTS=true` (refused in production per the `index.ts:883` comment, read only; compose defaults to false; bicep does not set it), `verification.ts:945` answers GET `/api/documents/:id` before the proxy. It answers for a document the gateway holds as pending_approval or rejected (lines 956, 1001, 1027), with no `owner`, so the read fails and the opening gets 503. It fails closed, but it is a third gateway effect that is not disclosed.
4. The gateway's test-token path (dev and test only) sets no `x-tenant-id`.
5. MEN (id not encoded) is equivalent: `DOCUMENT_ID_PATTERN` `/^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$/` accepts nothing that `encodeURIComponent` changes (my sweep of 0x00-0x10F: 0). M4a is equivalent, as gate 448 found.

## THE DELTA
- `git diff --numstat a8fe4671 82a2f2c0` equals GET `compare` (`cmp` rc 0; a perturbed copy differs, rc 1): 4 commits and 7 files, matching claims 4 and 7.
- PR numstat (merge base 4525dd21 to head) equals `pulls/2318/files`, 17 rows (`cmp` rc 0; perturbed rc 1). The new file is `deployment/azure/services.bicep`; none was dropped.
- `services/transfer/src/index.ts` has sha256 31533ade… at both heads (untouched this round).
- Commit messages, delta diff, title and branch: no closing word followed by a ticket id; no card id; 0 at-signs in added lines. A planted control string was caught. The fragment's "closed by this change; KS-2049" is an unchanged context line that the builder disclosed.
- R3(a): `ORIGINATE_SERVICE_URL` in services/transfer: 0 (control `SECUURA_API_URL` 6). Trailing slashes stripped; a malformed URL is `failed`; only accept and authorization are sent; the timeout measured 5003 ms. The empty-env cell was not run (it needs DNS); by source it falls to the default.
- R3(e), by program, control head against head: no title or expect line lost in any file under `__tests__`. R14's URL constant was renamed, and only the ks2049 file changed (13→18 titles, 29→44 expects); transfer.test.ts has 55/55 titles and 106/106 expects.
- R18 proves only the header shape (gateway URL, token unchanged, keys exactly accept and authorization); the tenant is proven by my C1. The body (lines 6, 54) truly calls it "read in code only".

## THE GATEWAY ROUTE
The chain probe (`_work/g450_chain_probe.test.ts`) ran on loopback with a synthetic key and secret: 8/8, rc 0.
- C1: a tenant-B token is read in tenant B, `vouched`. C2: sent straight to originate, the default tenant and 404. C3: a token with no tenant reads the default.
- C4: an expired token, 401 and `failed`; originate not reached. C5: an OAuth token without documents scope, 403 and `refused`. C6: one with `documents:read` reads the owner. C7: no token, 401 and `failed`. C8: no secret, as in Note 2.
- Past the global limiter, 429 gives `failed` and a 503 opening (my status sweep). The limiter itself (`index.ts:493`, `trust proxy` 1) is read only.

## THE TWO DISCLOSED EFFECTS (reported, not ruled)
- (i) True to the code (C5).
  - `requireScope` lets `jwt` and `email` through (`scopes.ts:36`). Login mints carry no `authMethod` (`auth jwt.ts:205`), so only OAuth-minted tokens meet the scope check. Wallet and social logins are unaffected.
- (ii) True to the code, read only. The global limiter has no keyGenerator, so it keys on `req.ip`; with `trust proxy` 1 that is the transfer service's address, and every owner read shares it.
  - Production allows 300 a minute (`RATE_LIMIT_MAX_REQUESTS`); non-production allows 10000. Past it the gateway answers 429, which gives 503.
  - The budget is per gateway replica (memory store) and per transfer egress address.
- Undisclosed: Note 3's mock-endpoints interceptor and Note 2's dependence on the vouch secret. Both belong on the card before Kam answers.

## THE MUTANTS
40 mutants on scratch edits of the head worktree. Each was proven landed (marker 1, one file in numstat), ran the whole 668-cell suite, and was restored (sha256 equal).
- **Killed:** M1 5, M2 9, M3 18, M4b 6, M5s 19, M5a 1, M5c 1, M6 2, M7r 1, M8 1, M9 15, M10 1, M11 2, M12 2, M13 1.
- **Door:** D1 2, D2 1, D3 17, D4 5.
- **This round's:** MB 3, MU 3, MD 4, MD400/401/408/429 1 each, MR403 1, MR404 2, MH 1, D3s 1.
- **Survivors:**
  - M4a and MEN, both equivalent;
  - MD409, MD410 and MD451 (G450-2318-2) and MT (G450-2318-3);
  - D3a, D3c, D1a and D1c (Note 1).
- Gate 448's anchors still land, except M7, whose `>= 400 && < 500` text is gone; I re-anchored it as M7r (5xx refused).
- MB and MU send to 127.0.0.1:9, so R17's real fetch makes no DNS query.
- The builder's sets (D1, D3, M1, M3, M4b, M5×3, M10, MD, MB) match mine cell for cell.

## THE COUNTS (Node v26.8.1 every run, load1 under 6)
- Base 639/639 in 24 files; control head 660/660 in 25; head 668/668 in 25, failing set empty. The new file at the head, twice: 29/29. At the base, twice: 21 RED fail, all by AssertionError, and 8 controls pass (copied in untracked, moved out after, base clean).
- `tsc --noEmit` rc 0. ESLint API over the 11 touched .ts files: 0 errors, 1 warning (`index.ts:666`, there before).

## CARRIED FROM GATE 448, NOT RE-TESTED
Census, newly-refused table, inheritance, the former owner. The delta cannot disturb them: `index.ts` is byte-equal, and only the read's address and status split changed (plus cells and the history fixture). The callers are untouched: the builder's 9 call sites, and my grep found no other reader.

## THE MERGE RESULT
`merge-tree --write-tree origin/develop head` rc 0, tree 1e468c6f. `refs/pull/2318/merge` (4bc41657) is current: parents 2ce4a5aa and 82a2f2c0, the same tree. Against the head it adds only PR 2316's 3 CI files; the transfer, gateway, originate and packages trees are equal.

## THE HOOK (13 of 16 legs is not a pass)
`push.out` line 4451 reads "PREFLIGHT INCOMPLETE — 13/16 legs ran, 3 SKIPPED"; line 4452 names "legs 3 4 8". Those legs did not run.

## NOT RUN BY ANYONE (each: does it matter for a GO)
- **The four platform suites live.** No. The CI rows ran: Schemathesis is green; the Akto, k6 and Playwright reds are environmental and are also red on develop.
- **The Python fixture.** No. It is untouched in the delta and AST-parses here. ruff is not installed here, so "ruff-checked" is NOT TESTED.
- **The gateway, originate and a non-default tenant, live.** Not blocking. My in-process chain ran the real code (C1). What remains is the network, the deployment and the vouch secret (Note 2).
- **Hook legs 3, 4 and 8.** No. They are local-stack legs, the delta's code touches transfer only, and the CI stack rows ran.

## ANY RED CHECK
- At the head, 22 rows, no next page (no `link` header), equal at both reads (03:24:51 and 03:26:23). 18 completed green or skipped; 4 red.
- **Akto:** "REFUSED: config.aktoImageVersion 2.46.5 is behind … 2.50.8".
- **k6:** "2 run account(s) cannot log in".
- **Playwright:** "systemTest/oxlint is not installed".
- **Code Security Gates:** its FAILED-line set equals develop's (job 147124228217) exactly; the control's run was on the old base.
- All four are red at a8fe4671 and at develop 2ce4a5aa. Dependency Audit was red at a8fe4671 and is green at the head. Nothing is still running.

## NOT TESTED
- The bicep compile: no bicep CLI outside a credentials folder (the builder's sits in `4_Credentials`).
- ruff. Node 24.
- The empty `SECUURA_API_URL` cell (it would need DNS off loopback).
- A live stack, Azure ingress and the global limiter in-process.

## PROVENANCE
- PR, pins, body ×3 | `_work/g450_pr_pin1.json`, `g450_pr_pin2.json`, `g450_body{1,2,3}.raw` | read 2026-12-08 03:08 and 03:26 UTC
- Clone, numstat, compare | `_work/g450_clone.out`, `g450_files_api.tsv`, `g450_compare.tsv` | read 03:08-03:09 UTC
- Suites, tsc, eslint | `_work/g450_suite_*.out`, `g450_tsc_head.out`, `g450_eslint_head.out` | read 03:11-03:12 UTC
- Probes | `_work/g450_chain_probe.*`, `g450_owner_read_probe.*` | read 03:15 and 03:18 UTC
- Mutants | `_work/g450_mutants.out`, `g450_mutants_b.out`, `g450_mut_probe.out` | read 03:19-03:28 UTC
- Cells, body diff, scans | `_work/g450_cells.out`, `g450_body_vs_g448.diff`, `g450_scan.out` | read 03:22-03:24 UTC
- Check rows, logs | `_work/g450_checks{1,2}.out`, `g450_log_h_*.txt`, gate 448's `g448_log_{h,d}_csg.txt` | read 03:24-03:26 UTC
- READY mail and the seat C 73rd record (read and grep only) | read 2026-12-08

**First-attempt harness faults (6, in `_work/g450_faults.txt`).** Of note: the first shared build left the update notifier on, and npm made one GET of `registry.npmjs.org/npm` (version metadata only, no package).

**Writes outside this lane: none.** Everything is under `_work/`: the clone, worktrees, node_modules (cp -c from gate 448), the npm home and the probes. The user npm cache was not used. Probe files sat in the head worktree only while running, then moved to `_work/g450_trash/`.

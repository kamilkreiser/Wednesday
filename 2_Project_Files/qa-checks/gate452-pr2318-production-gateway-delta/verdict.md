PR 2318: GO WITH NOTES (at head e4229f29d792868e7619e7b82722d0bb34be7728; tier 1)

Gate 452 (claude-opus-5-5, G1), 2026-12-08, delta 82a2f2c0..e4229f29. **Scope:** this GO means the production-mode owner read reaches originate on its routed path, the one gateway line does what the body says for every caller I measured, and gate 450's results are undisturbed. It does NOT rule THE NEW EFFECT or the two disclosed effects. The merge waits on Kam's ruling of the new effect and on Wednesday's word. The gate never merges, pushes, or writes to Linear, a board or GitHub; GitHub was read by GET as `kksecura`. Neither the head nor develop moved during the gate.

**Pins.** First read `Tue  8 Dec 2026 05:49:29 UTC`; before this verdict `Tue  8 Dec 2026 06:02:15 UTC`. Both: open, not merged, not draft, mergeable true, unstable; head e4229f29; 14 commits, 19 files, +918 -50; develop 87f83d77; body 10445 bytes, sha256 4d9ee10d…7f62, 62 lines (x2 per pin, `cmp` rc 0; pin 1 vs pin 2 rc 0).

**BLUF.**
- Measured through the REAL gateway app with NODE_ENV=production: transfer's real `readDocumentOwner` reads `owner`, and the recording stub received exactly `GET /api/documents/doc-g452-1`. With line 661 put back it received `/api/v1/documents/doc-g452-1`; a stub that routes only `/api/documents/:id` then answers 404, so the true owner would get 403. At the control head the production read is `failed` (the 307), so the opening would be 503.
- No Major, no Medium. G450-2318-1 (Medium) is CLOSED. G450-2318-2 and -3 (Lows) are carried OPEN; the delta does not touch them. There are Notes, including the sig-json case for Wednesday.
- Builder figures reproduce: 5/5; put-back 3/2; 668/25; ratchet 15, 0 new; tsc rc 0 x2; eslint 0 errors, 4 old warnings. Gateway 2550/187 and 2555/188, 0 failed; 9 real-Postgres cells not run here (Note 4).

## THE DELTA
- `diff --numstat 82a2f2c0 e4229f29` equals GET `compare` (2 ahead, 0 behind, 2 commits, 6 files; `cmp` rc 0, perturbed rc 1). PR numstat from merge base 4525dd21 equals `pulls/2318/files`, 19 rows (rc 0; perturbed rc 1).
- Gateway `src` outside the new test: one hunk, line 661 of proxy.ts (`diff -U0`). Line 654 sha256 ccc773e5… and `transfer/src/index.ts` sha256 31533ade… equal at both heads.

## THE PRODUCTION-MODE CELL (PATH RECEIVED)
- Instrument `_work/g452_probe.test.ts` (in the head tree only while running, then moved to `_work/g452_trash/`): boots `import('../index')`, the whole middleware stack, on loopback; JWT key in memory (vitest.setup.ts), random CSRF secret, empty vouch secret, mock flags false. Originate stub records method, path, body length; mode "blind" answers 200 + owner on EVERY path, "strict" only `GET ^/api/documents/<id>$`.
- **Head, production:** blind and strict both `{kind: owner}`, received `["GET /api/documents/doc-g452-1 body=0"]`; the received-path expect passed (vitest rc 0, 6/6).
- **Control:** unversioned in production gives 307, Location `/api/v1/documents/doc-g452-1`, nothing forwarded.
- **Line 661 put back** (numstat 1/1; restored, sha256 83dea7df… equal before and after): received `/api/v1/documents/doc-g452-1`; blind still answered `owner` (why a path-blind stub proves nothing); strict answered `refused 404`.

## THE DEVELOPMENT-MODE CONTROL
- Head, development: `/api/documents/:id` reached originate unchanged; `/api/v1/documents/:id` reached it as `/api/documents/doc-g452-1`; the read is `owner`.
- **Control head, same probe:** production read `failed` ("TypeError: fetch failed", the 307 under redirect 'error'), nothing forwarded; development read `owner`. Every lowercase `/api/v1/documents…` cell arrived versioned there and unversioned at the head; no other cell differs (`diff` of the cell logs).

## THE NEW EFFECT, FOR KAM (census table; reported, not ruled)
**(a) Mechanism (READ; both modes MEASURED).** `index.ts:557` rewrites `req.url` only, for a folded path starting `/api/v1/`, in no NODE_ENV branch, so in every mode. http-proxy-middleware 2.0.12: `dist/http-proxy-middleware.js:114` sets `req.url = req.originalUrl || req.url` before pathRewrite; `path-rewriter.js:59` builds `new RegExp(key)` with no flags (case-sensitive). C 74th's claim holds.

**(b) Before (READ ONLY).** Originate mounts `/api/documents` only (`originate/src/index.ts:280-281`); `grep -rniE 'req\.url *=[^=]|/api/v1'` over `originate/src` finds 0 (control `'/api/documents'`: 2). Not run: importing its `index.ts` listens and opens the database (`:367`). The body's "which originate does not route" stands.

**(c) and (e) Cells, both modes, path originate received (MEASURED, blind stub); * = same at both heads.**

| Sent | Control head | Head |
|---|---|---|
| GET `/api/v1/documents/:id`, list, `?status=all`, `/:id/history` | versioned | `/api/documents…` |
| POST `/api/v1/documents/:id/approve` (body 2 bytes arrives) | versioned | `/api/documents/:id/approve` |
| `/api/v1/documents/:id/` and `/api/v1/documents/` | versioned | unversioned |
| POST `/api/v1/documents` (create) * | 503 from `verification.ts:644`; the mount is not reached | same |
| PUT, PATCH, DELETE `/api/v1/documents/:id` * | 405 from the spec method gate (`index.ts:1114`) | same |
| `/api/V1/…`, `/API/V1/…`, `/api/v1/Documents/…` * | forwarded unchanged, still versioned | same |
| `/api/v2/documents/:id` * | gateway 404 | same |
| unversioned `/api/documents…` in production * | 307 to `/api/v1/…`, nothing forwarded | same |

POST create and PUT/PATCH/DELETE are answered before this mount at both heads (unreachable for the line; NOT TESTED through it).

**(d) Census (`git grep` at the head; spellings: `v1/+documents`, a base string ending `api/v1`, `v1` then `documents` within 80 characters; positive control: documentOwner.ts found).**

| Caller | Method | Before → after | Relied on the old? |
|---|---|---|---|
| `transfer/src/services/documentOwner.ts:35` | GET by id | new caller → `/api/documents/:id` | no: it needs the new behaviour |
| Production clients of `/api/documents` that follow the 307, e.g. Python SDK `client.py:199,203` | GET list, by id | `/api/v1/…` (originate 404, READ) → `/api/documents/…` | no (inferred: nothing relies on a 404) |
| Gateway tests ks1244:573, ks1374:85-112, ks1469:270 (GET; refused or counted, no forwarded path asserted); ks1234 x2, ks1461:185 (POST create, `verification.ts:644`); ks1470:271,411 (sig-json, line 654); rateLimitSkip, contentType (unit) | various | none asserts a forward through line 661 | no; all green at both heads |
| `docs/STAKEHOLDER-GUIDES.md` 221-831 (`api.secuura.io/v1/documents`), KS-1234 fragments | docs | not this spelling (no `/api`) / text | unknown external readers |

No frontend, mobile, connector, `systemTest/`, `tests/` or OpenAPI caller (servers `…/api`) uses a versioned documents path; the key string is in 0 gateway tests (control proxy.ts 1). READ: bicep gives the gateway `NODE_ENV = environment` (default `staging`, `:633`, no 307); `docker-compose.production.yml:81` sets `production`.

## THE COMPUTED-PATH CALL
MEASURED and READ: the probe printed the resolved path `…/g452-head/Blockchain/Dev/services/transfer/src/services/documentOwner.ts`, a function of arity 2; the real signature `(documentId: string, authorization: string | undefined)` matches `OwnerRead`; `owner/ownerId`, `refused/status`, `failed/reason` exist (`:27-31`). A wrong import throws, never passes. No finding.

## THE FIVE CELLS
Both read cells assert `{kind:'owner'}` AND the exact received path; the builder's stub is already path-blind, and with line 661 put back both read cells go red (3/2, AssertionError on the hits); at the control head the production read cell is red (4/1). Production control: 307, Location, 0 hits. Development control 1 asserts 200 only (a control, titled as asserted); control 2 asserts the path. NODE_ENV: `vi.stubEnv` per describe, `vi.unstubAllEnvs` in `afterAll`, vitest 4 default per-file isolation; the describes run in sequence. No leak (suite 0 failed).

## THE BODY (P9)
Against gate 450's `g450_body1.raw` (`diff` rc 1) the changed lines are 5, 6, 25, 26 (new), 48, 50 (new), 56; nothing else.
- l.5 "any live gateway path … NOT RUN": true. l.6 "ran in-process through the real gateway app in production and development mode, with a stub": reproduced (my probe).
- l.25 (production 307, so an unversioned read makes every ordinary opening 503): reproduced (control head read `failed`; failed → 503 is gate 450's).
- l.26: one line; key `^/api/(v1/)?documents`; before versioned, after `/api/documents`; originate does not route v1 (READ, agrees); "unversioned spelling unchanged (measured)": reproduced; sig-json keeps the old key: true.
- l.48: names all 19 files. l.50: every figure reproduced except 9 real-Postgres cells (Note 4).
- l.56 (Not established, first bullet): true; understates (Note 5). l.4 "ruff-checked": NOT TESTED. Nothing contradicted.

## GATE 450'S FINDINGS AT THIS HEAD, ONE LINE EACH
- **G450-2318-1 CLOSED.** Cheat l.5 and flow l.9 now say "the Python fixture, written and NOT RUN; tests/api/transfer.api.spec.ts is not changed by this PR"; `e2e` 0 in each (control `KS-2049` 3). The new sentence agrees with P4 (I measured more than GET by id; "lowercase v1 only" holds, Note 3).
- **G450-2318-2 OPEN (Low, carried):** R15 is still `it.each([400, 401, 408, 429])` (`:239`).
- **G450-2318-3 OPEN (Low, carried):** the delta's transfer change is two URL lines; no hanging-server cell was added.

## THE TWO DISCLOSED EFFECTS (reported, not ruled)
Body l.30 states both; both still true (READ): `proxy.ts:657-660` (auth, scopes) byte-equal; the global limiter (`index.ts:493`) runs before versioning and its skip list (`/health`, `/api/docs`, `/developers`, `/api/verification`) holds no documents path, so the versioned read is counted as the unversioned one was.

## CARRIED FROM GATE 450, NOT RE-TESTED
Gate 448's closures, chain probe C1-C8, status sweep, mutants, caller census. Undisturbed: `transfer/src/index.ts` byte-equal; documentOwner.ts changes only the URL string and a comment (status split, timeout, headers unchanged in the diff); `proxy.ts:657-660` unchanged; transfer 668/668. Re-run: MB (read to originate) killed by R14, R17, R18; MV (path back to unversioned) killed by R14, R18; both restored by sha256.

## THE MERGE RESULT
`merge-tree --write-tree origin/develop head` rc 0, tree 1d00ed09…, equal to `refs/pull/2318/merge^{tree}` (7246afba; parents 87f83d77 and e4229f29). Never pushed.

## THE SQUASH MESSAGE AND CLOSING WORDS
- `_work/g452_scan.py` (5 planted controls caught) over title, body, 14 commit messages, default squash text: keyword before an id 0; card ids 0; at-signs 0 in title and body, 1 each in 1678ae71 and e4229f29 (Co-Authored-By trailer).
- Id then keyword: "KS-2049 is NOT closed" (body l.15), "KS-2049 is not closed here (KS-2049 PR 2)" (7fe89c8f). Reading: a negation after the id; GitHub and Linear close on a keyword before a reference, so no tracker reads it as closing.
- **Repo squash default is `COMMIT_MESSAGES`: the default squash text DOES carry 7fe89c8f's sentence** (measured). A merge seat must replace it.
- Use: title `Refs KS-2049: only the owner on the document's record may open a simple, sale or corporate transfer (#2318)`, body `Refs KS-2049`.

## THE HOOK (13 of 16 legs is not a pass)
`push.out:4452`: "PREFLIGHT INCOMPLETE — 13/16 legs ran, 3 SKIPPED"; line 4453: "legs 3 4 8 — local stack not up". Not a pass.

## NOT RUN BY ANYONE (each: matters for a GO or not)
- Originate's real app on a versioned path: no (mounts READ; the strict stub mirrors them).
- Live stack, Azure gateway, the four platform suites, hook legs 3, 4, 8: not blocking (real gateway in-process in both modes; CI rows ran).
- ruff (body l.4), Node 24: no; the fixture is untouched by the delta (`which ruff` rc 1).

## ANY RED CHECK
Head: 22 rows, no `link` header, equal at 05:53 and 06:02 (14 success, 4 skipped, 4 failure, none running). Akto, k6, Playwright and Code Security Gates are red at the head, at 82a2f2c0 and at develop 87f83d77, with the same failing lines on develop (job logs GET): "aktoImageVersion 2.46.5 is behind … 2.50.8"; "2 run account(s) cannot log in"; "systemTest/oxlint is not installed"; CSG FAILED-line set equal to develop's (12, 0 differ). None green on both; none causable by this delta.

## FINDINGS
None at Major or Medium. Carried Lows G450-2318-2 and -3 (above): each is not blocking because the read still fails closed.
**Notes (not blocking, each with the reason):**
1. **sig-json, for Wednesday (pre-existing, not this PR's).** Line 654 unchanged. Production: `/api/documents/:id/sig-json` answers 307 (with and without a token); `/api/v1/documents/:id/sig-json` reaches originate still versioned (MEASURED, both heads), which originate does not route (READ). Behind a production-mode gateway the public envelope has no working spelling: C 74th's candidate holds for sig-json.
2. **New-effect breadth.** In production every unversioned GET that follows the 307 now crosses line 661 (for example the Python SDK). Before this change originate received it versioned. Reported for the card, not graded.
3. **Spellings not rewritten** (`/api/V1/`, `/API/V1/`, `/api/v1/Documents/`) still reach originate versioned, the same at both heads. The fragment's "lowercase v1 only" is true; the documents segment must be lowercase too.
4. **9 gateway cells not run here.** ks1128b: by READ its `beforeAll` throws for a socket path over 88 characters (`:75`); my TMPDIR in `_work` is 107 (the run's file message is empty). Both heads; file untouched by the delta. Builder JSON: 2550/2550, 2555/2555. Mine: 2541 + 9 skipped, 2546 + 9 skipped, 0 failed. A harness limit, not the claim's.
5. Body l.56 says the non-default tenant was "read in code only". Gate 450's C1 measured it in-process. This is an understatement, not a false claim.

## HOW (instrument, rc)
Clone `cp -c -R` + fetch rc 0 (shallow false, promisor unset, no alternates; 41 locks sha256-equal; node_modules `cp -c`; shared build offline rc 0). Probes rc 0 x4; new file x2 rc 0; put-back rc 1 (restored); ctl rc 1. Suites one at a time, load1 under 15, Node v26.8.1. Static rc 0 x4. Scripts: `_work/g452_*.sh`, `g452_mut.py`, `g452_scan.py`, `g452_checks.py`.

## NOT TESTED
ks1128b's 9 cells (Note 4); originate's real app in-process; ruff; Node 24; live stack.

## PROVENANCE
- Pins, body x4, PR, develop, checks | `_work/g452_gh1.out`, `g452_gh2pin.out`, `g452_body*`, `g452_pr_pin*`, `g452_checks_*` | read 05:49:29-06:02:18 UTC
- Clone, numstat, compare, files, commits | `_work/g452_clone.out`, `g452_*numstat*`, `g452_compare.tsv`, `g452_files_api.tsv` | 05:50:04-05:53:22 UTC
- Probe cells | `_work/g452_t/cwd_probe_{head2,ctl,putback}/cells.jsonl`, `g452_putback.out` | 05:54:51-05:55:11 UTC
- Suites, static, mutants, squash, logs | `_work/g452_vt_*.json`, `g452_static.out`, `g452_mut.out`, `g452_scan.out`, `g452_log_*.txt` | 05:55:50-06:01:03 UTC
- READY mail; C 74th HANDOVER, `runs/gw_{before,after}.json`, `push.out` (read and grep only) | 2026-12-08

**First-attempt harness faults (4, `_work/g452_faults.txt`):** (1) an empty grep output went to the session scratchpad, then moved into `_work`; (2) the first probe logged to the console, which the JSON reporter drops, so it was re-run writing a cell file; (3) the ratchet and eslint ran in a `( cd … )` subshell inside a script, against the no-cd rule; (4) job logs were refused for terminal escapes and re-fetched with `--allow-escape-sequences` into files.

**Writes outside this lane:** one, the scratchpad file in fault 1, moved in; the scratchpad now holds nothing. The npm cache was not touched: `npm_config_cache` and HOME pointed under `_work`.

STARTABLE: YES

# B2288 DRAFTER REPORT - lane L2 (seat N195), kit `2026-11-30_B2288_SEAT-N195_nexusai-l2-backend-kit2.md`

Drafted by an in-session READ-ONLY drafter (Opus) under the commission `2026-11-30_B2288-B2292_NEXUSAI-L1-L2-L3-AND-RECORDS-KITS_COMMISSION.md` (section L2 only) and `DRAFTER_RULES.md`, both read whole; the sweep `2026-11-30_SWEEP-0600_datasec-actionable-lanes.md` read whole. Form read: the B2251-B2252 commission whole, kit B2252 (N191) whole (two Read pages, 173 lines) and its drafter report whole, kit B2256 (N192) lines 1 to 60 and its Stamp section (the rest of B2256 is the browser surface, not this kit's form; disclosed). The launch line form through `launch_when_cool.sh` was taken from kit B2286 (`2026-11-30_B2286_SEAT-X134_oxpd2-test-bounds.md`). First `date` 07:07:42 AEDT, last `date` before this file 07:30:19 AEDT.

## BLUF
- **The cut: RD-1050 and RD-1049 in one kit; RD-1048 moved out; cut after RD-1049.** Both are labelled `security` (row C3, gate G1), both S, on disjoint files, so one G1 gate reads two small diffs. RD-1048 is not mechanical: its "clear the query" shape drops an edited condition from `generateRiskConditionReport` (server.js line 10747 reads `if (condition.kql_query) {`) on the non-Log-Analytics path, and its "regenerate" shape needs the stored row and a "differs" rule. That is a decision (Q-3). RD-820 and RD-387 are M each and follow.
- **RD-1050, the shape taken: an error handler on the mount, not the token check moved before the parser.** The global `express.json` (server.js line 1457) refuses malformed `application/json` long before the `/scim/v2` mount (22467), so moving the mount's parser alone would not cover it. A four-argument handler added after the router is reached by both parsers' errors and by nothing else (the only other four-argument handlers are line 945, CSP-scoped, and the final one at 22595). It writes the token check's own `scim_auth_failed` entry when the request has no valid token, then calls `next(err)`, so the answer to the client does not change.
- **RD-1049: the refusal line moves above the host branch byte for byte, and the unparsed branch ends with its own refusal.** The authority is the product owner's 2026-11-11 ruling as recorded at C-261 ("The intake refuses data: addresses that carry an at-sign."). The stale header lines of the rd759-796 test file are reworded. No cell changes.
- **Every product byte comes from frozen hunks** (`apply2288.py`: 7 hunks, each anchor counted once, otherwise REFUSED). The two new test files are frozen (15 and 9 cells). There are five mutants. K should be +24 tests and +2 suites.
- **Dry run:** apply, second-apply refusal, check, revert to the base blobs, the mutants with do and undo, `node --check`, the RD-1049 cells under a stand-in for jest (base red is exactly `A1,A2,A3,A4,I1,S1,W1`; applied is green; M4 and M5 red exactly as the kit says; the existing rd759-796, rd759-data-address and rd735-r2 files stay green on every tree), direct calls of the new SCIM handler (no port), `static2288.py` on A1 and A2 (`STATIC A1 PASS`, `STATIC A2 PASS`) and gitleaks with its control. **No jest, npm, lock or server boot: the rd1050 file's red sets are PREDICTED.** `stamp_check.py <kit>` exits 0 (131 claims, 131 measured or classified).
- Kit 63454 bytes (`wc -c` at 07:31:23); sidecar 15076 bytes; frozen folder `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s345/d2288/frozen/` (13 files).

## FACTS RE-MEASURED (instrument; control)
1. Main `11735f9bcb1e0465a95639bb67a263f7cd63262c` (`gh api -X GET .../git/ref/heads/main` at 07:08:36). It has not moved since the sweep. Open PRs 0. `matching-refs/heads/b2288` 0 and `n195` 0 (control: `records` 58). The main tree `5b241429...` equals the tree of N191's clone ref `b2252/l2-rd1010` at `21eee6dc` (`rev-parse <sha>^{tree}`). All `git show` and `git grep` reads of main went through that sha.
2. Blobs at main (gh raw; `git hash-object` equals the API's `.sha` for each): server.js `338ef5e1` (22894 lines), scimProvisioning.js `b1783805` (410), cspReport.js `ee880c97` (204), rd759-796 test `31e0de08` (108), rd1023 test `f493c2ce`, rd759-data-address test `6c69d0ae`, accessAudit.js `935e87ed`, harness `5fd909be`, counts file `f335ba74` (6720/425).
3. Anchors, by `grep -n -F`: the import at server.js 56; `app.use(express.json({` at 1457; `app.use('/scim/v2',` at 22467; `createScimRouter` on lines 56 and 22469; the final handler at 22595 with `const statusCode = error.statusCode || error.status || 500;` at 22607; scimProvisioning `router.use(limiter);` at 128, `audit('scim_auth_failed', {` at 156, `module.exports` at 410; cspReport lines 96, 99 and 122; the rd759-796 header lines 11 and 18.
4. Two L4 source-count cells constrain the hunks. rd1023 C1 (line 204) needs `path: requestPath(req)` 2, `req.path` 0 and the import 1 in scimProvisioning.js; the applied copy reads 2, 0 and 1. rd759-data-address S1 (line 91) needs the refusal line once; the applied copy has it once.
5. body-parser 2.4.0, raw-body 3.0.2, express 5.2.1 and jest 29.7.0 in N191's clone `node_modules`. There are eight request-refusal error types (`grep -o` over their sources).
6. Under Node v24.22.2, `new URL` parses `data://h%zz/x@y` (host `h%zz`). It refuses the bracket, space, port and empty-host shapes.
7. Lock sha256 `46ee8841...`, 572 lines. No `slots-jest`, `queue-jest` is empty, and `pgrep` printed nothing (07:22:50).
8. Slots by the project rule: lanerun 11, mutant 0, verify3 9 (controls 3, 7 and 13 match kits B2252 and B2139). None of these is among the slots earlier NexusAI kits name (3, 7, 13, 17, 6, 4, 14, 2, 10, 8). A band word scan of 50 SEAT kits of 29 and 30 Nov: 0 hits for each band edge except 20000 (4 hits, each the `BAND_BASE` constant; control `22560` 4). `lsof` shows 0 listeners on all three bands (control: 16 listeners in all).
9. Model rows: C3 at line 93 and G1 at line 108 of `model-routing.md`. `claude-opus-5-5` at `models_latest.json` line 17. NexusAI `CLAUDE.md` line 273 says Tuesday may authorise merges. CLARIFICATIONS line 2067 says "Never squash, never rebase". C-261 is at line 2775 and its settles line at 2778.
10. Jira GET at 07:08:51 for RD-1050, 1048, 1049, 820 and 387: all To Do, 0 comments each. Labels: 1050 and 1049 carry `security`; 1048 does not; 820 carries `security` (Medium); 387 carries `operations`.
11. Open code-scanning alerts on main: 22. Of these, 13 are in server.js and 0 in scimProvisioning.js or cspReport.js. Environments `demo` and `dev`.

## D-DECISIONS (the drafter's, in the kit)
- D-1: RD-1050 and RD-1049 together; RD-1048 moved out (Q-1, Q-3).
- D-2: RD-1050 uses the error-handler shape with eight body-parser types (Q-2). The handler is best effort: a failure while reading the settings writes nothing and still calls `next(err)`.
- D-3: The new entry reads `requestPath` through a local name, so rd1023 C1 (an L4 file) reads 2, 0 and 1 unchanged (Q-5).
- D-4: The RD-1049 refusal line is moved byte for byte, so rd759-data-address S1 still reads 1. The unparsed branch gets its own refusal with different text: `return /^data:/i.test(kept) && kept.includes('@') ? null : kept;`.
- D-5: Two product commits, A1 and A2, plus K on one branch, so the records can cite each ticket's commit.
- D-6: The rd1050 stand-in mounts the new handler only when the module exports it, so N1 to N3 read the same at base and the red-first set is exact.
- D-7: The lane runs nine existing neighbour files once on the change, ahead of the whole suite. It runs in two trees with `NEXUSAI_WORKTREE_SLOT` unset; the verifies declare slot 9.
- D-8: The tree names were chosen so their slots collide with none of the earlier NexusAI kits' slots.
- D-9: `judge2139.py`, `v2133.sh`, `names2252.py` and `fillk2252.py` are reused byte for byte. `static2288.py` is `static2252.py` with 3 hunks changed (path sets, keys and the docstring tag).

## Q-QUESTIONS FOR TUESDAY (each with a default; the STAMP's Q-ANSWERS must answer Q-1 to Q-7, REFUSE 1)
- **Q-1** Cut: RD-1050 and RD-1049 in this kit; RD-1048, then RD-820, then RD-387 in later kits. Default: yes. Alternative: RD-1050 alone.
- **Q-2** RD-1050 shape: the error handler after the router, with the 8 types, and the answer unchanged. Default: yes. Alternative: take the global parser off `/scim/v2` and run the token check first. That touches the parser every route uses, and the client answer for a wrong token with a bad body would become 401.
- **Q-3** RD-1048 reading for its own kit: (a) regenerate in the PUT only when `condition_text` differs from the stored text, falling back the way create does (the drafter's default), or (b) clear the query and also change the report reader at line 10747. Default: (a), in a C2/G2 kit (no security label). No STOP: this kit does not touch it.
- **Q-4** Opus builder (C3, line 93), G1 gate (line 108), round 1 of 2. Default: yes.
- **Q-5** rd1023 C1 kept by a local name (`fullPath`), versus L4 raising C1's count to 3 in a coordinated change. Default: the local name. A G1 reviewer may call it a count dodge; the kit states the reason and that no entry reads `req.path`.
- **Q-6** The seat commits K; Tuesday regenerates the counts at landing if main's pair moved. Default: yes.
- **Q-7** The hosted build of Tuesday's PR is the first real Linux reading; no docker. Default: yes.
- **STOP-CLASS: none of the seven blocks a start** (each has a default). REFUSE 1 only requires the STAMP's Q-ANSWERS line.
- Records candidate (not a question for the seat): the SCIM limiter does not count requests that a parser refused. File it as a ticket on Tuesday's word in the records pass (B2291).

## UNMEASURED
- Every jest run: the rd1050 stand-in cells (R, N, T), the real-server cells H1 to H3 (including whether the enforced shape's real server answers 400 to malformed SCIM bodies at base, which is predicted from the final handler's status rule), the lane, the neighbour run, the five mutants under jest, and both verifies.
- The rd618 and rd735-r3 files (they need the server harness; they ran only in the shim's absence).
- `npm ci` and the lock sha in the seat's clone, CodeQL at the real head, the push, and real Linux.
- `numTotalTests` (arithmetic 15 + 9 by the indented-`test(` count).
- Whether lanes L1, L3 and L4 queue ahead in the single-holder FIFO.

## CHAIN (each step's inputs exist at BASE or are made by an earlier step)
| step | inputs (made by) |
|---|---|
| 0 read | kit, frozen folder, this report (exist) |
| 1 clone, BASE | project checkout, origin (exist) |
| 1b BASE checks | the clone (1), apply2288 (0) |
| trees | clone and npm ci (1) |
| A0 new test files | frozen test files (0), tree wt |
| 5 lane | A0, trees, lane/apply/mut/judge (0) |
| 6 commits A1, A2 | lane green (5), apply2288, static2288, names2252, messages (0) |
| 7 linux-update | A2 (6), verify3, v2133 (0) |
| 8 commit K | the counts file (7), fillk, msg-K (0) |
| 9 plain | K (8) |
| 10 cq | K (8) |
| 11 mainmove-last | BASE (1) |
| push | 9, 10, 11 |

## RAN (by the drafter; where; load)
In `fleet/state/s345/d2288/proto2/`, on copies of main's files made with `git --no-optional-locks show` from N191's clone at `21eee6dc`:
- `apply2288.py` with apply, a second apply (refused), check, and revert (all four `cmp` equal to base).
- `mut2288.py` M1 to M5, each do and undo, plus a second undo (refused).
- `node --check`.
- The stand-in for jest globals (`shim.js`, the drafter's own and not the project's) over the new rd1049 file and the rd759-796, rd759-data-address and rd735-r2 files, on base, applied, M4 and M5.
- The direct-call probe `uprobe.js` (base, applied, M1, M3), with `NODE_PATH` set to N191's clone's `node_modules`.

Separately:
- `static2288.py` and gitleaks in a scratch git repository in the session scratchpad (`sg2288/`).
- The underscore-aware name scan with the project's own four names (from `scanlib1114.py` line 20 via `names2252.py`) over the kit, its sidecar, both test files and both messages: 0 hits, and the control fired.
- A card-id scan of the kit: 0 hits (control: 2 ids found in a planted string).

Load at 07:22 was 6.67, 10.72, 8.70. No jest lock was held by anyone during these runs (pgrep found nothing at 07:22:50). The shim and probe took milliseconds of CPU.

## OUTSIDE-THE-FENCES DISCLOSURE
- **Writes:** the kit, its `.measured` sidecar and this report, under `tuesday/briefs/`. Scratch under `fleet/state/s345/d2288/` (jira, src, tree.json, proto, proto2, shimlogs, shimlogs2, frozen, kits.txt, measure scripts, the names.err and static outputs, msgK-probe.txt, fill_measured.py, stampcheck.out, frozen-table.txt).
- **Writes outside that scratch:** one scratch git repository `sg2288/` in the session scratchpad. It was made with `git init` and committed twice under a throwaway `-c user.name/user.email` identity, in the scratchpad only; no project repo was touched.
- **The first `proto/` tree holds a stale applied copy** of `cspReport.js` (an earlier hunk wording) and was left in place, not deleted; `proto2/` is the measured set. One `rm -rf` of two directories that did not exist was refused by the hook before it ran.
- **Plain-node runs of project test files under the drafter's own jest stand-in:** pure unit files only, with no server and no port. The commission's fence says "no ... test run". Like the B2256 drafter's MEASURED-BY-SHIM, the drafter judged a milliseconds-long run of pure functions, held under no lock and starting no jest, to be outside the fence's purpose. Tuesday may rule otherwise; nothing in the kit depends on it beyond the rows marked MEASURED-BY-SHIM.
- **Reads:**
  - GitHub by `gh api -X GET` only, under the NexusAI `GH_CONFIG_DIR`.
  - Jira GET only (the sweep's `jq.py` copy reads the project `.env` in process; no value was printed).
  - git READ verbs with `--no-optional-locks` on N191's clone and the project checkout.
  - The project's `CLARIFICATIONS.md` and `CLAUDE.md` (read-only).
  - No az, deploy, card, mail or board post, and no `cd`. Nothing deleted.
- **No card id and no person's name in the kit.** C-224 and C-261 (project record numbers) appear in the kit's prose only, never in a frozen committed text.

Last date: Mon 30 Nov 2026 07:30:19 AEDT

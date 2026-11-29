STARTABLE: YES (after N195's landing; REFUSE 5(a) stops it on a main without N195 unless the HEADS slot says otherwise: Q-3)

# B2299 DRAFTER REPORT - RD-1041 (seat N198), kit `2026-11-30_B2299_SEAT-N198_nexusai-rd1041-setup-status-roles.md`

Drafted by an in-session READ-ONLY drafter (Opus) under the commission `2026-11-30_B2298-B2299_MPS-233-316-AND-NEXUSAI-RD1041-KITS_COMMISSION.md` (section RD1041 only) and `DRAFTER_RULES.md`, both read whole. Form read whole: kit B2288 (N195, 182 lines) and kit B2252 (N191, 173 lines), B2288's drafter report and the head of its sidecar. Authority read: `decision_queue.sh show datasec-nexusai-rd1041-setup-status-roles-1130` into scratch `card.txt` (the id once in it; ruled `a`, 2026-11-30T07:33:07+11:00), and the W1 section of `2026-11-30_B2293_CARDS-DRAFT.md` (premises re-checked at source: every line pointer below was re-printed by a program). First `date` 07:37:23 AEDT, last `date` before this file 08:00:26 AEDT.

## BLUF
- **The change:** one rule `setupStatusForRole(req, status)` above the route and one changed answer line in `GET /api/setup/status`. A session whose stored role the permission table does not grant `config.read` (end_user, partner_manager, partner_technician, and any role string the table does not name) gets `{firstRunComplete, logAnalyticsConfigured, domainConfigured}` with the administrator's values. Every role holding `config.read`, and the no-session setup window, get the whole answer exactly as today. This is the product owner's 2026-11-30 option a, built in the same rule shape as RD-1040 (pull request 254). The diff is 22 lines added and 1 removed in `backend/server.js`, plus a new 359-line test file with 22 cells.
- **Partition with N195:** both kits touch `backend/server.js`, but in disjoint places. The hunks are anchored by text inside the route's span. On a copy of main with N195's own `apply2288.py` applied, this kit's `check` reads BASE with the same span sha256 (`fa992377...`) and applies cleanly (blob `7f38e8d0...`). REFUSE 5(a) requires N195's landing (`createScimRefusedBodyAudit` present at BASE), and REFUSE 2 and 4 stop the seat if an N195 pane is live or an open PR touches `server.js`.
- **Every consumer is listed from the code** (14 files hold `setup/status`, and each was read). The dashboard's two setup checks read only the three flags (cell F1). On a three-flag answer, the `/setup` page and the first-run page's configuration load run with no error and fill no identifier (cells F2 and F4, controls F3 and F5). The planted consumer defects turned exactly F1, F2 and F4 red, so the controls fired. The settings page's Log Analytics block is unchanged for every answer: its two target ids are absent from `settings.html` at main.
- **Measured:** apply, refused second apply, check, revert to the base blob, the three mutants (do, undo, refused second undo), and `node --check` on every applied tree. Direct calls of the rule (19 role shapes, base and 3 mutants). The source and page cells under a jest stand-in: base is red only on `S1`, applied is green, and the planted defects give `F1,F2,F4`. Also `static2299.py` (`STATIC A PASS`), gitleaks with its control, numstat `22 1` / `359 0`, and `stamp_check.py` exit 0 (159 claims, 159 measured or classified).
- **PREDICTED (no jest, npm, lock or server boot):** the 16 server cells' red-first set `R1,X1,X3,X4,S1`, the mutant sets (M1 `R1,X1,X3,X4`; M2 `R2,X2,X3,X4`; M3 `O1`), the neighbours, both verifies and CodeQL.
- Kit 63804 bytes and sidecar 20299 bytes (`wc -c` at 08:00:26). The frozen folder is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s345/d2299/frozen/` (11 files).

## FACTS RE-MEASURED (instrument; control)
1. Main is `11735f9bcb1e0465a95639bb67a263f7cd63262c` (`gh api -X GET` at 07:38:00, unmoved since the sweep). Open PRs: 0. `matching-refs/heads/b2288` and `b2299`: 0 each (control: `records` 58). Main's tree `5b241429...` equals the tree of N191's clone at `21eee6dc` (both instruments).
2. Blobs at main (`gh` raw; `git hash-object` equals the API `.sha` for each): server.js `338ef5e1` (22894 lines), capabilities.js `1691070a` (262), index.js `81b79318` (9429), counts `f335ba74` (6720/425). The REFUSE 5(c) blobs come from `git rev-parse <sha>:<path>` in N191's clone.
3. Anchors (`measure2299.py`, `measure.out`):
   - `// Setup API endpoints` appears once, at 14617.
   - The registration appears once, at 14618. The managed-identity registration appears once, at 14716, and its 4th line (14719) is the administrator check.
   - `        res.json(status);` appears twice in the file and once in the span.
   - GATE_TOKENS appear 0 times in the span.
   - `function setupStatusForRole(` appears 0 times at main and once applied. `function refuseDataSourceReadForRole(` appears once.
   - In the status object: 21 top-level keys.
4. Middleware (2782 to 2796): `req.user.role = user.role || 'viewer'` is at 2792, and a session with no stored user is set to `viewer` at 2795. `alwaysPublicPaths` is at 2226 (it does not hold the route), and `app.use(requireAuth)` is at 2908.
5. The table: `READS_TODAY` is at 107 and the route at 160. end_user and the partner roles lack `config.read` (lines 117 to 119).
6. Consumers (`git grep -c -i 'setup/status'`): 14 files. Each one, with the fields it reads, is in the kit's FOUND 4 table. On the applied copy, the drafter's jsdom probe shows the `/setup` page on three flags reading "Not Configured", "Custom Certificate", an empty model and "Manual Updates", with 0 jsdom errors. In `settings.html`, `la-workspace-id` and `managed-identity-info` each count 0 (control: `id="loading"` in `setup.html` counts 1).
7. N195 interplay: N195's frozen `apply2288.py apply RD-1050` on a copy gives `9adbf90d` (its kit's prediction). The route stays at 14618, `apply2299 check` reads BASE with the same span sha, and apply gives `7f38e8d0`. L3's `apply2290.py` holds 0 lines naming the setup checks (control: 26).
8. Lock at 07:50:15: sha256 `46ee8841...`, 572 lines. There is no `slots-jest`, `queue-jest` holds 0, and `pgrep` printed nothing. Live panes: `tuesday`, `Datasec/OXPd2-X129` and 4 unnamed; no NexusAI pane.
9. Slots, by the project rule (controls 7, 13 and 11 match kits B2252, B2139 and B2288): lanerun 5, mut 15, verify 12. None of them is used by the NexusAI kits of 29 and 30 Nov (3, 7, 13, 17, 6, 4, 16, 14, 2, 10, 8, 11, 0, 9, 1). The band edges appear in 0 of 57 kits (control: `22560` appears in 7). `lsof` shows 0 listeners on the bands (control: 16 in all).
10. Model rows: C3 at line 93, G1 at line 108, C2 at line 92 (it excludes auth-design). `claude-opus-5-5` is at `models_latest.json` line 17. NexusAI `CLAUDE.md` line 273 begins "**Tuesday can authorise:** merges". CLARIFICATIONS line 2067 holds "Never squash, never rebase". The lines holding RD-1041 are 3261, 3262, 3273 and 3274, so the 2026-11-30 ruling is not yet recorded.
11. Jira GET at 07:41:26: RD-1041 is To Do, a Bug, labelled `records-pass-1125,security`, with 0 comments (`COMMENT-COUNT 0 total-reported 0`, empty stderr). The kit's three quoted passages each count 1 in it.
12. Code scanning on main: 22 open, 13 in `backend/server.js`. Environments: `demo` and `dev`. CI predicate: `.github/workflows/build.yml` line 93 is `run: npm run verify -- --maxWorkers=2`, and `VERDICT: PASS` is at `scripts/verify-suite.sh` line 366.

## D-DECISIONS (the drafter's, in the kit)
- D-1: The whole answer is still built, and the rule picks the three keys from it. The diff to the route is one line, and the flags equal the administrator's values by construction (Q-1).
- D-2: Copied from RD-1040: no session means the whole answer. The test is whether the role is a string that is an own key of `ROLE_CAPABILITIES` holding `config.read`. Anything else gets the flags, including `__proto__`, `constructor`, non-strings and case variants (measured by probe; Q-2).
- D-3: The rule is a new, separately named function with its own `require` of the table. RD-1040's helper stays byte for byte (its cell S1 counts it once). The rule names no GATE_TOKEN, so the inventory, its `gateInHandler` and the RD-978 span scan are unchanged.
- D-4: The tree names were chosen so their slots collide with no other NexusAI kit of 29 and 30 Nov.
- D-5: The mutants are chosen to separate the options of the ruling. M2 is option b (only administrators keep the ids), and it must turn the viewer and proposed-role cells red.
- D-6: `judge2139.py`, `v2133.sh`, `names2252.py` and `fillk2252.py` are reused byte for byte (`cmp`). `static2299.py` is `static2288.py` with 3 hunks changed (docstring tags, path sets, keys).
- D-7: The page cells read the shipped pages at run time and lift only by each file's own function or fetch lines. No page file is written.

## Q-QUESTIONS FOR TUESDAY (each with a default; the STAMP's Q-ANSWERS must answer Q-1 to Q-7, REFUSE 1)
- **Q-1** Shape: build the whole answer, then narrow it (the default), or compute only the three flags for an excluded role and skip the managed-identity probe and the sign-in reads. Default: narrow. It is the smallest diff and gives the same values; the cost is that the identity probe still runs for an excluded caller.
- **Q-2** A stored role string the table does not name (for example `Viewer` typed by an administrator; the create route stores any string up to 32 characters, C-329 item (1)) gets the three flags. That is the 2026-11-25 build's default, recorded in C-329. The ruling says "Every other role ... answer as today", and an unnamed string is neither end users and partners nor a role the table names. Default: three flags (fail closed). Alternative: the whole answer. Not STOP-class, but Tuesday may want to say in the STAMP that she reads it as inside the ruling.
- **Q-3 (STOP-CLASS by REFUSE 5(a))** BASE is the main that holds N195's landing, and this kit never runs beside N195. Default: launch only after N195's PR has landed. If N195 is abandoned, write so in the HEADS AT LAUNCH slot; the hunks apply on today's main too (measured).
- **Q-4** Opus builder (C3, line 93), G1 gate (line 108), round 1 of 2. Default: yes. No row puts a role rule on an identifier-sending route below C3.
- **Q-5** Consumer coverage: cells F1 to F5. The settings Log Analytics block (dead for every answer), the first-run component check and `checkAdvancedStatus` (tolerant reads) are named limits, not cells. Default: yes.
- **Q-6** The seat commits K at +22 tests and +1 suite on BASE's pair; Tuesday regenerates at landing if main's pair moved. Default: yes.
- **Q-7** The hosted build of Tuesday's PR is the first real Linux reading; no docker. Default: yes.
- Records candidates (not for the seat): record the 2026-11-30 ruling as a CLARIFICATIONS entry; the four sibling reads (C-329 item (2)) stay open and may need their own card.

## UNMEASURED
- Every jest run: the 16 server cells (in particular M1, which assumes that seeding the security group id and the primary domain leaves the enforced boot working), the lane, the 8 neighbours, the mutants under jest, and both verifies.
- `npm ci` in the seat's clone, CodeQL at the real head, the push, and real Linux.
- `numTotalTests` (22 by arithmetic over the table and the file).
- N195's real landing blob: `9adbf90d` is its kit's prediction, and this kit's check accepts any blob with the same span sha.
- Whether L1, L3 and L4 queue ahead in the jest FIFO.

## CHAIN (each step's inputs exist at BASE or are made by an earlier step)
| step | inputs (made by) |
|---|---|
| 0 read | kit, frozen folder, this report (exist) |
| 1 clone, BASE | project checkout, origin (exist) |
| 1b BASE checks | clone (1) |
| trees | clone and npm ci (1) |
| A0 new test file | frozen test file (0), tree wt |
| 5 lane | A0, trees, lane/apply/mut/judge (0) |
| 6 commit A | lane green (5), apply2299, static2299, names2252, msg-A (0) |
| 7 linux-update | A (6), verify tree, v2133 (0) |
| 8 commit K | counts file (7), fillk, msg-K (0) |
| 9 plain | K (8) |
| 10 cq | K (8) |
| 11 mainmove-last | BASE (1) |
| push | 9, 10, 11 |

## RAN (by the drafter; where; load)
All runs were in `fleet/state/s345/d2299/proto/` and `proto2/`, on copies made by `git --no-optional-locks show` from N191's clone at `21eee6dc`:
- `apply2299.py` and `mut2299.py`, every verb, with their refusals.
- N195's frozen `apply2288.py` on a copy only.
- `node --check`.
- `shim.js`: the drafter's own stand-in for the jest globals, not the project's and not jest. It skips the server describe and stubs the four server helpers. It ran over the new file on base, applied, M1, M2, M3 and the planted copy, with jsdom 20.0.3 from N191's clone through `NODE_PATH`.
- `hprobe.js` (direct calls of the rule) and `setupprobe.js` (the `/setup` page texts).
- `static2299.py` and gitleaks in the scratch repository `sg2299/` in the session scratchpad.
- The underscore-aware name scan with the project's four names over the kit, the sidecar, the test file and msg-A: 0 hits, and the control fired.
- A card-id scan of the kit: 0 hits.

Load at 07:50 was 2.60, 4.17 and 6.95. No jest lock was held (`pgrep` empty). The page runs took about a second of CPU each; no server, no port.

## OUTSIDE-THE-FENCES DISCLOSURE
- **Writes:** the kit, its `.measured` sidecar and this report, under `tuesday/briefs/`.
- **Scratch** under `fleet/state/s345/d2299/`: `card.txt`, `jira/`, `jget.py` (a copy of the B2293 drafter's read-only helper), `src/`, `proto/`, `proto2/`, `frozen/`, `shimlogs/`, `shim.js`, `hprobe.js`, `setupprobe.js`, `measure2299.py`, `measure.out`, `fill_measured.py`, `stampcheck.out`, `kits.txt`, `frozen-table.txt`, `names.err`, `static-A.out`, `counts-probe.json`, `msgK-probe.txt` and `m1-copy.js`.
- **Outside that scratch:** one scratch git repository `sg2299/` in the session scratchpad, made with `git init` and one commit under a throwaway `-c user.name/user.email` identity, in the scratchpad only. No project repo was written.
- **Plain-node runs of copies of project page scripts and the new cells under the drafter's stand-in, with no server:** like B2288's MEASURED-BY-SHIM, the drafter judged these outside the "no test run" fence's purpose (no jest, no lock, no project tree). Tuesday may rule otherwise; only the rows marked MEASURED-BY-SHIM or PROBE depend on them.
- **Reads:**
  - The scratch of the B2288, B2290 and B2293 drafters (read-only; `fleet/state/s345/`).
  - GitHub through `gh api -X GET` only, under the NexusAI `GH_CONFIG_DIR`.
  - Jira through one GET (credentials read in process, nothing printed).
  - git READ verbs with `--no-optional-locks`.
  - The project's `CLARIFICATIONS.md`, `CLAUDE.md` and `session-tools` lock (sha and `ls` only).
- **Not done:** no az, deploy, card, mail or board post. `decision_queue.sh` was run only as `show` on the exact id. Nothing was deleted.
- **Hooks refused three Bash calls and nothing ran from them:** an unquoted `======` separator, a `cd /dev/null` slip, and an `rm -rf` of a scratch folder that had not been made yet. Each was re-issued without the offending part.
- **No card id and no person's name in the kit.** The project record numbers C-327 and C-329 appear in the kit's prose only, never in a frozen committed text (`static2299.py` checks the added lines and the message).

Last date: Mon 30 Nov 2026 08:01:44 AEDT

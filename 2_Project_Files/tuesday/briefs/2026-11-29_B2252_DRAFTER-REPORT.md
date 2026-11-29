STARTABLE: YES

# B2252 DRAFTER REPORT - lane L2 (seat N191), kit `2026-11-29_B2252_SEAT-N191_nexusai-l2-backend.md`

Drafted by an in-session READ-ONLY drafter (Opus) under the commission `2026-11-29_B2251-B2252_NEXUSAI-L1-LOCK-L2-BACKEND-KITS_COMMISSION.md` (section L2) and `DRAFTER_RULES.md`, both read whole; the sweep `2026-11-29_SWEEP-1941_datasec-actionable-lanes.md` read whole (L1, L2, the partition, serial-or-parallel, W10). Form read: kit B2139 (N182) whole, kit B2202 (N188) `.pre-stamp` whole, kit B2244 (N189) whole and its commission. First `date` 19:47:43 AEDT, last `date` before this file 20:10:45 AEDT.

## BLUF
- **The cut: RD-1010 alone.** It is security-labelled (G1), measure-first, up to 24 handlers of `backend/server.js`, about 50 generated cells and two whole-suite runs: one seat window with its gate. RD-1050 is a second G1 subject with its own fix-shape decision; RD-1048, RD-1049, RD-820, RD-387 follow in later kits (Q-1).
- **The shape: census first, then a mechanical plan.** The seat runs a frozen one-cell jest census (`census2252.test.js`, two real server boots through the project's own harness: open window and enforced, AI on, limiters raised) over the 31 frame rows x 3 modes (open, admin, viewer) x 5 shapes (three unparsed content types, no body, and `{}` JSON as the control). A frozen `plan2252.py` turns the census into decisions; `apply2252.py` inserts ONE line above each convicted read (RD-1009's one-line form, so RD-1007's whole-file block-text count stays 1); `gencells2252.py` writes the committed test file from a frozen template (U cell per changed route, N cell per changed route, S cell per route already below 500, C1 over source). No hand-written hunk or cell.
- **What moved since the ticket (measured):** at main `e98b6fd9` the frame is still 31 lines, but 4 are already guarded (user add RD-1007; chat stream RD-1009 = PR 263; log-analytics setup's own check; business-hours via the shared check) and 1 is a second read of ai-config. **Two exclusions found:** POST /api/chat (existing cell `rd1005` E1 asserts its 500; L4's file) and POST /api/validate-condition (the 500 comes from `validateInput` middleware in `backend/validators.js` before the handler, outside L2's files). So at most 24 handlers change.
- **Dry-run:** all frozen programs ran on main's real `backend/server.js` with a synthetic census (PASS and HELD paths, refusals, revert to the BASE blob, controls fired); `static2252.py` and gitleaks ran on a scratch repo; a plain-node probe read the generated C1 red at BASE, green after apply, red with one guard skipped. **No jest, npm, lock or server boot by the drafter: every jest line in the kit is PREDICTED.** `stamp_check.py <kit>` exits 0 (152 claims, 152 measured or classified).
- Kit 60094 bytes; sidecar 11801 bytes; frozen folder `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s341/d2252/frozen/` (16 files).

## FACTS RE-MEASURED (instrument; control)
1. Main `e98b6fd984bf7eaaf55fa0302dac222b5e6ee5f3` (`gh api -X GET .../git/ref/heads/main` 19:48:58; open PRs 0; `matching-refs/heads/b2252` 0, control `records` 58). Main's tree `e3bf2ca0...` equals `fc5975f6`'s tree in N187's clone (`rev-parse` and `gh api git/commits`), so `git --no-optional-locks show/grep fc5975f6` read main's files.
2. `backend/server.js` at main: blob `2ac5badf96579f2f78a7e3a4508c72ea32854785` (git hash-object = contents `.sha`), 22871 lines; frame regex count 31 (ticket's own control 31); per-row prefixes printed by program (`prefixes.txt` in scratch).
3. `isPlainRequestObject` defined once (line 20731); RD-1007 block text count 1; `RD-1010:` count 0 (control `RD-1009:` 1).
4. Existing source-count cells: rd1007 C1 (lines 122, 124), rd1009 C1 (152-163, per route), rd691 (159). rd1005 E1 (line 145) pins POST /api/chat 500.
5. `validateInput` (`backend/validators.js` line 264) calls `validateObject(body)` -> `Object.entries(undefined)` throws (lines 264-322 read).
6. Express `^5.1.0` (`package.json` line 58). CI build.yml: `node -c backend/server.js`, a placeholder lint, browser assert, `npm run verify -- --maxWorkers=2`; `verify-suite.sh` line 366 prints `VERDICT: PASS - ...`.
7. Counts at main: tests 6655, suites 421 (blob `1fca3963...`).
8. Lock: sha256 `52713e55...`, 498 lines; base idle, `slots-jest` absent; pgrep empty (rc 1). L1 kit (B2251) names this seat in its partition and uses worktree slots 17, 6, 4.
9. Slots for this kit's trees: run 3, mut 13, verify3 7 (control run3 of B2139 = 13); port-band scan of 46 SEAT kits of 28-29 Nov: 0 hits each (control 22560: 1); lsof 0 for each band (control 19 listeners).
10. Model rows: C3 line 93, G1 line 108 of `model-routing.md`; `claude-opus-5-5` at `models_latest.json` line 17; NexusAI CLAUDE.md model words 0 (control `model` 5); line 273 Tuesday may authorise merges; CLARIFICATIONS line 2067 "Never squash, never rebase".
11. RD-1010 read by Jira GET (19:48:36), 0 comments; RD-1050, RD-1048, RD-1049, RD-820, RD-387 also read (scratch `jira/`).
12. Open code-scanning alerts on main: 22. Environments `demo`, `dev`.

## D-DECISIONS (the drafter's, in the kit)
- D-1 RD-1010 alone (Q-1). D-2 The census is a frozen jest file run once in the run tree, then quarantined (never committed): it needs the project's harness and a server, which only jest under the lock should run. D-3 The guard is the RD-1009 one-line form with a trailing `// RD-1010:` comment; never the RD-1007 block form (whole-file count). D-4 The answer of a convicted route = its own `{}` answer when that is a flat 400 that wrote nothing (admin, then open, then viewer), else the fixed text (Q-4). D-5 The viewer mode is in the census and the cells (Q-7): the guard sits directly above the read, so every check that ran before still runs first; a viewer that reached the read now gets 400 instead of 500. D-6 No neighbour runs in the lane: the Linux-shape whole-suite run (step 7) is the neighbour run, and an existing red there is a STOP. D-7 Mutants: three (first, middle, last change row, printed by `plan2252.py`), each must read red on exactly its U cell and C1. D-8 The lane runs alone (`unset NEXUSAI_WORKTREE_SLOT`: two trees in one acquisition); census declares slot 3, verifies slot 7 (RD-1054's caller half, so they can share once `slots-jest` > 1). D-9 `static2252.py` is `static2139.py` with only its path sets and keys changed (diff: 3 hunks). D-10 `judge2139.py` and `v2133.sh` reused byte for byte.

## Q-QUESTIONS FOR TUESDAY (each with a default; the STAMP's Q-ANSWERS must answer Q-1 to Q-9, REFUSE 1)
- **Q-1** Cut at RD-1010 alone. Default: yes; RD-1050 next (its own kit), then RD-1048, RD-1049, RD-820, RD-387.
- **Q-2** Opus builder (row C3, line 93), G1 gate (line 108), round 1 of 2. Default: yes.
- **Q-3** POST /api/chat excluded (rd1005 E1 pins its 500, an L4 file). Default: excluded, RD-1010 stays open for it; alternative: an L4 seat changes E1 first.
- **Q-4** The fixed text `{ error: 'A JSON object body is required' }` where a route's `{}` answer is not a flat 400 that changes nothing (e.g. a route whose `{}` stores something). Default: yes; alternative: Tuesday sets per-route texts by ADDENDUM after the census.
- **Q-5** POST /api/validate-condition excluded (the 500 is in `validateInput`, `backend/validators.js`, which no lane owns). Default: excluded; alternative: grant L2 `backend/validators.js` in a later kit (it also fronts POST /api/risk-conditions).
- **Q-6** No Tuesday checkpoint between the census and the build (the plan is mechanical and must meet Step P's closed property). Default: proceed on PASS; alternative: STOP after Step P for a read of `plan.out`.
- **Q-7** Viewer mode included in census and cells. Default: yes.
- **Q-8** Linux leg: the hosted build of Tuesday's PR is the first real Linux measurement; no docker. Default: yes.
- **Q-9** The seat commits K (counts); Tuesday regenerates at landing if main's pair moved. Default: yes (as B2139).
- **STOP-CLASS: none of the nine blocks a start** (each has a default); REFUSE 1 only requires the STAMP's Q-ANSWERS line to exist.

## UNMEASURED
The census and every jest cell (no server was booted by the drafter); whether any unparsed shape is refused by CSRF or another global middleware before a handler (the census reads it); the real number of convicted routes and their answers; `numTotalTests` of the generated file under jest (arithmetic 2U + S + 1); the lane; `npm ci` in the clone and its lock sha; both verifies; CodeQL at the real head; the push; real Linux; whether `settings.json` changes from background work during a request (would show as a HELD plan); `backend/validators.js` blob (the seat prints it).

## CHAIN (each step's inputs exist at BASE or are made by an earlier step)
0 read (kit, frozen folder, this report) -> 1 clone/BASE (project checkout, origin) -> 1b BASE checks (base-server.js from 1) -> trees (clone, npm ci from 1) -> C census (run tree; census2252.sh, census2252.test.js, frame2252.json from 0) -> P plan (census.jsonl from C; base-server.js from 1) -> A0 generated file (plan.json from P; template, gencells from 0; wt from trees) -> 5 lane (A0 file; run, mut; plan; MUTANTS from P) -> 6 commit A (lane green; apply2252, plan, A0 file) -> 7 linux-update (A; verify3) -> 8 commit K (counts from 7) -> 9 plain (K) -> 10 cq (K) -> 11 mainmove-last (BASE) -> push (9, 10, 11).

## OUTSIDE-THE-FENCES DISCLOSURE
- Writes: the kit, its `.measured` sidecar and this report under `tuesday/briefs/`; scratch under `fleet/state/s341/d2252/` (jira dumps, src copies, frame, frozen, proto, fill program). **Also, outside the named scratch:** one `tee` wrote `/tmp/claude-501/x_unparsed.txt` (503 bytes, a list of 10 test-file names; not deleted, never-delete rule); the session scratchpad holds `kits.txt`, `names.bin` (the four ban-list names, NUL-separated, never printed) and a scratch git repo `sg/` (made with `git init` and one commit under a throwaway `-c user.name/user.email` identity, in the scratchpad only; no project repo touched).
- Reads: GitHub by `gh api -X GET` only under the NexusAI `GH_CONFIG_DIR`; Jira GET only (the sweep's `jq.py` copy reads the project `.env` in process; no value printed); git READ verbs with `--no-optional-locks` on N187's clone and the project checkout. No jest, npm, lock, server boot, az, deploy, card, mail. No `cd`. Nothing deleted (one `rm -f` of a file that did not exist was refused by the hook before it ran; one `git init` aimed at the TUESDAY proto folder was refused by the hook and re-made in the scratchpad).
- No card id is named in the kit; no person's name (underscore-aware scan of the kit with the project's four names: 0 hits, control fired).

Last date: Sun 29 Nov 2026 20:10:45 AEDT

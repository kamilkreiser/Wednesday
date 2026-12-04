STARTABLE: YES (after the Stamp; every product and test byte is frozen and was applied, reverted, compiled and run by a plain-node runner on copies; the lane variant ran end to end on a stand-in with a fake jest; jest itself is the seat's first measurement)

# B2571 DRAFTER REPORT: NexusAI, RD-1064's last raw write (the printer detail's toner percent), seat N218

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2571_SEAT-N218_nexusai-rd1064-percent-cell.md` (158 lines, sha256 prefix `55c740cb13b1355e` at 14:10:37) and its sidecar `.measured` (77 claims, 77 measured; `stamp_check.py <kit>` exit 0). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s376/d2571/` (frozen/, M -> tarball of main 5ab8cec8, proto/, proto-applied/, redfirst/, mut/, trial/ (a scratch git tree, fake jest, logs), tools/, scan/, jira/, branches.txt, nb_idx.txt). Model of this drafter: Opus (the Agent call). Read window: 13:52:33 to 14:10:37 AEDT (`date`); load1 1.60 at 14:03.

## BLUF
- **The fix is one line:** `static/js/index.js:7843` (main `5ab8cec8`), `<td><strong>${c.percent}%</strong></td>` becomes `${escapeHtml(c.percent)}`. Gate B2566's F1 site, unmoved: part F's blob `988690d3` IS main's index.js.
- **The cell is D11 in the EXISTING rd1064-a file** (the suite whose D1 to D10 it joins), frozen with the product row in one writer `apply2571.py` (rows P1, T1, T2). The plain-node runner reads: applied 13 cells green; red-first exactly `D11`; mutant M1 (P1 put back, which is byte-equal to main) exactly `D11`. Counts move 6953 -> 6954 tests, suites stay 453 (DERIVED).
- **One new tool:** `lane2354.sh` refuses a test path that already exists in the lane tree, so `lane2571.sh` is a five-line variant for an EDITED existing test file (diff in the kit, FOUND 7). It ran end to end on a stand-in with a fake jest, and its red-set judge fails when told the wrong set (control). `static2571.py` is `static2419a.py` with this kit's shape (counts numstat 2/2, since suites do not move): 15 OK and PASS on a stand-in commit A, 8 OK and PASS on K, each of four planted messages FAIL.
- **Records:** gate B2566 F2 (i) `first-run-setup.js:4503` and (ii) `:3380` as Candidates C-1 and C-2, and F5 (I2 `index.js:2080`, I5 `:7468` and `:7844` at main) as FOR RECORDS FR-2, all into the seat's own STATUS (part F's lane used no other records file). **JIRA-TEXTS** for RD-1075, RD-1065, RD-1060 (complete, no slot: pull request 294's merge commit is measured) and RD-1064 (five slots), each scanned clean by a copy of NexusAI's own Jira text scanner.
- Deploy: a landing STARTS `deploy-demo.yml`; its jobs skip while `CI_DEPLOY_ENABLED` is unset (variables `total_count` 0; the run at `5ab8cec8` concluded `skipped`).

## Facts re-measured with instruments
| fact | instrument | reading | control |
|---|---|---|---|
| main | `gh api -X GET .../commits/main` 13:54 | `5ab8cec8ddcef3ed7b4c13428cc05ad3b45844c8`, parents `57d04a6a`, `6d466419` | PR 294 GET: closed, merged, merge_commit_sha equal |
| open PRs | `pulls?state=open` 13:54 and 14:01 | 0, 0 | closed list shows 294, 293 |
| PR 294 checks | `commits/6d466419.../check-runs` | 8 runs, 7 names, all success | main's check runs 8 (two deploy-demo jobs `skipped`) |
| blobs at main | tarball + `git hash-object`; contents API for 7 paths | index.js `988690d3`, rd1064-a `26324bf6`, counts `1a9abcc8` (6953/453) | 453 `__tests__/*.test.js` = suites |
| the site | `grep -n -F` on the raw copy | 7843 the raw percent (1 line); escaped form 0; I4 at 7467 already escaped | capacity 7844 escaped |
| who lifts it | `grep -l -i -F renderPrinterDetailHtml` over `__tests__`, `tests` | 1 file (rd1064-a) | `updateMaintenanceSupplyPanels` 2 files |
| applier | check / apply / apply / check / revert on copies | BASE 3 -> 2 blob-afters -> REFUSED rc 1 -> APPLIED 3 -> cmp equal 2/2 | the first draft read `NEITHER (0, 2, of 3)` after apply: T1's NEW held its OLD; fixed by widening OLD by one line; the check fires |
| behaviour | `tools/shim.js` (N217's plain-node runner) | applied 13 green; red-first `D11`; main's file over main 12 green | received at red-first: hostile 1, text `%` |
| absent / null | `tools/probe-absent.js` | main `undefined%`, `null%`; applied `%`, `%`; 40 and 0 unchanged | markup: main 1 img, applied 0 |
| mutant | `mut2354.py` do / `node --check` / runner / undo | blob-after = main's blob; `D11`; back to `3071d4d6` | |
| lane variant | `lane2571.sh` on a scratch git tree, fake jest, 2 neighbours | a1 red PASS, a3 3 green PASS, b1 red PASS, a4 porcelain 0, rc 0 | reds told `D10`: `JUDGE red FAIL` |
| static checker | `static2571.py` on that tree with `names2252.py` (count 4) | A: 15 OK PASS; K: 8 OK PASS | 4 planted messages: 1 FAIL each |
| neighbours | `grep -l -E 'static/js/index\.js|'index\.js''` over 453 files | 37, less rd1064-a, plus 3 = 39 | each path exists at main (MISSING 0) |
| slots | worktreeSlot formula (python) | `b2571-nodot/lane` 7, `whole` 15 | `b2561d-nodot` lane 15, whole 7, as kit B2561D |
| ports | `lsof -nP -iTCP:<band> -sTCP:LISTEN` 14:03:35; word scan of 54 SEAT kits of 12-03/12-04 | 0 and 0; bands named only by kit B2561D (seat done, pane closed) | all listeners 12; `b2561d-nodot` 1 kit |
| lock | `ls`, `od -c` 14:03 | slots-jest `2\n`; queues empty; `released` b2571 0 | `released` b2561d 6 |
| seat id | `ls briefs | grep -o SEAT-N[0-9]*` | max 217; N218 0 files | |
| prior work | branches GET (557), Briefs ls, `search/issues is:pr` | 0 of `b2571|n218|rd1064|rd-1064|percent`; RD-1064 -> 294 only | `b2561d` 2 branches, `B2561D` 2 Briefs |
| Jira texts | copy of `session-tools/b1375/scanlib1114.py` (GH_CFG path changed) | every class 0 in all 4, and 0 with underscores split | `controls()` ok True (every planted class fires) |

## Chain inputs (DRAFTER_RULES measured literals 4)
Printed in the kit as "The chain": every step's inputs are made by an earlier step or exist at BASE (the 13 frozen files at Step 0; BASE at Step 1; `WT`, `LN`, `VF` at Step 2; A at Step 5; the counts file at Step 6; K at Step 7).

## D-decisions (the drafter's, in the kit as Tuesday's defaults)
- D-1: freeze the test cell as well as the product row (one cell; no seat authoring, no HOLD 70 correction).
- D-2: D11 asserts the markup read-back AND the two numbers (40, 0) in one cell, so the commission's ONE cell also pins "a number reads as before"; S1's NEW_TEXTS list is left alone (an edit to an existing cell).
- D-3: a lane variant (`lane2571.sh`) rather than a new test file, to keep the commission's "existing suite"; frozen, diffed, dry-run.
- D-4: commit A's message frozen (`msg-2571-A.txt`), so the static name and id scans run on fixed bytes.
- D-5: the records step writes STATUS only: part F's OWNS was Briefs files only, and NexusAI's JIRA.md holds 0 `RD-1015` (control for an RD ticket) while HISTORY.md is written by records passes.

## Questions for Tuesday (each with a default)
- **Q-1** Tier: Opus builder (the commission; row C3 line 93, a markup-injection surface, though the edit is frozen and spelled out, which the table would let run on Sonnet); gate G2 (line 109: gate B2566 measured the mechanism), round 1 of 2. Default: yes.
- **Q-2** D11 in the EXISTING `rd1064-a` file, frozen by the drafter (tests +1, suites +0), not a new test file. Default: yes.
- **Q-3** `lane2571.sh` (drafter-made, dry-run on a fake jest only) for the edited existing test file. Default: yes; any lane refusal is a STOP.
- **Q-4** The cut against part F: one part, 3 acquisitions, 1 mutant, 39 neighbours, CodeQL once; both whole-suite verifies kept. Default: yes.
- **Q-5** Records into the seat's own STATUS only (`## Candidates` C-1, C-2; `## FOR RECORDS` FR-1 to FR-3); HISTORY.md, JIRA.md and Jira stay with a records pass and Tuesday. Default: yes.
- **Q-6** JIRA-TEXTS: Tuesday posts all four after this lane lands, re-reading each ticket by GET first and re-scanning JT-4 after filling its slots; suggested move of each to Testing (the 2026-11-30 precedent, HISTORY.md line 10633). JT-1 to JT-3 carry no slot and could be posted now. Default: after landing, as the commission says.
- **Q-7** Jest slots 7 (`b2571-nodot/lane`) and 15 (`whole`): the same two slots N217 used, swapped; no live seat on them. Default: yes.
- **Q-8** Branch `b2571/rd1064-printer-detail-percent`. Default: yes.
- **Q-9** An absent or null percent shows `%` where it showed `undefined%` / `null%` (named in the commit message). Default: accept.

## UNMEASURED
Jest anywhere (the lane, the 39 neighbours under jest, both verifies), `npm ci`, CodeQL, gitleaks (the stand-in runs did not call it), the push; whether the 37 neighbours not run by the plain-node runner stay green (PREDICTED: P1 changes one template text no other test reads); the Jira tickets' current state (RELAYED from seat N217's 09:4x GET; I did not read Jira: the project's Jira helper reads its `4_Credentials/.env`, which my fences forbid me to open); a real browser; real Linux; whether any supplies feed sends a text percent.

## NEEDS KAM
None.

## Outside-the-fences disclosure
- Writes: only this report, the kit, its `.measured` sidecar, and scratch under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s376/d2571/` (plus one scratchpad file listing kit names). No write in NexusAI, no `.tools` change, no lock touched, no Jira or GitHub write, no card read, no HTTP to any hosted host.
- In my scratch I made a git tree (`trial/ln`) and committed to it with `git -c user.name=trial -c user.email=trial@example.invalid`: a stand-in repository with no remote, never a project repo; named because the identity rule is in DRAFTER_RULES.
- `python3 -m py_compile` on `static2571.py` wrote a `__pycache__` into my frozen folder; I moved it to `d2571/_quarantine/pycache-frozen` before hashing. The frozen hashes in the kit are of the folder without it.
- Read-only uses inside NexusAI: `require()` of jsdom, expect and jest-mock from `.tools/b2561d/clone/node_modules`; a byte copy (`cat >`) of N217's `tools/probe/shim.js` and of `session-tools/b1375/scanlib1114.py` into my scratch (the scanner's `GH_CFG` path changed to this drive's so it could read the login by GET; its person class is that file's line 20, never printed); N217's STATUS, wrappers, logs and `raw/jira/RD-1064.txt` read.
- One tarball of main (80 MB) fetched by GET and unpacked in my scratch.
- Another drafter (B2570, OXPd) ran beside me: none of its files read or touched.

READY-FOR-STAMP B2571: kit sha256 prefix 55c740cb13b1355e, report finished after `date` printed 14:11:31 AEDT 2026-12-04

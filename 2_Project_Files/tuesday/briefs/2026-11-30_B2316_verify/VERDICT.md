GATE B2316: GO WITH FINDINGS @ 9c1d936 on main 11735f9

Gate G1 (Opus), round 1 of 2, read-only. Branch b2290/l3-rd1014-kit2. Head K 9c1d93611c28b8ae6bf6a3556047845817c0ff15, parent A 82ac2b48a5ae59a7af6e9902d5b55807758f444d, parent main 11735f9bcb1e0465a95639bb67a263f7cd63262c. Read 11:01 to 11:25 AEDT Mon 30 Nov 2026. gh calls: `gh api -X GET` only, under the NexusAI GH_CONFIG_DIR. Every run happened in the scratch folder /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s347/d2316/.

No Blocker. No High. No Medium. Two Low findings and four Info notes are listed below.

## Ask 1: the diff at GitHub
- FOUND: `compare/main...9c1d9361` reads ahead 2, behind 0, merge base 11735f9b. It holds exactly 3 files, which are the three repository paths in OWNS-B2290:
  - `__tests__/rd1014-page-values-are-text.test.js`: added, 401/0, blob 5fb5f51a
  - `scripts/verify-expected-counts.json`: modified, 3/3, blob 3115c16f
  - `static/js/index.js`: modified, 33/33, blob ab285419
- Both commits carry the clone's configured email (the noreply address) on both the author and committer sides. Main at 11:01 was 11735f9b, so it has not moved.
- TESTED: I ran the frozen `apply2290.py` (sha256 634637b9, equal to the kit's table) with `apply` on a fresh copy of BASE's `index.js` (blob 81b79318). The result has blob ab285419, 476801 -> 477167 bytes, and `cmp` reads it EQUAL to the head's `index.js`.
- So **all 26 frozen rows (34 writes) are PRESENT. None is absent, none is different, and no other byte changed.** The test file at the head is the frozen file byte for byte (blob 5fb5f51a; frozen sha256 e2f0ae0b). The counts file changes only `_updated`, `tests` (6720 -> 6752) and `suites` (425 -> 426).
- HOW: gh compare JSON, a scratch clone of the seat's clone, `git show`, `git hash-object`, `cmp`.

## Ask 2: the property and the callers
- FOUND: every changed write is either `escapeAttrValue(...)` inside an attribute or `escapeHtml(...)` as element content. The helpers (index.js:113 and :142) are unchanged.
  - For a value with no quote, `escapeAttrValue` emits the same bytes `escapeHtml` emitted before. So U01, U02, U06, U08, U09 and U10 change nothing for ordinary values.
  - For element content, `getAttribute` and `textContent` read back the same text as before for ordinary values. A value that holds `&`, `<` or `>` now shows exactly as typed, which is RD-861's rule.
  - `escapeHtml(null/undefined)` returns '' (index.js:114). This is the stated Q-4 change: "undefined" now reads as empty.
  - U03 escapes after `truncateText`, so no entity can be split by the truncation.
- Function signatures and return shapes are unchanged. Callers (`git grep -w` at the head):
  - `renderRecentScansTable` (1734, 1821), `renderPrinterTable` (5767, 5834), `updateAnomalyTable` (390, 413, 4676), `updateMaintenanceTable` (790, 4682, 7500), `updateMaintenanceSupplyPanels` (786, window export 7505), `handleFileSelect` (index.html:211/224/237, index.js:8229), `load{High,Medium,Low}RiskAnomalies` (8856-8858), `displayRiskLevelResults` (9244) and `showFullResultsModal` (button data-csp-fn at 3209): each is called for its side effect and uses no return value. They still get what they relied on.
  - `showKeyInsights` has no in-file caller; it is reached by other dispatch (not traced).
  - `supplyColourDot` (7464, 7841): its string is put into innerHTML. Its attribute consumer `applySupplyColourDots` (7433) reads `getAttribute('data-supply-colour')`, which decodes entities, so it gets the same colour key.
  - `data-arg` consumer `static/js/csp-helpers.js:72` reads `getAttribute('data-arg')`. It gets the same string for ordinary hosts, and the full value instead of a truncated one for a quoted host.
  - `data-destination` consumer (index.js:1789): `getAttribute`, same value.
- Double-escape check: the backend does not pre-escape these values. `escapeHtml` appears in `backend/` only in `bootPreflight.js` and `riskAlertScheduler.js` (email and boot pages). The insight texts in `generateAutomaticInsights` (server.js 20400-20670) contain no markup (0 tag matches; control: 10 `description:` lines). The maintenance `issue`/`status` are built from plain text (index.js 7523-7563). Client anomalies (3991, 4009) are plain text.
- Nothing wider was found.

## Ask 3: the tests
- STATUS red-first evidence (read whole): in lane `b2290-lane`, a1-red failed exactly the 27 tokens and K1-K5 stayed green. a3-green passed 32/32. Each of the mutants U02, U12 and S03 read red on exactly {id, C1}. Every judge line was PASS, with 32 cells collected in each run.
- TESTED by this gate in its own scratch clone, inside ONE project jest acquisition `d2316-cells` (it waited 1115 s behind N195's b2288-verify-plain; NODE_OPTIONS unset; released; lock-wrapper rc=0):
  - At BASE (index blob 81b79318) plus the test file (blob 5fb5f51a): jest rc=1, `JUDGE red PASS`, exactly the 27 named cells failed, 0 skipped.
  - At the head (index blob ab285419): jest rc=0, `JUDGE green PASS`, 32/32.
  - I did not re-run the mutants. I accept them from STATUS: the mutated rows are frozen `mut2290.py` rows and the judge logs are printed whole.
- Whole suite (STATUS): linux-update and plain both read `VERDICT: PASS — 6752/6752 tests passed across 426 suites`, EADDRINUSE 0, FAIL lines 0.
- Was any cell green at base and now skipped or removed? **None.** The base pair is 6720/425 and the head pair is 6752/426. That is exactly +32/+1, the new file's 32 cells (`^[[:space:]]+test\(` counts 32). The diff adds one test file and changes no existing test file. "6752/6752 passed" means 0 skipped. The new file has 0 `.skip/.only/.todo/xit` (control: 32 `test(` lines).
- Browser (STATUS): r0 reads `BR2290 base PASS`, r1 reads `BR2290 fixed PASS`, and c0/c1 read `JUDGE2256 plain PASS`. The local CodeQL comparison is rc 0 (29/29, NEW 0, KEPT 0).

## Findings
### LOW-1: the brief's pointer to the landing rule
- FOUND: "Never squash" does not occur in `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/CLAUDE.md` (`grep -n -i "never squash"`: 0 lines; control `grep -c -i merge`: 3).
- The rule is C-190 in `1_Project_Definition/CLARIFICATIONS.md` line 2067 (printed with awk NR==2067). The kit cites it correctly.
- CLAUDE.md line 273 gives Tuesday merge authority.
- landing.txt uses the CLARIFICATIONS line. There is no effect on the code.

### LOW-2: count fields from the data are still written raw
- FOUND (census of every `${...}` on HTML lines in the 13 functions at the head; my own scratch script `census.py`): several count fields come from the data and go into HTML without being turned into numbers or escaped:
  - `sheets` (`result.totalPrinted || result.totalSheets || result.Total_Sheets_Used`, then `.toLocaleString()`) at 8911/8961/9011
  - `totalSheets` at 9314
  - `anomaly.sheets` at 7404
  - `scan.totalSheets` at 1777
  - `c.percent` at 7466
- A string arriving in one of these fields would be written as HTML. The kit lists "the numbers and dates" as values the code sets. The dates are safe (they go through `new Date().toLocaleString()`), but these counts are values from outside the page that the code never converts.
- Whether any ingest path delivers a string there is UNMEASURED.
- This is not a regression and not in the 26-row scope, so it does not block the landing. I put it in FOR-RECORDS as a candidate and named it in pr-body's limits.

### INFO
1. Commit A carries no Co-Authored-By trailer, because the frozen message may not be reworded (STATUS Corrections 4).
2. STATUS Corrections 1: a `builtin cd` inside a subshell at Step 0. It was process only; the hash check that counted was done by a program (15/15).
3. Only 3 of the 26 rows were mutated. The other rows rest on their own cell being red at BASE (each U/S/A cell failed at BASE, and I re-measured that) plus C1's per-row source count.
4. Landing order: L2 (N195, kit B2288) has not pushed (matching-refs/heads/b2288 was empty at 11:04) and its K also writes the counts file. Whichever lands second needs a MERGE commit and a regenerated pair (landing.txt).

## Landing facts (detail in landing.txt)
- N = 7 distinct check names on PR 273: CodeQL, scan, audit-production-deps, build, and Analyze (javascript-typescript / actions / python), 8 runs in all.
- Ruleset: deletion, non_fast_forward, code_scanning (high_or_higher), required_status_checks [].
- 22 open alerts on main, 0 in changed paths (control: backend 21).
- Merge form: `gh pr merge <n> --merge --match-head-commit 9c1d93611c28b8ae6bf6a3556047845817c0ff15`.
- Deploy: deploy-demo.yml:27-32 starts on this push. Its jobs are gated at :53 and :91 by `vars.CI_DEPLOY_ENABLED`, and the variable is unset in the repository, the organisation and the demo environment (all three read 0 at 11:04). `deploy` is bound to `environment: demo` (:95, required_reviewers). So: **nothing deploys** while the variable is unset.

## Scratch (all mine)
- clone/ (detached at the head; `npm ci --ignore-scripts`), basetree/ (worktree at BASE plus the test file), applytree/, logs/ (d2316-cells.out, g-base/g-head json and judge logs), raw/compare.json, census.py, cells.sh, run-cells.sh. Nothing is left running.

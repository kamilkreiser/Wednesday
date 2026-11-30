GATE B2326: GO WITH FINDINGS @ b2e3813 on main 13f8d36

Delta gate G1 (Opus), read-only, on the merge commit M2 b2e38138d98590fff547381d6732aa9af057592d (branch b2288/l2-rd1050-rd1049) only; the product code was graded by B2318 (GO WITH FINDINGS) and is not re-graded. Read 13:22 to about 13:30 AEDT Mon 30 Nov 2026. gh: `gh api -X GET` only, NexusAI GH_CONFIG_DIR. Scratch: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s348/d2326/ (a `--no-checkout --no-hardlinks` clone of `.tools/b2288/clone`; every sha cross-checked against the API). No jest, no npm, no write in the project folder.

No Blocker. No High. No Medium. One Low, three Info.

## Ask 1: M2 against both parents
- FOUND (API): main = 13f8d36d (NM); branch ref = b2e38138 (M2); commit M2 parents `[20e682fd1189e3933ae6958502b0f93767a9d8c3, 13f8d36da6320697d6fad444d72f2767927f8225]` (K then NM), tree f840061d5f414b8bd10592fcd61629d3da933f94; author and committer the repo's noreply identity (same as A1 to K). Open PRs: none.
- FOUND: compare NM...M2: ahead 5, behind 0, merge base NM; commits 5a103c71, acdf7666, b0560688, 20e682fd (one parent each) and b2e38138 (two). Eight files, numstat exactly the kit's: rd1049 96/0, rd1050 231/0, rd759-796 3/3, rd994 1/1, server.js 8/1, cspReport.js 8/4, scimProvisioning.js 47/1, counts 3/3.
- FOUND: the seven non-counts blobs at M2 equal K's, path by path (`rev-parse M2:<p>` vs `K:<p>`): ebc6350e, 27da5454, 7982866d, 3ee7dd91, 9adbf90d, b4c760ce, 8e3c60c9; these are the blobs B2318 graded (its Ask 1 list, and compare 11735f9b...K read now). **The graded code is unchanged.** Counts: new blob 0ed5a6ae (K f3e815e2, NM 3115c16f).
- FOUND: compare K...M2 and `git diff --numstat K M2`: exactly rd1014 401/0, counts 3/3, static/js/index.js 33/33; rd1014 5fb5f51a and index.js ab285419 equal NM's blobs (L3's landed bytes).
- FOUND: `git show --cc` and `git diff-tree --cc --name-only M2`: one combined hunk, `scripts/verify-expected-counts.json` only, the three lines `_updated`, `tests`, `suites`. No other content in M2.
- HOW: gh compare/commit JSON; `git diff --numstat`, `--raw`, `rev-parse <sha>:<path>`, `show --cc` in scratch.

## Ask 2: the counts and the logs
- FOUND: M2's counts file: tests 6776, suites 428, `_updated` 2026-11-30T01:56:52.374Z (NM 2026-11-29T23:01:25.737Z, K 2026-11-29T23:27:58.431Z: newer than both). Same key order, 7 lines and 496 bytes as NM's; only lines 3 to 5 differ; `_why` byte-equal to NM's and K's (python compare).
- TESTED (arithmetic): NM 6752/426 + (K 6744/427 - base 6720/425 = 24/2) = 6776/428. Equal. Structurally sound too: diff-tree --cc shows no file differing from both parents, and neither diff deletes a file, so every test file at M2 is byte-equal to one parent's.
- FOUND (both logs read, `.tools/b2288/m2/logs/`): linux-update: expectation 6752/426, `expectation UPDATED` 6776/428, `VERDICT: PASS - 6776/6776 tests passed across 428 suites (jest exit 0)`; plain: expectation 6776/428 (so the tree held M2's file), the same VERDICT. In each: VERDICT 1 (control), `^PASS ` 428 (= suites), `^FAIL ` 0, `EADDRINUSE` 0 (case-insensitive), `x` marks 0, `Test Suites: 428 passed, 428 total`, `Tests: 6776 passed, 6776 total`, `failed=0 jest.success=true`. PASS lines present for rd1050, rd1049, rd994, rd1014 and rd421-sentinel: **the rd421 race did not fire.** Every case-insensitive word `FAIL` hit (3 per log) is app log text or the file name `auth-gate-fail-closed`, not a result. Both `.out` files: acquired after 0 s, `verify ... rc=0`, `lock-wrapper rc=0`; two acquisitions, as allowed.

## Ask 3: the commit message
- FOUND (`git cat-file commit`): exactly `RD-1050, RD-1049: merge main; suite counts 6776 tests in 428 suites, written by the project's own command`, a blank line, `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>`, trailing newline. Byte-equal to the frozen template (sha256 ddc6b4a7..., equal at source and at the seat's copy) filled with 6776/428. ASCII only. Hits 0 for `B2[0-9]{3}`, `N1[0-9]{2}`, and person/coordinator/seat/card/product-owner words (control string read 1/1/1).

## Ask 4: landing texts
Written to this folder: `pr-title.txt` (byte-equal to B2318's), `pr-body.md` (variant B; names PR 274 and `b2e3813`; states both runs at 6776/428; scopes the local CodeQL line to the pre-merge branch, which is what was measured; ends with the Generated-with line), `landing.txt` (C1 re-measure with the full expected compare, C2 open, C3 waiter `60 60 --min-checks 7` + build-log read + code scanning, C4 the three CI_DEPLOY_ENABLED reads, C5 `--merge --match-head-commit b2e38138...` + read-back of parents [NM, M2] and tree f840061d, C6 Deploy demo both jobs skipped).
Reads now (13:23): actions/variables 0, organization-variables 0, environments/demo/variables 0; code scanning at NM: javascript-typescript 29, python 0, actions 0; open alerts 22; NM's Deploy demo run 46335235545 push completed/skipped.

## Findings
- **Low-1 (FOUND).** CLARIFICATIONS.md C-57 (line 670 and C-133) asks for an id-superset control when counts are regenerated on a merge; it was not run on M2. The seat disclosed it and followed the kit (Tuesday's two-acquisition allowance; precedent 5a06c6b6 landed the same way). TESTED as a stand-in: every test file at M2 is byte-equal to one parent's, no file is deleted on either side, and the pair is exactly additive with 0 failures, so no cell can be lost. Not a landing condition; Tuesday rules whether C-57 binds this form of merge.
- Info-1: each log has one jest "worker process has failed to exit gracefully" line; N195's plain log at K has the same one (control read 1). Pre-existing.
- Info-2: the counts file's `_why` holds a non-ASCII em dash; it is unchanged from NM, so nothing new.
- Info-3: B2318's Low-1 and Low-2 (blob:null, limiter gap) stand as records candidates; nothing in M2 touches them.

## Files written
- /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2326_verify/VERDICT.md
- /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2326_verify/pr-title.txt
- /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2326_verify/pr-body.md
- /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2326_verify/landing.txt

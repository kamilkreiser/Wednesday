GATE B2275: GO
@ 5a06c6b on main 5a95a51

Tier G2 (Sonnet), a DELTA read, one reader, read-only. Commission `tuesday/briefs/2026-11-30_B2275_GATE_COMMISSION.md`; the list is the kit's WHAT THE GATE READS (B2269) items (1) to (5), in order. Window 01:27 to 01:35 AEDT Mon 30 Nov 2026. Blocker 0, Major 0, Minor 0, Info 4. The branch may be landed by Tuesday per landing.txt (holds 0b and step 5 first).

## Lane (re-measured by gh api -X GET under the NexusAI GH_CONFIG_DIR, 01:27:23 and 01:28:20)
- main = 5a95a51d58536b3c42e8257781243748ecc478cc (did not move). matching-refs/heads/b2257: ONE row, refs/heads/b2257/l4-rd1046-rd249 at 5a06c6b63159c5eb27277941ade5da36993b2852 (control: matching-refs/heads/records length 58). Open pull request heads: [].
- commits/5a06c6b6 parents (gh): 741b24b4... then 5a95a51d... (K then main). compare main...5a06c6b6: ahead 4, behind 0, five files, numstat 9/2, 156/0, 167/0, 85/3, 3/3 (equal to the commission and to the seat's push print).
- Own clone in scratch `fleet/state/s343/g2275/c` (`git clone --no-checkout --no-hardlinks` of the seat's clone, read only, then ONE fetch of the branch ref from that clone into `refs/g2275/m2`; the fetched sha equals the gh sha). Limit: the objects came from the seat's clone, not from origin directly; the sha equality with gh (parents, tree-independent compare) is the tie.

## (1) The combined diff: counts file only (OK)
- `git show --cc --format= M2`: ONE combined file, one hunk, three lines: `_updated` 2026-11-29T14:01:13.430Z, `tests` 6668, `suites` 424, against K's side (2026-11-29T10:34:52.171Z / 6664 / 423) and main's side (2026-11-29T11:21:40.316Z / 6659 / 422). `_why` is identical on all three (context line, not a change). `git diff-tree --cc --name-only --no-commit-id -r M2` prints `scripts/verify-expected-counts.json` only (1 path). rev-list parents of M2: K then NM.

## (2) M2 against main: the five paths (OK)
- `git diff --name-only NM M2`: rd1044 test, rd1046 test, rd249 test, scripts/qa-surface-up.sh, scripts/verify-expected-counts.json (= B2265's landing text, five paths). numstat `9 2`, `156 0`, `167 0`, `85 3` for the four product paths, `3 3` counts.
- The four product blobs at M2 equal K's, which B2265 graded: script 41e8418d, rd1046 941fea90, rd249 f37f82c4, rd1044 c1b4e9a8 (`git rev-parse M2:<path>` and `K:<path>`, equal pairs printed).
- M2 tree ff0bd5c4a4b2dd0259822fd93697301f85e68225; NM tree 9a80731ebb2145e0f6cd7dab8f570989263fe9a0 (= 2a4f284a's tree).

## (3) M2 against K: the six L3 paths (OK)
- `git diff --name-only K M2`: rd1038 test, counts file, dark-mode.css, index-styles.css, index.js, light-baselines.json (= B2268's six). numstat `82 0`, `3 3`, `7 0`, `3 0`, `1 1`, `0 1` (= B2268's). The five non-counts blobs at M2 equal main's (rd1038 f3e5d5af, dark-mode 5c4b8331, index-styles 1a6a5912, index.js 81b79318, light-baselines ddd5f31c; equal pairs printed). package-lock.json blob equal at K and M2 (2d7dbece); `.github`, package.json, jest.config.js: 0 changed paths vs main.
- Counts diff M2 against NM and against K: only `_updated`, `tests`, `suites` (numstat 3/3 each); the file parses as JSON with four keys and tests 6668, suites 424; its blob 5f43ec17 equals the seat's worktree file by `git hash-object` (control: both read the same 40-hex).

## (4) The pair equals the project command's own line; the plain verify passed at it (OK)
- `.tools/b2269/logs/verify-linux-update.log` (read by cat/grep only): line 6 `expectation` tests=6659 suites=422 (main's scaffold parsed); `Test Suites: 424 passed, 424 total`; `Tests: 6668 passed, 6668 total`; `suites=424 tests=6668 passed=6668 failed=0 jest.success=true`; `verify-suite: expectation UPDATED` tests=6668 suites=424; `VERDICT: PASS` 6668/6668 across 424 suites. `^PASS ` 424, `^FAIL ` 0, EADDRINUSE 0 (control: the `^PASS .*rd1046` pattern fires once).
- `verify-plain.log`: line 6 `expectation` tests=6668 suites=424 (the committed pair); the same ending without UPDATED; `VERDICT: PASS` 6668/6668 across 424; PASS 424, FAIL 0, EADDRINUSE 0. Both ran in tree `worktrees/b2269-merge`; the lock wrapper `.out` files read `rc=0`, `acquired after 0s`, `released`; the update run ended 01:01:13 AEDT, which is the file's `_updated` 14:01:13Z; the plain run ran after the commit and its seat-side porcelain read empty with HEAD unchanged (RELAYED from STATUS; I did not run jest).
- The committed pair therefore equals the command's UPDATED line, and the plain verify at the committed pair passes.

## (5) Message line, identity, pre-push checks (OK)
- Message (one line, 106 bytes, 0 non-ASCII, empty body): `RD-1046, RD-249: merge main; suite counts 6668 tests in 424 suites, written by the project's own command`, the frozen template filled with the committed pair. 0 hits for seat, card, build, trailer or tool ids in the message; 0 non-ASCII and 0 hits for coordinator names in the diff's added lines against main (control: the diff has 425+ `+` lines).
- Identity: author email = committer email (46 bytes each, compared by program), equal to K's author email; the address is not printed here.
- Pre-push: STATUS reads gitleaks `no leaks found` on both diffs (the seat's control printed `leaks found: 1` against the kit's 2: see Info 3), merge2269 conflicts/counts/post PASS and 24 OK lines, FILL2269 PASS, last look main = NM and branch = K before the ONE fast-forward push `741b24b..5a06c6b`; the gh ref afterwards equals M2 (re-measured by me). No ADDENDUM or ANSWER file for B2269 exists (control: the kit itself matches the same ls). STATUS last line `READY B2269: 5a06c6b63159c5eb27277941ade5da36993b2852 | tests 6668/424`.

## Findings
- Info 1 (limit, named): the scaffold step is a hand-run git redirect of main's counts file into the tree before the project command; its result is proven by the three equal-pair reads in (3) and (4) (the committed file differs from main's in `_updated`, `tests`, `suites` only, and the pair is the command's).
- Info 2 (not covered): real Linux (the hosted build of Tuesday's pull request is the first measurement), CodeQL at M2 (no local run; the branch adds no path beyond B2265's read; main's baseline is 29 and 22 open alerts, none in the changed paths), two jest holders at once. I ran no jest, npm or test; the seat's two verifies are the evidence.
- Info 3: the seat's gitleaks control printed `leaks found: 1` where the kit said 2 and the seat did not read the rc; the text line is the evidence and the scan of the diffs is clean. The one slip of the seat (a zsh `:s` modifier in a read command) changed nothing.
- Info 4: main's own `Build` run at 5a95a51d (46267729003) was in_progress at 01:28; Gitleaks Scan, npm-audit and Deploy demo (both jobs skipped) are done. Landing.txt 0b asks Tuesday to read it green first.

## Deploy readings (01:28)
Repo variables 0, organization variables 0, demo environment variables 0; environments demo [required_reviewers], dev []. Deploy demo at 5a95a51d: build skipped, deploy skipped. See landing.txt step 5.

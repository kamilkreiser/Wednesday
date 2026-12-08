# VERDICT B2856 N232 (G2 round 1) - read-only, no jest run (NOT RUN)

Verdict: GO WITH FINDINGS. Diff is tests plus counts only (2 files, ahead 1 behind 0, re-measured by GH GET and git diff); the writer of the repo data/settings.json is gone and the fix is proved by mechanism (watch + plant), not by reproducing the race.

## Findings
- Minor - bookkeeping test, APP_TREE mkdtemp at module load (line ~50) and afterAll unlinks without ENOENT guard: a -t filter that skips all cells leaves an empty f2-app-* dir; a beforeAll that fails midway makes afterAll throw ENOENT on unlink. Only temp litter / masked error; rmSync does not follow links, so nothing outside the tree can be deleted.
- Minor - the plant (rd421 :107 red when repo data/settings.json holds user config) shows rd421 still depends on the repo data folder; a dev checkout with its own gitignored settings goes red. Seat disclosed it (FOR RECORDS). Hosted CI is a clean checkout.
- Info - lane log prints "mut2354" for the mutant helper (name drift, harmless). No Windows CI workflow (.github/workflows: build, deploy, gitleaks, npm-audit, arm-ttk), so directory symlinks are untested but not in CI.

## Answers
1. After the change the file writes only under mkdtemp trees. The child gets explicit HOME and DATA_DIR='' and runs from <T> with --preserve-symlinks; resolveDataDir mkdirs only DEFAULT_DATA_DIR/FALLBACK and the logger writes to $HOME/LogFiles (temp home). No path reaches repo data/. Other files that unset DATA_DIR (data-dir-single-source, feedback-attachments, data-dir-unset-branch) were not reviewed, so "no writer anywhere" is not claimed. rd421 and bookkeeping cannot collide through the repo data folder any more.
2. Together at BASE 0 reds in 10, overlap 10 of 10 (269-285 ms): that leg could not fail. What can fail: watch (BASE seen 3 of 17 plus dir mtime changed; head 0 of 11, unchanged; MD1 fires 3 of 10, so the watch has a control) and plant (BASE a2-plant: exactly the :107 cell red, Expected home/data, Received lane/data, a real assertion, not a time-out; no-plant control 7 of 7 green). Proved: the writer is removed and the bad state turns :107 red. Only plausible: that the writer caused a red in a real run, because it never reproduced.
3. MD2 drops --preserve-symlinks, in the lane tree only, undone (blob restored, a8 porcelain 0). It goes red in exactly the two cells, at the intended assertions (:91 not.toBe, :126 toBe app tree). Safe and useful: it proves the new cell guards the flag. Not in the commit.
4. Counts file 7078 to 7079, suites 461; both logs say VERDICT PASS 7079/7079, 461 suites, FAIL lines 0, 461 PASS lines. The 3 existing cell names and 4 assertions are kept; only the fixture path and its restore code changed. Nothing skipped. The removed 21 lines are the save-and-restore of the repo file, which is no longer needed.
5. No production file. Only the test and the counts JSON.
6. STATUS is true on every point I checked (sha, branch, diff, lane log, judges, VERDICTs). NOT TESTED list: Windows and hosted order remain open; reading closes nothing more.

FOUND: above. TESTED: git diff, GH GET, source reads, lane and verify logs, judge and watch files. NOT TESTED: any jest run (NOT RUN), hosted CI, other DATA_DIR-unset test files.
GATE B2856-N232: GO WITH FINDINGS
(Line above copied by Tuesday s496 from the reviewer agent reply, which ended with it; the agent wrote the file without it.)

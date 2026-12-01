STARTABLE: YES

# B2405A DRAFTER REPORT - NexusAI N204 counts regeneration (lane A, seat N206)
Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2405A_SEAT-N206_nexusai-n204-counts-regen.md` (127 lines, plain ASCII, 5 four-underscore lines: four Stamp slots and the last line) + `.measured` (118 claims, `stamp_check.py` exit 0; 66 measured or relayed with their source, 52 marked as prose names the seat measures). Drafter reads ran Wed 2 Dec 2026 00:00:01 to 00:09:41 AEDT (`date` in each command).

## BLUF
A Sonnet seat merges main `1a8940d7` into N204's branch at `eb8a9f09` by a merge commit (M), takes main's counts blob, regenerates the counts file with the project's own command (expected 6853/436), runs the plain verify, proves the delta by a frozen program, runs local CodeQL with only the alert-232 twin accepted, and fast-forwards the SAME branch. No PR, no product byte, no test. The merge, M's tree, the K2 static check and the delta program were dry-run in my scratch clone, so the main literals are measured, not predicted.

## Facts re-measured (instrument; control)
- main `1a8940d7225194ccde21e8acbaa08c8637453cdd`, open PRs 0, `heads/b2384b/...` = `eb8a9f09` (gh api GET 00:00:01-05); `heads/b2405` 0 (control records 62); N205 head `6953b983`.
- main since BASE `96636801`: 4 paths; N204: 8 paths; overlap the counts file only (compare API).
- Counts: BASE 6822/431 `3cbfb244`, head 6842/435 `da1f389a`, main 6833/432 `584c9bd1`; merge-file rc 1, 1 hunk (control 0 markers in main's file).
- Scratch merge: the CONFLICT line, the porcelain set, M tree `708ecbf7`; stand-in K2: fillk line with 6853/436, `names2252 count 4`, 8 OK + `STATIC K PASS`, numstat 3/3; `DELTA PROOF PASS`, three controls FAIL.
- Cells 6/6/5/3 indented, col-1 0 (control rd1070 11 = 6833-6822). Test files 434 -> 438.
- deploy-demo.yml lines 26-33, 53, 91; repo Actions variables 0; `Deploy demo` on 1a8940d7: skipped.
- Last merged PR 283 head `bd4dfee7`: 8 check runs, **7 distinct names** (control PR 281 head: 7) -> `--min-checks 7` for Tuesday's PR waiter.
- Slot of `b2405a-nodot/check` 12 (controls 8, 18 match kit B2384B); band 0 listeners; band edges in 0 of 62 kits (control fires).
- Alert 232 open at `backend/server.js:3638` on main.

## D-decisions (mine, Tuesday may overrule)
- D1: push the SAME branch forward (the commission's "N206 writes only N204's branch"), not a new branch as N202 did.
- D2: M's message and the delta program are frozen files in my scratch `fleet/state/s356/d2405/a/frozen/` (sha256 in the kit), not typed by the seat.
- D3: Step 6 adds `git add` before the VF checkout: both N202 and N204 hit the abort there.
- D4: every git write verb with a typed `-C` path; rc never through a pipe (both earlier seats breached this).
- D5: a main move after M by anything but records files is a STOP before the push (lane B landing first means re-merge, Tuesday's ANSWER).

## Q-questions for Tuesday (answer in the STAMP slot)
- Q-1: Sonnet builder, row C1 line 91? default YES.
- Q-2: run local CodeQL and accept rc 1 only for exactly the alert-232 twin pair (fps `...be5d:1` NEW / `...c6f6:1` GONE, KEPT high+ 0)? default YES (ANSWER-2 allowed that twin; gate B2389 read it as the same flow). NO = skip Step 7 (the hosted check decides alone).
- Q-3: the new head gets a delta read only (delta2405a PASS + hosted checks), no new G1 gate? default YES.
- Q-4: same branch fast-forward (D1)? default YES.

## Landing (for Tuesday, not the seat)
Open the PR from `b2384b/l1-rd1063-1067-1068-1061`; land `gh pr merge <n> --merge --match-head-commit <K2>`; waiter `--min-checks 7`. A landing starts `Deploy demo`; both jobs skip on vars (org-level vars UNMEASURED). F2 applies: the PR's own CodeQL names the twin new -> no merge, no dismissal. If N205 lands first, this branch needs one more counts commit.

## UNMEASURED
The real merge and both verifies; the 6853/436 pair; real CodeQL fingerprints at base=main (PREDICTED equal: server.js at main = BASE's blob); the hosted PR checks; organisation-level variables; lane B's tree names (its slots 7/13 are my guesses from likely names).

## Outside-the-fences disclosure
Writes outside the two files: the `.measured` sidecar (stamp_check --init, then filled) and my commissioned scratch `fleet/state/s356/d2405/a/` (a bare clone and a working clone of `.tools/b2384b/clone` by local `git clone` (a read of it), a scratch-only identity `scratch-drafter` set repo-local in the scratch clone, a scratch merge, M and stand-in K2 commits that exist only there, fetched blobs, the two frozen files). No write in any NexusAI tree or GitHub; no jest, npm, lock, Jira, mail, HTTP to a host. No other lane's file written.

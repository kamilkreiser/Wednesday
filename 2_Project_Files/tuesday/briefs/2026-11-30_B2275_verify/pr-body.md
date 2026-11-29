Four commits on `5a95a51d`; five paths. Three commits are the change itself (two test files new, one edited, `scripts/qa-surface-up.sh` +85 -3); one is a merge commit of `main` (pull request 271) into the branch, whose own bytes are the suite counts file only. `scripts/verify-expected-counts.json` moves by 9 tests and 2 suites on main's pair (6659 / 422 to 6668 / 424). No product code, workflow or other file is changed, and nothing is deployed.

## RD-1046: a failed first boot no longer blocks its own retry
- The first-boot block of the stand script runs only on an empty data folder. A first attempt that failed after the product wrote a file left that file in the folder, so the retry skipped the block without a message, no sentinel was written, and the dataset copied in afterwards read as a wiped volume.
- A failed attempt now moves what it wrote into one new folder beside the data folder, `<data folder>.first-boot-failed-<UTC stamp>-<pid>`, before it exits 13. Nothing is deleted. The data folder is empty again, so the retry makes a real first boot.
- A folder that already held anything when the block began is not touched and keeps the product's own alarm.
- The first-boot log is removed when the first boot worked. It is kept, and its path printed, when the first boot failed.
- A TMPDIR that cannot make the log now stops the block with exit 13 and the script's own message, before the product runs. It used to be exit 1 from `mktemp` under `set -e`.

## RD-249: two stands of one head no longer race
- Two surfaces stood at one head share one worktree, one `node_modules` and one data folder. Started together they raced: `npm ci` begins by removing `node_modules`, so the second install deleted the first one's tree and exited 5, and `git worktree add` collided the same way.
- Everything from the worktree step to the verified seed now runs under one lock per head: a directory `<worktree>.setup.lock`, made with `mkdir` beside the worktree, holding the holder's pid. A later stand waits (`QA_SETUP_WAIT_SECONDS`, default 900), then finds the worktree, the dependencies and the data in place and reuses them. The lock is released when the seed is verified, before the server starts, so two surfaces still run side by side on their two ports.
- A lock whose pid is not running is moved aside to `<lock>.stale-<UTC stamp>-<pid>` and the move is checked; it is never deleted. A lock held by a running process is never taken, and is refused with exit 5 after the wait. A broken install still exits 5 and leaves no lock.

## Cells
- `rd1046-...` has five cells. F1 (the retry after a failed attempt that wrote a file), L1 (the log removed) and T1 (the unusable TMPDIR) read red before the change. F2 (data already there is left alone) and L2 (the log kept on failure) are controls.
- `rd249-...` has four cells, run on the script's own text through the dependency step against a fixture repository and a stand-in `npm`. C1 (two stands together: one install, none overlapping, one waited), C3 (a dead holder's lock moved aside) and C4 (a live holder's lock refused after the wait) read red before the change. C2 is the control that the refusal stays and leaves no lock.
- In the RD-1044 file, cell S1 now finds the sentinel in the folder moved aside instead of in the data folder, and every run of the block gets its own TMPDIR that the file removes.
- Four deliberately broken copies of the script each turn exactly the cells they should red and no others: no move aside (F1 and S1), log kept (L1), bare `mktemp` (T1), no setup lock (C1, C3 and C4).

## The merge of main
- Main gained the RD-1038 change (pull request 271) after this branch was built; both rewrite the suite-size file, so the branch's counts line conflicted with main's. The conflict is resolved by a merge commit of main into the branch, not by a rebase and not by hand: the file was set to main's version and the project's own command (`npm run verify -- --maxWorkers=2 --update-counts`) wrote the new pair. The merge commit's own diff against both parents is that one file, and the six paths main gained are main's bytes unchanged.
- The full verify passes at the merge commit: 6668 tests in 424 suites, once as the update run and once as a plain run at the committed pair. The pair is main's 6659 and 422 plus 9 and 2.

## Choices made by the coordinator, not by the product owner
- RD-1046 and RD-249 together, because both live in one script and one lock scope covers both.
- The failed attempt's files are moved aside, not deleted, and not tested by dataset file names.
- The lock covers the worktree step to the seed, not the dependency step alone: the worktree, the first boot and the seed race in the same way.
- The lock is released by removing its own pid file and its empty directory.
- The wait is 900 seconds, and a refused wait exits 5.
- Cell S1 is changed, as described above; every other existing cell is unchanged.
- Main is merged into the branch (a merge commit), and the counts pair is written by the project's own command, never typed.

## Reviewed
An independent review read the three change commits, re-ran the cell files and the four broken copies, and tried shapes outside the cells; a second, narrower read took the merge commit alone. The results are in the limits below.

## Named limits (nothing is refused for these)
- A stand killed with `kill -9` between `mkdir` and the pid write leaves a lock with no pid. It is never taken over, and the next stand is refused after the wait; the message names the lock.
- A lock holder owned by another user answers `kill -0` with a refusal and reads as not running, so its lock can be moved aside while it runs. QA stands run as one user.
- When a stale lock is present and five or more stands start in the same instant, the take-over is not atomic: in the measured runs two holders overlapped and a lock was left without a pid. Two or three stands, the real shape, ran clean.
- Two stands given different spellings of one commit (a short and a full sha) use two worktree paths and so two locks, as before this change.
- The cells use a stand-in store and a stand-in `npm`; the real product's failing first boot and a real two-surface stand with a real install are a QA pass's to repeat.
- The merge's update run used the hosted-runner shape on a Mac; the hosted `build` job of this pull request is the first run of the merged tree on a real Linux machine. No code-scanning run was made locally at the merge commit.

## Deploy
None. The merge touches `__tests__/` and `scripts/`, which the Deploy demo workflow does not ignore, so a run starts on the push. Its jobs are expected to read skipped because the switch variable is not set.

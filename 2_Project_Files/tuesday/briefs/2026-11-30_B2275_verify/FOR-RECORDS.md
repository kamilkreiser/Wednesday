# B2275 FOR RECORDS (for a records seat; Jira writes are that seat's, not the gate's)

The gate did not read Jira (credentials sit in `4_Credentials/`, which this gate may not open). The tickets are the same two as gate B2265's; their state (RD-1046 To Do, RD-249 To Do, no comments, from the builder's Step 0 on 29 Nov) is not re-read here. Re-read both before writing. The comment texts of gate B2265's FOR-RECORDS.md stand, with these three changes: the pin is the merge commit 5a06c6b6 (parents 741b24b4 and 5a95a51d), the verified pair is 6668 of 6668 across 424 suites, and the line below is added.

## RD-1046 and RD-249: AFTER the merge commit M is on main and landing.txt steps 4b, 4c and 5 read as expected
Add to each comment (plain text; no person, seat, card or build id):
> Landed on main by merge commit <M> (pull request #<n>, merge commit pinned to 5a06c6b6, not squashed). The branch carries a merge commit of main (pull request 271) whose own diff is the suite-counts file only; the pair 6668 tests in 424 suites was written by the project's own command (`npm run verify -- --maxWorkers=2 --update-counts`) and a plain verify at that commit read 6668 of 6668 across 424 suites.

Move: as gate B2265's FOR-RECORDS.md says (RD-1046 To Do -> Done; RD-249 the coordinator's call).

## Ticket candidates (carried from gate B2265; create only on Tuesday's word; search first for a duplicate)
1. **qa-surface-up: the setup lock's stale take-over is not atomic** (B2265 m-1; two holders overlapped with five or more stands and a stale lock).
2. **qa-surface-up: a lock with no pid wedges the head for the whole wait** (B2265 m-2).
3. **qa-surface-up: the stale message says "not running" for a pid owned by another user** (B2265 i-1).
4. **Tests: no cell reads the release after the seed** (B2265 m-3).
5. Info only: two spellings of one commit give two worktrees and two locks.
6. New, Info: **the counts-merge scaffold** is a hand-run `git show <main>:scripts/verify-expected-counts.json` into the tree before the project command, because the command refuses a file with conflict markers; a documented step in the landing rule (not a defect) would save the next seat the question.

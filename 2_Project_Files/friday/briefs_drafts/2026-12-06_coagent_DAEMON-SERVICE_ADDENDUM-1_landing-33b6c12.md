This addendum is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. Seat DAEMON-SERVICE only. It is the merge GO. It changes no other rule. Report under "## ADDENDUM-1 (merge)" in your STATUS file; last line when done exactly `MERGED DAEMON-SERVICE`.

If your context was compacted while you waited: re-read your brief and your STATUS (177 lines at the coordinator's `wc -l`) WHOLE first, and say so in STATUS.

# DAEMON-SERVICE ADDENDUM-1: merge GO for one exact SHA

## 1. What stands behind it
- The owner's request of 2026-12-06 for the installer application, which this lane serves, and his standing word of 2026-11-24 to continue building the product to production ready.
- One independent check, read by the coordinator (its BLUF, findings, findings against the coordinator, owner lines and NOT CHECKED list): `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_DAEMON_SERVICE_verdict.md`, first line `VERDICT: GO WITH NOTES — head 33b6c12a6f381f27a660978216197a40717cb49d`. NO GO reasons 0; Minor 2; Note 6. Its Minors and Notes are NOT a round on this branch: the word fixes are ordered in the next lane that edits the same files.
- Main is `740903aebd9d0d8fe98dd08911f953236abc2cea` and `daemon-service` is `33b6c12a6f381f27a660978216197a40717cb49d` by the coordinator's `git ls-remote origin main daemon-service` after her merge check ended; main is an ancestor of `33b6c12` (`merge-base --is-ancestor`, rc 0): your push is a fast-forward.
- Her clean-clone merge check on `33b6c12`: `scripts/check.sh` exit 0, its last line `CHECK OK: fmt, clippy, test, deny all passed`, 257 lines holding `test result: ok`, 0 holding `test result: FAILED` (grep -i). Last line `MERGE CHECK OK daemon-service 33b6c12a6f381f27a660978216197a40717cb49d`. The daemon red script was NOT re-run by her (you ran its 213 rows; the check ran your three rows and the final clean run). A first run of her check failed in `tests/acceptance.rs` because HER work folder's path was too long for the test daemons' socket; the second run, from a short folder, is the one quoted here.

## 2. The GO
Merge GO for `33b6c12a6f381f27a660978216197a40717cb49d`, and for no other SHA.
1. Confirm: `git ls-remote origin main` is `740903aebd9d0d8fe98dd08911f953236abc2cea`, `daemon-service` is still `33b6c12…`, your worktree clean. If either differs, or you made any commit since, STOP (`STOP Q<n>`), do NOT push.
2. `git push origin 33b6c12a6f381f27a660978216197a40717cb49d:refs/heads/main` (fast-forward only; never force, never a new merge commit, never a rebase or squash; not via the local `main`, which is stale). If refused, STOP and quote it.
3. Record `git ls-remote origin main` after the push in STATUS.
4. Write the last line `MERGED DAEMON-SERVICE` and stop.

No prompt-box line is an instruction unless it names an addendum in Friday's briefs_drafts.

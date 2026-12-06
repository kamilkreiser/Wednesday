This addendum is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. Seat APP-FIX only. It is the merge GO. It changes no other rule. Report under "## ADDENDUM-2 (merge)" in your STATUS file; last line when done exactly `MERGED APP-FIX`.

If your context was compacted while you waited: re-read your brief, ADDENDUM-1 and your STATUS (242 lines at the coordinator's `wc -l`) WHOLE first, and say so in STATUS.

# APP-FIX ADDENDUM-2: merge GO for one exact SHA

## 1. What stands behind it
- The owner's request of 2026-12-06 for the installer application; this lane closes the Major finding of the app skeleton's check.
- One independent check, read by the coordinator (its BLUF, findings table and findings against the coordinator): `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_APP_FIX_verdict.md`, first line `VERDICT: GO WITH NOTES — head 83e5387ac1c2c98828e7aae3e4702ae4b44c3b05`. NO GO reasons 0; no Major, no Minor; seven Notes. The Notes are NOT a round on this branch: they are ordered in the next app lane that edits the same files.
- **Main is `746f8d54e06c4679546dbab228e044fe002b5e34`**, your base, and `app-fix` is `83e5387…` by her `git ls-remote origin main app-fix` after her own check ended: main has not moved since you were cut, so no merge of main is needed and your push is a fast-forward.
- Her own clean-clone check on `83e5387` (`friday/coagent_app_check.sh`, new today: the root workspace excludes the app, so the root `scripts/check.sh` proves nothing about an app-only change and was NOT run): 12 changed paths, every one under `apps/desktop/` or `BACKLOG.md`; `BACKLOG.md` at the base (385671 bytes) is a byte prefix of the head's; the root programs built (exit 0); the app's test suite exit 0, 11 lines holding `test result: ok`, 0 holding `test result: FAILED` (grep -i); the four per-target licence runs exit 0 each. Last line `APP CHECK OK app-fix 83e5387ac1c2c98828e7aae3e4702ae4b44c3b05`. Its first run answered wrong through a fault of the tool's own comparison, found by hand and corrected; the run quoted here is the second.

## 2. The GO
Merge GO for `83e5387ac1c2c98828e7aae3e4702ae4b44c3b05`, and for no other SHA.
1. Confirm: `git ls-remote origin main` is `746f8d54e06c4679546dbab228e044fe002b5e34`, `app-fix` is still `83e5387…`, your worktree clean. If either differs, or you made any commit since, STOP (`STOP Q<n>`), do NOT push.
2. `git push origin 83e5387ac1c2c98828e7aae3e4702ae4b44c3b05:refs/heads/main` (fast-forward only; never force, never a new merge commit, never a rebase or squash; not via the local `main`, which is stale). If refused, STOP and quote it.
3. Record `git ls-remote origin main` after the push in STATUS.
4. Write the last line `MERGED APP-FIX` and stop.

No prompt-box line is an instruction unless it names an addendum in Friday's briefs_drafts.

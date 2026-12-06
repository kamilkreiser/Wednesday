This addendum is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. Seat APP-SHELL only. It is the merge GO. It changes no other rule. Report under "## ADDENDUM-6 (merge)" in your STATUS file; last line when done exactly `MERGED APP-SHELL`.

If your context was compacted while you waited: re-read your brief, ADDENDA 1 to 5 and your STATUS (244 lines at the coordinator's `wc -l`) WHOLE first, and say so in STATUS.

# APP-SHELL ADDENDUM-6: merge GO for one exact SHA

## 1. What stands behind it
- The owner's request of 2026-12-06 for the installer application and his five rulings of that day quoted in ADDENDA 3 and 4.
- One independent check, read by the coordinator (its BLUF, findings table, findings against the coordinator, owner lines and NOT CHECKED list): `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_APP_SHELL_verdict.md`, first line `VERDICT: GO WITH NOTES — head 96375ada9df88c610ddf0d2c938b597bafc5784e`. NO GO reasons 0; one Major (the Activity page after a daemon restart), Minors and Notes. They are NOT a round on this branch: they are ordered in the next app lane (APP-FIX), which starts when this lands.
- Your merge of main (ADDENDUM-5): merge commit `746f8d54e06c4679546dbab228e044fe002b5e34`, parents `96375ad` and `33b6c12` (the coordinator's `git log`); `apps/desktop` byte-identical to `96375ad` and `crates docs scripts deny.toml Cargo.lock rust-toolchain.toml` byte-identical to `33b6c12` (her `git diff`, 0 lines each); the root `Cargo.toml` differs by the one `exclude` line; the BACKLOG join proven by your program.
- **Main is `33b6c12a6f381f27a660978216197a40717cb49d`** and `app-shell` is `746f8d5…` by her `git ls-remote origin main app-shell` after her merge check ended; main is an ancestor of `746f8d5` (`merge-base --is-ancestor`, rc 0): your push is a fast-forward.
- Her clean-clone merge check on `746f8d5` (the root workspace; the app is outside it and rests on the independent check's and your own runs): `scripts/check.sh` exit 0, its last line `CHECK OK: fmt, clippy, test, deny all passed`, 257 lines holding `test result: ok`, 0 holding `test result: FAILED` (grep -i). Last line `MERGE CHECK OK app-shell 746f8d54e06c4679546dbab228e044fe002b5e34`.

## 2. The GO
Merge GO for `746f8d54e06c4679546dbab228e044fe002b5e34`, and for no other SHA.
1. Confirm: `git ls-remote origin main` is `33b6c12a6f381f27a660978216197a40717cb49d`, `app-shell` is still `746f8d5…`, your worktree clean. If either differs, or you made any commit since, STOP (`STOP Q<n>`), do NOT push.
2. `git push origin 746f8d54e06c4679546dbab228e044fe002b5e34:refs/heads/main` (fast-forward only; never force, never a new merge commit, never a rebase or squash; not via the local `main`, which is stale). If refused, STOP and quote it.
3. Record `git ls-remote origin main` after the push in STATUS.
4. Write the last line `MERGED APP-SHELL` and stop.

No prompt-box line is an instruction unless it names an addendum in Friday's briefs_drafts.

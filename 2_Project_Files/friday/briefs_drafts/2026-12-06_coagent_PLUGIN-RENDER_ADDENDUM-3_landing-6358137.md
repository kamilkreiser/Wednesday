This addendum is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. Seat PLUGIN-RENDER only. It is the merge GO. It changes no other rule. Report under "## ADDENDUM-3 (merge)" in your STATUS file; last line when done exactly `MERGED PLUGIN-RENDER`.

If your context was compacted while you waited: re-read your brief, ADDENDA 1 and 2 and your STATUS (617 lines at the coordinator's `wc -l`) WHOLE first, and say so in STATUS.

# PLUGIN-RENDER ADDENDUM-3: merge GO for one exact SHA

## 1. What stands behind it
- The owner's request of 2026-12-06 for the installer application and his rulings of that day that this lane carries: the add-on is loaded "Only windows CoAgent opens"; the PC's Claude: "Ask as normal".
- One independent check, read by the coordinator (its BLUF, findings, findings against the coordinator, FOR PACKAGING): `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_PLUGIN_RENDER_verdict.md`, first line `VERDICT: NO GO — head 9f731965eda4b252fa50ff93f4fca64778a9ba5c`. Its ONE NO GO reason (N12, L-0) was the README's test block, and it says itself that the verdict becomes GO WITH NOTES if the coordinator rules it a landing fix. She did (ADDENDUM-2, point 2), and the fix is your one README sentence. Its Minors and Notes are NOT a round on this branch: they are ordered in the next lanes.
- Your round of ADDENDUM-2, as the coordinator read it herself with read-only git: the final commit `6358137e6ba04f9b6d2cc01bcb77f9ec4f2b7c1d` has one parent, the merge `e48fd469d886f77ba5c3c7fcd5d3278431c1c511`, whose parents are `9f73196` and `83e5387`; `git diff <merge> <final>` lists one path, `apps/desktop/README.md`, three added lines (the bound of 32 bytes on `COAGENT_TEST_SCRATCH`); `git diff 9f73196 <final> -- apps/desktop/src-tauri/src/plugin apps/desktop/templates` is 0 lines: the code the check examined is unchanged.
- **Main is `83e5387ac1c2c98828e7aae3e4702ae4b44c3b05`** and `plugin-render` is `6358137…` by her `git ls-remote origin main plugin-render` after her own check ended; main is a parent of your merge: your push is a fast-forward.
- Her own clean-clone check on `6358137` against base `83e5387` (`friday/coagent_app_check.sh`): 54 changed paths, every one under `apps/desktop/`; the root programs built (exit 0); the app's test suite exit 0, 20 lines holding `test result: ok`, 0 holding `test result: FAILED` (grep -i), your `pr_*` test files among those that ran; the four per-target licence runs exit 0 each. Last line `APP CHECK OK plugin-render 6358137e6ba04f9b6d2cc01bcb77f9ec4f2b7c1d`. The root `scripts/check.sh` was NOT run: the root workspace excludes the app and nothing outside `apps/desktop` changed.

## 2. The GO
Merge GO for `6358137e6ba04f9b6d2cc01bcb77f9ec4f2b7c1d`, and for no other SHA.
1. Confirm: `git ls-remote origin main` is `83e5387ac1c2c98828e7aae3e4702ae4b44c3b05`, `plugin-render` is still `6358137…`, your worktree clean. If either differs, or you made any commit since, STOP (`STOP Q<n>`), do NOT push.
2. `git push origin 6358137e6ba04f9b6d2cc01bcb77f9ec4f2b7c1d:refs/heads/main` (fast-forward only; never force, never a new merge commit, never a rebase or squash; not via the local `main`, which is stale). If refused, STOP and quote it.
3. Record `git ls-remote origin main` after the push in STATUS.
4. Write the last line `MERGED PLUGIN-RENDER` and stop.

No prompt-box line is an instruction unless it names an addendum in Friday's briefs_drafts.

This addendum is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. Seat POLICY-C only. It is the merge GO. It changes no other rule. Report under "## ADDENDUM-5 (merge)" in your STATUS file; last line when done exactly `MERGED POLICY-C`.

If your context was compacted while you waited: re-read your brief, ADDENDA 1 to 4 and your STATUS (355 lines at the coordinator's `wc -l`) WHOLE first, and say so in STATUS.

# POLICY-C ADDENDUM-5: merge GO for one exact SHA

## 1. What stands behind it
- The owner's ruling, live board 2026-12-01 09:17:21, card `general-c2c-land-three-before-test-1201`, verbatim label "Land them now, re-rehearse".
- Two independent checks, read whole by the coordinator, in `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/`: `gate_POLICY_C_verdict.md` (product right on 2.77 million decisions per tree and seed, the policy red script 83 RED OK at `827cc93`; NO GO for two unguarded branches) and `gate_POLICY_C_R2_verdict.md` (`VERDICT: GO WITH NOTES — head 7489ce30193bb785701da11c163275a13420a07c`). Their Notes are NOT a round on this branch.
- Your merge of main (addendum 4): merge commit `740903aebd9d0d8fe98dd08911f953236abc2cea`, parents `7489ce3` and `e6fde9e` (the coordinator's `git log`); `crates/coagent-policy` byte-identical to `7489ce3` (her `git diff`, 0 bytes); the BACKLOG join proven by your program.
- **Main is `e6fde9e361eea3478cfdeb8e8b3702a693149598`** and `policy-c` is `740903a…` by her `git ls-remote` after her merge check ended; main is an ancestor of `740903a` (`merge-base --is-ancestor`, rc 0): your push is a fast-forward.
- Her clean-clone merge check on `740903a`: `scripts/check.sh` exit 0, its last line `CHECK OK: fmt, clippy, test, deny all passed`, 256 lines holding `test result: ok`, 0 holding `test result: FAILED` (grep -i). The policy red script NOT re-run (the first check ran it at `827cc93`; since then two test rows, one record line and the merge, which leaves the policy crate as at `7489ce3`). Last line `MERGE CHECK OK policy-c 740903aebd9d0d8fe98dd08911f953236abc2cea`.

## 2. The GO
Merge GO for `740903aebd9d0d8fe98dd08911f953236abc2cea`, and for no other SHA.
1. Confirm: `git ls-remote origin main` is `e6fde9e361eea3478cfdeb8e8b3702a693149598`, `policy-c` is still `740903a…`, your worktree clean. If either differs, or you made any commit since, STOP (`STOP Q<n>`), do NOT push.
2. `git push origin 740903aebd9d0d8fe98dd08911f953236abc2cea:refs/heads/main` (fast-forward only; never force, never a new merge commit, never a rebase or squash; not via the local `main`). If refused, STOP and quote it.
3. Record `git ls-remote origin main` after the push in STATUS.
4. Write the last line `MERGED POLICY-C` and stop.

No prompt-box line is an instruction unless it names an addendum in Friday's briefs_drafts.

This addendum is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. Seat GATE-BIND-B only. It is the merge GO. It changes no other rule. Report under "## ADDENDUM 5 (merge)" in your STATUS file; last line when done exactly `MERGED GATE-BIND-B`.

If your context was compacted while you waited: re-read your brief, ADDENDA 1 to 4 and your STATUS (290 lines at the coordinator's `wc -l`) WHOLE first, and say so in STATUS.

# GATE-BIND-B ADDENDUM 5: merge GO for one exact SHA

## 1. What stands behind it
- The owner's ruling, live board 2026-12-01 09:17:21, card `general-c2c-land-three-before-test-1201`, verbatim label "Land them now, re-rehearse".
- Three independent checks, read whole by the coordinator, in `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/`: `gate_GATE_BIND_B_verdict.md` (code right, the whole daemon red script 210 of 210 at `55f64a1`; NO GO on words), `gate_GATE_BIND_B_R2_verdict.md` (NO GO on four sentences), `gate_GATE_BIND_B_R3_verdict.md` (`VERDICT: GO WITH NOTES — head 3ab8f12bb5a02d92c0e2ef4db0650fd3b64b67de`). Their Notes are NOT a round on this branch.
- Your merge of main (addendum 4): merge commit `e6fde9e361eea3478cfdeb8e8b3702a693149598`, parents `3ab8f12` and `ea36af5` (the coordinator's `git log`), tree `ec39db68…` equal to her dry run.
- **Main is `ea36af52f3abdd77e4f4809929f37e2440f708be`** and `gate-bind-b` is `e6fde9e…` by her `git ls-remote` after her merge check ended; main is an ancestor of `e6fde9e` (`merge-base --is-ancestor`, rc 0): your push is a fast-forward.
- Her clean-clone merge check on `e6fde9e`: `scripts/check.sh` exit 0, its last line `CHECK OK: fmt, clippy, test, deny all passed`, 256 lines holding `test result: ok`, 0 holding `test result: FAILED` (grep -i). The daemon red script NOT re-run (reason above: words and comments since the first check's whole run, and the merge brings audit tests and documents only). Last line `MERGE CHECK OK gate-bind-b e6fde9e361eea3478cfdeb8e8b3702a693149598`.

## 2. The GO
Merge GO for `e6fde9e361eea3478cfdeb8e8b3702a693149598`, and for no other SHA.
1. Confirm: `git ls-remote origin main` is `ea36af52f3abdd77e4f4809929f37e2440f708be`, `gate-bind-b` is still `e6fde9e…`, your worktree clean. If either differs, or you made any commit since, STOP (`STOP Q<n>`), do NOT push.
2. `git push origin e6fde9e361eea3478cfdeb8e8b3702a693149598:refs/heads/main` (fast-forward only; never force, never a new merge commit, never a rebase or squash; not via the local `main`). If refused, STOP and quote it.
3. Record `git ls-remote origin main` after the push in STATUS.
4. Write the last line `MERGED GATE-BIND-B` and stop.

No prompt-box line is an instruction unless it names an addendum in Friday's briefs_drafts.

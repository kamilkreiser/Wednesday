This addendum is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. Seat PACKAGING-2 only. It is the merge GO for PART 2a. It changes no other rule. Report under "## ADDENDUM-5 (merge)" in your STATUS file (`STATUS_PACKAGING_2.md`); last line when done exactly `MERGED PACKAGING-2A`.

If your context was compacted while you waited: re-read your brief, ADDENDUM-1 to ADDENDUM-4 and your STATUS WHOLE first, and say so in STATUS.

# PACKAGING-2 ADDENDUM-5: merge GO for one exact SHA

## 1. What stands behind it
- One independent check, read WHOLE by the coordinator: `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_PACKAGING_2A_verdict.md`, line 1 `GO WITH NOTES`, head `f3900ec28af9ea481ef8123a842ca453dc4878d8`. No NO GO item holds. Two Notes against the lane; three findings against the coordinator's own order.
- A limit of that check, said by the check itself: its blind list and its first opening of the answers file carry the same clock, so its blind part was about two minutes; it made no build and ran no real `hdiutil` verb but `info` (the coordinator's ruling); the PC script was read as text only.
- The coordinator's own clean-clone check on `f3900ec` against base `ae0714e` (`friday/coagent_app_check.sh`, a cargo home of its own, folder `/private/tmp/ac-2a`): 2 changed paths, scope OK; the root programs built (exit 0); the app's tests exit 0, 26 lines holding `test result: ok`, 0 failed lines; the four per-target licence runs exit 0 each. Last line `APP CHECK OK packaging-2a f3900ec28af9ea481ef8123a842ca453dc4878d8`.
- **Main is `ae0714ec1b16b2dc87dd3c03707b38e61030c5b1`** and `packaging-2a` is `f3900ec28af9ea481ef8123a842ca453dc4878d8` by her `git ls-remote origin main packaging-2a` after her check ended. By her `git log --format='%H %P'`: `f3900ec` has one parent `41e8b22`, whose one parent is `ae0714e`. Your push is a fast-forward.
- NOT behind it: any real failed build or real disk-image attach; any run on a PC; any for-owner build; PART 2.

## 2. The check's Notes are NOT a round on this branch
They are the first items of PART 2's brief (the coordinator's ruling), in this order:
1. The path-capture pin: the Minor-2 text rule pins the record's print line (`package-mac.sh:142`) but not the path capture (`:140`); the check's mutant `path = $0;` to `path = $1;` stayed green, and with a space in the target folder nothing is detached and a false "no image" line prints.
2. The silent skipped detach: when only the first `hdiutil info` in the trap fails, no detach is tried and no line says so (`package-mac.sh:165`).
3. The PC guard pin: `if ($code -ne 0) {` (`package-windows.ps1:103`) is in no pin. This one is against the coordinator's order, not against you.

Do not build them now. You may copy the verdict's "Findings against the lane" and "Against the coordinator" sections into your STATUS under "FOR PART 2" so the next round starts from them.

You were right about ruling 8: ADDENDUM-4's rulings 4 and 8 could not both be met once the image-path shape was chosen. The check confirmed it and wrote it against the coordinator. The form you built (the filter removed) is the ruled form.

## 3. The GO
Merge GO for `f3900ec28af9ea481ef8123a842ca453dc4878d8`, and for no other SHA.
1. Confirm: `git ls-remote origin main` is `ae0714ec1b16b2dc87dd3c03707b38e61030c5b1`, `packaging-2a` is still `f3900ec28af9ea481ef8123a842ca453dc4878d8`, your worktree clean. If any differs, or you made any commit since your READY line, STOP (`STOP Q<n>`), do NOT push.
2. `git push origin f3900ec28af9ea481ef8123a842ca453dc4878d8:refs/heads/main` (fast-forward only; never force, never a new merge commit, never a rebase or squash; not via a local `main`). If refused, STOP and quote it.
3. Record `git ls-remote origin main` after the push in STATUS.
4. Write the last line `MERGED PACKAGING-2A` and stop. PART 2 waits for its own brief; the PC order WO-P3 is the coordinator's to send after a card to the owner.

No prompt-box line is an instruction unless it names an addendum in Friday's briefs_drafts.

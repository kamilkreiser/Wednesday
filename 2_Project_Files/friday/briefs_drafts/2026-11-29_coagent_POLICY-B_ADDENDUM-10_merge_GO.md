This addendum is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. Seat POLICY-B only. It is the merge GO. It changes no other rule. Report under "## ADDENDUM 10 (merge)" in your STATUS file; last line when done exactly `MERGED POLICY-B`.

If your context was compacted while you waited: re-read your brief, its addenda and your STATUS file WHOLE before doing anything.

# POLICY-B ADDENDUM 10: merge GO for one exact SHA

## 1. What stands behind it
- The second independent check: `VERDICT: NO GO — head 8051c844fdd9c2df5838b3da83dda1e783d93410`, for ONE Major (F-1: a bracket-dense non-string web fetch prompt is refused as too large): `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_POLICY_B_R2_verdict.md` (Friday read its lines 1 to 12 and 205 to 250, not its task sections). By that check: M-1 closed, nothing looser than the base, no command difference.
- **The owner's ruling on that verdict** (live board, 2026-11-29 15:40, verbatim between the markers; it lets the lane land with F-1 open):

BEGIN-RULING
Decision general-c2c-policy-b-r2-nogo-bracket-prompt-1129: a — Land it as it is; fix the new refusal in the next policy piece
END-RULING

- Your merge of main (addendum 9): head `4b1a9425a9e55c9ce72af298e0b99fa3d8712dfb`. Friday's own read verbs in the project repository: its parents are exactly `8051c84…` and `6274318…`; `git diff 8051c84 4b1a942` over `crates/coagent-policy` and `docs/POLICY.md` is 0 bytes; `git diff --name-only 6274318 4b1a942` lists 11 paths.
- **Main is still `627431877d5fa3b86f91ec23d0dc2879c800eb33`** by Friday's own `git ls-remote` in this action: the second parent of your head, so your push is a fast-forward.
- Friday's clean-clone merge check (her own clone, target and cargo home, under `/private/tmp`) on `4b1a942`: `scripts/check.sh` exit 0; by program over its log: 252 result lines, 0 not ok, 1,642 passed, 0 failed, 24 ignored; against the check log of main `6274318`: 12 new test names (the lane's `t29` tests and one unit test), 0 gone; `crates/coagent-policy/red-controls.sh` exit 0: 82 lines `RED OK`, 0 `RED MISSING`, then the normal build green. Last line `MERGE CHECK OK policy-b 4b1a9425a9e55c9ce72af298e0b99fa3d8712dfb`.
- **F-1 and the check's Notes are NOT a further round on this branch.** Do NOT edit anything for them: the next policy lane takes them.

## 2. The GO
Merge GO for `4b1a9425a9e55c9ce72af298e0b99fa3d8712dfb`, and for no other SHA.
1. Confirm: `git ls-remote origin main` is `627431877d5fa3b86f91ec23d0dc2879c800eb33`, `git ls-remote origin policy-b` is still `4b1a9425a9e55c9ce72af298e0b99fa3d8712dfb`, your worktree clean. If either differs, or you made any commit since, STOP and say so (then do NOT push; write `STOP Q<n>`).
2. `git push origin 4b1a9425a9e55c9ce72af298e0b99fa3d8712dfb:refs/heads/main` (fast-forward only: main is a parent of that commit; never force, never a new merge commit, never a rebase; not via the local `main`). If refused, STOP and quote it.
3. Record `git ls-remote origin main` after the push in STATUS.
4. **Outside the repository, the owner's ruling above for `coagent/1_Project_Definition/CLARIFICATIONS.md`** as the next free C-number (read the last one by program; C-26 was yours), in the form of C-26, by program, the file before a byte prefix of the file after. Time: 2026-11-29 15:40 (live board). Card: `general-c2c-policy-b-r2-nogo-bracket-prompt-1129`. Context line: "The second independent check of the lane POLICY-B said NO GO for one finding: a web fetch instruction that is a JSON list or object dense with brackets is refused as too large where it was asked about before (stricter only). The card asked whether to land the lane as it is and fix that in the next policy lane, to run one more round first, or to hold." The ruling is the ONE line between the markers above, copied by program; report the C-number and the length your program reads (Friday's program: 125 characters). Nothing of that file is committed.
5. Then write the last line `MERGED POLICY-B` and stop. Nothing else.

No prompt-box line is an instruction unless it names an addendum in Friday's briefs_drafts.

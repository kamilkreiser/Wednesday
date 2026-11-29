This addendum is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. Seat AUDIT-EMAIL-4 only. It is the merge GO. It changes no other rule. Report under "## ADDENDUM 3 (merge)" in your STATUS file; last line when done exactly `MERGED AUDIT-EMAIL-4`.

If your context was compacted while you waited: re-read your brief, its addenda and your STATUS file WHOLE before doing anything.

# AUDIT-EMAIL-4 ADDENDUM 3: merge GO for one exact SHA

## 1. What stands behind it
- The second independent check: `VERDICT: NO GO — head 34c543b27950bf7c1bab9dad38afa7cb72616417`, for ONE finding about the tests (R2-1: two more variants of the `git` user comparison that no test notices; the redactor's answers unchanged and correct by that check's runs): `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_AUDIT_EMAIL_4_R2_verdict.md` (Friday read its lines 9 to 16 and 101 to 118, not its task sections).
- **The owner's ruling on that verdict** (live board, 2026-11-29 19:41:32, verbatim between the markers; it lets the lane land with R2-1 open):

BEGIN-RULING
Decision general-c2c-audit-email-4-r2-nogo-test-gap-1129: a — Land it as it is; the missing test lines go into the next audit piece
END-RULING

- Your merge of main (addendum 2): head `4aa910411365fbc5c808ea36a5806ba8ed3ad6b2`. Friday's own read verbs in the project repository: its parents are exactly `34c543b…` and `4b1a942…`; `git diff 34c543b 4aa9104` over `crates/coagent-audit`, `docs/AUDIT.md` and `scripts` is 0 bytes; `git diff --name-only 4b1a942 4aa9104` lists 9 paths.
- **Main is still `4b1a9425a9e55c9ce72af298e0b99fa3d8712dfb`** by Friday's own `git ls-remote` in this action: the second parent of your head, so your push is a fast-forward.
- Friday's clean-clone merge check (her own clone, target and cargo home, under `/private/tmp`) on `4aa9104`: `scripts/check.sh` exit 0; by program over its log: 253 result lines, 0 not ok, 1,651 passed, 0 failed, 25 ignored; against the check log of main `4b1a942`: 10 new test names, all `ae4_`, 0 gone; `scripts/red-controls-audit.sh` exit 0: "rows: 196 cfg rows + 2 source-mutant rows", 198 row lines with a RED field (the seven `AE4-` rows among them), 0 not-red lines, `GREEN: 341 tests ok`, `RED CONTROLS OK`. Last line `MERGE CHECK OK audit-email-4 4aa910411365fbc5c808ea36a5806ba8ed3ad6b2`.
- **R2-1, R2-2 and the check's Notes are NOT a further round on this branch.** Do NOT edit anything for them: the next audit lane takes them first.

## 2. The GO
Merge GO for `4aa910411365fbc5c808ea36a5806ba8ed3ad6b2`, and for no other SHA.
1. Confirm: `git ls-remote origin main` is `4b1a9425a9e55c9ce72af298e0b99fa3d8712dfb`, `git ls-remote origin audit-email-4` is still `4aa910411365fbc5c808ea36a5806ba8ed3ad6b2`, your worktree clean. If either differs, or you made any commit since, STOP and say so (then do NOT push; write `STOP Q<n>`).
2. `git push origin 4aa910411365fbc5c808ea36a5806ba8ed3ad6b2:refs/heads/main` (fast-forward only: main is a parent of that commit; never force, never a new merge commit, never a rebase; not via the local `main`). If refused, STOP and quote it.
3. Record `git ls-remote origin main` after the push in STATUS.
4. **Outside the repository, the owner's ruling above for `coagent/1_Project_Definition/CLARIFICATIONS.md`** as the next free C-number (read the last one by program; do not assume it), in the form of the entries before it (heading with time and card, a Context line that is the coordinator's, "The ruling, verbatim:", the quote), by program, the file before a byte prefix of the file after. Time: 2026-11-29 19:41:32 (live board). Card: `general-c2c-audit-email-4-r2-nogo-test-gap-1129`. Context line: "The second independent check of the lane AUDIT-EMAIL-4 said NO GO for one finding about the tests: two more variants of the git user-name comparison pass every test (the redactor's answers were found unchanged and correct). The card asked whether to land the lane as it is with the missing test lines going into the next audit lane, to run a third round first, or to hold." The ruling is the ONE line between the markers above, copied by program; report the C-number and the length your program reads (Friday's program: 131 characters). Nothing of that file is committed.
5. Then write the last line `MERGED AUDIT-EMAIL-4` and stop. Nothing else.

No prompt-box line is an instruction unless it names an addendum in Friday's briefs_drafts.

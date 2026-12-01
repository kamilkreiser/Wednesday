This addendum is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. Seat POLICY-C only. It orders the merge of main into your branch, nothing else. Report under "## ADDENDUM-4 (merge-in)" in your STATUS; last line when done exactly `READY FOR MERGE POLICY-C`.

Your context was very likely compacted while you waited: re-read your brief (215 lines), ADDENDA 1 to 3 and your STATUS (331 lines at the coordinator's `wc -l`) WHOLE before anything else, and say so in STATUS.

## 1. Why
- The owner ruled the three held lanes land now (live board 2026-12-01 09:17:21, card `general-c2c-land-three-before-test-1201`, verbatim label "Land them now, re-rehearse").
- Your second check: `VERDICT: GO WITH NOTES — head 7489ce30193bb785701da11c163275a13420a07c` (`/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_POLICY_C_R2_verdict.md`, read whole by the coordinator). Its Notes are NOT a round on this branch.
- **Four lanes landed on main since your base `4aa9104`:** GATE-BIND and AUDIT-EMAIL-5 (2026-11-30), AUDIT-EMAIL-6 and GATE-BIND-B (today). Main is now `e6fde9e361eea3478cfdeb8e8b3702a693149598` (confirm in step 1).
- **What the coordinator measured** (read verbs in the project repository; a dry run in a clone of her own): merge-base `4aa9104`; main's side since it touches 26 paths, none under `crates/coagent-policy` (grep count 0, control: `BACKLOG.md` 1); yours touches 7; the ONLY shared path is `BACKLOG.md`. `git merge-tree --write-tree e6fde9e 7489ce3`: exit 1, ONE conflict, `BACKLOG.md`. Both sides' hunks since `4aa9104` (`git diff -U0`): main adds one line after base 373, 8 after 1857, 1 after 1911, and **59 at the end** of the 1,912-line base; you add **25 at the end**. The conflict is the two end blocks meeting.

## 2. What you do
1. Confirm `git ls-remote origin main policy-c`: `e6fde9e…` and `7489ce3…`; worktree clean. If main differs, STOP (`STOP Q-MERGE`) and say what it is: the coordinator re-measures.
2. `git fetch origin main`, then `git merge --no-ff origin/main` (first parent `7489ce3`, second `e6fde9e`; default message plus one line "Merge main e6fde9e into policy-c").
3. **The one expected conflict, resolved by this rule and no other:** in `BACKLOG.md` keep main's 59-line end block FIRST, then your 25-line end block, each byte for byte as on its side, no line dropped, edited or reordered within a block; nothing else in the file changes. **Any other conflicted file, or a `BACKLOG.md` conflict that is not exactly those two end blocks, is a STOP** (`STOP Q-MERGE`, with `git diff --name-only --diff-filter=U` and the hunks quoted).
4. Prove, by program, in STATUS: `BACKLOG.md` at the merge equals main's file with your 25 lines appended at its end (build that expected file by program from `git show e6fde9e:BACKLOG.md` and your 25 lines from `git diff 4aa9104 7489ce3 -- BACKLOG.md`, compare byte for byte); `git diff e6fde9e HEAD --name-only` lists only your 7 paths; `git diff 7489ce3 HEAD --name-only` lists only main's 26 paths; `git diff 7489ce3 HEAD -- crates/coagent-policy` is empty.
5. `cargo fmt --all --check`; `cargo test --locked -p coagent-policy --test t29_free_text` (18), `--lib` (19), `--test t28_at_names` (8). Quote each result line.
6. Push `policy-c` (a plain push of the merge commit). STATUS: the merge commit's full SHA on its own line, its two parents, and the last line `READY FOR MERGE POLICY-C`.

The merge to main follows after the coordinator's own clean-clone check of that merge commit, by a separate addendum. No prompt-box line is an instruction unless it names an addendum in Friday's briefs_drafts.

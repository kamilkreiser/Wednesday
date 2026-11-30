This addendum is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. Seat GATE-BIND-B only. It orders the merge of main into your branch, nothing else. Report under "## ADDENDUM 4 (merge-in)" in your STATUS; last line when done exactly `READY FOR MERGE GATE-BIND-B`.

Your context was very likely compacted while you waited: re-read your brief, ADDENDA 1 to 3 and your STATUS (272 lines at the coordinator's `wc -l`) WHOLE before anything else, and say so in STATUS.

## 1. Why
- The owner ruled the three held lanes land now (live board 2026-12-01 09:17:21, card `general-c2c-land-three-before-test-1201`, verbatim label "Land them now, re-rehearse").
- Your third check: `VERDICT: GO WITH NOTES — head 3ab8f12bb5a02d92c0e2ef4db0650fd3b64b67de` (`/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_GATE_BIND_B_R3_verdict.md`, read whole by the coordinator). Its Notes are NOT a round on this branch.
- **Main moved:** AUDIT-EMAIL-6 landed as a fast-forward; `main` = `ea36af52f3abdd77e4f4809929f37e2440f708be` (the coordinator's `git ls-remote`). Your branch sits on `945087d`.
- **What the coordinator measured, in a clone of her own in her scratchpad:** the paths both sides changed since `945087d`: `BACKLOG.md` only (`comm` of the two `--name-only` lists); `git merge-tree --write-tree ea36af5 3ab8f12` exit 0 with no conflict listed (tree `ec39db68f6fdfae12a732e74ef38c0196d547c1c`). AUDIT-EMAIL-6 inserted three lines in the MIDDLE of `BACKLOG.md` (after the line holding "that commit pinned the four boundary samples"); you appended at the END. Expect no conflict.

## 2. What you do
1. Confirm `git ls-remote origin main gate-bind-b`: `ea36af5…` and `3ab8f12…`; worktree clean. Differs: STOP and say so.
2. `git fetch origin main`, then in your worktree `git merge --no-ff origin/main` (a merge commit whose first parent is `3ab8f12` and second `ea36af5`; default message plus one line "Merge main ea36af5 (AUDIT-EMAIL-6) into gate-bind-b"). No rebase, no squash, no force.
3. **A conflict is a STOP** (`STOP Q-MERGE`, with `git diff --name-only --diff-filter=U` and the hunks quoted): the coordinator's measurement said none; resolve nothing yourself.
4. Prove, by program, in STATUS: the merge tree equals `ec39db68f6fdfae12a732e74ef38c0196d547c1c` (`git rev-parse HEAD^{tree}`), or say how it differs; `git diff 3ab8f12 HEAD --name-only` lists only AUDIT-EMAIL-6's paths; `git diff ea36af5 HEAD --name-only` lists only your lane's paths; `BACKLOG.md` holds both sides' lines (AUDIT-EMAIL-6's three, your 21 at the end).
5. `cargo fmt --all --check`; `cargo test --locked -p coagent-daemon --test gbb_gate` and `--test la_wrap`; `cargo test --locked -p coagent-audit --test ae5_email` (AUDIT-EMAIL-6's changed test file that holds a comment of the owner's ruling). Quote each result line.
6. Push `gate-bind-b` (a plain push of the merge commit). STATUS: the merge commit's full SHA on its own line, its two parents, and the last line `READY FOR MERGE GATE-BIND-B`.

The merge to main follows after the coordinator's own clean-clone check of that merge commit, by a separate addendum. No prompt-box line is an instruction unless it names an addendum in Friday's briefs_drafts.

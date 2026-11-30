This addendum is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. Seat POLICY-C only. Read it whole.

**FIRST: your context was compacted while you waited. Before anything else re-read, WHOLE: your brief `2026-11-29_coagent_POLICY-C_brief.md` (215 lines), `…_ADDENDUM-1_fold-cost-record.md` (15 lines), `…_ADDENDUM-2_disk-space.md` (21 lines), all in Friday's `briefs_drafts`, and your STATUS `coagent/5_Project_History/STATUS_POLICY_C.md` (294 lines). Say in STATUS that you did, with those counts.**

## 1. The check's verdict: NO GO, two unguarded branches of your new code; the product is right
The independent check wrote `VERDICT: NO GO — head 827cc937af4abb172ddcb8ad3a1db5abc0c5e6c3`. The file: `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_POLICY_C_verdict.md` (189 lines; sha256 `2ade35e4c8a6a4b6bf313b877be1ed6457cbb7ef01c17c693745a45d41b01b2d` at the coordinator's read). Read it WHOLE. Its evidence folder `gate_policy_c_tests/` beside it holds its mutant diffs (`diffs/M1.diff`, `diffs/M6.diff`) and its row makers are in `coagent/tools/tmp/qpc/81eead/h/` (`mk_rows_m16.py`, `mk_rows_time.py`, `time_drive.py`): you may READ and COPY them into your own folder (sha256 in STATUS); never run anything inside the check's folders.

Its account, read whole by the coordinator, re-run by nobody but the check: on two seeds of 2.77 million decisions per tree, nothing is looser than main or `5cab5e4`, every difference from main is in the allowed class, terminal commands are unchanged, the bracket-dense list is fixed, every built shape stays refused, your claims re-made hold, the words carry no NO GO. **Two mutants of your new code survive every committed test** and then ADMIT calls the head refuses: **M-1** (`shell/mod.rs:530`, `last_window = scan.pieces.len();` deleted) admits `K-M1:20:92`; **M-6** (`shell/mod.rs:538`, the re-spelling set seeded with scan A's pieces too) admits `K-M6:40:88`. No test in the crate has a web fetch whose URL holds `[`. The coordinator's lane brief named no mutant list and asked for no such row; that gap is hers (its FC-1), not your work's.

## 2. The fix round: the CLOSED list
1. **F-1 (M-1):** one `t29` test row of the kind the verdict's finding 1 describes (a web fetch whose URL, after scan A's 161 pieces, holds bracketed words that the prompt hides behind `x[`), asserting `L L L L` and its B work as a literal.
2. **F-2 (M-6):** one `t29` test row of the kind the verdict's finding 2 describes (bracketed tokens inside scan A's share of the URL), asserting `L L L L` and its B work as a literal.
3. **The cost line (the verdict's Minor m-1), the coordinator's addition so the record she tells the owner from is right:** ONE dated correction line appended to `BACKLOG.md` after the fold entry, naming that entry by its first words: the slowest built rows that POLICY-C's check measured at the head (`c4:1136` and `c4:831`, 13 711 and 15 049 checked units) decide in about 1.39 and 1.58 s with the longer list and 0.50 and 0.57 s with the default list (release), against the record's "811 to 822 ms"; attribute the figures to "POLICY-C's check" and quote them from its table (verdict lines 104 and 105), never re-typed from this addendum.
- Nothing else: no code change in `src/`, no answer changes, the Notes n-1 to n-8 stay for a later lane (a sibling you notice: list it in STATUS, do not change it).

## 3. How each row is proven (before the commit)
- Build each row from the check's row maker (copied) or your own, with the literal B work the HEAD gives; at the head both rows answer `L L L L`.
- **Red proof, each on its own copy of the head with the check's diff applied, own target, the log showing `coagent-policy` compiled from that copy's path:** with `M1.diff` the F-1 row turns red on its OWN assertion and tag; with `M6.diff` the F-2 row turns red on its own. Then the unmutated head: all `t29` tests green (16 before, 18 after), `--lib` 19, `t28` 8. Quote each first panic in STATUS.
- **A row that is not red on its mutant is not committed:** STATUS, last line `STOP Q-ROWS`, with what you saw.
- `cargo fmt --all --check`; `cargo clippy -p coagent-policy --all-targets --locked -- -D warnings`; the red script's row count unchanged (no red row added: these are ordinary test rows).

## 4. Commit and report
- ONE new commit on top of `827cc93`. No amend, no rebase, no force push. Main is NOT merged in now (it has moved to `945087d`; the merge-in comes at landing, after the owner's test session).
- Expected numstat against `827cc93`: `crates/coagent-policy/tests/t29_free_text.rs` rows added only; `BACKLOG.md` 1 added 0 removed. A different shape: say why in STATUS before you push.
- Push `policy-c` (a plain push). Then STATUS: the new head's full SHA on its own line, the numstat, and the last line exactly `READY FOR QA POLICY-C R2`.

## 5. Two rulings of the coordinator on the verdict, so you know them
- The check asked her to rule two time cells (CHECK-RULING 3 (ii)), 0.1 to 0.2 ms beyond the run-to-run spread on rows of 200 to 570 ms, where the head equals main within about 1 %: **not a stop reason.** Nothing for you to do.
- A short re-check of the fix range follows your READY; the merge is held behind the owner's test session, like every merge of this project today.

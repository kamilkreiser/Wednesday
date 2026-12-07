BLOCKERS: 0  FIXES: 2  NOTES: 3  BLOCKS: 3 (target: `2026-12-08_coagent_QA-LAUNCH-3_AFTER-BLIND_DRAFT.md`)
Read whole: the AFTER-BLIND draft (47 lines) and what it cites. At `68cd610` and `2f27833` by `git show`: the five paths whole; `git diff 68cd610 2f27833` whole [RAN]. Nothing built or run.

1. FIX (a, g). The header says `H` "did not exist when it was written: every line number is at `H0`"; it exists (`2f27833`, lane STATUS `:993`), and the seat gets none of the lane's real names or lines at `H` for (RC) and (M). Read at `2f27833` [READ]: the names are "newline-name row" (inside `ln_mac_script`, no new `#[test]`), `run_nl`, `NL_REFUSAL`, "red control 3" (`ln_mac_script.rs`), `plan_waits` and "red control 2" (`ln_check_states.rs`); line numbers as in block 2. Blocks 1, 2.
2. FIX (a). Section 3's MX-2p leaves "exit code or stderr" open; by reading it is the exit code: `:263` asserts `Some(1)` before the stderr assertion `:264-268`. MX-3/MX-4 messages are fixed by `plan_waits`' text (`:225` OK-Plan half, `:232` refused half): its loop checks the OK-Plan half first, so MX-3 passes it for i=0 and fails the refused half; `run_table` (`:250`, before `plan_waits` at `:251`) stays green under both, since neither mutant changes `ready` [READ]. Block 3.

NOTES
- N1. Every [READ at `H0`] line holds: `combine` `mod.rs:112-129`, `:432` (`PLAN_WAITS_TEXT` when program or work folder missing), `:446` ("Ready to start."), `:337` (L-m2's text), `NEVER_PASS` `plan.rs:107-108`, `PLAN_WAITS_TEXT`'s text (verdict row table); verdict ids N13-a `:7`, N13-b `:8`, U2 `:162`, L-M1 `:337`, L-m1 `:343`, L-m2-4 `:346-352`, N-1 to N-11 `:357-367`; the order's quotes in sections 1-2 [READ].
- N2. Expected reds of MX-1, MX-2 (copy assertion `:216` [READ-H], before the 17 work-folder rows and the newline-name row) and MX-1p (exit-code assertion `:263`) hold by reading; harness re-runs as stated, given the new fake-open records the file's exit code.
- N3. The mark [S] is defined and never used.

### REPLACE 1 (finding 1)
<<<OLD
No writer of this file built or ran anything at `H`, which did not exist when it was written: every line number is at `H0`.
OLD>>>
<<<NEW
No writer of this file built or ran anything at `H`. Every line number is at `H0` but those marked [READ-H]: read by a second reader at `2f27833b8dd41664eade264d394c16c65604819e` with git read verbs; at another `H`, re-read them.
NEW>>>

### REPLACE 2 (finding 1)
<<<OLD
## 3. Expected reds of the mutants ([DR], not run)
OLD>>>
<<<NEW
- **[READ-H] The lane's names at `H`.** `tests/ln_mac_script.rs`: `assert_eq!(MAC_REMOVE, REMOVE)` `:216`, before the 17 work-folder rows (`:220-246`) and the "newline-name row" (`:255-271`: exit code `:263`, stderr `:264-268`, then `rec/args`, `rec/env`, `planted` absent); `run_nl` `:146-168`; `NL_REFUSAL` `:69`; red control 3 `:303-314`. `tests/ln_check_states.rs`: `plan_waits` `:203-242`, called `:251` after `run_table`; red control 2 `:302-309`. `launch/mod.rs`: `combine` `:116-138`, `blocked_lines` `:476`, `check`'s fallback `:504`. `launch/plan.rs`: `MAC_REMOVE` one source line `:213`; the `cd` line `:260`.

## 3. Expected reds of the mutants ([DR], not run)
NEW>>>

### REPLACE 3 (finding 2)
<<<OLD
MX-2p: the same row (exit 0, but the stand-in NOT run: name which assertion fires, exit code or stderr).
- MX-3: `ln_check_states` `plan_waits`, its refused-Plan half. MX-4: `plan_waits`, its OK-Plan half.
OLD>>>
<<<NEW
MX-2p: the same row (exit 0, the stand-in NOT run), on its exit-code assertion (`:263`, before stderr [READ-H]).
- MX-3: `ln_check_states` `plan_waits`, its refused-Plan half ("part 0 blocked: a refused Plan part became …"). MX-4: `plan_waits`, its OK-Plan half ("part 0 blocked: the Plan part is …"). Both through the `unwrap` at `:251`; `run_table` stays green under both [READ-H].
NEW>>>

## NOT VERIFIED
- No mutant compiled or run; reds by reading only.
- Section 2's [RAN-D]/[RAN-2] figures taken from ADDENDUM-5 and its second-reader file, not re-run.

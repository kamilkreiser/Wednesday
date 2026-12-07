BLOCKERS: 1  FIXES: 4  NOTES: 7
Read whole: the order (67 lines), the FOR-FRIDAY note, the verdict lines 1-411, ADDENDUM-4; at `68cd610` by `git show`: `launch/plan.rs`, `launch/mod.rs` (lines 1-140, 395-590), `ui/claude.js`, `tests/ln_mac_script.rs`, `tests/ln_check_states.rs`, `ln_no_skip_option.rs` (1-80), `as_client_has_six_commands.rs` (1-200), `as_scan/mod.rs` (60-120), `as_web_view_rules.rs` (word lists), `ln_mac_start_standin.rs` (110-250), `ln_pc_plan.rs` (155-175), `ln_support/mod.rs` (60-110); STATUS_LAUNCH.md lines 145-148, 177-180 and its `STOP Q` lines (Q6 last); brief line 219. Every line number, function name, test name and quoted sentence in the order matches the code at `68cd610` [READ]; the order's two `git grep` proofs at `68cd610` print what it says (`mod.rs:17`, `mod.rs:21`, `claude.js:2`, rc 0; then rc 1) [RAN]; its five paths are all among the lane's 30 (`grep -x -F -c` = 5) [RAN].

Ran (scratch only, `/usr/bin/python3 -I`, a stand-in at the end that records `env -0`; no Claude Code, no Terminal): the whole launch-file middle, old and new, under `/bin/sh` (here `/private/var/select/sh` -> bash 3.2.57), `/bin/dash` and `/bin/zsh --emulate sh`. Under bash, new: `ANTHROPIC_NL\nX` rc 1, stderr exactly the line plus `\n`, stand-in not run; `ANTHROPIC_\n` rc 1; `ANTHROPIC_A<0x01>B` (no newline) rc 1, SAME line; a value holding `\n`, 0x01 and `\nANTHROPIC_Q=1` rc 0, removed; `QA_X\nANTHROPIC_X` rc 0 (reaches the stand-in, correctly, it does not begin `ANTHROPIC_`); `TRY_LINE`-style value rc 0; empty environment rc 0; `ANTHROPIC_OK` rc 0, removed. Old under bash: `ANTHROPIC_NL\nX` and `ANTHROPIC_\n` reach the stand-in, `ANTHROPIC_A<0x01>B` is removed. Under dash and zsh-as-sh, old and new: every case rc 0 and no name holding a newline reaches the stand-in (both shells drop a name that is not an identifier before the file runs), so the refusal never fires there. The `cd` line is the only thing before the refusal; nothing is exec'd before `exit 1`.

1. BLOCKER. R4 and PART B follow the literal rule; Friday ruled it NARROW (Q1). Line 11 ("unless all four other parts are OK"), PART B step 1 (only the OK-plan half is pinned), step 2 (`kept as given only when others`) and the side-effect sentence (refusals hidden, `check`'s fallback shows the waits text) would make the seat build and pin what Friday ruled against. Under the narrow rule `check`'s fallback (`mod.rs:495`, all five blocked) is unchanged and the Plan part's own refusals always show. Red-first still holds: at `68cd610` `combine` keeps an OK Plan part under a blocked part, so the first half fails [READ]; red control 2 (keep as given) fails the same half. Blocks 1-4.

2. FIX. Q3: no line for STATUS `:147` ("every `ANTHROPIC_*` name", false at `68cd610`). PART D step 4 names only `:179`. Block 5.

3. FIX. The refusal also fires for an `ANTHROPIC_` name holding byte 0x01 and no newline [RAN, bash], which the old file removed correctly [RAN]; the shown line (Q2, binding) then says "holds a line break", which is false for that name. Fails closed; the doc sentence the order adds says newline only. Block 6.

4. FIX. The order's [RAN] sentence ends "Not run inside a launch file, nor in Terminal." and the NOT VERIFIED list does not say that the new row and red control 3 hold only where `/bin/sh` passes a name that is not an identifier: bash does (this Mac); dash and zsh drop it [RAN], so on such a machine the green row sees exit 0 and red control 3 sees no `ANTHROPIC_` name. Also unverified by anyone: that `std::process::Command::env` passes a key holding `\n` (no `rustc` here; reasoned from std building `k=v` with only a NUL check). Blocks 7, 8.

5. FIX. Failures with no named STOP: PART A step 4's green run (not exit 0, or a red control line missing), PART B step 3's green run, PART C step 4's proofs (another output), and a failed commit. Only PART D step 1 says "do not push" for a red run. Block 9.

6. NOTE (item c). Pinned scans read against the new text: `ln_no_skip_option` WORDS (9), `as_client_has_six_commands` (quoted refused names, `remove_`, wire names in `code_only`, which cuts at `//`: the new shell text holds no `//`), `as_web_view_rules` SINKS and schemes (the `claude.js` comment holds no `(//`), brief line 219's interpreters grep: none matches the refusal line, the four shell lines, the new doc sentences or the `claude.js` comment [READ, not run]. `ln_mac_start_standin` builds its bytes with `mac_script` (`:71`, `:106`) and runs no `ANTHROPIC_` name, so it follows the new text.

7. NOTE (item c). No Rust literal is given; the seat writes it. Checked with a Rust-escape unescaper (Python; no `rustc` on this machine) that this fragment, inserted after `set --\n`, gives exactly the order's four lines: `if [ -n \"$(/usr/bin/env -0 | LC_ALL=C /usr/bin/tr '\\n\\0' '\\001\\n' | LC_ALL=C /usr/bin/sed -n 's/^\\(ANTHROPIC_[^=]*\\)=.*/\\1/p' | LC_ALL=C /usr/bin/tr -dc '\\001' | LC_ALL=C /usr/bin/tr '\\001' x)\" ]; then\n  echo 'CoAgent did not start Claude Code: a variable whose name begins ANTHROPIC_ holds a line break, which CoAgent cannot remove.' >&2\n  exit 1\nfi\n`. `assert_eq!(MAC_REMOVE, REMOVE)` (`:182`) catches a mismatch between the two copies only; the new row catches a wrong shared text.

8. NOTE (item d). No other test turns red: `combine`'s callers in tests are `ln_check_states` only; `run_table`'s rows keep `ready` as before under the narrow rule; the `start_with` rows assert `contains`/`starts_with`, which a trailing waits text does not break; `ln_settings_view` reads `.work_folder` only; `claude.js` shows `part.ok` and `c.ready`, not the text "Ready to start." [READ]. Red-first of PART A: at `68cd610` the new row's file runs the stand-in (exit 0, bash passes the name) [RAN as above], so it fails on the exit-code assertion if that is asserted first.

9. NOTE. A lower-case `anthropic_nl\nx` (or `anthropic_x`) reaches the stand-in in old and new files [RAN]: the Mac file matches `ANTHROPIC_` with case, while `NEVER_PASS` (`plan.rs:107-108`) compares without case for the lists. Not in the fix list; the sentences R1 keeps say `ANTHROPIC_*`.

10. NOTE. The push is `refs/heads/launch:refs/heads/launch` with no force, on top of `H4`: a fast-forward [READ]. The draft has no "one suite run" line (R6 of the note), so Q4 needs no block; three commits as Q5.

11. NOTE. Placeholders to fill at issue: `<HH:MM>`, `<main sha>`, `<launch sha>` (line 3). No other `<…>` is Friday's to fill.

12. NOTE. STATUS `:147` and `:179` quoted as the order quotes them [READ]; `STOP Q6` is the last Q used (`:266`, `:294`), so Q7 is right.

Rulings vs order: Q1 differs (blocks 1-4). Q2 matches. Q3 differs (block 5). Q4: nothing in the draft contradicts it. Q5 matches.

### REPLACE 1 (finding 1, R4)
<<<OLD
It shows the existing `words::PLAN_WAITS_TEXT` unless all four other parts are OK. No new shown words. PART B.
OLD>>>
<<<NEW
The rule is narrow: an OK Plan part is replaced by the existing `words::PLAN_WAITS_TEXT` when at least one of the four other parts is not OK; a Plan part that carries its own refusal keeps its own text. No new shown words. PART B.
NEW>>>

### REPLACE 2 (finding 1, PART B step 1)
<<<OLD
with all four OK the Plan part comes back unchanged.
OLD>>>
<<<NEW
with all four OK the Plan part comes back unchanged; and for each i in 0..4, part i blocked and the Plan part `Part { ok: false, lines: vec!["The start file cannot be written: x.".into()] }` → `c.plan` must equal that same part, unchanged (a refused Plan part keeps its own text).
NEW>>>

### REPLACE 3 (finding 1, PART B step 2)
<<<OLD
the Plan part is kept as given only when `others`, else `Part::blocked(vec![words::PLAN_WAITS_TEXT.into()])`
OLD>>>
<<<NEW
the Plan part is kept as given when `others` or when it is itself not OK; an OK Plan part when not `others` becomes `Part::blocked(vec![words::PLAN_WAITS_TEXT.into()])`
NEW>>>

### REPLACE 4 (finding 1, side effects)
<<<OLD
Expected side effects (say them in STATUS): the Plan part's own refusals ("The start file cannot be written: …", `:426`) show only once the other four are OK; a refused start's text (`blocked_lines`, `:467-475`) now ends with `PLAN_WAITS_TEXT` when another part is blocked; `check`'s fallback (`:495`) shows it in the Plan part.
OLD>>>
<<<NEW
Expected side effects (say them in STATUS): a refused start's text (`blocked_lines`, `:467-475`) now ends with `PLAN_WAITS_TEXT` when the Plan part was OK and another part is blocked; the Plan part's own refusals ("The start file cannot be written: …", `:426`) show whatever the other parts are; `check`'s fallback (`:495`, all five parts blocked) is unchanged.
NEW>>>

### REPLACE 5 (finding 2, Q3)
<<<OLD
; "Where this order and the code differ"; NOT DONE (below);
OLD>>>
<<<NEW
; a second dated line correcting `:147` ("every `ANTHROPIC_*` name" was false at `68cd610ac1a5d54547917e7d088d26eca4047061` for a name holding a newline, and is true from this round's head, where the file refuses such a name), never editing the old line; "Where this order and the code differ"; NOT DONE (below);
NEW>>>

### REPLACE 6 (finding 3)
<<<OLD
so the file prints one line and exits 1 before `exec`.
OLD>>>
<<<NEW
so the file prints one line and exits 1 before `exec`; a name that begins `ANTHROPIC_` and holds byte 0x01 itself (no newline) is refused the same way, with the same line, because the pipeline cannot tell it from a newline (second reader [RAN], bash as `/bin/sh`). Say in STATUS that the shown line is then not exact for that name.
NEW>>>

### REPLACE 7 (finding 4, the [RAN] sentence)
<<<OLD
Not run inside a launch file, nor in Terminal.
OLD>>>
<<<NEW
A second reader [RAN] the whole file middle, old and new, with a stand-in at the end, under `/bin/sh` (bash 3.2 here), `/bin/dash` and `/bin/zsh --emulate sh`: under bash as above; under dash and zsh a name that is not an identifier is dropped before the file runs, so the refusal never fires and nothing reaches the stand-in. Not run in Terminal.
NEW>>>

### REPLACE 8 (finding 4, NOT VERIFIED)
<<<OLD
that the refusal line shows in a real Terminal window (no real window has been opened);
OLD>>>
<<<NEW
that the refusal line shows in a real Terminal window (no real window has been opened); that the new row and red control 3 hold where `/bin/sh` is not bash (dash and zsh drop such a name: the row would see exit 0); that `Command::env` passes a key holding a newline (reasoned from std, not run before your red-first run);
NEW>>>

### REPLACE 9 (finding 5)
<<<OLD
Anything this order does not cover: last STATUS line
OLD>>>
<<<NEW
A green run of PART A step 4 or PART B step 3 that does not exit 0 or lacks a named `red control … fired` line, a PART C step 4 proof with another output, or a commit that fails: quote it whole, `STOP Q<n>: <what failed>; what now?`, fix nothing beyond the step, push nothing. Anything this order does not cover: last STATUS line
NEW>>>

## NOT VERIFIED
- Nothing compiled or tested: no `rustc`/`cargo` run; the Rust fragment in note 7 checked by a Python unescaper only.
- The scans of note 6 read, not run.
- The worktree's state, `heavy_runs`, `df` and `ls-remote` (not run).
- Terminal, a login profile, and a real launch (not run).
- STATUS_LAUNCH.md beyond the lines named; the brief beyond line 219; ADDENDUM-1 to -3 not read.

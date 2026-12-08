Second reader, ADDENDUM-6 draft (launch_a6_DRAFT.md, 93 lines), against H5 = 2f27833b8dd41664eade264d394c16c65604819e. Read verbs only in the repo; nothing built or run of the product.

SUMMARY: BLOCKERS 1, FIXES 8, NOTES 7.
- BLOCKER (REPLACE 8): PART D's "diff the red-control lines, expected no line changed" fails on every run. The lines carry the scratch folder (`/private/tmp/ln-be9202/it-a5/...`), clock times, `at_ms` and start ids. [RAN] on the seat's own logs: suite-a4.log vs suite-a5.log, whole lines differ in three hunks (shape B answer and no-restart control lines; three activity rows; the ln_mac_script line) besides the two new red controls. "ADDENDUM-5's method" does not exist (ADDENDUM-5 only says "quote"). A literal seat STOPs and pushes nothing. The replacement is a counted list, proven [RAN] a4 vs a5: exactly the two expected count changes.
- FIX (REPLACE 1-4): the owner sentence is wider than the code in three clauses: "its usual settings folder" (false for an owner who normally uses CLAUDE_CONFIG_DIR, which the file removes: say "default"); "with your own settings" while every upper-case ANTHROPIC_ variable from the shell is removed (Mac: MAC_REMOVE; PC: never passed); "may update its own settings" while the check saw plugin `synced/` state files change, which are not settings. The add-on (`--plugin-dir`) is also unnamed. The new words are below, carried into the test literal, the const value, its doc and PART C proof 2 (its pattern must follow the new sentence ending or it prints 2 lines and the seat STOPs).
- FIX (REPLACE 5): the PART A step 3 citation and its backticks are broken. The parenthesis sits at :5-6, not :4-5, and "`CLAUDE_CONFIG_DIR` unchanged`, add ` (" does not parse.
- FIX (REPLACE 6): PART A step 4 says "with every line it printed at H5". No H5 log of `ln_mac_start_standin` alone exists, so the expectation cannot be checked. It is replaced by the two red-control lines this test prints.
- FIX (REPLACE 7): the PART B row placed after :275 shadows `s`, so the existing "no work folder" block at :277-281 silently runs on the new Setup. Place the row after :295.
- FIX (REPLACE 9): the `diff -U0` hunk positions must be read on the OLD side. Adding doc lines shifts the new-side numbers of program_part.

### REPLACE 1 (fix): owner sentence in the test literal: "usual" is false when CLAUDE_CONFIG_DIR is the owner's usual; ANTHROPIC_ removal, the add-on and non-settings files unnamed
<<<OLD
msg.ends_with(". CoAgent starts your own Claude Code with your own settings, from its usual settings folder. Claude Code itself may ask its own questions in the window (the first time, whether you trust this folder) and may update its own settings."),
OLD>>>
<<<NEW
msg.ends_with(". CoAgent starts your own Claude Code with your own settings, from Claude Code's default settings folder, and with CoAgent's add-on; CoAgent leaves out CLAUDE_CONFIG_DIR and every ANTHROPIC_ variable. Claude Code itself may ask its own questions in the window (the first time, whether you trust this folder) and may update its own settings and files."),
NEW>>>

### REPLACE 2 (fix): the same sentence as TRUST_TEXT's value (must equal REPLACE 1's literal)
<<<OLD
   `CoAgent starts your own Claude Code with your own settings, from its usual settings folder. Claude Code itself may ask its own questions in the window (the first time, whether you trust this folder) and may update its own settings.`
OLD>>>
<<<NEW
   `CoAgent starts your own Claude Code with your own settings, from Claude Code's default settings folder, and with CoAgent's add-on; CoAgent leaves out CLAUDE_CONFIG_DIR and every ANTHROPIC_ variable. Claude Code itself may ask its own questions in the window (the first time, whether you trust this folder) and may update its own settings and files.`
NEW>>>

### REPLACE 3 (fix): the const's new doc says "after every start", but the text is shown only after a start that opened a window (a refused start returns blocked_lines)
<<<OLD
becomes `/// Said after every start: CoAgent starts the owner's own Claude Code; Claude Code itself may ask its own questions and update its own settings (ADDENDUM-6 R1).`
OLD>>>
<<<NEW
becomes `/// Said after a start that opened a window: CoAgent starts the owner's own Claude Code from Claude Code's default settings folder; Claude Code itself may ask its own questions and update its own settings and files (ADDENDUM-6 R1).`
NEW>>>

### REPLACE 4 (fix): PART C proof 2 must follow the new sentence ending, else it prints two lines and the seat STOPs
<<<OLD
-e 'may update its own settings\.' HEAD -- apps/desktop/src-tauri/src` prints exactly three lines
OLD>>>
<<<NEW
-e 'may update its own settings and files\.' HEAD -- apps/desktop/src-tauri/src` prints exactly three lines
NEW>>>

### REPLACE 5 (fix): wrong line span (the parenthesis is :5-6) and broken backticks a literal reader cannot parse
<<<OLD
`tests/ln_mac_start_standin.rs:4-5`: after `CLAUDE_CONFIG_DIR` unchanged`, add ` (the stand-in `claude` writes nothing; a real Claude Code may update its own settings)` before ` (the owner's 12:02:50 ruling as a test)`.
OLD>>>
<<<NEW
`tests/ln_mac_start_standin.rs:4-6` (the doc reads "… and `CLAUDE_CONFIG_DIR` unchanged (the owner's 12:02:50 ruling as / a test) …"): between the word `unchanged` (:5) and `(the owner's 12:02:50 ruling as` insert the words `(the stand-in claude writes nothing; a real Claude Code may update its own settings)` followed by one space.
NEW>>>

### REPLACE 6 (fix): no H5 log of this test alone exists, so "every line it printed at H5" cannot be checked; name what it prints
<<<OLD
exit 0, with every line it printed at `H5`; quote its `red control … fired` lines.
OLD>>>
<<<NEW
exit 0, `1 passed`; quote its two `red control … fired` lines (`red control (A1) fired: …` and `red control fired: …`, as at `H5`).
NEW>>>

### REPLACE 7 (fix): inserted after :275 the new `let s` shadows the Setup that :277-281 (the no-work-folder block) use; put it after the last start row
<<<OLD
after the not-ready start row (`:262-275`, ending `assert!(!s.rec.join("opened").exists());`), a row:
OLD>>>
<<<NEW
after the ready start row (`:292-295`, ending `assert!(s.rec.join("opened").exists());`) and before `// Red control: a combiner that ignores the Program part.` (`:297`), a row:
NEW>>>

### REPLACE 8 (blocker): whole-line diff differs every run (scratch path, clock, ids); "ADDENDUM-5's method" does not exist
<<<OLD
Extract the red-control / `ln_*` / NOT RUN / SKIPPED lines with ADDENDUM-5's method and `diff` them against `suite-a5.log`: **expected no line added, removed or changed** (the new assertions print nothing); any other diff: quote it.
OLD>>>
<<<NEW
Count, do not diff whole lines (they hold the scratch folder `it-a5`/`it-a6`, clock times and ids, which differ every run): `diff <(/usr/bin/grep -a -o -e '[Rr]ed control[^:]*fired' -e 'NOT RUN' -e 'SKIPPED' /private/tmp/ln-be9202/suite-a5.log | sort | uniq -c) <(/usr/bin/grep -a -o -e '[Rr]ed control[^:]*fired' -e 'NOT RUN' -e 'SKIPPED' /private/tmp/ln-be9202/suite-a6.log | sort | uniq -c)`: **expected no output** (the new assertions print nothing; the same command over suite-a4.log and suite-a5.log printed exactly the two counts ADDENDUM-5 added, `red control 2` 14→15 and `red control 3` 11→12 [second reader RAN]). Any output: quote it, `STOP Q<n>`.
NEW>>>

### REPLACE 9 (fix): hunk positions are old-side; a wrapped doc shifts program_part's new-side numbers
<<<OLD
shows hunks only in the module doc (`:1-29`) and `program_part` (`:177-183`).
OLD>>>
<<<NEW
shows hunks only in the module doc and `program_part`: the old-side start of every `@@ -n` header within `:1-29` or `:177-183` (new-side numbers may shift by the lines added to the doc).
NEW>>>

NOTES (no change made)
- N1 Byte-equal claim HOLDS [RAN]. `git show H5:…/mod.rs | sed -n '/^pub fn launch_dir_checks(/,$p'` gives sha256 a10822c6c47595e6d957b9840b0d2e6cb6a3703e001f9faa6705e7828afb0249 and 392 lines (the file is 783 lines; the region starts at :392). ls-tree at H5: plan.rs 4e04512492ec51ac56a177181b28e81463dedc85 and ln_mac_script.rs f1776f4c5831381b4f94deb4de6b4e1c809750e5. program_part (:177-183) and the module doc (:1-29) lie above :392, so they are outside the region. TRUST_TEXT's value lives only in words.rs:24; it is used only at mod.rs:735 (spawn_mac's return) and :770 (spawn_pc's return). The launch FILE's bytes come from plan.rs `mac_script` alone: "#!/bin/sh", a comment, `cd -- <work>`, MAC_REMOVE, then sh_quote(claude) and `launch_args` (plugin/launch.rs:44, `--plugin-dir <dir>`). Nothing there reads TRUST_TEXT or a Part line. gather and blocked_lines are in the region and keep their code, but the refused-start TEXT they return changes through program_part. That is no launch-file change. So the claim that the launch observed at H5 stands is sound on the bytes.
- N2 Owner sentence, the clauses that hold: "your own Claude Code" is true (find_mac/find_pc pick the owner's installed `claude`; QA saw the canonical ~/.local/share/claude/versions/2.1.339). The PC path is consistent: CLAUDE_CONFIG_DIR is never passed (NEVER_PASS; PC_PASS does not list it), and USERPROFILE/APPDATA pass, so the default folder is the one read. "The first time, whether you trust this folder" is Claude Code's behaviour, not CoAgent code (the spikes show the prompt). Minimum change if the coordinator keeps the ruled sentence: "its usual settings folder" → "Claude Code's default settings folder". That keeps the sentence within the code except for the unnamed ANTHROPIC_ removal. With the minimum, REPLACE 4 is not needed (the sentence still ends "settings.").
- N3 PART A: msg comes from start_with → spawn → spawn_mac, `format!("A Terminal window was opened for {}. {}", work_dir, TRUST_TEXT)` (mod.rs:732-736). The test's starts_with is at :40-43. The new ends_with is red before the fix (the value ends "…trust this folder.") and green after. No other test, UI file or JS holds the old sentence or TRUST_TEXT [RAN, the ordered git grep over apps/desktop; outside it only spikes/ and BACKLOG.md hits, which are not lane paths]. The PC text says "A console window", the same const.
- N4 PART B compiles as written, by reading: `Line` is reachable (lib.rs `pub mod service`, service/mod.rs:32 `pub mod state`). program_part, start_with, ProgramState and Setup are already imported at ln_check_states.rs:13-20. PROGRAM_NOT_RUNNING_TEXT and PLAN_WAITS_TEXT come from `words::*`. `Line::text(self) -> &'static str` feeds `.into()` String. start_with returns `Result<String, String>`. `Part.lines: Vec<String>` is pub. Expected after the fix: "Not started. <line>. <PLAN_WAITS_TEXT>" (combine turns the OK Plan part into the waits text; blocked_lines joins with a space). Red before the fix on the first assert_eq. No existing test asserts a Program line's exact text without a stop: ln_program_state.rs:96-101 compares ProgramState and `.ok`, ln_check_states.rs:155/:271 use `contains`. No Line text ends in ':'. Three already end in '.' (QuitRefused*, at :93-94). Source scans that read mod.rs/words.rs (as_client_has_six_commands steps 4/7, ln_no_skip_option WORDS, ln_pc_plan :161, ln_mac_start_standin :213) find no banned word in the new text. The page shows program_part's lines through the check, which is the side effect R4 states.
- N5 PART D figures: suite-a5.log has 57 `test result: ok` lines and 86 passed [RAN]. No `#[test]` is added, so 57/86 holds by reading. The `!` path is in single quotes, the sed address in single quotes, `shasum -a 256` is standard: copy-safe.
- N6 STOP numbering: STATUS_LAUNCH.md holds `STOP Q6` only (2 hits), so Q7 is right. In PART B step 2, the backslash-escaped backticks inside an inline code span (`\`.\``) are the same pattern ADDENDUM-5 used and the seat handled; not changed.
- N7 My process fault: besides this file I wrote two scratch files, /private/tmp/claude-501/s/225281999103/scratchpad/sr_a4.txt and /private/tmp/claude-501/s/225281999103/scratchpad/sr_a5.txt (the extracted lines of the two suite logs, from my first diff). They were left in place, nothing removed. I also piped one grep into `cut` once (only to show lines; no absence was drawn from it).

NOT VERIFIED: compiling or running anything (PART A/B red and green, rustfmt's layout of the longer const, clippy on the new arm); ADDENDUM-4 PART B step 1's block and the "24 tree ids" (not read); the worktree's state (I read the 2_Project_Files repo at H5, not `<wt>`); origin's refs (no ls-remote); whether Claude Code reads lower-case anthropic_ names; whether the owner's Claude Code wrote the changed files; the PC (cfg(windows) never type-checked); find_mac/find_pc in full (read only through their call sites).

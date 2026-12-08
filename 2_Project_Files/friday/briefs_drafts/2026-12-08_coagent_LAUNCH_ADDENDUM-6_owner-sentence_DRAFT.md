From Friday (the coordinator on Kam's laptop). Seat LAUNCH only. ADDENDUM-6 to your brief `2026-12-06_coagent_LAUNCH_brief.md`; you have no mailbox and send no mail: you report in your STATUS (`/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_LAUNCH.md`) under `## ADDENDUM-6 (the owner sentence and two notes)`. READ WHOLE. Your pane may have compacted: first re-read whole your brief, ADDENDUM-1 to ADDENDUM-5 (`…_LAUNCH_ADDENDUM-5_verdict-fixes.md` the last), this file and your STATUS, and say in STATUS that you did. Read no `_DRAFT`, `_FOR-FRIDAY` or second-reader file beside them.

The one independent check (QA-LAUNCH-3) read your head `2f27833` and answered NO GO on ONE reason, N15: during the one real launch the owner's `~/.claude/settings.json` and two `synced/` files of the `~/.claude/plugins` listing changed. The owner then said he answered Claude Code's own two questions in that window (the folder trust question, and one about staying at 1m tokens). **The owner ruled the verdict's fix (b):** his own Claude Code may update its own settings, and the product tells him so. Every other cell is GO WITH NOTES. This order is that sentence plus two of the check's Notes, as Friday ruled them. Friday read `git ls-remote origin main launch` at `<HH:MM>` AEDT on 2026-12-08: main `3266ab971e28b7827e26e761f420d412b02b1a5c`, launch `2f27833b8dd41664eade264d394c16c65604819e`. Friday ran no step of this order. A drafter read the code at `H5` with git read verbs only (no build, no test); every line number below is at `H5`. Where this order is wrong about the code, the code wins and you say so in STATUS.

`<wt>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/launch'`. `M2` = `3266ab971e28b7827e26e761f420d412b02b1a5c` (main). `H5` = `2f27833b8dd41664eade264d394c16c65604819e` (your head, ADDENDUM-5). `B` = `/private/tmp/ln-be9202`. Write `M2` and `H5` out in full in every command. `STOP Q<n>`: the next free n, from Q7 (your STATUS names Q6 as the last one used).

## Friday's rulings for this round (binding)
- R1. **RULED: one owner sentence, in the start answer.** The text shown after a start is built in `spawn_mac` (`launch/mod.rs:732-736`, `"A Terminal window was opened for {}. {}"` with `words::TRUST_TEXT`) and in `spawn_pc` (`:767-771`, the same const). The new sentence goes into the VALUE of `words::TRUST_TEXT` (`launch/words.rs:24`), so `spawn_mac` and `spawn_pc` keep every byte of their code. The const keeps its name (a rename would touch `spawn_mac`). PART A.
- R2. **RULED: the doc that a reader could take as "your Claude settings are left untouched"** (`launch/mod.rs:16`, under **Written:**, "nothing in a Claude Code settings or sign-in folder") says it is CoAgent's own writes; the test doc `tests/ln_mac_start_standin.rs:4-5` says the same of its stand-in. PART A.
- R3. **RULED: Note N3-1**, `launch/mod.rs:21` "(shown by the check)" becomes "(shown by the independent check's live gate request)". PART C.
- R4. **RULED: Note N3-2**, the refused-start text joins main's not-ours line, which has no final full stop (`service/state.rs:74`, main's, NOT yours), into "… until it is gone Nothing can be started …". The line enters your code unchanged in `program_part` (`launch/mod.rs:181`, `ProgramState::Blocked(l) => Part::blocked(vec![l.clone()])`) and is joined in `blocked_lines` (`:476-484`, `out.join(" ")`). The fix is in `program_part` only: a blocked Program line that does not end with `.`, `!` or `?` is shown with `.` added. `blocked_lines` is NOT changed. PART B.
- R5. **CARRIED, not in this order:** the check's Notes N3-3 (lower-case `anthropic_` names, an owner call), N3-4 (the "window was opened" answer for a start the file refuses), N3-5 (red control 3 does not clear `rec/env`), and everything ADDENDUM-5 carried (its "NOT in this order" and NOT DONE lists).
- R6. Nothing beyond these; see "NOT in this order".

## Lines this order overtakes, by name
- ADDENDUM-5's closed path list: this round changes exactly four of your 30 paths: `apps/desktop/src-tauri/src/launch/words.rs`, `apps/desktop/src-tauri/src/launch/mod.rs`, `apps/desktop/src-tauri/tests/ln_mac_start_standin.rs`, `apps/desktop/src-tauri/tests/ln_check_states.rs`. Any other path: `STOP Q<n>: <path> needs a change; may I?`.
- **BYTE-EQUAL TO `H5` (the one real launch observed at `H5` stands for your new head only if these hold):**
  - `apps/desktop/src-tauri/src/launch/plan.rs` whole: blob `4e04512492ec51ac56a177181b28e81463dedc85` at `H5` (the Mac launch file's text: `MAC_REMOVE` `:213`, `sh_quote` `:216`, `has_control` `:231`, `mac_script` `:237`; the plan: `mac_plan` `:312-340`, `pc_plan` `:343`, `MAC_PASS`, `pass_list`, `NEVER_PASS`, `MAC_OPENER`, `TERMINAL_ID`, the `LAUNCH_*` names).
  - `apps/desktop/src-tauri/src/launch/mod.rs` from the line `pub fn launch_dir_checks(` to the end of the file: at `H5` 392 lines, sha256 `a10822c6c47595e6d957b9840b0d2e6cb6a3703e001f9faa6705e7828afb0249` [RAN, `git show H5:…/mod.rs | sed -n '/^pub fn launch_dir_checks(/,$p' | shasum -a 256`]. It holds `launch_dir_checks`, `plan_part`, `gather`, `blocked_lines`, `start_with`, `check`, `start`, `OPENER_BOUND`, `read_nofollow`, `write_launch_file`, `first_line`, `run_opener` (the opener), `spawn`, `spawn_mac`, `spawn_pc`.
  - `apps/desktop/src-tauri/tests/ln_mac_script.rs` (blob `f1776f4c5831381b4f94deb4de6b4e1c809750e5`) is not touched.
  - Only the VALUE of `TRUST_TEXT` changes what `spawn_mac` returns; its code does not change. If R1, R2 or R4 cannot be done without a byte of the above changing: `STOP Q<n>: <what>; may I?`, edit nothing there.
- Targets: new `B/root-a6`, `B/it-a6`, `B/suite-a6.log`.
Still binding: brief sections 3 and 4 (STOP rule, heavy runs, floors, no `cd`, no removal outside `B`, no network but the `ls-remote` lines and the push, names and redaction, owned and forbidden files), ADDENDUM-1 to ADDENDUM-5 and their results.

## PART 0. Before any edit
1. Record `git -C '<wt>' ls-remote origin main launch`. Main not `M2`: `STOP Q<n>: main is <sha>, not 3266ab9; which?`. Origin's `launch` or `git -C '<wt>' rev-parse HEAD` not `H5`, or `git --no-optional-locks -C '<wt>' status --porcelain` prints a line: `STOP Q<n>: <what differs>; what now?`. `df -g /private/tmp /Volumes/Laptop-DEV`: floors 8 and 2 (below: `STOP Q-DISK: <the df line>; wait for space?`, remove nothing).
2. Re-read at `HEAD` and quote in STATUS with `same` / `moved to :n` / `CHANGED` each line this order cites. A `CHANGED`: `STOP Q<n>: <path:line> changed; what now?`. Record the two byte-equal figures above at `HEAD` (= `H5`) as your baseline.

## PART A. R1 and R2: the owner sentence, red first
1. **Test first.** In `tests/ln_mac_start_standin.rs`, right after the `starts_with("A Terminal window was opened for ")` assertion (`:40-43`), add:
   ```rust
   assert!(
       msg.ends_with(". CoAgent starts your own Claude Code with your own settings, from Claude Code's default settings folder, and with CoAgent's add-on; CoAgent leaves out CLAUDE_CONFIG_DIR and every ANTHROPIC_ variable. Claude Code itself may ask its own questions in the window (the first time, whether you trust this folder) and may update its own settings and files."),
       "{msg}"
   );
   ```
   (the sentence as a literal, NOT `TRUST_TEXT`, so the test pins the words). Run (`B/it-a6r` new and empty; `<T>` = the test's name, `<log>` the log's) ADDENDUM-5 PART A step 1's command with `it-a5r` → `it-a6r`, `<T>` = `ln_mac_start_standin`, `<log>` = `red-a6-start.log`. **It must fail on this new assertion** (the answer ends with "…whether you trust this folder."); quote the panic line. Passing, or failing elsewhere: `STOP Q<n>: the red-first row did not go red as ordered; what now?`.
2. **The fix.** `launch/words.rs:24`: the value of `TRUST_TEXT` becomes exactly
   `CoAgent starts your own Claude Code with your own settings, from Claude Code's default settings folder, and with CoAgent's add-on; CoAgent leaves out CLAUDE_CONFIG_DIR and every ANTHROPIC_ variable. Claude Code itself may ask its own questions in the window (the first time, whether you trust this folder) and may update its own settings and files.`
   Its doc (`:23`, "The first time Claude Code opens a folder.") becomes `/// Said after a start that opened a window: CoAgent starts the owner's own Claude Code from Claude Code's default settings folder; Claude Code itself may ask its own questions and update its own settings and files (ADDENDUM-6 R1).` Keep the string on one line; take rustfmt's layout around it (as `UNREADABLE_PC_TEXT`, `:8-9`).
3. **R2, words only.** `launch/mod.rs:16`: `Nothing on the PC; nothing in a Claude Code settings or sign-in folder;` becomes `Nothing on the PC; CoAgent writes nothing in a Claude Code settings or sign-in folder (the Claude Code it starts may update its own settings there);`. `tests/ln_mac_start_standin.rs:4-6` (the doc reads "… and `CLAUDE_CONFIG_DIR` unchanged (the owner's 12:02:50 ruling as / a test) …"): between the word `unchanged` (:5) and `(the owner's 12:02:50 ruling as` insert the words `(the stand-in claude writes nothing; a real Claude Code may update its own settings)` followed by one space. Add one sentence to that doc naming the new assertion (ADDENDUM-6 R1). Wrap as you like, but keep each of `CoAgent writes nothing in a Claude Code settings` and `a real Claude Code may update its own settings` on one line.
4. Run the same command with `<log>` = `green-a6-start.log`: exit 0, `1 passed`; quote its two `red control … fired` lines (`red control (A1) fired: …` and `red control fired: …`, as at `H5`). Commit: `LAUNCH: the start answer says Claude Code may ask its own questions and update its own settings` (no name, no card id).

## PART B. R4: the Program line ends with a full stop, red first
1. **Test first.** In `tests/ln_check_states.rs`, add `use coagent_app::service::state::Line;` (as `tests/ln_program_state.rs:23` does) and, after the ready start row (`:292-295`, ending `assert!(s.rec.join("opened").exists());`) and before `// Red control: a combiner that ignores the Program part.` (`:297`), a row:
   ```rust
   // ADDENDUM-6 R4: main's not-ours line (no final full stop) reads as its own sentence.
   let s = Setup::new("2.1.333 (Claude Code)");
   let e = start_with(
       &s.ctx(),
       &ProgramState::Blocked(Line::RunningOutsideUnchecked.text().into()),
   )
   .unwrap_err();
   assert_eq!(
       e,
       format!(
           "Not started. {}. {}",
           Line::RunningOutsideUnchecked.text(),
           PLAN_WAITS_TEXT
       )
   );
   assert_eq!(
       program_part(&ProgramState::Blocked(PROGRAM_NOT_RUNNING_TEXT.into())).lines,
       vec![PROGRAM_NOT_RUNNING_TEXT.to_string()]
   );
   ```
   (the second assertion: a line that already ends with `.` is not given a second one). Add one sentence to the test's doc (`:1-5`) naming the row. Run PART A step 1's command with `<T>` = `ln_check_states`, `<log>` = `red-a6-states.log`: **it must fail on the first `assert_eq!` of the new row** (left "… until it is gone Nothing can be started …"); quote the panic. Otherwise: `STOP Q<n>`.
2. **The fix, in `program_part` (`launch/mod.rs:177-183`)**: the `Blocked` arm keeps `l` as it is when `l` ends with `.`, `!` or `?`, else `format!("{l}.")`. Its doc (`:177`, "The program part.") gains: `A blocked line that does not end with \`.\`, \`!\` or \`?\` is shown with a full stop added (ADDENDUM-6 R4).` `program_state_from`, `program_state_of` (`:152-175`) and `blocked_lines` (`:476-484`) unchanged. Expected side effects (say them in STATUS): the Program part's line on the page also shows the full stop (main's `Line` texts without one, `service/state.rs:72-95`); `ProgramState` values are unchanged, so `tests/ln_program_state.rs:96-101` is untouched.
3. Run it with `<log>` = `green-a6-states.log`: exit 0; quote both `red control … fired` lines (unchanged from ADDENDUM-5). Commit: `LAUNCH: a Program line without a full stop is given one` (no name, no card id).

## PART C. R3: words, no behaviour
1. `launch/mod.rs:21`: `(shown by the check)` becomes `(shown by the independent check's live gate request)`. Keep `Covered by main` and `live gate request` on one line; nothing else in the bullet changes.
2. Proofs (all at `HEAD`, `-- apps/desktop`):
   - `git -C '<wt>' grep -n -e 'denied (shown by the check)' -e 'nothing in a Claude Code settings or sign-in folder;' -e 'Claude Code asks whether you trust this folder' HEAD -- apps/desktop` prints nothing, exit 1 (control at `H5`: `mod.rs:16`, `mod.rs:21`, `words.rs:24` [RAN]).
   - `git -C '<wt>' grep -n -e 'live gate request' -e 'CoAgent writes nothing in a Claude Code settings' -e 'may update its own settings and files\.' HEAD -- apps/desktop/src-tauri/src` prints exactly three lines (`mod.rs`, `mod.rs`, `words.rs`) (at `H5` none, exit 1 [RAN]).
   Commit: `LAUNCH: the gate sentence names the independent check` (no name, no card id).

## PART D. One run, the invariants, the push
1. Before: `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` prints 0-2 (3+: wait); floors as PART 0; `B/root-a6` and `B/it-a6` new and empty. Then ADDENDUM-4 PART B step 1's `bash -c` block exactly, with `a4` → `a6` in its three names, into `B/suite-a6.log`, each exit printed. No app bundle, no `cargo xwin`, no window. Quote `rustc --version`, each `STEP` line, the count of `test result: ok` lines and the totals. **Expected: 57 and 86 passed, 0 failed, as ADDENDUM-5** (no `#[test]` is added). Count, do not diff whole lines (they hold the scratch folder `it-a5`/`it-a6`, clock times and ids, which differ every run): `diff <(/usr/bin/grep -a -o -e '[Rr]ed control[^:]*fired' -e 'NOT RUN' -e 'SKIPPED' /private/tmp/ln-be9202/suite-a5.log | sort | uniq -c) <(/usr/bin/grep -a -o -e '[Rr]ed control[^:]*fired' -e 'NOT RUN' -e 'SKIPPED' /private/tmp/ln-be9202/suite-a6.log | sort | uniq -c)`: **expected no output** (the new assertions print nothing; the same command over suite-a4.log and suite-a5.log printed exactly the two counts ADDENDUM-5 added, `red control 2` 14→15 and `red control 3` 11→12 [second reader RAN]). Any output: quote it, `STOP Q<n>`. Afterwards `pgrep -fl '/private/tmp/ln-be9202/'` prints nothing. A red run, a nonzero exit, or a figure you cannot account for: quote it whole, do not fix, do not push; `STOP Q<n>: <what failed>; what now?`.
2. Section 5 against `M2`, as ADDENDUM-5 PART D step 2: the same 30 paths; `git -C '<wt>' diff --name-only 2f27833b8dd41664eade264d394c16c65604819e HEAD` lists exactly the four paths of "Lines this order overtakes"; the numstat rows for `commands.rs`, `lib.rs`, `tray.rs` and the three pinned tests unchanged; the 24 tree ids equal at `M2` and `HEAD`; the two `git grep` lines with the same counts. **The byte-equal proof:** `git -C '<wt>' diff --exit-code 2f27833b8dd41664eade264d394c16c65604819e HEAD -- apps/desktop/src-tauri/src/launch/plan.rs apps/desktop/src-tauri/tests/ln_mac_script.rs` exit 0, no output; `git -C '<wt>' show HEAD:apps/desktop/src-tauri/src/launch/mod.rs | sed -n '/^pub fn launch_dir_checks(/,$p' | shasum -a 256` prints `a10822c6c47595e6d957b9840b0d2e6cb6a3703e001f9faa6705e7828afb0249` and `| wc -l` prints 392 (control: the same at `H5`); `git -C '<wt>' diff -U0 2f27833b8dd41664eade264d394c16c65604819e HEAD -- apps/desktop/src-tauri/src/launch/mod.rs` shows hunks only in the module doc and `program_part`: the old-side start of every `@@ -n` header within `:1-29` or `:177-183` (new-side numbers may shift by the lines added to the doc). Then the byte scan over the added lines of `git -C '<wt>' diff 3266ab971e28b7827e26e761f420d412b02b1a5c HEAD` and the three new commit messages, UTF-8 and UTF-16LE, with a planted line as control. A figure other than the one given: both values, `STOP Q<n>`, push nothing.
3. Push exactly `git -C '<wt>' push origin refs/heads/launch:refs/heads/launch` (a fast-forward of `H5`; no force). A refusal: quote it, `STOP Q<n>: push refused; what now?`. Record `git -C '<wt>' ls-remote origin main launch`.
4. STATUS: the section `## ADDENDUM-6 (the owner sentence and two notes)` (this file's `wc -l -c`; each step [RAN] or [READ] with its output); "Where this order and the code differ"; NOT VERIFIED and NOT DONE (below); then the head's full SHA alone on a line, then the LAST line exactly:

READY FOR QA LAUNCH

## NOT in this order
- No landing in this order. A short delta check follows. Whether the one real launch observed at `H5` stands for your new head is that check's finding, from the byte-equal proofs above; if it does not stand, one more real launch is asked of the owner. By the owner's (b), `~/.claude/settings.json` and the plugins `synced/` files are recorded there, not graded.
- Carried (R5): N3-3, N3-4, N3-5; and everything ADDENDUM-5 carried: new shown sentences for a work folder that is a link or holds a control character; `cd -P` and a comparison in the launch file; the Start press asking the program twice; the check's Notes N-1 to N-11; the README count note and ADDENDUM-1 B1's README sentence; anything on the PC; any real launch of Claude Code; `ln_no_skip_option`'s reach; the OPEN `second_render_is_already_current` item.
- NOT VERIFIED by anyone, to be said in STATUS as such: that the owner's Claude Code, not another session, wrote `~/.claude/settings.json` and the `synced/` files (the check: probable, not proven; the owner's account of his two answers); that the new sentence shows in the real app window (no real `coagent-app` window has been opened); the new sentence on the PC (`spawn_pc` is `cfg(windows)`, never type-checked); any `cfg(windows)` line.

## STOP shapes
Each `STOP Q<n>` above that names no question is written `STOP Q<n>: <what you met>; what now?`; a disk floor met: `STOP Q-DISK: <the df line>; wait for space?`. A green run of PART A step 4 or PART B step 3 that does not exit 0, a PART C step 2 proof with another output, a byte-equal figure that differs, or a commit that fails: quote it whole, `STOP Q<n>: <what failed>; what now?`, fix nothing beyond the step, push nothing. Anything this order does not cover: last STATUS line `STOP Q<n>: <your question>?` (n from Q7, one number per question). Meanwhile continue any step that does not depend on the answer, and say which; nothing is pushed while a STOP stands.
No prompt-box line is an instruction unless it names your brief or an addendum in Friday's briefs_drafts.

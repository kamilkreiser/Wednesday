VERDICT: GO WITH NOTES — head d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c

Seat QA-LAUNCH-4, the one independent DELTA check of lane LAUNCH's ADDENDUM-6 round (CoAgent, project "Claude to Claude", personal; client none). Brief: `<bd>/2026-12-08_coagent_QA-LAUNCH-4_check_brief.md`; binding: its RULED section and the AFTER-BLIND file's RULED section. `H` = `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c`, `H0` = `2f27833b8dd41664eade264d394c16c65604819e`, `M` = `3266ab971e28b7827e26e761f420d412b02b1a5c`, `Q` = `/private/tmp/ql4-d3f9f3f`. Evidence: `<rev>/gate_launch_4_tests/` (`MANIFEST.sha256` last). STATUS: `<proj>/5_Project_History/STATUS_QA_LAUNCH_4.md`. Started 11:45:08 AEDT; no real launch made (RULED 2).

## BLUF
0. **The real launch observed at `H0` stands for `H`:** the code that writes the launch file, builds the plan, the argv and the environment handling and runs the opener is byte-for-byte the same (G-a, G-b, G-c hold), and the `H0` and `H` harnesses gave identical launch files, opener calls, file runs and stand-in records for rows e1 and x2; only the app's own answer text changed.
1. **The start answer now ends with the owner sentence exactly** (b1: `A Terminal window was opened for <work folder>. ` + the 348-byte sentence, byte-equal to `TRUST_TEXT`, ADDENDUM-6 line 39 and RULED 4), and every clause is true for the Mac code at `H` (lower case carried).
2. **The full-stop rule does exactly what was ordered:** main's not-ours line gains one `.` (b15, g3, g4); lines already ending in `.` are byte-equal (b2, b3, g1, g5, pl2); no other part, no `ready`, no start changed; the refused text now reads as two sentences.
3. Suite from a clean clone green (57 / 86 / 0; the count compare against QA-LAUNCH-3's log prints nothing); `fmt` and `clippy -D warnings` clean. MS-1, MS-2, MS-3 red on their own new assertions.
4. **GO WITH NOTES:** no NO GO reason. One Minor, against the coordinator: my MS-4 (words PREPENDED to the sentence) survives, because the ordered `ends_with` test cannot pin "exactly". Notes: one test-doc wording; QA-LAUNCH-3's N3-3, N3-4 (a little wider now), N3-5 carried.

## Section 0 facts (all as the brief gives them)
- `ls-remote origin launch main`: `d3f9f3fc…` (= H), `3266ab97…` (= M).
- `merge-base --is-ancestor H0 H` exit 0; `M H` exit 0. `log H0..H`: three commits, one parent each (`2198d78` R1+R2, `e2ada19` R4, `d3f9f3f` R3); no merge.
- Lane STATUS last two non-empty lines: `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` / `READY FOR QA LAUNCH`.
- LaunchAgents record 0: `44ff8f74714df2fae8cfc80e1fa2b5b7bea507b62ec2ef744c6e4c4d5e28e590`. `/private/var/select/sh` → `/bin/bash`.
- Python `/usr/bin/python3` (its six added variables ignored by the carried comparers, as QA-LAUNCH-3).
- Sockets: `Q` 24 bytes; longest home socket 96 bytes (bound 103); scratch `Q/it` 27, mutant scratch 28 (bound 32).

## The blind list and the comparisons
BLIND LIST BL-1…BL-6 in STATUS (written 11:47:27; AFTER-BLIND opened 11:47:27). Copied in the evidence folder (`STATUS_QA_LAUNCH_4_copy.md`).
- **Lane tests my list did not have:** nothing substantive. The lane pins the sentence as an independent literal (I feared a tautology against `TRUST_TEXT`: not so), and pins the whole refused text through `start_with` for main's not-ours line (I had that as a harness row only).
- **My items the lane did not test:** that `ends_with` cannot pin R1's "exactly" (MS-4); the `!`/`?` arms; lines ending `)`, `:`, `…`, a space or nothing; the two other outer-`Err` sources (`NoFolders`, "service step did not finish"); the other four parts unchanged under the rule; the launch file/argv/env unchanged (only by byte-equal figures, not by a run); x2's answer at `H`; the truth of `mod.rs:16` and `:21`.

## (D) What is unchanged — TESTED; PASS (N1 not triggered)
- `diff --name-only H0 H`: exactly the four ordered paths. numstat: `mod.rs` 6/4, `words.rs` 2/2, `ln_check_states.rs` 22/1, `ln_mac_start_standin.rs` 9/3. Each diff read whole and saved with its sha256 (`diffs/`).
- Every hunk named: `words.rs` `@@ -23,2` R1; `mod.rs` `@@ -16` R2, `@@ -21` R3, `@@ -177` R4 (doc), `@@ -181` R4 (arm): old-side starts within `:1-29` / `:177-183` / `:23-24`; `ln_mac_start_standin.rs` three hunks R2 doc, R1 doc, R1 assertion (added only); `ln_check_states.rs` three hunks R4 doc, `use … Line;`, the row (added only). None outside R1-R4; no existing assertion removed.
- Pinned tests: blob ids equal at `H0` and `H` (`9ade0000…`, `433b7830…`, `8f92c648…`); control `ln_check_states.rs` shows two ids.
- `diff --name-only M H | wc -l` = 30; the owned-path filter prints nothing; its control prints `apps/desktop/ui/app.js`.
- Both `Cargo.lock`, the three `Cargo.toml`: ids equal at `H0` and `H`.

## (G) The central cell — READ + TESTED; the observed launch STANDS (not a NO GO cell)
**The real launch observed at `H0` stands for `H`: the code that writes the launch file, builds the plan, the argv and the environment handling and runs the opener is byte-for-byte the same, and the `H0` and `H` harnesses produce identical files, opener calls, file runs and stand-in records for e1 and x2; only the app's start answer text changed.**
- **G-a** `plan.rs` blob `4e04512492ec51ac56a177181b28e81463dedc85` at `H` and `H0`.
- **G-b** `mod.rs` from `pub fn launch_dir_checks(` to the end: sha256 `a10822c6c47595e6d957b9840b0d2e6cb6a3703e001f9faa6705e7828afb0249`, 392 lines, at `H` (region starts `:394` of 785) and at `H0` (`:392` of 783).
- **G-c** `ln_mac_script.rs` blob `f1776f4c5831381b4f94deb4de6b4e1c809750e5` at both.
- **G-d READ.** (i) `TRUST_TEXT` is used only in the returned `format!` of `spawn_mac` (`mod.rs:737`, after `write_launch_file` `:729` and `run_opener` `:733`) and `spawn_pc` (`:772`, after `.spawn()`); `program_part` only at `:470`; control `PLAN_WAITS_TEXT` found (`mod.rs:113,127,443`, `words.rs:22`). (ii) `program_part`'s `ok` depends only on the variant (Answers → ok, both Blocked arms → blocked, as at `H0`); `combine` reads only `ok`s; `plan_part` never reads the Program part: `ready` and the plan cannot change. (iii) Every other changed src line is a `//!`/`///` line; `include_str!` in src only reads `templates/` (`plugin/mod.rs:42-47`). (iv) By (D)'s hunk positions, `Ctx::production`, `find`, `claude_part(_of)`, `work_folder_part(_of)`, `addon_part(_of)` are unchanged. (v) By (D)'s name list, `launch_args`, `find_mac.rs`, `crate::settings`, `paths_with`, the service and the root programs are unchanged (both harnesses used `Q/tr/debug` built from `Q/h`).
- **G-d TESTED, one comparison run (11:52:47-11:52:54):** `ge1o`, `gx2o` through the harness built at `H0` (`Q/ox`, `Q/tox`: `Compiling coagent-app v0.0.1 (/private/tmp/ql4-d3f9f3f/ox/apps/desktop/src-tauri)`), `ge1n`, `gx2n` at `H` (`Q/hx`, `Q/thx`: `Compiling coagent-app v0.0.1 (/private/tmp/ql4-d3f9f3f/hx/apps/desktop/src-tauri)`), each a fresh home, stand-in opener and stand-in `claude`. The `H0` side behaved as QA-LAUNCH-3 recorded (x2: file exit 1, the refusal line, two `version` records, no `run`; e1: exit 0, version, version, run).

| compared (tokens per side: e1 ROWS 4 / WS 6 / HM 11 / SYS 0; x2 3 / 3 / 9 / 0; equal both sides) | e1 | x2 |
|---|---|---|
| `F(home)` bytes and mode | EQUAL | EQUAL |
| opener argv and environment (`open.jsonl`) | EQUAL | EQUAL |
| file exit, stdout, stderr (`fo_run.jsonl`) | EQUAL (0) | EQUAL (1, the refusal line) |
| stand-in records: kind, prog, argv, cwd, pwd, environment (`rec.jsonl`) | EQUAL (version, version, run) | EQUAL (version, version; no `run` on either side) |
| the whole check | EQUAL | EQUAL |
| start answer | differs only after `A Terminal window was opened for <WS>/w. ` | the same |
- Comparer control: one byte of `ge1n`'s `F(home)` copy flipped in memory → `F(home): DIFFERS`. Carried `acmp.py`: ge1o/ge1n PASSED, gx2o/gx2n REFUSED; nothing changed outside `L`/`D`/`service`.
- What neither (G) nor the observed launch proves: see 6(a) below.

## (S) The owner sentence — TESTED + READ; PASS (N2 not triggered)
- **b1** (all five OK, a fresh home, the stand-in opener): `Ok("A Terminal window was opened for /private/tmp/ql4-d3f9f3f/ws/b1/w. CoAgent starts your own Claude Code with your own settings, from Claude Code's default settings folder, and with CoAgent's add-on; CoAgent leaves out CLAUDE_CONFIG_DIR and every ANTHROPIC_ variable. Claude Code itself may ask its own questions in the window (the first time, whether you trust this folder) and may update its own settings and files.")`. By program: the answer = the prefix + the sentence EXACTLY; `TRUST_TEXT` at `H`, ADDENDUM-6 line 39's one backticked span and RULED 4's second span are byte-equal (348 bytes each). No byte differs.

| clause | code that makes it true at `H` | grade |
|---|---|---|
| "CoAgent starts your own Claude Code" | the program is the one `find_mac` chose from the owner's own places (`mod.rs:222-227`, `find_mac.rs`), checked by its version run, and the plan's `program` (`plan.rs:312-340`); the launch file `exec`s that canonical path (`plan.rs:262`); QA-LAUNCH-3 (R) saw the owner's `…/claude/versions/2.1.339` run | true (when the file refuses, nothing starts but the answer is still shown: carried N3-4) |
| "with your own settings, from Claude Code's default settings folder" | `MAC_REMOVE` `exec /usr/bin/env -u CLAUDE_CONFIG_DIR …` (`plan.rs:213`); `launch_args` passes only `--plugin-dir <dir>` (`plugin/launch.rs:44-53`): no `--settings`, `--setting-sources` or settings flag; PC: `CLAUDE_CONFIG_DIR` in `NEVER_PASS` (`plan.rs:109`), not in `PC_PASS` | true (Claude Code may also read the work folder's own `.claude/` and managed settings: those are still the owner's own, and the sentence does not say "only") |
| "and with CoAgent's add-on" | `--plugin-dir <P(home)>` (`launch_args`; the stand-in's argv in (G) e1 and in b1) | true |
| "CoAgent leaves out CLAUDE_CONFIG_DIR and every ANTHROPIC_ variable" | `MAC_REMOVE`: each upper-case `ANTHROPIC_` name found at run time becomes one `-u`; a name it cannot remove makes the file refuse before `exec` (x2 in (G): nothing starts); PC: `never_passed` (`plan.rs:114-117`) | true for upper case (lower case `anthropic_` reaches the Mac window: carried N3-3, RULED 5); narrower than the code (it also removes `CLAUDECODE`, `CLAUDE_CODE_ENTRYPOINT`): not wider |
| "Claude Code itself may ask its own questions in the window (the first time, whether you trust this folder)" | nothing in the plan or file sets a permission mode or a skip flag (`launch_args` default; the Mac never adds the skip flag); the owner reports answering two such questions (ADDENDUM-6) | true as "may" (Claude Code's own behaviour, not re-read from documentation today: UNVERIFIED) |
| "and may update its own settings and files" | nothing in the plan or file stops Claude Code writing its own folder: no permission mode, no read-only or `--settings` flag; QA-LAUNCH-3 (R) saw `settings.json` and two `synced/` files change (probable, not proven) | true as "may" |
- READ: `spawn_pc` (`cfg(windows)`, `mod.rs:754-776`) returns "A console window was opened for … " + the same const; its truth on the PC is under What was NOT checked.

## (P) The Program line — TESTED + READ; PASS (N3 not triggered)
Fifteen rows, each a fresh home through the harness at `H` (11:53:50-11:54:41): `b1`, `b2`-`b8`, `b15`, `g1`, `g3`, `g4`, `g5` (with `start`), `pl1`, `pl2`. Laid by `pcmp.py` (mine) against `<ev3>/rows/<name>/result.json` and `drive.json`, field by field (per check step: `ready`, each part's `ok` and `lines`, `program_state`; per start: `ok`, `start`; opener calls and file runs; the `CoAgent/launch` listing rows), `ql3-2f27833` → `ql4-d3f9f3f` (3-6 replacements per row).

| row | Program line at `H` | difference from `H0` | start |
|---|---|---|---|
| b1 | `CoAgent's program is running.` (ok) | the Ok answer only after the prefix (class d) | opened, `F(home)` written |
| b2, g1, pl2 | `CoAgent's program is not running.` | none (byte-equal, b) | refused |
| b3, g5 | `CoAgent's program did not answer as expected: CoAgent's program does not answer.` | none (byte-equal, b) | refused |
| b15, g3, g4 | `… Start session is refused until it is gone.` | exactly one `.` added (a: 5 lines over their check steps); refused text `Not started. … until it is gone. Nothing can be started until the parts above are ready.` (c) | refused |
| b4, b5, b6, b7, b8, pl1 | `CoAgent's program is running.` (another part blocked) | none | refused |
- **No other difference** in any row: every other part's lines (the Claude, Work-folder, Add-on and Plan parts; pl1/pl2 keep their own Plan lines, ADDENDUM-5's rule unchanged), `ready`, `program_state`, opener calls (0 in every blocked row), file runs and launch listing rows equal. Comparer control: a second `.` planted on b15's Program line in a copy → reported.
- READ at `H`: `program_part` `mod.rs:177-185`: `Blocked(l) if l.ends_with(['.', '!', '?'])` keeps `l`; else `format!("{l}.")`. Sources: `program_state_of`'s three texts end in `.` (no change); `program_state_from`'s outer `Err` carries `Line::RunningOutsideUnchecked` (gains one, seen), `Line::NoFolders` (gains one; no row makes it) and `"CoAgent's service step did not finish"` (`commands.rs:69`; gains one; no row makes it). main's other `Line` texts (`service/state.rs:72-95`; two end in `.`, two in `)`) never reach `page_ask`'s `Err` at `H`.

## (W) The words — READ + by program; PASS (N4 not triggered)
By program over the 39 added lines and the three messages: 5 added lines hold one of the nineteen words, the messages none; control found.

| where (`H`) | sentence | evidence | grade |
|---|---|---|---|
| `launch/mod.rs:15-17` | "Written: only `<CoAgent>/launch/start-claude.command` … Nothing on the PC; CoAgent writes nothing in a Claude Code settings or sign-in folder (the Claude Code it starts may update its own settings there); nothing else is removed …" | the only writes are `write_launch_file` into `<CoAgent>/launch`, refused inside a Claude Code folder by `checks::forbidden` (`plugin/checks.rs:252-`), N7 in every row of mine; the parenthesis as (S) | true |
| `launch/mod.rs:21` | "Covered by main's `--gate-dir <CoAgent>` on the Mac; a gated agent's write is denied (shown by the independent check's live gate request)." | QA-LAUNCH-2's (P): a live `PreToolUse` `Write` of `F(home)` → deny; the daemon and service code unchanged since (D) | true (N3-1 answered) |
| `launch/mod.rs:177-178` | "The program part. A blocked line that does not end with `.`, `!` or `?` is shown with a full stop added (ADDENDUM-6 R4)." | (P), MS-2, MS-3 | true |
| `launch/words.rs:23` | "Said after a start that opened a window: CoAgent starts the owner's own Claude Code from Claude Code's default settings folder; Claude Code itself may ask its own questions and update its own settings and files (ADDENDUM-6 R1)." | `spawn_mac`/`spawn_pc` return it only after the opener/spawn succeeded; the rest as (S) | true (when the file then refuses, nothing starts: carried N3-4) |
| `ln_mac_start_standin.rs:5-7` | "… `CLAUDE_CONFIG_DIR` unchanged (the stand-in claude writes nothing; a real Claude Code may update its own settings) (the owner's 12:02:50 ruling as a test) …" | the stand-in writes its records to the scratch `o<n>` folder outside `HOME` (`ln_support/mod.rs:184-190`), nothing in the seeded folders | true as placed (Note: "writes nothing" means nothing in those folders) |
| `ln_mac_start_standin.rs:14-15` | "ADDENDUM-6 R1: the start's answer ends with the owner sentence, pinned word for word (…)" | the literal `:47` | true ("ends with": see MS-4 for what it does not pin) |
| `ln_check_states.rs:5-6` and `:298` | "ADDENDUM-6 R4: a row starts with main's not-ours line (no final full stop) and reads it as its own sentence." | the row `:298-316` | true |
| commits `2198d78`, `e2ada19`, `d3f9f3f` | the three subjects (bodies: the co-author trailer only) | the diffs | true |
| lane STATUS ADDENDUM-6 section | every [RAN] figure (four paths, numstat, hunk headers, byte-equal figures, 57 / 86 / 0, empty count diff) and "Where this order and the code differ: none found"; NOT VERIFIED (who wrote the files; the real window; the PC) and NOT DONE lists | my (D), (G), (T) reproduce every figure I re-ran | true |
- No sentence claims a real `claude` run at `H`, a window or a PC run. Rulings named only by addendum; card ids: 0.

## (T) The suite from the clean clone — TESTED
PASS (N5 not triggered). The carried `T.sh` in `Q/h`, target `Q/th` (empty), scratch `Q/it`, 11:55:54-11:59:41: build exit 0 (22 s), `fmt --check` 0 (2 s), `clippy … -D warnings` 0 (12 s), `cargo test … -- --test-threads=1 --nocapture` 0 (191 s); `Compiling coagent-app v0.0.1 (/private/tmp/ql4-d3f9f3f/h/apps/desktop/src-tauri)` in the build, clippy and test logs.
- **57** `test result: ok` lines, **86 passed, 0 failed, 0 ignored**, 0 panics, as the brief gives (no `#[test]` added). The 86 test names equal those of `<ev3>/logs/T_test.log`.
- The brief's count compare against `<ev3>/logs/T_test.log`: **no output, exit 0** (180 matches each). The two lines it does not see (`red control (APP-SHELL's rule) fails: …`, `red control 19 edits package-windows.ps1:103 only`): once in each log. All red-control / NOT RUN / SKIPPED lines: 190 in each. SKIPPED `ln_spawn_pc_console` (Windows only) and `pk_bundler_pin` "NOT checked", as at `H0`.
- The new assertions print nothing, as the order says.

## (M) Mutants of the new code — TESTED
Each in its own copy `Q/m<n>` from `H` (`diff -r` = that hunk only), its own EMPTY target `Q/tm<n>` and scratch; exact edits written in STATUS before the runs; each log shows `Compiling coagent-app v0.0.1 (/private/tmp/ql4-d3f9f3f/m<n>/apps/desktop/src-tauri)`; 22-25 s each.

| mutant | edit | test | first red | message |
|---|---|---|---|---|
| MS-1 | ` and files.` → `.` in `TRUST_TEXT` | `ln_mac_start_standin` | `ln_mac_start_standin.rs:46` (the new `ends_with`) | the whole answer, ending "… may update its own settings." |
| MS-2 | the two `Blocked` arms → `l.clone()` (H0's) | `ln_check_states` | `ln_check_states.rs:305` (the new row's first `assert_eq!`) | left "… until it is gone Nothing can be started …" |
| MS-3 | the two arms → `format!("{l}.")` always | `ln_check_states` | `ln_check_states.rs:313` (the second `assert_eq!`) | left `["CoAgent's program is not running.."]` |
| MS-4 (mine) | `TRUST_TEXT` = "Your Claude Code settings are left untouched. " + the sentence | `ln_mac_start_standin` | **SURVIVES** (1 passed) | — |

MS-4 was chosen, and its survival predicted, in STATUS before it ran: R1 orders that the value becomes EXACTLY the sentence and that the answer is the prefix "followed by" it; the ordered test checks only `starts_with(prefix)` and `ends_with(". " + sentence)`, and no test compares the whole answer, so a false reassurance put in front of the sentence passes the suite. The product at `H` is right ((S) proves the answer equals prefix + sentence exactly). The assertion is the order's, word for word (ADDENDUM-6 PART A step 1), so I grade the survival as a **Minor against the coordinator**, not as an N6 NO GO reason against the lane (section 5: a finding against the coordinator is not a stop reason unless it made the product wrong). N6's wording is met in form; I say so plainly here. The `!` and `?` arms are untested too (no source ends a line in either at `H`): Note.

## (N) Names — TESTED; PASS
- 123 needles on the command line only (user, full and host names, home path, the owner's name and account forms, drive and workspace parts, every folder under `!CODING` and one level below, the WO records' PC user names by a pipe); forms plain/any case, URL, backslash, JSON `\u`, all-`\u`, UTF-16LE; over the 39 added lines and the 12 message lines; output 12-hex hashes.
- 18 hits from 2 needles, both generic words (6 and 7 characters; product words that are also folder names). No personal, account, machine or path name. Controls through a pipe: a planted folder-name line and the user name all-`\u`-escaped, both found. Card ids: 0.

## Weighing the AFTER-BLIND's points
**(a) What "stands" means.** The observed launch proved, at `H0`, the launch file, the argv, the working folder and the absent names. (G) proves the code that makes them is the same at `H`: the bytes of `plan.rs`, of `mod.rs` from `launch_dir_checks` to the end (the writer, the opener, `spawn_mac`), of `ln_mac_script.rs`; the remaining hunks are docs, a string const used only in a returned text, and a `program_part` arm that cannot change `ok`. A same-harness run at both heads agreed field for field. Neither proves: the new sentence in a real app window (the answer is the app's text, never shown in a window by any check); Terminal and the owner's login-shell environment on another day; later Claude Code versions (the observed launch ran 2.1.339).

**(b) The sentence against the code.** "From Claude Code's default settings folder" is true: the file removes `CLAUDE_CONFIG_DIR` and passes no settings flag. Claude Code may also read a work folder's own `.claude/` and managed settings; the sentence does not say "only", so that is outside it, not wider. "Leaves out … every ANTHROPIC_ variable" holds for upper-case names; a name it cannot remove makes the file refuse, and then nothing starts (gx2n). The answer is still shown then (carried N3-4, which this delta made a little wider: it now says "CoAgent starts your own Claude Code" for a start that the file refuses; the AFTER-BLIND already lists it). Lower case is carried N3-3. "May update its own settings and files" rests on QA-LAUNCH-3's observation, the owner's account, and nothing in CoAgent preventing it (no permission mode, no read-only setting): true as "may".

**(c) The full-stop rule's reach.** On the page, the Program part's line now ends in `.` for main's not-ours line (ordered side effect). A line ending in `)` would become `).`, but no such line reaches the Program part at `H` (only `RunningOutsideUnchecked`, `NoFolders` and the service-step text come through `program_state_from`'s outer `Err`; all three gain one `.`). Any line from another source that ended in `…`, `:` or a space would gain an odd `.`; none exists at `H`. The `!` and `?` arms have no source and no test (see (M)).

**(d) The two pinned figures and the count compare.** The figures 57 / 86 / 0 pin counts, and the test-name list is identical to `H0`'s, so no test was swapped. The count compare counts each red-control label up to "fired", and each NOT RUN / SKIPPED. It would show a red control that stopped firing or was added, but not one whose reason text after "fired:" changed, nor the two lines outside its pattern (read by program here: present once each, as at `H0`). Comparing against QA-LAUNCH-3's `H0` log rather than the lane's own `H` log makes it independent of the lane's run. This delta adds no red control and changes no existing one ((D): the test hunks only add an assertion and a row), so here the compare hides nothing. In general it cannot see a red control that fires for a new reason under the same label.

## Findings against the lane
**NO GO reasons:** none.
**Major:** none. **Minor:** none against the lane.
**Notes:**
- **N4-1** `tests/ln_mac_start_standin.rs:6` "(the stand-in claude writes nothing; …)": the stand-in does write its records, to the scratch `o<n>` folder outside `HOME` (`ln_support/mod.rs:184-190`). True as placed (nothing in the seeded Claude Code folders). Reproduce: `git -C <repo> show d3f9f3f:apps/desktop/src-tauri/tests/ln_mac_start_standin.rs | sed -n 5,7p`. Fix in words: "(the stand-in claude writes nothing there; …)".
- **N4-2** The `!` and `?` arms of the full-stop rule have no test and no source at `H` (MS-4's alternative would survive). Fix if wanted: one row with a line ending `!`.
- **Carried, not re-graded (AFTER-BLIND section 5):** N3-3 lower-case `anthropic_` names (no row of mine re-ran lc1/lc2); **N3-4**, seen in `gx2n`: when the launch file refuses, the app still answers `A Terminal window was opened …` and now also "CoAgent starts your own Claude Code …" (the widening the AFTER-BLIND already names); N3-5; QA-LAUNCH-2's L-m2..L-m4 and N-1..N-11. No row of mine shows any of them changed otherwise.

## Findings against the coordinator
- **ADDENDUM-6 PART A step 1 (R1's test):** the ordered `ends_with` assertion cannot pin "the value becomes exactly the owner sentence" or "the answer is the prefix followed by it"; MS-4 (a false sentence prepended) survives. Minor. Fix: assert the whole answer equal to `format!("A Terminal window was opened for {}. {}", work, <the literal>)`.
- **This brief:** line numbers at `H0` re-found at `H` as the doc lines moved them (`TRUST_TEXT` uses `:737`/`:772` at `H`, the byte-equal region from `:394`); no literal had to be corrected. `tests/ln_check_states.rs` still holds one `#[test]`; the AFTER-BLIND's expected reds for MS-1..MS-3 matched exactly.
- **This brief, MS-4:** "your choice … not covered by MS-1 to MS-3" together with N6 ("a mutant surviving its named test") means a useful mutant can name a NO GO reason for a test the coordinator wrote. I graded it against the coordinator, as section 5 allows; a ruling on that reading would settle it.
- **My own process faults** (in STATUS as they happened): a stray link, moved to `Q/_quarantine_20261208/`; one failed and one successful `cd` in my own shell, against RULED 7 (no result affected: the successful one preceded only a read-only `acmp.py` run under `-I`); a zsh `:a` modifier on `$H:apps…` in my first G-a..c read, re-run with braces; an extra pristine `H0` tree `Q/ox0` (never built) as the control for `Q/ox`; the names-scan control's location tag echoed the planted lines to my terminal (no file).

## For the owner, in plain words
- **What the start answer now says:** after a start that opened the window: "A Terminal window was opened for <your work folder>. CoAgent starts your own Claude Code with your own settings, from Claude Code's default settings folder, and with CoAgent's add-on; CoAgent leaves out CLAUDE_CONFIG_DIR and every ANTHROPIC_ variable. Claude Code itself may ask its own questions in the window (the first time, whether you trust this folder) and may update its own settings and files."
- **Is it true:** yes, for the Mac code as it stands. Two limits: names in lower case (`anthropic_…`) are not removed (your call, carried); and if your shell held an `ANTHROPIC_` variable whose name has a line break, the window shows a refusal and Claude Code does not start, but CoAgent still shows this sentence (carried).
- **Does this morning's launch still count:** yes. Nothing that decides what the window runs changed: the launch file, the program, its arguments, its folder and the removed variables are made by code that is byte-for-byte the same, and a side-by-side run of the old and new heads gave identical results. No new real launch is needed for this change.
- The Program line on the "Start Claude" panel now ends with a full stop when CoAgent's program reports another program in the way, so the refusal reads as two sentences.

## What was NOT checked
- QA-LAUNCH-3 cells not re-run, standing for unchanged code: (A) beyond e1/x2 in (G); (PL) beyond its rows re-run here; (RC); (R). And every QA-LAUNCH-2 cell those stood on.
- The README's "Build and test" block (not run, RULED 6; it stands from QA-LAUNCH-3: 56 / 85 / 0 with its `cargo deny` loop cut).
- A real launch at `H` (none made, RULED 2); the new sentence in a real app window; the sentence on the PC (`spawn_pc` `cfg(windows)`, never run or type-checked); any `cfg(windows)` line.
- A `/bin/sh` other than this Mac's bash.
- That Claude Code asks a trust question, or writes its own settings, as the sentence says it may (Claude Code's own behaviour; not re-read from documentation today: UNVERIFIED).
- `scripts/check.sh`, the root red scripts, root `cargo test --workspace`, `cargo deny`, `cargo xwin` (forbidden).
- Program-line sources no row can make (`NoFolders`, "service step did not finish"): READ only.
- Every closed set's limits; outside them nothing was run.

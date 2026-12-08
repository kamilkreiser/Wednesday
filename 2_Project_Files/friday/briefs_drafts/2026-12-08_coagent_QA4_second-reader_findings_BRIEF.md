Second reader's findings on the QA-LAUNCH-4 check brief draft (`2026-12-08_coagent_QA-LAUNCH-4_check_brief_DRAFT.md`, 117 lines), 2026-12-08. Read-only work: git read verbs in the project repository, reads of the evidence folder and the lane's two suite logs, Python over recorded JSON. Nothing built, no test run, nothing fetched. `H` = d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c IS present locally (`git cat-file -t` = commit for H0, H and M).

## Findings

1. FIX: the four (G) rows cannot run as the brief names them. The names `ge1o`, `gx2o`, `ge1n` and `gx2n` exist neither in `gen_rows.py` (its `ROWS` table; `make()` raises KeyError on an unknown name) nor in `qa_ln_run.rs`'s `rows!(…)` list (lines 586-594), and `drive.py` runs a row as `<binary> --exact <name>`, so an unlisted name runs no test and leaves no `result.json`. The brief allows "what a row of section 4 needs" but never says these additions are needed. [READ `<ev3>/scripts/gen_rows.py:22-78,210,284`, `qa_ln_run.rs:582-594`, `drive.py:21-26`] REPLACE 2.
2. FIX: other carried scripts hold more than the folder name. `mx.py` holds `H = '2f27833b…'` (that is H0) and QA-LAUNCH-3's six mutants (MX-1 to MX-4 on `plan.rs` and `combine`). If the seat changes only the folder, it builds the mutant trees from H0 and the MS-1 anchor is not there. `M.sh`'s loop names those six mutants. `plcmp.py`'s normaliser maps `ql2-68cd610` to `ql3-2f27833`. The brief's own rule that `ql3-2f27833` occurs in no copy (`grep -c` 0) then blocks the one change `plcmp.py` needs, which is reading `<ev3>`'s records under `ql3-2f27833`. [READ `mx.py:5-6,92-99`, `M.sh:3`, `plcmp.py:31`] REPLACE 2.
3. FIX: the (G) token rule covers only the home, but the row's work folder, row folder and system folder also differ by row name. `gen_rows.py` puts the work folder at `Q/ws/<name>/w`, not under the home (line 42). That path is in `F(home)`'s `cd` line, the stand-in's `cwd` and `pwd`, and the start answer. `fo_run.jsonl`'s `row` field holds `Q/rows/<name>`. `rec.jsonl` and `fo_run.jsonl` keep paths HEX-encoded, so a text replacement over the raw JSON misses them. Under the rule as written the comparison reports differences in every row, both of them false. [READ `gen_rows.py:42,48,53-57`; RAN `<ev3>/rows/e1/drive.json`: run cwd `/private/tmp/ql3-2f27833/ws/e1/w`; record keys `argv, cwd, env, kind, pid, prog, pwd, t` and `exit, file, row, secs, stderr, stdout`] REPLACE 4.
4. FIX: "for `x2`, that it was NOT run" needs a definition. x2's `rec.jsonl` slice is not empty: it holds two `version` records (the check's version runs) and no `run` record. [RAN over `<ev3>/rows/x2/drive.json`: rec kinds `['version', 'version']`; fo_run exit 1 with the refusal text; start answer `Ok("A Terminal window was opened for …/ws/x2/w. …")`] REPLACE 5.
5. FIX: (P)'s "Any other difference: name it", with N3's "any other difference from QA-LAUNCH-3's records" as a NO GO reason, would flag noise. Every record holds pids (`pid`, `mine_pid`, `silent_pid`, `obs.daemon_pid`), timings (`secs`, `ask_secs`) and racy states (`obs_setup.line` was `Starting` in b15). The listings carry sizes and sha256 of files that hold paths, ports and pids. Their roots are hex keys that a folder-name replacement does not reach. The fields to compare and to ignore need to be written down. [RAN over `<ev3>/rows/b15/result.json`: obs keys `app_log, daemon_pid, foreign, line, line_text`; start keys `ask_secs, obs, ok, program_state, secs, start`; listing roots hex] REPLACE 8.
6. FIX: (P)(b) can now name its rows. At H0 the re-run rows whose Program line already ends in `.` are b2, b3, g1, g5 and pl2 (b2 `CoAgent's program is not running.`, as Friday read it; b3 and g5 `…did not answer as expected: CoAgent's program does not answer.`; g1 and pl2 `CoAgent's program is not running.`). Among the re-run rows, the set whose line lacks a final stop is exactly b15, g3 and g4, in every check and start step. The refused text there is `Not started. <line> Nothing can be started …` because Plan is `PLAN_WAITS_TEXT`, so (c)'s expected form holds. b1 and b4-b8 and pl1 have Program OK. [RAN: my dump of every check/start step of the fifteen rows] REPLACE 9.
7. FIX: `b1` is ordered twice, in (S) "By run" and in (P)'s re-run list. `gen_rows.make` asserts that the row folder does not exist, so a second run of `b1` fails in setup. RULED 6 says each harness row runs once. [READ `gen_rows.py:28`] REPLACE 6.
8. FIX: (S) compares "the start answer" against the sentence, but the harness records it in Rust's debug form, `Ok("…")` (`qa_ln_run.rs:364`). The sentence holds no `\`, no `"` and no non-ASCII byte, so the text inside the wrapper needs no unescaping. RULED 4's line holds TWO backticked spans (`TRUST_TEXT` first), so the RULED 4 copy to compare is the second. [RAN: order line 39 holds exactly one backticked span, 348 bytes; byte-equal to RULED 4's second span, to `words.rs:24`'s value at H and to the `ends_with` literal in `ln_mac_start_standin.rs:47` at H] REPLACE 6, REPLACE 7.
9. FIX: (T) says "Root programs first (`<b2>` section 3, into `Q/tr`)". (G), (S) and (P) come earlier and every row needs `Q/tr/debug` (`gen_rows.py:4`, the `bin` of every spec). `<b2>` section 3, which is carried, already builds them first, so (T)'s wording reads as a second build into a target the brief says is never reused. REPLACE 10.
10. FIX: the count-compare is no longer UNRUN. I ran it with `/bin/bash -c` and `/bin/zsh -c` (process substitution works in both). Over `T_test.log` against itself, `suite-a5.log` against `suite-a6.log`, and `T_test.log` against `suite-a6.log` it printed nothing and exited 0 every time. It counts 180 matches in each of the three logs, and it misses two lines that hold `red control` without `…fired`: `red control (APP-SHELL's rule) fails: […]` and `red control 19 edits package-windows.ps1:103 only`. The lane's `suite-a6.log` at H has 57 `test result: ok` lines (57 `test result:` in all), 86 passed, 0 failed, 0 ignored, the same as `T_test.log` and `suite-a5.log`. Use bash or zsh, either one. [RAN] REPLACE 11.
11. FIX: G-d does not name (D)'s path list as a condition. G-a to G-c and G-d (i) to (iv) cover `plan.rs`, `mod.rs` and the four changed items. The real launch at H0 also depended on `plugin/launch.rs`'s `launch_args`, `find_mac.rs`, `crate::settings`, `plugin::paths_with` and the root programs (both harness builds use `Q/tr/debug` built from H). Only (D)'s "exactly four paths" proves those are unchanged. Otherwise "ONLY IF" is complete: I read `git diff H0 H` whole, and the only product changes are two `//!` lines, a `///` line, the `TRUST_TEXT` value and its `///`, and `program_part`'s arms. Both `Blocked` arms return `Part::blocked`, so `ok`, `ready` and the plan cannot change. `TRUST_TEXT` is used only after `run_opener` returns (`mod.rs:737`, `:772` at H). No `include_str!` under `src` reads a launch file (only `plugin/mod.rs:42-47`, templates). Downstream, `commands.rs:203` returns the answer and `ui/claude.js:46` displays it. [RAN `git diff`, `git grep` at both heads] REPLACE 3.
12. FIX: the MS-2 and MS-3 edits name "the `Blocked` arm", but at H there are two (`mod.rs:182-183`). Each arm's text occurs exactly once in `mod.rs` at H; ` and files.` occurs once in `words.rs` and not in `mod.rs`. The expected reds are right. Both test files hold one `#[test]`. In `ln_check_states` every earlier Program comparison uses `contains` (`:180`, `:273`): MS-2 fails first at `:305` (the lane's own red, its STATUS line 1051), and MS-3 passes `:305` and fails at `:313`. In `ln_mac_start_standin` nothing before `:46` reads the sentence. [RAN anchor counts; READ both test files at H] REPLACE 12, REPLACE 13.
13. QUESTION (RULED 7): `drive.py` gives the harness binary its working folder as `subprocess.run(…, cwd=rdir)` (`drive.py:26`, a child's folder inside `Q`). That is neither the subshell form nor `cg.sh`'s child `cd`, and RULED 7 says "nowhere else". A literal seat must rewrite `drive.py` or `STOP`. Recommendation: allow it by name in RULED 7 and in section 3's Working-folder bullet ("or `drive.py`'s `cwd=` for the test binary it starts"). I wrote no block because it widens a ruling.
14. NOTE, checked and holding: G-a `4e04512…` and G-c `f1776f4…` at H0 and H. G-b's sha256 `a10822c6…0249` and `392` lines at both heads; the region starts at `:392` at H0 and at `:394` at H; mod.rs is 783 lines at H0 and 785 at H. The `-U0` mod.rs hunk headers are `-16`, `-21`, `-177` and `-181`, and words.rs's is `-23,2`, all inside the ordered ranges. The three pinned tests, both `Cargo.lock` and the three `Cargo.toml` have equal ids at H0 and H, and the `ln_check_states.rs` control shows two. `git diff --name-only M H | wc -l` = 30. The `<b2>` (H) filter prints nothing and its `ui/app.js` control prints. ls-remote shows `launch` = H and `main` = M. `merge-base --is-ancestor` H0 H and M H both exit 0. `H0..H` is three commits with no merge. Numstat is 6/4, 2/2, 22/1 and 9/3. The lane STATUS ends `d3f9f3f…` then `READY FOR QA LAUNCH`. `/private/var/select/sh` points to `/bin/bash`. [RAN]
15. NOTE: every cited line at H0 holds what the brief says: `words.rs:23-24`; `mod.rs:16`, `:21`, `:164-173`, `:177-183`, `:201-212`, `:220-230`, `:417-461` (`plan_part`), `:464-473` (`gather`), `:470-471`, `:476-484`, `:735`, `:770`; `plan.rs:213` (`MAC_REMOVE`); `plan.rs:109` (`NEVER_PASS`); `plugin/launch.rs:44` (`launch_args`). At H everything from `:177` onward moves down by 2 (`program_part` `:179-185`, `plan_part` `:419-463`, `gather` `:466-475`, `blocked_lines` `:478-486`, `TRUST_TEXT` uses `:737`, `:772`). One small slip: the brief's R2 cites `ln_mac_start_standin.rs:4-6`, the order cites `:4-5`, and the H0 hunk is `-5,2` (lines 5-6). The order binds and the seat finds it by the diff; no block. [RAN `git show … | awk`]
16. NOTE: every path the brief names exists or is absent as it says. `gate_LAUNCH_4_verdict.md`, `gate_launch_4_tests` and `STATUS_QA_LAUNCH_4.md` are absent. `gate_APP_SHELL_verdict.md`, `<proj>/CLAUDE.md`, `<wt>`, the deploy key, `tools/cargo/bin`, `tools/rustup`, `heavy_runs.sh` and `/private/tmp/ql3-2f27833` exist. All 16 carried script names exist in `<ev3>/scripts/`, beside `r_*.py`, `readme_run.sh`, `repro_x2.py` and `fake-open.H0-orig`. [RAN `ls -d`]
17. NOTE: sockets. With `Q` at its 25-byte maximum, the longest home socket (`Q/hm/<11 bytes>/Library/Application Support/CoAgent/data/ipc/daemon.sock`) is 97 bytes, and the four (G) names (4 bytes each) give 90. Both are under 103. `Q/it` is 28 bytes, under 32. [RAN Python length arithmetic]
18. NOTE: `qa_ln_run.rs` should compile unchanged at H0 (it did, in QA-LAUNCH-3, at H0) and at H. Its imports (`client`, `launch::{Ctx, Env, PlanKind, ProgramState, gather, start_with, program_state_from, …}`, `service::{daemon::Layout, relay::AddrError, Between, Config, Listen, Service}`, `settings::Settings`) are all outside the four changed paths, apart from `launch/mod.rs`, whose public signatures did not change in the diff. [READ `qa_ln_run.rs` whole; REASONED, not compiled]
19. NOTE: the time bound is credible. QA-LAUNCH-3's STATUS records its whole larger check, from 07:52 to 08:17: root programs 11 s, the harness build 21 s, the first `ln_mac_script` compile 23 s, the suite from 08:03 to 08:11 including a 230 s README block, six mutants from 08:11 to 08:14, and the (PL) rows in 51 s. One extra harness build, four mutants and about nineteen rows fit in sixty minutes. Those records come from a machine with the same tools links. [READ `STATUS_QA_LAUNCH_3.md:77,88,110,129,180-189,212`]
20. NOTE: the blind part. Section 0 needs nothing forbidden. The allowed reads leak no H-side test text, but the brief itself states the lane's test placement and expected reds (R1, R4, MS-1 to MS-3), and Friday may accept that by design. A real leak: these second-reader files are named `_coagent_QA4_…` and hold neither `LAUNCH` nor `_coagent_QA-LAUNCH-4`, so the Forbidden list as written lets a blind seat open them. REPLACE 1.
21. NOTE: `M.sh` calls `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh`, which `<b2>` section 3 orders before each build. It writes nothing; no change needed.

## Replace blocks (all against the brief draft)

### REPLACE 1 forbid the second-reader files
<<<OLD
and, ever, a `<bd>` file whose name holds `_coagent_QA-LAUNCH-4` but this brief, the AFTER-BLIND and your addenda.
OLD>>>
<<<NEW
and, ever, a `<bd>` file whose name holds `_coagent_QA-LAUNCH-4` or `_coagent_QA4_` but this brief, the AFTER-BLIND and your addenda (the coordinator's drafts, notes and readers' findings hold the answers).
NEW>>>

### REPLACE 2 what the carried scripts need
<<<OLD
change ONLY the folder they name (`/private/tmp/ql3-2f27833` → `Q`) and what a row of section 4 needs, each change shown in STATUS by `diff`. After the changes `ql3-2f27833` occurs in no copy (`grep -c`, each 0).
OLD>>>
<<<NEW
change ONLY the folder they name (`/private/tmp/ql3-2f27833` → `Q`) and what a row or mutant of section 4 needs, each change shown in STATUS by `diff`. These changes are needed (read in the scripts by the coordinator's second reader): `gen_rows.py` gets `row('ge1o')` and `row('ge1n')` (made as `e1`) and `row('gx2o', …)` and `row('gx2n', …)` with exactly `x2`'s `env_extra`; the ONE harness file that both `Q/ox` and `Q/hx` hold gets the four names in its `rows!(…)` list (`drive.py` runs a row by its test name with `--exact`; an unlisted name runs nothing); `mx.py`'s `H` (it holds `H0`) becomes `H` and its mutant table becomes MS-1 to MS-4; `M.sh`'s loop names your mutants and their tests; `plcmp.py`'s normaliser (it maps `ql2-68cd610`) maps `ql3-2f27833`, the folder name in `<ev3>`'s records, to `Q`'s last name. After the changes `ql3-2f27833` occurs in no copy but that one normaliser line (`grep -c`, each 0, `plcmp.py` 1).
NEW>>>

### REPLACE 3 G-d names the path list
<<<OLD
(`Ctx::production`, `find`, `claude_part`, `work_folder_part`, `addon_part`) unchanged, by (D)'s hunk positions.
OLD>>>
<<<NEW
(`Ctx::production`, `find`, `claude_part`, `work_folder_part`, `addon_part`) unchanged, by (D)'s hunk positions; (v) nothing outside the four paths changed, by (D)'s name list: `plugin/launch.rs`'s `launch_args`, `find_mac.rs`, `crate::settings`, `plugin::paths_with`, main's `service` and the root programs (both harness builds use the `Q/tr/debug` built from `H`), which the launch at `H0` also used.
NEW>>>

### REPLACE 4 the comparison's tokens
<<<OLD
each side's own home path bytes replaced by one fixed token first, the number of replacements recorded and equal on both sides.
OLD>>>
<<<NEW
each side's own row paths replaced by fixed tokens first, in the DECODED bytes (`rec.jsonl`, `open.jsonl` and `fo_run.jsonl` keep paths and environments as hex): `Q/hm/<name>`, `Q/ws/<name>`, `Q/rows/<name>` and `Q/sys/<name>` (the work folder is `Q/ws/<name>/w`, outside the home, and it is in `F(home)`'s `cd` line, the stand-in's `cwd` and `pwd` and the start answer), the number of replacements per token recorded and equal on both sides; the fields `pid`, `t` and `secs` are pids and clocks and are not compared.
NEW>>>

### REPLACE 5 what not run means for x2
<<<OLD
for `x2`, that it was NOT run, on both sides)
OLD>>>
<<<NEW
for `x2`, that it was NOT run: no record of kind `run`, on both sides; its two `version` records, made by the check, are there in QA-LAUNCH-3's record and are compared as `e1`'s are)
NEW>>>

### REPLACE 6 b1 once, and the debug form
<<<OLD
**By run:** the carried row `b1` (all five parts OK), a fresh home, through the harness at `H` with the stand-in opener: the start answer, quoted whole (hex if it holds a non-printing byte), must END
OLD>>>
<<<NEW
**By run:** the carried row `b1` (all five parts OK), a fresh home, through the harness at `H` with the stand-in opener (the same single run of `b1` that (P) lays against its record: `gen_rows.py` refuses a row folder that exists, so `b1` runs once): the start answer, quoted whole (hex if it holds a non-printing byte; `result.json` holds it in Rust's debug form `Ok("…")`: compare the text inside, which for this sentence needs no unescaping, as the sentence holds no backslash, no double quote and no non-ASCII byte), must END
NEW>>>

### REPLACE 7 line 39 and RULED 4's two spans
<<<OLD
and the sentence extracted by program from line 39 of ADDENDUM-6 (between its backticks)
OLD>>>
<<<NEW
and the sentence extracted by program from line 39 of ADDENDUM-6 (between its backticks: that line holds exactly one backticked span, 348 bytes; if you also compare RULED 4's copy by program, it is that line's SECOND backticked span, the first being `TRUST_TEXT`)
NEW>>>

### REPLACE 8 the fields (P) compares
<<<OLD
Laid by program against QA-LAUNCH-3's records (`<ev3>/rows/<name>/result.json`, its folder name replaced by `Q`'s, the count recorded):
OLD>>>
<<<NEW
Laid by program against QA-LAUNCH-3's records (`<ev3>/rows/<name>/result.json` and `drive.json`, its folder name replaced by `Q`'s, the count recorded), field by field: per `check` step in order, `ready`, each part's `ok` and `lines`, and `program_state`; per `start` step, `ok` and `start`; from `drive.json`, the number of opener calls (`open`) and file runs (`fo_run`); from the listings, the rows under `CoAgent/launch` (relative path, type, mode). NOT compared, as pids, clocks and races rather than product text: `pid`, `mine_pid`, `silent_pid`, `secs`, `ask_secs`, every `obs`, `obs_setup` and `stop` object, the listings' sizes and sha256 (the files hold paths, ports and pids; the listing roots are hex), and `drive.json`'s `secs`, `procs_before`, `procs_after`, `stdout` and `stderr`. N7's writes outside are judged on each run's own before and after listings, not against the old records.
NEW>>>

### REPLACE 9 the rows that already end in a stop
<<<OLD
name in STATUS the row or rows that show such a line at `H`; if no re-run row shows one, the lane's own second assertion, MS-3's target, is the only proof and the verdict says so)
OLD>>>
<<<NEW
at `H0` the re-run rows `b2`, `b3`, `g1`, `g5` and `pl2` show such a line in every check and start step (`b3` and `g5`: `CoAgent's program did not answer as expected: CoAgent's program does not answer.`; the others: `CoAgent's program is not running.`); name in STATUS those that show it at `H`, byte-equal)
NEW>>>

### REPLACE 10 root programs built once
<<<OLD
Root programs first (`<b2>` section 3, into `Q/tr`).
OLD>>>
<<<NEW
Root programs: the ones `<b2>` section 3 built into `Q/tr` before (G) (every row of (G), (S) and (P) needs `Q/tr/debug`); not built again.
NEW>>>

### REPLACE 11 the count compare has been run
<<<OLD
[UNRUN on these two logs]: expected NO output (the new assertions print nothing).
OLD>>>
<<<NEW
[RAN by the coordinator's second reader, in `/bin/bash -c` and `/bin/zsh -c` alike: `<ev3>/logs/T_test.log` against itself, the lane's `suite-a5.log` against `suite-a6.log`, and `T_test.log` against `suite-a6.log` (the lane's run at `H`, 57 / 86 / 0) each printed nothing, exit 0; it counts 180 matches in each log and does not see the two lines `red control (APP-SHELL's rule) fails: …` and `red control 19 edits …`, so read those two by eye]: expected NO output (the new assertions print nothing).
NEW>>>

### REPLACE 12 MS-2 names both arms
<<<OLD
`program_part`'s `Blocked` arm made exactly `ProgramState::Blocked(l) => Part::blocked(vec![l.clone()]),` (its `H0` form).
OLD>>>
<<<NEW
`program_part`'s two `Blocked` arms at `H` (the guarded `ProgramState::Blocked(l) if l.ends_with(['.', '!', '?']) => Part::blocked(vec![l.clone()]),` and `ProgramState::Blocked(l) => Part::blocked(vec![format!("{l}.")]),`, each once in `mod.rs`) replaced by the one line `ProgramState::Blocked(l) => Part::blocked(vec![l.clone()]),` (its `H0` form).
NEW>>>

### REPLACE 13 MS-3 names both arms
<<<OLD
the same arm made to add `.` to EVERY blocked line (`format!("{l}.")` unconditionally).
OLD>>>
<<<NEW
the same two arms replaced by the one line `ProgramState::Blocked(l) => Part::blocked(vec![format!("{l}.")]),` (a `.` added to EVERY blocked line).
NEW>>>

## NOT CHECKED BY THE SECOND READER
- Nothing was built, compiled or run: not the harness, not `gen_rows.py` with the new rows, not any mutant, not the suite. That `qa_ln_run.rs` compiles at H is reasoned from its imports and the diff, not compiled.
- I did not run the (G) comparison and did not prove that the e1 and x2 rows behave the same at H0 and H; the token rule in REPLACE 4 is reasoned from the record shapes.
- `mk_standins.py` and the stand-ins, `listing.py`, `acmp.py`, `ecmp.py`, `silent.py`, `setup1.sh`, `T.sh`, `cg.sh`, `fake-open`, `drive.py`, `gen_rows.py`, `plcmp.py`, `mx.py`, `M.sh` and `nscan3.py` were read whole; `r_*.py`, `readme_run.sh`, `repro_x2.py` and `fake-open.H0-orig` were not read.
- `<b2>` was read at section 3, cells (T), (M), (X), (W), (N), (R), sections 6, 7, 8 and its RULED part; its other cells only by heading. `<b3>` (the QA-LAUNCH-3 brief) and its AFTER-BLIND were NOT read; the brief's references to `<b3>`'s "What the lane promises" are unchecked.
- The QA-LAUNCH-3 verdict was read only by grep (line 1, (R) line 115, Notes N3-1 to N3-5), not whole; its "refusal table" and "section 0" (the six Python variables) are not checked. `acmp.py` and `ecmp.py` list the six names.
- The ADDENDUM-6 order was read at lines 5-32 and line 39 by program; its PARTs A to D were read only by grep. Its second-reader findings were read only by grep.
- The lane STATUS ADDENDUM-6 section (`:993-1125`) was read whole; not checked against the lane's red/green logs beyond `suite-a5.log` and `suite-a6.log`.
- `find_mac.rs`, `plan.rs` beyond grep lines, and `plugin/launch.rs` beyond grep lines were not read; the (S) clause table's code anchors were checked only by grep (`plan.rs:109`, `:213`, `plugin/launch.rs:44`).
- The (N) needle scan, the (W) nineteen-word sweep and the cards rule were not tried.
- The disk floors, `heavy_runs.sh`'s output and the LaunchAgents record were not taken.

BLOCKS: 13

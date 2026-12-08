Second reader's findings on the QA-LAUNCH-4 AFTER-BLIND draft (`2026-12-08_coagent_QA-LAUNCH-4_AFTER-BLIND_DRAFT.md`, 51 lines), 2026-12-08. Read-only work, as in the BRIEF findings file beside this one. `H` = d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c is present locally. The file's "`H` did not exist when it was written" was true for its writer and stays as a statement about the writer.

## Findings

1. FIX: the count of main's `Line` texts that end in a full stop. TWO is right, by program at M. The 24 texts at `service/state.rs:72-95` (the blob `41aebc6…` is the same at M, H0 and H) end in `.` only in `QuitRefusedLive` (`:93`) and `QuitRefusedWaiting` (`:94`), and none ends in `!` or `?`. The "three" comes from the ADDENDUM-6 second reader's note N4 ("Three already end in '.' (QuitRefused*, at :93-94)"), which names two. Two texts end in `)`, not one: `RestartedRelink` (`:81`) and `SessionOn` (`:86`, "…port 7443)"). [RAN Python over `git show M:…/state.rs`; READ `…_ADDENDUM-6_second-reader_findings.md:87`] REPLACE 1.
2. FIX: section 3's open question on MS-3 has an answer. No earlier row in `ln_check_states` compares a Program line exactly. `run_table` uses `contains` (`:180` at H), and so does the not-ready start row (`:273`); the file holds one `#[test]`. So MS-3 passes the new row's first `assert_eq!` (`:305`) and fails on the second (`:313`). MS-2 fails at `:305` with the left text the lane's own red shows (lane STATUS `:1053`). [READ `ln_check_states.rs` whole at H] REPLACE 2.
3. FIX: section 2's suite figures can now cite the lane's run at H. `suite-a6.log` has 57 `test result: ok` lines, 86 passed, 0 failed, 0 ignored. The brief's count-compare counts 180 matches in each of `T_test.log`, `suite-a5.log` and `suite-a6.log`, so [V3]'s "182 lines" was counted another way. The command printed nothing for `T_test.log` against `suite-a6.log`, in bash and in zsh. It misses two lines: `red control (APP-SHELL's rule) fails: …` and `red control 19 edits …`. This bears on 6(d): the compare cannot see a change in those two lines. [RAN] REPLACE 3.
4. NOTE, checked and holding [RAN or READ at H0 and H]: `spawn_mac` `:732-736` and `spawn_pc` `:767-771` at H0 (`:734-738`, `:769-773` at H). `TRUST_TEXT` is used only at `mod.rs:735` and `:770` at H0 and defined at `words.rs:24`. G-b's sha256, 392 lines, region from `:392`, file 783 lines; `plan.rs` `4e045124…` and `ln_mac_script.rs` `f1776f4c…` at both heads. `plan_part` is `:417-461`, `gather` `:464-473`, `Ctx::production` `:201-212`, `find` `:220-230` and `claude_part_of` from `:240` at H0. `program_state_of`'s `format!`s at `:164-173` all end in `.`. `ln_check_states.rs:292-295` and `:297` at H0 hold the ready row and the red-control comment, and the new row landed between them (`:298-316` at H). `ln_program_state.rs` is unchanged by the delta. `cg.sh:7` is the child `cd "$0"`. `silent.py` is used by b3 (`daemon='silent'`) and g5. `pl2` links to `Q/out/l2` (`gen_rows.py:307-309`). [V3]'s (R) facts (one pid, 27 names, none listed; answer in 0.134 s) are in `gate_LAUNCH_3_verdict.md:115` and `STATUS_QA_LAUNCH_3.md:217`.
5. NOTE: section 2's "The byte-equal claim" quotes "`plugin/launch.rs:44`, `--plugin-dir <dir>`". `launch_args` is at `plugin/launch.rs:44` at H [RAN `git grep`]. The rest of that quoted paragraph is the ADDENDUM-6 second reader's, not re-run here.
6. NOTE: section 4's README item relies on (D) to prove no build step changed. Both `Cargo.lock` files and the three `Cargo.toml` files have equal ids at H0 and H, and only four paths changed, none of them a build file. [RAN]
7. NOTE: there is no contradiction between this file and the brief draft. RULED 6 (four mutants) matches N6's bound. RULED 7 matches RULED 3 of the brief. RULED 3 grades the owner sentence in (S), not (W), as the brief does. Section 3's MS-4 caution matches the brief's MS-4. The one shared gap, x2's "not run" meaning "no record of kind `run`", is fixed in the brief file (its REPLACE 5).

## Replace blocks (all against the AFTER-BLIND draft)

### REPLACE 1 two stops, two closing brackets
<<<OLD
two end in `.` (`QuitRefusedLive`, `QuitRefusedWaiting`, `:93-94`; the second reader wrote "three", this drafter counted two by `grep -c`), none in `?` or `!`. `RestartedRelink` ends in `)`: it would become `…again).` [DR].
OLD>>>
<<<NEW
two end in `.` (`QuitRefusedLive`, `QuitRefusedWaiting`, `:93-94`; the ADDENDUM-6 second reader's note wrote "three" while naming these two; two by `grep -c` and, by program over the 24 texts at `M`, by the coordinator's second reader; `state.rs` is the same blob at `M`, `H0` and `H`), none in `?` or `!`. Two end in `)`: `RestartedRelink` (`:81`) would become `…again).` and `SessionOn` (`:86`) `…port 7443).` [DR], if either reaches the Program part.
NEW>>>

### REPLACE 2 MS-3's first red, answered
<<<OLD
If an earlier row in `ln_check_states` compares a Program line exactly, it may fire first: say which.
OLD>>>
<<<NEW
No earlier row in `ln_check_states` compares a Program line exactly: `run_table` (`:180` at `H`) and the not-ready start row (`:273`) use `contains`, and the file holds one `#[test]` (read at `H` by the coordinator's second reader); a red anywhere else first is a finding.
NEW>>>

### REPLACE 3 the suite figures at H and the compare's reach
<<<OLD
[V3 (T)]: 182 red-control / NOT RUN / SKIPPED lines in `<ev3>/logs/T_test.log`.
OLD>>>
<<<NEW
[V3 (T)]: 182 red-control / NOT RUN / SKIPPED lines in `<ev3>/logs/T_test.log`. Run by the coordinator's second reader: the lane's `suite-a6.log` (its run at `H`) has 57 / 86 / 0; the brief's count compare counts 180 matches in each of `T_test.log`, `suite-a5.log` and `suite-a6.log`, printed nothing for `T_test.log` against `suite-a6.log` in bash and in zsh, and does not see the two lines `red control (APP-SHELL's rule) fails: …` and `red control 19 edits …` (weigh this in 6(d)).
NEW>>>

BLOCKS: 3

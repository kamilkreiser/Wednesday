ADDENDUM-1 to the QA-APP-NOTES check brief. From Friday, 2026-12-12, sent `13:34` AEDT. It answers your `STOP Q8` on the `remove_file` in a test helper (`tests/ln_mac_names.rs:96`) and changes nothing else. It binds with the brief's RULED sections; where it and the brief's cell (D) or section 5 (N1) differ on an added `remove_file`, this addendum wins.

## What was read before answering
- Your STATUS's last line (the question), and `apps/desktop/src-tauri/tests/ln_mac_names.rs` lines 84 to 100 at `H` by `git show`: in `World::run` (`impl World`, line 92), `for n in ["args", "env"] { let _ = fs::remove_file(self.rec.join(n)); }`.
- `git diff M H` holds 3 added lines with `remove_file` and NO removed line with it (count over the whole diff, any prefix, `grep -i`: 3; control: the same file's `+++` headers counted 35): one in `tests/ln_mac_names.rs` (a new file, line 96 at `H`) and two in `tests/ln_mac_script.rs` (`fs::remove_file(rec.join("args"))` and `…("env")`, lines 339-340 at `H`, in `fn ln_mac_script`, red control 3). `ln_mac_script.rs` holds 4 such lines at `M` (123, 147, 260, 261) and 6 at `H` (128, 152, 286, 287, 339, 340), so by the rule below all three are added lines, none moved. The product files' counts are equal at `M` and `H` (`launch/mod.rs` 1, `plugin/write.rs` 1, `service/login.rs` 2, `service/record.rs` 3). [Read by Friday's second reader by `git diff`, `git show` and `git grep -c`; you confirm by your own read.]
- How each path is made [second reader, READ at `H`]: `ln_mac_names.rs`: `self.rec` is set only in `fn world()` (lines 73-90), `rec = d.join("rec")` with `d = ln_support::fresh("n")`; `World` is built nowhere else. `ln_mac_script.rs`: `rec` is `d.join("rec")` with `d = ln_support::fresh("q")` (lines 207-208). `ln_support::fresh` makes a new folder under `ln_support::base()` = `<COAGENT_TEST_SCRATCH, or /private/tmp/ln-t>/ln` (`tests/ln_support/mod.rs:17-46`).
- The scan [second reader, READ at `H`; the file is unchanged `M`..`H`]: its section 7 is `as_client_has_six_commands.rs:146-194` at `H` (`<lb>` cites it as `:144-154` "at the base"). It walks only paths beginning `src-tauri/src/` (`as_scan::under`, `tests/as_scan/mod.rs:60-66`): no file under `src-tauri/tests/` is scanned, so it cannot go red on these three lines. Under `src/` it allows `remove_` in `plugin/`, only `remove_file` in `service/`, and in `launch/` only the one `std::fs::remove_file(&new)` of `launch/mod.rs`.
- The lane's order `<lb>`: line 91 (in U1, the data step), "No `remove_*` call: the scan (`as_client_has_six_commands.rs:144-154` at the base) allows only `remove_file` under `service/`."; line 206, ending "no `remove_dir*` anywhere; `remove_file` only where it already is."

## The ruling
The property the brief's N1 protects is that the PRODUCT removes no file but where its orders name it. The brief's words ("no new `remove_file`") are wider than that property: that is the coordinator's fault, and a finding against the coordinator in your verdict.

**Which lines are graded.** Take every line of `git diff M H` (prefix `+` or `-`, headers excluded) that holds `remove_file` in any letter case. Group them by file path and by the line's text with leading and trailing white space stripped. In each group, `a` = its `+` lines and `r` = its `-` lines: the first `min(a, r)` `+` lines (in diff order) are MOVED and get no grade; the rest are ADDED. Nothing else (which function the line sits in, its line number) enters the rule. At this diff `r` is 0 in every group: the three lines above are all ADDED.

For EACH added line (each on its own row in cell (D)), the FIRST row that applies:

| row | the line is | grade |
|---|---|---|
| 0 | `remove_file` only inside a comment, a doc comment, a string literal or a non-Rust file (not a call) | as the brief says: quoted and judged by reading |
| 1 | a call in a file NOT under `apps/desktop/src-tauri/tests/` (product code, a build script, any other place) | N1, as the brief says |
| 2 | a call under `apps/desktop/src-tauri/tests/` (support modules such as `ln_support/` included), and you cannot show by reading that every path it can be given, from every caller at `H`, lies under `ln_support::base()`, under a folder from `sv_support::scratch` (`tests/sv_support/mod.rs:16`), or under a folder that test created itself | a Major against the lane, not N1; quote the path it can reach |
| 3 | a call under `apps/desktop/src-tauri/tests/`, and by your reading (the lines quoted, every caller at `H`) every path it can be given lies under such a folder | a Minor against the lane (`<lb>` line 206: "`remove_file` only where it already is"), not N1 |

In rows 1 to 3 also say whether the scan's section 7 (`as_client_has_six_commands.rs:146-194` at `H`) covers the file, by your own read of it, and whether that test passed in your (T1) run. Minors of row 3 in one file may be written as one finding that names each line.

Nothing else changes: `remove_dir` (any form, also on a line that holds `remove_file`), `unsafe`, `eval`, `unset`, `osascript`, a dependency and a new test caller of `Ctx::production()` are graded as the brief says, and no other cell's grade moves.

## What to write
One STATUS line saying you read this addendum, with the time by `date`; then, in cell (D) of the verdict, each added `remove_file` line with its file:line, its row number and its grade by the table above, and the finding against the coordinator. Your STATUS last line goes back to `IN PROGRESS: ` with what you are on. A line this table does not settle: `STOP Q8 AGAIN: <your question>?`, and the other cells go on.

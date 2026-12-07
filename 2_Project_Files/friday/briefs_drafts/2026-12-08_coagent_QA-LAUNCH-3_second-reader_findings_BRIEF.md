BLOCKERS: 1  FIXES: 12  NOTES: 8  BLOCKS: 16 (target: `2026-12-08_coagent_QA-LAUNCH-3_check_brief_DRAFT.md`)
Read whole: the pair, the FOR-FRIDAY note, QA-LAUNCH-2's brief, its ADDENDUM-1 and -2, ADDENDUM-5 and its second-reader findings, lane STATUS `:834-994`, verdict lines 1-411 (and its row table `:434-605` for the Plan column). At `2f27833` by `git show`: the five paths whole, `git diff 68cd610 2f27833` whole (264 lines), `log H0..H` (three commits, one parent each) [RAN]. Carried harness: `qa_ln_run.rs`, `gen_rows.py`, `drive.py`, `mk_standins.py` (folder lines), `repro_x2.py`, `fake-open` [READ]. Nothing built, no test run, no harness run.

1. BLOCKER (c, e). The carried `r_launch` (`<ev2>/scripts/qa_ln_run.rs:533-581`) polls for `Q/L/go` up to 6 h, then for `Q/L/stop` up to 1800 s [READ]; QA-LAUNCH-2's ADDENDUM-2 records it ending after 21600 s. The brief carries the harness and allows changes only for "the folder" and "what a row of section 4 needs"; R4's "no wait" and "at most 90 s" are not tied to that file, so a seat may run it as carried: a process holding a home with a link to the owner's program, waiting. Block 1.
2. FIX (f). The blind MAY list gives "sections 0 to 3 and 5 to 7 of this brief", yet line 1 orders a whole read first and each BL item must name "which cell of section 4" (in `<b2>` the list is all sections, its 5 being moved). No file at `H` is readable in the blind part, yet BL items cite "file and line at `H`". Block 2.
3. FIX (b). Section 3 copies from `<ev2>/scripts/`, which the blind part forbids; nothing places the copy after the blind list. Blocks 3, 6.
4. FIX (d). `mk_standins.py` writes `Q/sa/fake-open` from its own embedded text (its `:45-63`, `os.execve` included) [READ]: the ordered fake-open change made in the copied `sa/fake-open` is undone when the stand-ins are written. `ql2-68cd610` occurs 30 times over the eight carried files (17 in `gen_rows.py`) [RAN `grep -o -c`]; nothing proves none is left. Block 1.
5. FIX (c). The release names `<bd>/<date>_…ADDENDUM-<n>*.md` (R-b), but lines 9, 35 and 127 fix `2026-12-08_`: a release written another day is not "such an addendum" under line 127, and a later non-addendum `QA-LAUNCH-3` file is not forbidden by line 35. `ls <bd>`: no file matches `*QA-LAUNCH-3_ADDENDUM*` today [RAN]. Blocks 4, 5, 6.
6. FIX (b). Two answer leaks before the blind list: BL area (4) "(including an assertion on a copy of the text that hides the behaviour row)" and (RC)(c) "fires before the behaviour row and so hides it" state the AFTER-BLIND's MX-1/MX-2 expectation and its weigh point (b). Blocks 7, 8.
7. FIX (c). R1 is "in that process", but the carried `r_launch` reads `Q/L/spec.json` and makes no home, link or work folder [READ]; and "Not `ready`: no start; the piece ends." leaves the `Service` and its daemon with no stop. Blocks 9, 10.
8. FIX (e). R-b has no rule for `Q/tr/debug` or the harness binary gone after a restart (the release may come hours later; a rebuild would breach the ten minutes), and no STATUS last line while waiting for another release. Block 11.
9. FIX (c). "What happens if the addendum never comes": the verdict keeps " (verdict so far, (R) pending)" in line 1 and (R) `PENDING`; nothing says who turns it into NOT RUN, or what an addendum ending (R) without a launch orders. Block 12.
10. FIX (e). "When done (at R-a …) as `<b2>` section 8" carries `<b2>`'s "`VERDICT WRITTEN: <that line>` last in STATUS", which contradicts R-a's fixed line. Block 13.
11. FIX (a). MX-3/MX-4: "the body … (from the `{` … to its matching `}`) replaced by" text holding no braces: replacing braces included does not compile. Text otherwise compiles by reading at `2f27833`: `words` and `Part::blocked` in scope (`mod.rs:37`, `:127`), field and parameter names match `ClaudeCheck` (`:100-111`, `:116-122`) [READ]. Block 14.
12. FIX (d). The carried row `g5` has actions `check, obs, check, sleep` and no `start` (`gen_rows.py`) [READ]; (PL) asks every row's START call. Block 15.
13. FIX (a). "both `Cargo.toml`": `ls-tree` at `2f27833` lists three outside `crates/` and `spikes/` (root, `apps/desktop`, `apps/desktop/src-tauri`) [RAN]. Block 16.

NOTES
- N1 (a). Literals at `2f27833` [RAN/READ]: diff is exactly the five paths, numstat `16 7`, `5 1`, `53 0`, `66 1`, `2 1`; `plan.rs:256` (`|| exit 1`), `ln_mac_script.rs:182` (copy assertion), `mod.rs:495` (fallback), `plan.rs:16-19` all as stated at `H0` (at `H`: `:260`, `:216`, `:504`, `:16-19`). Anchors: `if [ -n ` once in `plan.rs`, TWICE in the test (`:59` and red control 3's `text.find` `:306`: anchor at line start); `exit 1` on two lines of `plan.rs` (`:213`, `:260`): `exit 1\nfi` (backslash-n as written) once; the test's `^  exit 1$` once. Every mutant goes red on the assertion the AFTER-BLIND names, by reading.
- N2 (d). 57/86 against 56/85 and `as_join_blob_child`: verdict `:204-207`; lane [S] 57/86 at `H` (STATUS `:933`). With `Q` = `/private/tmp/ql3-2f27833` (24 bytes) the README `<folder>` is `ql3-2f27833/rd` (14) and `Q/it` 27 bytes.
- N3 (d). `qa_ln_run.rs` `rows!` (`:589-593`) already holds `x3`-`x8` with no row in `gen_rows.py`; `lc1`, `lc2`, `pl1`, `pl2` must be added. `gen_rows.py`'s `__main__` (`:272`) sits before the `x2` row, so `gen_rows.py x2` run directly fails (REASONED); `drive.py` imports it and works.
- N4 (f, d). Paths by `ls` [RAN]: present: the seven scripts and `sa/fake-open`, `heavy_runs.sh`, the deploy key, `<proj>/tools/cargo/bin`, `tools/rustup`, `<proj>/CLAUDE.md`, `gate_APP_SHELL_verdict.md`, QA-LAUNCH-2 ADDENDUM-1 and -2; absent: `gate_LAUNCH_3_verdict.md`, `gate_launch_3_tests`, `STATUS_QA_LAUNCH_3.md`, `/private/tmp/ql3*`. `/private/tmp/ql2-68cd610` still exists (`gho`, `h`, `hm`, `hx`, `_quarantine_20261208`); section 7 forbids running there. `/private/var/select/sh` -> `/bin/bash`; `df -g`: 170 and 19 GiB free.
- N5 (f). Pointers opened: `<b2>` sections 3, 4 (harness, (H), (T), (M), (W) nineteen words, (N), (R) last bullet), 6 (N15), 7, 8 ("No model run" … "socket under `Q`", "When done", STOP counts) say what the brief relies on; none depends on a dropped cell but (C)'s listing, which (A) restates.
- N6 (c). R6's "60 s after `LAUNCH NOW`" now also covers R1's setup (render, `Service` start, the version run), which QA-LAUNCH-2 did before `LAUNCH NOW`.
- N7 (c). If the partial verdict is NO GO, the brief still holds (R) for a head that will not land: Friday's call.
- N8 (b). The (T) clause "the order adds no `#[test]`" and the (A) rows mirroring [RAN-2]'s cases tell the seat where the lane's checks sit; guidance, not results.

### REPLACE 1 (finding 1, 4)
<<<OLD
Rows are made fresh by `gen_rows.py`. A harness you judge unfit
OLD>>>
<<<NEW
Rows are made fresh by `gen_rows.py` (through `drive.py`). `mk_standins.py` writes `Q/sa/fake-open` from its own text: change it there. After the changes `ql2-68cd610` occurs in no copy (`grep -c`). **The carried `r_launch` waits up to 6 h for `Q/L/go` and 1800 s for `Q/L/stop`: before the harness is built, make it start right after its check (never when not `ready`) and Quit its `Service` at most 90 s later; a copy still holding either wait is never run.** A harness you judge unfit
NEW>>>

### REPLACE 2 (finding 2)
<<<OLD
`<b2>`; `<proj>/CLAUDE.md`; sections 0 to 3 and 5 to 7 of this brief.
OLD>>>
<<<NEW
the files at `H` under `apps/desktop/src-tauri/src` and `apps/desktop/ui`; `<b2>`; `<proj>/CLAUDE.md`; this brief whole.
NEW>>>

### REPLACE 3 (finding 3)
<<<OLD
Copy them into `Q` (sha256
OLD>>>
<<<NEW
After your blind list is in STATUS, copy them into `Q` (sha256
NEW>>>

### REPLACE 4 (finding 5)
<<<OLD
naming a file `<bd>/2026-12-08_coagent_QA-LAUNCH-3_ADDENDUM-<n>*.md` is how you are answered.
OLD>>>
<<<NEW
naming a file `<bd>/<date>_coagent_QA-LAUNCH-3_ADDENDUM-<n>*.md` (`<date>` any day) is how you are answered.
NEW>>>

### REPLACE 5 (finding 5)
<<<OLD
any `<bd>/2026-12-08_coagent_QA-LAUNCH-3_ADDENDUM*` file
OLD>>>
<<<NEW
any `<bd>/<date>_coagent_QA-LAUNCH-3_ADDENDUM*` file
NEW>>>

### REPLACE 6 (findings 3, 5)
<<<OLD
your addenda (`2026-12-08_coagent_QA-LAUNCH-3_ADDENDUM-<n>*.md`, each read as it comes); QA-LAUNCH-2's verdict and `<ev2>`; and, ever, a `<bd>` file named `2026-12-08_coagent_QA-LAUNCH-3*` but
OLD>>>
<<<NEW
your addenda (`<date>_coagent_QA-LAUNCH-3_ADDENDUM-<n>*.md`, each read as it comes); QA-LAUNCH-2's verdict and `<ev2>` (its scripts included); and, ever, a `<bd>` file whose name holds `_coagent_QA-LAUNCH-3` but
NEW>>>

### REPLACE 7 (finding 6)
<<<OLD
or fires for another reason than the one it prints (including an assertion on a copy of the text that hides the behaviour row);
OLD>>>
<<<NEW
or fires for another reason than the one it prints;
NEW>>>

### REPLACE 8 (finding 6)
<<<OLD
which compares two copies of the text, fires before the behaviour row and so hides it.
OLD>>>
<<<NEW
which compares two copies of the text, can fire before the behaviour row.
NEW>>>

### REPLACE 9 (finding 7)
<<<OLD
- **R1. Setup (inside `Q` only, in that process):**
OLD>>>
<<<NEW
- **R1. Setup (inside `Q` only; home, link, work folder and spec by one script of yours just before that process, the rest in it):**
NEW>>>

### REPLACE 10 (finding 7)
<<<OLD
Not `ready`: no start; the piece ends.
OLD>>>
<<<NEW
Not `ready`: no start; the process Quits its `Service`, then R7; the piece ends.
NEW>>>

### REPLACE 11 (finding 8)
<<<OLD
do not launch: say so in STATUS and wait for another.
OLD>>>
<<<NEW
or `Q/tr/debug` or the harness binary is gone, do not launch and build nothing: say so in STATUS, last line again the R-a line, and wait for another.
NEW>>>

### REPLACE 12 (finding 9)
<<<OLD
**No release:** the verdict stands with (R) NOT RUN and the lane does not land.
OLD>>>
<<<NEW
**No release:** the verdict stands with (R) NOT RUN and the lane does not land. An addendum ending (R) without a launch: (R) NOT RUN, line 1 without the `verdict so far` words, then "When done".
NEW>>>

### REPLACE 13 (finding 10)
<<<OLD
with the STATUS last line as section 0 gives it.
OLD>>>
<<<NEW
with the STATUS last line at R-a the R-a line, else `VERDICT WRITTEN: ` + line 1.
NEW>>>

### REPLACE 14 (finding 11)
<<<OLD
the body of `pub fn combine` (from the `{` after `-> ClaudeCheck` to its matching `}`) replaced by exactly:
OLD>>>
<<<NEW
the lines of `pub fn combine` between the `{` after `-> ClaudeCheck` and its matching `}` (both braces kept) replaced by exactly:
NEW>>>

### REPLACE 15 (finding 12)
<<<OLD
(one other part blocked, the Plan part OK at `H0`).
OLD>>>
<<<NEW
(one other part blocked, the Plan part OK at `H0`; the carried `g5` has no `start`: add it).
NEW>>>

### REPLACE 16 (finding 13)
<<<OLD
Both `Cargo.lock`, both `Cargo.toml`:
OLD>>>
<<<NEW
Both `Cargo.lock`, the three `Cargo.toml` (root, `apps/desktop`, `src-tauri`):
NEW>>>

## NOT VERIFIED
- Nothing built or run at `2f27833`: mutant compiles and reds by reading only; the harness neither built nor run against `2f27833`.
- `gen_rows.py x2`'s failure when run directly: reasoned from the file order, not run.
- Verdict lines 412-605 read only for the row table; `<b2>`'s AFTER-BLIND not read.

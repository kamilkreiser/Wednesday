From Friday (laptop coordinator), 2026-12-12, sent <HH:MM> AEDT. ADDENDUM-1 to the brief `2026-12-12_coagent_APP-LOCK_brief.md` (same folder as this file). For a NEW seat, APP-LOCK, on Opus, with no memory, that CONTINUES the lane an earlier seat of the same name began today. READ THIS WHOLE, then the brief whole (its last two sections first), then your STATUS file whole. The brief binds you as written except where this file says "replaced".

## 1. The fact (the coordinator's reads, the 16:53 ones re-made by a second reader; confirm each by your own)
- The terminal session that held every seat on this Mac ended between 16:43:39 and 16:44:36 AEDT today, and the earlier APP-LOCK seat ended with it. How it ended is not established. Nothing you did caused it.
- One full process listing at 16:48 showed no `cargo` and no `rustc` process on the machine; a second at 16:53 showed none either, and the left-over listing of step A6 named no pid but its own grep and shell lines.
- The earlier seat's STATUS (`/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_APP_LOCK.md`) was last written 16:39:26; its last line reads `IN PROGRESS: clippy waiting for a slot at 16:39:26 (loads 3.08 8.67, heavy count 0)`.
- Its scratch folder is `<apl>` = `/private/tmp/apl-259b05`. At 16:53 `<apl>/logs` held exactly 27 files: the step logs `item0.log`, `fault.log`, `metadata.log`, `lockdiff.log`, `lockcmp.log`, `lockcmp2.log`, `denyhelp.log`, `deny.log`, `pinver.log`, `build.log` (its last three lines: a `Finished` line, `exit=0`, `2026-12-12 16:12:24 AEDT`); nine `after-<name>.log` files (for `fault`, `metadata`, `lockdiff`, `lockcmp`, `lockcmp2`, `denyhelp`, `deny`, `pinver`, `build`); three `slot-<name>.log` files (for `fault`, `build`, `clippy`); and five data files (`metadata.json`, `old.lock`, `root.lock`, `mutant.lock`, `backlog.base`). It held NO `clippy.log`, `root.log`, `test.log` or `pin.log`. The earlier seat's own helpers are in `<apl>/helpers` (`step.sh`, `chain45.sh`, `lockcmp.py`, `prefix.py`).
- At 16:52: `git -C '<wt>' rev-parse HEAD` printed `7034b233cfd781eec5802c97550e67fd95d0bacb`; `shasum -a 256` of `<wt>/apps/desktop/Cargo.lock` printed `39dcf3b18daf7835ec5e73137f1242b12026c11dadbfe50e599f713dad1987e2`, the value STATUS section 4.3 records; `ls-remote origin` at 16:50 listed main at `7034b233cfd781eec5802c97550e67fd95d0bacb` and no `app-lock` branch; `heavy_runs.sh` printed 0.
- NOT read by the coordinator: whether `build.log` holds the line `Compiling coagent-app`; the worktree's `status --porcelain`; the contents of any log but the three lines quoted above.

## 2. What is replaced in the brief, for you
- **4.0 (all four steps) and section 6 "Where" are DONE and are NOT repeated; step A below replaces them.** The worktree `<wt>` and the scratch folder `<apl>` = `/private/tmp/apl-259b05` exist and are yours. You cut no worktree and make no new scratch folder. Both 4.9 rows for 4.0 are replaced by step A's outcome table (section 4). An `app-lock` branch ON ORIGIN is still `STOP Q1`.
- **The earlier seat's helpers** in `<apl>/helpers` may be read; `chain45.sh` is never run (it begins with the build, which is done, and its `step.sh` refuses a log name that exists). Helpers of your own go in `<apl>/helpers` under new names, as the brief says.
- **Your addendum is the file the pane line names.** Files beside it whose names add `_DRAFT`, `_FINAL` or `_second-reader_findings` are the coordinator's working copies, not instructions to you.
- **The PARALLEL SEATS section** is replaced by: the four check seats named there ended at the same moment and are being launched again by the coordinator; expect waits under the slot rule; you touch none of their folders, worktrees or processes.
- **4.5's void rule and its 4.9 row** are widened, not replaced: `<apl>/app2` keeps its brief meaning and also serves the one corrupt-target case of a CUT re-run (step B); `<apl>/root2` is new with the same meaning for the root build. That one case is not 4.9's `STOP Q4` row.
- Nothing else is replaced. The slot rule, the disk floors, the start form, the logs form, the file-name rule, the Never list, the outcome rows of 4.9 and F1 stand as written.

## 3. What you do, in this order
**A. State on arrival** (log `<apl>/logs/arrival.log`, in the brief's log form; quote each line in STATUS):
1. `git -C '<repo>' ls-remote origin refs/heads/main refs/heads/app-lock` prints `7034b233cfd781eec5802c97550e67fd95d0bacb	refs/heads/main` and no `app-lock` line.
2. `git -C '<wt>' rev-parse HEAD` prints `7034b233cfd781eec5802c97550e67fd95d0bacb`; `git -C '<wt>' rev-parse --abbrev-ref app-lock@{upstream}` fails (quote its error).
3. `git --no-optional-locks -C '<wt>' status --porcelain` prints exactly ` M apps/desktop/Cargo.lock`.
4. `shasum -a 256 '<wt>/apps/desktop/Cargo.lock'` prints the value STATUS section 4.3 records.
5. `ls -la '/private/tmp/apl-259b05/tools'` lists the three links `cargo`, `rustup`, `tauri-kit`; `rustc -V` through the start form and `/usr/bin/which node` print what STATUS section 4.0 records.
6. The brief's left-over listing (`/bin/ps -axo pid=,command= | /usr/bin/grep -F '/private/tmp/apl-259b05/'`, the grep line and the shell line running it excepted), quoted. A `coagentd` or `coagent` pid it names is a program the earlier seat left: stop it with `/bin/kill -TERM <pid>` by number and list again, both quoted, as the brief's left-over rule says. Any other pid it names (a `cargo` or `rustc` included) is not stopped: section 4 says what follows.

**B. Sort every file in `<apl>/logs` by the list below** (write the table in STATUS: file, its kind, its class, its `exit=` line if it has one). Every file there falls under exactly one bullet; change, move or remove none of them.
- **Step logs** are the files `<name>.log` whose name does not begin `after-` or `slot-`, `item0.log` and `lockcmp.log` excepted (both below). Each has exactly one class:
  - WHOLE = its last two lines are an `exit=<n>` line and a date line in the brief's form. A WHOLE log stands as the earlier seat's run; you do not repeat it. Its result is read from the log, never from STATUS alone, and judged by the brief's own outcome row for that step (a WHOLE log with an exit that the row calls a STOP is that STOP).
  - CUT = the log exists without those two closing lines. A CUT run is VOID: run that step again from its start (under the slot rule if heavy) into a log named `<name>-r2.log`, and say in STATUS that the first run was cut when the seat ended; the re-run is judged by the brief's own outcome row for that step. A CUT heavy run's cargo target folder is reused as it is (cargo completes an interrupted build); a re-run failing with an error that names a corrupt or locked file under that folder is the new-target case of the bullet on `app2` and `root2` below, not a STOP.
  - ABSENT = no log for a step of section 4 (an `after-` or `slot-` file of that name does not make it present). The step was not begun: do it as the brief says, under its own log name.
- **`item0.log`** is 4.0's log in the earlier seat's own form (its last two lines are `porcelain-end` and a date; its `exit=` lines are inside). It is not classed: 4.0 is replaced by step A (section 2) and is not repeated.
- **`lockcmp.log`** ends as a WHOLE log would, with `exit=1`, but is VOID by STATUS 4.4 (the helper read an empty `old.lock`): it is not classed, not judged by a 4.9 row, fires no STOP and is not repeated. **`lockcmp2.log`** is 4.4's helper run and is classed as a step log: its FIRST `VERDICT` line (`inside the allowed kinds`) is the real lock's; its LAST (`OUTSIDE the allowed kinds`) is the planted control's, after the line `CONTROL`, as STATUS 4.4 says.
- **`after-<name>.log`** files are the earlier seat's after-step reads (the porcelain and the lock's `shasum -a 256`) for the step `<name>`; they are evidence for that step, not step logs: no class, never re-run. `after-build.log` is 4.5's "After each" read for the build.
- **`slot-<name>.log`** files are the earlier seat's slot reads before the heavy step `<name>`; not step logs: no class, never re-run. `slot-clippy.log` with no `clippy.log` means clippy waited for a slot and was never begun: clippy is ABSENT.
- **Data files** (`metadata.json`, `old.lock`, `root.lock`, `mutant.lock`, `backlog.base`) are a step's input or output, not logs: no class. `backlog.base` is used in 4.7 as it stands only if `wc -l -c` prints 2473 lines and 468523 bytes (the brief's figures); otherwise write the base again to `<apl>/logs/backlog-r2.base` and use that.
- **A file not named in section 1 and not written by you** (none at 16:53; your `arrival.log` is yours): write its name and last two lines in STATUS and `STOP Q7: the scratch folder is not as the earlier seat's STATUS says`.
- **`build.log`**: before you rest on it, confirm by your own read that it holds `exit=0` AND the line `Compiling coagent-app v0.0.1` (the brief's 4.5 void rule applies to it as written, with `app2` as the next bullet defines it).
- **`app2` and `root2` (one meaning each).** `<apl>/app2` is the ONE new empty target for the app, made at most once in this lane, for either cause: 4.5's void build log, or a re-run of a CUT app step failing with an error that names a corrupt or locked file under `<apl>/app`. Once made, it is used for every later app run (the build run again into it first, then clippy, test and the pin run). `<apl>/root2` is the same for the root build and `<apl>/root` (and the test's `COAGENT_TEST_BIN_DIR` becomes `<apl>/root2/debug`). A second cause to make either is `STOP Q4`. Say in STATUS when and why either was made.
- **4.6's registry `ls`** has no log of its own (STATUS records it beside `pinver.log`): make it again, light, in its own log before `pin.log`.
- Expected by the second reader's read at 16:53 (confirm each): WHOLE `fault`, `metadata`, `lockdiff`, `lockcmp2`, `denyhelp`, `deny`, `pinver`, `build`; ABSENT `clippy`, `root`, `test`, `pin`; no step log CUT.

**C. Go on with the brief** from the first step that is not WHOLE, in the brief's order: 4.5 (clippy, root build, test, each under the slot rule; the left-over step after the test run), 4.6 (`pin.log`), 4.7, 4.8, F1, READY. Before 4.8, confirm once more that the lock's `shasum -a 256` is the value of step A 4.

## 4. Outcomes of step A (one sentence each)
| read | outcome | what you do |
|---|---|---|
| A1 to A5 | every line as named | Write them in STATUS under `## ADDENDUM-1 (the seat ended at 16:44; a new seat goes on)` and go to A6. |
| A1 | main is another SHA, or an `app-lock` line is printed | Write the lines and `STOP Q1`, changing nothing. |
| A2, A3, A4 | HEAD is not that SHA, the upstream read succeeds, the status prints anything else (nothing at all included), or the checksum differs | Write the lines and `STOP Q7: the worktree is not as the earlier seat's STATUS says`, changing nothing (no checkout, no reset, no second `cargo metadata`). |
| A5 | a link missing, or `rustc -V` or `node` not as recorded | Write the lines and `STOP Q1`, changing nothing. |
| A6 | no pid listed | Write the listing and go to B. |
| A6 | only `coagentd` or `coagent` pids listed, each gone after its `TERM` | Quote both listings and go to B. |
| A6 | only `coagentd` or `coagent` pids listed, one still listed after its `TERM` | Quote both listings and go to B (the check decides), as the brief's left-over row says. |
| A6 | any other pid listed (a `cargo` or `rustc` included) | Quote the listing and `STOP Q7: a program of the earlier seat still runs`, stopping nothing and running nothing. |

**Outcomes of step B (one sentence each)**
| file | outcome | what you do |
|---|---|---|
| a step log | WHOLE, and the step's row in 4.9 is a pass (for `build.log`: `exit=0` AND the `Compiling coagent-app v0.0.1` line) | It stands and is not repeated; go on. |
| a step log | WHOLE, and the step's row in 4.9 is a STOP | Write that STOP as the row says. |
| a step log | CUT | Run the step again into `<name>-r2.log` as step B says, and judge the re-run by the step's own row, save the one case of the next row. |
| a CUT step's re-run | fails with an error naming a corrupt or locked file under its target folder | Make `app2` or `root2` as step B defines it and run the step once more there (a second cause to make either: `STOP Q4`). |
| a step of section 4 | ABSENT | Do it as the brief says, when its turn comes in step C. |
| `build.log` | WHOLE with `exit=0` but no `Compiling coagent-app v0.0.1` line | The brief's 4.5 void row: run it again into `app2`. |
| `item0.log`, `lockcmp.log`, an `after-` or `slot-` file, a data file | as named in step B | Write it in the table without a class and repeat nothing. |
| a file not named in section 1 and not yours | any | Write its name and last two lines and `STOP Q7: the scratch folder is not as the earlier seat's STATUS says`. |

`Q7` is a new STOP label for this addendum, with the three causes named above (the worktree, a program still running, the scratch folder); each fires once per cause, as the brief's labels do. Every other STOP label is the brief's.

## 5. STATUS
Keep the earlier seat's STATUS text as it is and append to it; never rewrite a line of it. Your first appended lines: the heading named in section 4's first row, one sentence that you are a new seat going on under ADDENDUM-1, then step A's lines and step B's table. The last line of STATUS keeps the brief's three forms.

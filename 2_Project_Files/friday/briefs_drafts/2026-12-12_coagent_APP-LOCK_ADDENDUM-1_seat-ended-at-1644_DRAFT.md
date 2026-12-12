From Friday (laptop coordinator), 2026-12-12, sent <HH:MM> AEDT. ADDENDUM-1 to the brief `2026-12-12_coagent_APP-LOCK_brief.md` (same folder as this file). For a NEW seat, APP-LOCK, on Opus, with no memory, that CONTINUES the lane an earlier seat of the same name began today. READ THIS WHOLE, then the brief whole (its last two sections first), then your STATUS file whole. The brief binds you as written except where this file says "replaced".

## 1. The fact (the coordinator's reads; confirm each by your own)
- The terminal session that held every seat on this Mac ended between 16:43:39 and 16:44:36 AEDT today, and the earlier APP-LOCK seat ended with it. How it ended is not established. Nothing you did caused it.
- One full process listing at 16:48 showed no `cargo` and no `rustc` process on the machine.
- The earlier seat's STATUS (`/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_APP_LOCK.md`) was last written 16:39:26; its last line reads `IN PROGRESS: clippy waiting for a slot at 16:39:26 (loads 3.08 8.67, heavy count 0)`.
- Its scratch folder is `<apl>` = `/private/tmp/apl-259b05`. At 16:52 `<apl>/logs` held, among others, `item0.log`, `fault.log`, `metadata.log`, `lockdiff.log`, `lockcmp2.log`, `deny.log`, `pinver.log`, `build.log` (its last three lines: a `Finished` line, `exit=0`, `2026-12-12 16:12:24 AEDT`) and `slot-clippy.log`; it held NO `clippy.log`, `root.log`, `test.log` or `pin.log`.
- At 16:52: `git -C '<wt>' rev-parse HEAD` printed `7034b233cfd781eec5802c97550e67fd95d0bacb`; `shasum -a 256` of `<wt>/apps/desktop/Cargo.lock` printed `39dcf3b18daf7835ec5e73137f1242b12026c11dadbfe50e599f713dad1987e2`, the value STATUS section 4.3 records; `ls-remote origin` at 16:50 listed main at `7034b233cfd781eec5802c97550e67fd95d0bacb` and no `app-lock` branch; `heavy_runs.sh` printed 0.
- NOT read by the coordinator: whether `build.log` holds the line `Compiling coagent-app`; the worktree's `status --porcelain`; the contents of any log but the three lines quoted above.

## 2. What is replaced in the brief, for you
- **4.0 step 2 and section 6 "Where" are DONE and are NOT repeated.** The worktree `<wt>` and the scratch folder `<apl>` = `/private/tmp/apl-259b05` exist and are yours. You cut no worktree and make no new scratch folder. The 4.9 row "4.0 | … `app-lock` exists … as a worktree → `STOP Q1`" is replaced by step A below. An `app-lock` branch ON ORIGIN is still `STOP Q1`.
- **The PARALLEL SEATS section** is replaced by: the four check seats named there ended at the same moment and are being launched again by the coordinator; expect waits under the slot rule; you touch none of their folders, worktrees or processes.
- Nothing else is replaced. The slot rule, the disk floors, the start form, the logs form, the file-name rule, the Never list, the outcome rows of 4.9 and F1 stand as written.

## 3. What you do, in this order
**A. State on arrival** (log `<apl>/logs/arrival.log`, in the brief's log form; quote each line in STATUS):
1. `git -C '<repo>' ls-remote origin refs/heads/main refs/heads/app-lock` prints `7034b233cfd781eec5802c97550e67fd95d0bacb	refs/heads/main` and no `app-lock` line.
2. `git -C '<wt>' rev-parse HEAD` prints `7034b233cfd781eec5802c97550e67fd95d0bacb`; `git -C '<wt>' rev-parse --abbrev-ref app-lock@{upstream}` fails (quote its error).
3. `git --no-optional-locks -C '<wt>' status --porcelain` prints exactly ` M apps/desktop/Cargo.lock`.
4. `shasum -a 256 '<wt>/apps/desktop/Cargo.lock'` prints the value STATUS section 4.3 records.
5. `ls -la '/private/tmp/apl-259b05/tools'` lists the three links `cargo`, `rustup`, `tauri-kit`; `rustc -V` through the start form and `/usr/bin/which node` print what STATUS section 4.0 records.
6. The brief's left-over listing (`/bin/ps -axo pid=,command= | /usr/bin/grep -F '/private/tmp/apl-259b05/'`, the grep line and the shell line running it excepted), quoted. A pid it names is a program the earlier seat left: stop it with `/bin/kill -TERM <pid>` by number and list again, both quoted, as the brief's left-over rule says.

**B. Sort every step of section 4 by its log** (write the table in STATUS: step, log name, WHOLE / CUT / ABSENT, its `exit=` line):
- WHOLE = the log's last two lines are an `exit=<n>` line and a date line in the brief's form. A WHOLE log stands as the earlier seat's run; you do not repeat it. Its result is read from the log, never from STATUS alone, and judged by the brief's own outcome row for that step (a WHOLE log with an exit that the row calls a STOP is that STOP).
- CUT = the log exists without those two closing lines. A CUT run is VOID: run that step again from its start, under the slot rule, into a log named `<name>-r2.log`, and say in STATUS that the first run was cut when the seat ended. For a CUT heavy run, its cargo target folder is kept and reused (cargo completes an interrupted build); if the re-run fails with an error that names a corrupt or locked file under the target folder, run it once more into a new empty target (`/private/tmp/apl-259b05/app2` for the app, `/private/tmp/apl-259b05/root2` for the root build), used from then on, and say so; a failure there is the step's own outcome row.
- ABSENT = no log. The step was not begun: do it as the brief says.
- `build.log`: before you rest on it, confirm by your own read that it holds `exit=0` AND the line `Compiling coagent-app v0.0.1` (the brief's 4.5 void rule applies to it as written).
- `lockcmp.log` is the earlier seat's void first helper run (STATUS 4.4 says why); `lockcmp2.log` is the good one. Leave both.
- STATUS records `deny.log` and `pinver.log` as read early, beside the build. They stand if WHOLE.

**C. Go on with the brief** from the first step that is not WHOLE, in the brief's order: 4.5 (clippy, root build, test, each under the slot rule; the left-over step after the test run), 4.6 (`pin.log`), 4.7, 4.8, F1, READY. Before 4.8, confirm once more that the lock's `shasum -a 256` is the value of step A 4.

## 4. Outcomes of step A (one sentence each)
| read | outcome | what you do |
|---|---|---|
| A1 to A5 | every line as named | Write them in STATUS under `## ADDENDUM-1 (the seat ended at 16:44; a new seat goes on)` and go to B. |
| A1 | main is another SHA, or an `app-lock` line is printed | Write the lines and `STOP Q1`, changing nothing. |
| A2, A3, A4 | HEAD is not that SHA, the upstream read succeeds, the status prints anything else (nothing at all included), or the checksum differs | Write the lines and `STOP Q7: the worktree is not as the earlier seat's STATUS says`, changing nothing (no checkout, no reset, no second `cargo metadata`). |
| A5 | a link missing, or `rustc -V` or `node` not as recorded | Write the lines and `STOP Q1`, changing nothing. |
| A6 | no pid listed | Write the listing and go on. |
| A6 | a pid listed and gone after its `TERM` | Quote both listings and go on. |
| A6 | a pid still listed after its `TERM` | Quote both listings and go on (the check decides), as the brief's left-over row says. |

`Q7` is a new STOP label for this addendum; it fires once. Every other STOP label is the brief's.

## 5. STATUS
Keep the earlier seat's STATUS text as it is and append to it; never rewrite a line of it. Your first appended lines: the heading named in section 4's first row, one sentence that you are a new seat going on under ADDENDUM-1, then step A's lines and step B's table. The last line of STATUS keeps the brief's three forms.

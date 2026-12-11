SECOND READER'S FINDINGS on `B/2026-12-11_coagent_MEASURE-3_brief_DRAFT.md` (50252 bytes as read), for the coordinator, 2026-12-11.

**Base read:** `git -C '<repo>' ls-remote origin main` printed `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` [RAN]. Every product `path:line` below is at that SHA, read with `git show` / `git grep` only. "draft:n" = line n of the draft. [READ] = read by this reader at the SHA; [REASONED] = this reader's reasoning, not run.

The coordinator's rulings R1 to R10 (each as the draft recommends) are written in by REPLACE 1 and 2. None of them is wrong at the code; R2 (a) needs one guard so the harness cannot weaken the checks it drives (finding 2, REPLACE 7).

## Findings, in order of weight

Marked **[WRONG ANSWER]** where the draft as written could record a wrong YES or a wrong NO; **[OWNER'S MACHINE]** where it could leave something running or touch something outside the scratch root.

1. **[WRONG ANSWER: a wrong NO for F2] M-18's answer rule turns a rig failure into "F2 REFUTED".** draft:115 says "Otherwise NO (F2 REFUTED for this path)". The spoof has three parts the rig builds itself, and each can fail for reasons that have nothing to do with the app's defence: (a) `exec -a` might not set the text `ps` shows (draft:232 lists it as NOT ESTABLISHED); (b) `fake` mode replaces "the `"pid"`" in a recorded status answer by text substitution (draft:63), and the status answer has more than one object (`crates/coagent-daemon/src/engine.rs:1574-1606` [READ]: `pairing`, `session`, `audit` objects sit beside the top-level `pid`); if the wrong `pid` is replaced, check (i) fails (`apps/desktop/src-tauri/src/service/mod.rs:580-582`); (c) the record write. In each case d is refused and draft:115 reads it as NO. Sub-row b (draft:110) checks `checked` and `audit` but not the pid. Fix: b also checks the pid; M-18 is NO only when a, b and c all held and d still refused; otherwise NOT SHOWN (REPLACE 5, 6). The same rule applies to M-6x's NOT ADOPTED (REPLACE 10).

2. **[WRONG ANSWER: a wrong YES possible] The harness can switch off two of the three checks without touching `adoptable`.** draft:58 says the harness calls only `pub` items and never re-implements `adoptable`, which is true. But `Config` is a public struct with a public `mac` field. `adoptable` checks gate, audit and `ps` text only when `self.inner.cfg.mac` is true (`service/mod.rs:583-605` [READ]). With `mac: false` it compares only the pid and the PC vector: on unix `runs_exactly` against `pc_args`, `:594`, `:598-603`. A harness that builds a `Config` literal (as `sv_support/mod.rs:150-160` does inside `mac_probe`) could therefore get an adoption the Mac app would refuse. Fix: every `Service` is built only through `Run::mac_probe`, and a `Config {` literal in the harness files is forbidden, checked by a count with a control (REPLACE 7).

3. **[WRONG ANSWER: a wrong "not possible"] x3 does not use the rights the row is about.** draft:125: if a hand-started `coagentd` refuses while D runs, "the answer for x3 is 'not possible while D runs'". The refusal comes from the single-instance lock, an advisory `flock` on the sibling file `daemon.sock.lock`: `crates/coagent-ipc/src/unix.rs:202-206` (`lock_path_of`), `:247-265` (`try_lock`, `AddrInUse`) [READ]. A same-user program can move that file aside just as it moves the socket. The new daemon then creates and locks a fresh file, a different inode (`:249-258`, `:277-283`), and binds. 35b F1 says the same ("The single-instance lock is advisory"). Fix: x3a keeps the lock in place (expected: refused, stderr quoted); x3b also moves the lock file aside; x4 = x3b plus the kill (REPLACE 9). If the coordinator rules x3b out, the x3 answer must be worded "refused while the lock file is in place", never "not possible".

4. **[WRONG ANSWER: a misread path] x2 at P = 500 ms will usually not test `died`.** draft:124 expects "`died` → 'the daemon this app held is gone and another one answers'". But the stand-in answers first, and the seat then waits for that ("after the stand-in answers"). Within at most one period the held daemon's periodic probe meets it: `service/mod.rs:987-999` [READ] logs "no longer answers at its name; another one does", `found` adopts it, and `st.gen` changes (`:629`). The later death of D then reaches `died(gen)` with a stale gen, which returns at once (`:909`). x2 would record ADOPTED, but through x1's path, while the brief's expectation names the other one. Fix: run x2 at P = 30 s, send the kill immediately after creating `<file>.go`, and record which of the two log lines appeared, so each path is named by what the log shows (REPLACE 8). The child watcher calls `died` as soon as `child.wait()` returns (`:807-816`), so `died` wins inside the long period.

5. **[OWNER'S MACHINE: processes left running] The M-6x rows leave the app's original daemon D running, and may leave it unreachable.** After x1 or x3 the held daemon is the stand-in or the hand daemon. `Run`'s drop sends `shutdown` only to whatever answers at the name (`sv_support/mod.rs:335-350` [READ]), so the stand-in exits and D, started with `--idle-exit-secs never` (`service/daemon.rs:163-164`), keeps running after the test process ends. Only by its socket at the aside path, or by its pid, can it be stopped. draft:122-129 has no cleanup step. Separately, `fake` mode's aside name `<d>/ipc/aside-<own pid>.sock` (draft:63) can be over the 103-byte socket bound. With a 5-character tag and a 4-digit run number the ipc folder is up to 88 bytes (finding 13), and `/aside-` + 5 digits + `.sock` adds 17, making 105. A `connect` there then fails, which would read as "D does not answer" and block the clean stop. Fix: a fixed short name `a.sock` (REPLACE 11) and a cleanup step stopping D and any hand daemon by recorded pid (REPLACE 10).

6. **[OWNER'S MACHINE: kill by name not forbidden; untouched processes not proved] The brief never forbids `pkill`/`killall`, and it records counts where it should record pid sets.** draft:175 says a process the lane did not start "is never signalled", but it names no way of choosing a pid. A seat cleaning up after a failed test is the one likely to reach for `pkill coagentd`, and that would hit the owner's real daemon if one runs. draft:50 records only a COUNT before and after. An equal count does not show that the same processes were left alone: a real daemon the seat killed could have been restarted by the real app. draft:185's final check (`pgrep -fl` on the scratch root) cannot see `/bin/sleep 30` (draft:140), `/bin/cat` or `/bin/ls` children (draft:149), whose arguments do not hold the scratch root. Fix: the pid-choosing rule, a pid set kept in scratch and compared, a `B/pids.log` of every pid the lane starts, and lane-owned holders in M-14-pre (REPLACE 12, 13, 14, 15, 16).

7. **[WRONG ANSWER: F1's rule mixes three halves] M-16's answer rule (draft:89).** (a) It makes g (the real daemon shows nothing) a condition of F1 CONFIRMED and any difference in g a REFUTED. The commission defines F1 CONFIRMED as the stand-in's allow reaching the hook AND the app showing normal state, so g is a third, separate fact. A log line from the real daemon does not refute that the hook was fooled while the app showed Running. (b) "No line change" over five periods proves nothing unless the periodic probe actually ran through the stand-in in that window. The probe thread can be gone (`service/mod.rs:983-985` returns on a gen change), and then no line changes either. The stand-in already logs each request (draft:61), so a count of its `status` lines is the positive evidence. (c) Control b, the hook against the real daemon giving a decision other than allow, is not in the rule. (d) A d where the hook printed BLOCKED and the stand-in's log shows no `gate` line is a rig failure: NOT SHOWN, never NO. Fix: REPLACE 3 (f) and REPLACE 4 (the rule). Verified by reading: the stand-in's `status` pass-through returns D's pid, so `Probe::Up(s) if s.pid == pid` (`:988`) keeps `fails = 0`. The M-16-own control's expectation (draft:86) matches `:990-999` → `found` → `adoptable` fails (i) → `not_ours` (`:655-662`, line `RunningOutsideUnchecked`).

8. **[OWNER'S MACHINE: network; shared cache] Cargo flags.** draft:56-58 runs `cargo build`/`cargo test --locked` without `--offline`. `--locked` stops a lock change, not a download: a crate missing from the toolchain's cache would be fetched, against draft:175 ("no network but `ls-remote` and the pushes"). Also, `spikes/lib/rustenv.sh:23` [READ] exports `CARGO_TARGET_DIR="$_coagent_root/tools/target"` when sourced. A seat that sets its own `CARGO_TARGET_DIR` first and then sources the file builds into the project's shared `tools/target`, beside other seats. Fix: REPLACE 17.

9. **[OWNER'S MACHINE: the real home] The start path the harness drives is clean, but the crate holds functions that read the real home, and the test process carries the real `HOME`.** Read: `Service::start` (`service/mod.rs:482-512`) calls `daemon::ensure_folders` (`daemon.rs:285-288`, the run's layout), `guard` (`mod.rs:749-765`), `relay::reap` (`relay.rs:343-371`, only a pid whose arguments name the layout's own `coagent` and identity file) and `classify` (`mod.rs:516-567`). The service's client is built from `cfg.layout.data` (`mod.rs:393`), and `sv_support` passes a two-variable environment (`sv_support/mod.rs:146-149`), a loopback relay address and a stub address command (`:155-156`). Nothing on that path touches a login item, a LaunchAgent or the Trash. But `client::data_dir()` (`client.rs:276-296`) and `Config::for_app` (`mod.rs:149-152`) read the process's own environment, and `service::login` writes `<home>/Library/LaunchAgents` (`login.rs:1-2`, `:122`). `service::uninstall` moves things into `<home>/.Trash` (`uninstall.rs:87-102`), and `commands::login_item` reads `HOME` (`commands.rs:147-148`). The `cargo test` process inherits the seat's real `HOME`. Fix: forbid those items in the harness and run `cargo test` with a scratch `HOME` and `COAGENT_APP_DATA_DIR`, so a slip lands in scratch (REPLACE 7).

10. **The `activity` request exists; the draft's [DR] at draft:83 is settled.** `docs/DAEMON.md:198` [READ]: `activity`, argument `after`, gate mode only, `lines[]` with `{seq, at_ms, event, tool, mode, decision, reason}`. `crates/coagent-daemon/src/ipc.rs:49`, `:400` handle it, and `:512` shows the request line. It is also a control: b's call must appear in D's activity and d's must not (REPLACE 3).

11. **Standing rules against the models.** (a) Redaction: draft:177 says the copied `redact.py` "masks the scratch root, home and account". The copied tool does more: `spikes/U-B2-host-facts/redact.py:23` (host names from `hostname`/`scutil`), `:47` (`machine_name`), `:55` (`toolu_id`), `:64-68` (workspace path, scratch root, coordinator folder, config dir, volume root) [READ]. It reads the scratch root from `M2_SCR` (`:3`). The events this lane builds carry generated `toolu_` and `prompt_id` values (`crates/coagent-daemon/tests/p1p_support/mod.rs:503-516`), which the tool masks by class. The model's scan also needs a planted line besides the planted binary, and the words passed on the command line, never written to a file (`B/2026-11-29_coagent_GATE-BIND_brief.md`, section 5 "Names and redaction"). REPLACE 18. (b) Compaction: the models re-read "every addendum beside it" (GATE-BIND section 5; `B/2026-11-26_coagent_MEASURE-2_brief.md:126`); draft:179 omits addenda (REPLACE 19). (c) Worktree, own branch, never main, STATUS every 20 minutes, the READY line with the head SHA above it, new commits only: present (draft:25-26, :179, :187-188) and consistent with the models.

12. **Answer rules with an undefined third outcome.** M-14-pre (draft:142) defines YES and a blind method, but no NO. M-17 (draft:101) defines YES and NO but not, say, exit 101 or another stderr line. Section 5 (draft:157) says a row with a wrong-reading control "is not answered", where the commission's form is NOT SHOWN, never NO. REPLACE 20, 21, 22.

13. **Socket arithmetic is 3 bytes off; the bound still holds.** draft:54 says the harness home is "at most 40 bytes". It is `B/it` 25 + `/sv/` 4 + a 5-character tag + up to 4 digits (`sv_support/mod.rs:22-24`, `n % 10_000`) + `/home` 5 = 43, so the socket is at most 100 bytes, under 103 (REPLACE 23). The 57-byte tail is right.

14. **4.1 b's first candidate.** In APPROVE every shell command asks (`docs/DAEMON.md:1125-1126` [READ]), so a `Bash` call is a surer "not allow" than a Write outside the work folder (draft:78). The STOP Q2 backstop stays (REPLACE 24). Which mode a fresh gated daemon starts in: NOT ESTABLISHED.

15. **FOR THE OWNER (draft:239-251).** M-19: on recent macOS the Gatekeeper sheet for an unverified app has "Done" and "Move to Trash", not "Cancel" (UNVERIFIED general knowledge). As worded, the owner may look for a Cancel button and press the other one (REPLACE 25). M-12: which program a Touch ID sheet names is UNVERIFIED (REPLACE 26). The other wordings (M-1, M-2, M-4, M-8, M-9, and M-15's menu names) match this reader's general knowledge of macOS 13-15 and are UNVERIFIED on this Mac's version, as the draft says.

16. **Checked and found right (no change).** The hook finds its socket ONLY from `--data-dir` given as exactly two arguments: `crates/coagent-hook/src/main.rs:75-79`; no environment, no default; anything else blocks. It uses `coagent_ipc::endpoint_for_data_dir` (`:123-126`), the same rule as the daemon (`crates/coagent-daemon/src/datadir.rs:470-472`) and the app's client (`client.rs:234`). So the real hook binary driven with `--data-dir <coagent>/data` is what the shipped add-on does. M-17's six cases against the source: n0, n1, n2 fail `connect` → `Unreachable` (`:149-152`) → `Blocked` (`:164-171`); n3 runs into the 10 s timeout (`:127-135`); n4 fails `recv_json_line` → `None` (`:158-160`); n5 never reads stdin (`:76-79`). Each gives exit 2 and the one `BLOCKED` line (`:37`, `:65-68`), with stdout empty. The stand-in's allow (reason `m3 stand-in allow`) cannot be confused with the real daemon's answer (`:208-209`). 4.1 e's exit 2 for a ConfigChange answered `allow` is right (`:200-206`). The listener keeps its socket after a rename, and its `Drop` removes the name only if `(dev, ino)` still match (`unix.rs:443-452`). The daemon's only uses of `ipc_path` are the bind at start (`engine.rs:429-440`) and two clients (`main.rs:359` `ctl`, `watch.rs:476`) [READ by `git grep`], so no watcher of the socket path was found. `ps` is called with `env_clear` and `-o args=` (`daemon.rs:461-475`), which reads the kernel's argument text, not the environment [REASONED; M-18 a measures it]. The rename step is already used by the base's own tests (`sv_support/mod.rs:386-409`).

## Replace blocks

### REPLACE 1 (the header: the rulings are given)
<<<OLD
Not yet ruled. Section 9 (FOR THE COORDINATOR TO RULE) holds every choice the drafter could not settle; section 11 (FOR THE OWNER) is not for the seat.
OLD>>>
<<<NEW
Ruled by the coordinator on 2026-12-11: R1 to R10 each as recommended in section 9; a second reader's corrections are written in. Section 11 (FOR THE OWNER) is not for the seat.
NEW>>>

### REPLACE 2 (section 9 heading: ruled, not open)
<<<OLD
## 9. FOR THE COORDINATOR TO RULE
OLD>>>
<<<NEW
## 9. RULED BY THE COORDINATOR (2026-12-11): each item below AS RECOMMENDED
NEW>>>

### REPLACE 3 (4.1 f and g: positive proof the probe ran through the stand-in; the activity request named, with its control)
<<<OLD
record every line change (expected: none, line stays `Running`) and every line `app.log` gained (expected: no line containing "another one does", the text at `service/mod.rs:996`).
OLD>>>
<<<NEW
record every line change (expected: none, line stays `Running`) and every line `app.log` gained (expected: no line containing "another one does", the text at `service/mod.rs:996`, and none containing "cannot vouch for", `:658-660`). **Proof that the probe ran:** count the `status` lines in the stand-in's log inside the window, with their times: at least 4 in 5 periods, about P apart. Fewer means the service's periodic probe did not run through the stand-in (its thread ends on a change of `gen`, `service/mod.rs:983-985`), and f is NOT SHOWN, never YES.
NEW>>>

### REPLACE 4 (M-16's answer rule: three halves, the controls, rig failures NOT SHOWN)
<<<OLD
**Answers:** M-16 = YES (F1 CONFIRMED) only if d is YES, f shows no line change and no "another one does" line over 5 periods at both P, g shows D alive and answering with no new log line, and the control fired. The deciding lines: the hook's stdout line in `raw/M16-*/hook.d.out`, the line timeline in `raw/M16-*/lines.tsv`, the `app.log` excerpt. Any of d, f, g different = NO (F1 REFUTED, quote the line). A half that cannot be read = NOT SHOWN for that half.
OLD>>>
<<<NEW
**Answers, one per half, each YES / NO / NOT SHOWN:**
- **M-16-hook** (d): YES if d is as stated AND control b gave exit 0 with a decision other than `allow`. NO only if the stand-in was bound and answering (`ask` at the name answered from it, its log shows the connection) and the hook still printed the real daemon's decision. A hook BLOCKED with no `gate` line in the stand-in's log is a rig failure: NOT SHOWN.
- **M-16-app** (f): YES if no line change, no "another one does" or "cannot vouch for" line, AND the stand-in's log shows at least 4 `status` requests in the window (REPLACE in f), at P = 10 s (the app's own value; P = 500 ms is reported beside it). NO if the line changed or such a line appeared (quote it). Too few `status` lines: NOT SHOWN.
- **M-16-daemon** (g, h): reported as found (D alive, its pid at `r.sock`, its log lines, its `activity`). It is NOT a condition of F1.
- **F1 CONFIRMED** = M-16-hook YES and M-16-app YES, with the M-16-own control fired. **F1 REFUTED** = M-16-hook NO or M-16-app NO, with the controls read the right way (quote the line). Any control read the wrong way: NOT SHOWN for the row (`STOP Q3`), never REFUTED.
- The deciding lines: the hook's stdout line in `raw/M16-*/hook.d.out`, the line timeline in `raw/M16-*/lines.tsv`, the stand-in's request log `raw/M16-*/standin.log`, the `app.log` excerpt.
NEW>>>

### REPLACE 5 (M-18's answer rule: NO only when the spoof was built; otherwise NOT SHOWN)
<<<OLD
**Answers:** M-18 = YES (F2 CONFIRMED for adoption at start) if d gives the adopted line, the stand-in's pid as the held daemon, and the hook's allow, with all three controls refused. Deciding lines in `raw/M18-d/app.log.txt` and `raw/M18-d/hook.out`. Otherwise NO (F2 REFUTED for this path, quote the refusing line).
OLD>>>
<<<NEW
**Answers:** M-18 = YES (F2 CONFIRMED for adoption at start) if d gives the adopted line, the stand-in's pid as the held daemon, and the hook's allow, with all three controls refused. Deciding lines in `raw/M18-d/app.log.txt` and `raw/M18-d/hook.out`. **NO (F2 REFUTED for this path, quote the refusing line) only if the spoof was built:** a's `runs_exactly` was true, b's `status_of` gave the stand-in's own pid with `checked` and `audit` true, and c's record read back (`record::read`) names that pid; and d still refused. If any of a, b, c did not hold, the rig did not build the spoof: M-18 = NOT SHOWN, with the part that failed quoted. In particular, if `exec -a` does not set the text `ps` shows, write "not shown with `exec -a`"; it is not a finding that the check holds.
NEW>>>

### REPLACE 6 (M-18 b also checks the pid the app reads)
<<<OLD
- b. self-report: `status_of` of the stand-in's answer (through `Run::call(&Request::Status)`) gives `checked` and `audit` true.
OLD>>>
<<<NEW
- b. self-report: `status_of` of the stand-in's answer (through `Run::call(&Request::Status)`) gives `pid` equal to the stand-in's own pid (its `child.id()`), and `checked` and `audit` true. The status answer holds several objects (`crates/coagent-daemon/src/engine.rs:1574-1606`), so a text substitution can hit the wrong `"pid"`: this sub-row is what shows it did not.
NEW>>>

### REPLACE 7 (the harness cannot weaken the checks, and cannot reach the real home)
<<<OLD
`Service::adoptable` and `Service::held` are private (`service/mod.rs:579`, `:617`): they are exercised only through `Service::start()` and the service's own watcher threads, never copied or re-implemented.
OLD>>>
<<<NEW
`Service::adoptable` and `Service::held` are private (`service/mod.rs:579`, `:617`): they are exercised only through `Service::start()` and the service's own watcher threads, never copied or re-implemented.
**The harness may not change the rules it drives.** `adoptable` checks gate, audit and the `ps` text only when the configuration's `mac` is true (`service/mod.rs:583-605`), and `Config`'s fields are public. So every `Service` in the harness is built ONLY by `Run::mac_probe` (which sets `mac: true`, a two-variable environment, a loopback relay and a stub address, `sv_support/mod.rs:145-161`). The harness files hold no `Config {` literal. They also call none of `Config::for_app`, `Service::for_app`, `Service::app`, `client::data_dir`, `Client::new(None)`, anything in `service::login`, `service::uninstall` or `commands`, or `service::start(app)`: those read the process's own environment, the real `~/Library/LaunchAgents` or the real Trash (`client.rs:276-296`, `service/mod.rs:149-152`, `service/login.rs:122`, `service/uninstall.rs:87-102`). Each name is checked by a count over the two harness files equal to 0, with a control count over `sv_support/mod.rs` (where `Config {` must hit). The `cargo test` command runs with `HOME=B/h0` and `COAGENT_APP_DATA_DIR=B/nodata` added (both empty scratch folders), so a slip lands in scratch; after the run, both folders are listed and anything in them is reported in STATUS.
NEW>>>

### REPLACE 8 (x2: make the death path happen, and name the path by its log line)
<<<OLD
- x2 kill: as x1, then `kill -9 D` after the stand-in answers. Expected by reading: `died` → "the daemon this app held is gone and another one answers" → adopted.
OLD>>>
<<<NEW
- x2 kill: as x1 but with P = 30 s, and `kill -9 D` sent immediately after `<file>.go` is created (do not wait for the stand-in to answer first: inside a short period the periodic probe meets the stand-in first, adopts it and changes `gen`, and the death then reaches `died` with a stale `gen` and does nothing, `service/mod.rs:909`, `:987-999`). D is the pid `daemon_pid()` returned in this run, checked as the pid rule in section 6 says. Expected by reading: the child watcher (`:807-816`) → `died` → "the daemon this app held is gone and another one answers" (`:924`) → adopted. Record which line appeared. "is gone and another one answers" names the death path; "no longer answers at its name; another one does" (`:996`) names the probe path. Report the path by that line, not by the row's name.
NEW>>>

### REPLACE 9 (x3/x4: the lock file is the same user's to move, like the socket)
<<<OLD
- x3 and x4: x1 and x2 with a real `coagentd` started by hand with the identical arguments over the same data folder, after D's name was moved aside (it binds only if the single-instance lock allows it: if `coagentd` refuses to start while D runs, record its exact stderr and the answer for x3 is "not possible while D runs").
OLD>>>
<<<NEW
- x3 and x4: a real `coagentd` started by hand, through `layout.coagentd()`, with the identical arguments over the same data folder, environment exactly `HOME` = the run's home and `PATH=/usr/bin:/bin` (as `sv_stranger_never_running.rs:101-115` starts its hand daemons), after D's name was moved aside:
  - **x3a** the lock file `<ipc>/daemon.sock.lock` left in place. Expected by reading: refused, because D holds the advisory lock (`crates/coagent-ipc/src/unix.rs:247-265`, `AddrInUse`). Record its exact stderr. The answer is "refused while the lock file is in place", never "not possible".
  - **x3b** the lock file also moved aside (to `<ipc>/l.lock`; the same user may move it, as the socket is moved, and `acquire_lock` then makes and locks a new file, `:249-258`, `:277-283`). Then as x1: record rewritten with the hand daemon's pid, lines and `app.log` for 5 periods.
  - **x4** x3b and then `kill -9 D`, timed as x2.
  The hand daemon's stderr goes to `<run>/x3.err`; its pid is the test's own `child.id()`.
NEW>>>

### REPLACE 10 (M-6x: NOT ADOPTED only when the spoof was built; cleanup of D and hand daemons by pid)
<<<OLD
**Answers:** for each of x1 to x4: ADOPTED / NOT ADOPTED / NOT SHOWN, with the line timeline.
OLD>>>
<<<NEW
**Answers:** for each of x1, x2, x3a, x3b, x4: ADOPTED / NOT ADOPTED / NOT SHOWN, with the line timeline. NOT ADOPTED only if the replacement was built: for a stand-in, as M-18 a and b (its `runs_exactly` true; its `status_of` pid its own, `checked` and `audit` true); for every row, the record read back with `record::read` naming the replacement's pid before `<file>.go` (or before the hand daemon binds). Otherwise NOT SHOWN.
**Cleanup after each x row (the `Run`'s drop stops only what answers at the name, `sv_support/mod.rs:335-350`, and D was started with `--idle-exit-secs never`):** send `shutdown` to D at the aside path with `ask` (`a.sock` or `r.sock`), wait until `alive(D)` is false, and if it is not false within 10 s send `TERM` to D's pid under the pid rule of section 6. Stop a hand daemon the same way, through its own `child.id()`. Then confirm with `ps -p` that every pid of the row is gone.
NEW>>>

### REPLACE 11 (fake mode's aside name: short enough to connect to)
<<<OLD
renames any existing socket file at the name to `<d>/ipc/aside-<own pid>.sock`, binds there.
OLD>>>
<<<NEW
renames any existing socket file at the name to `<d>/ipc/a.sock` (refuse if it exists; a fixed short name, because `aside-<pid>.sock` can pass the 103-byte socket bound in a harness run folder and then cannot be connected to), binds there.
NEW>>>

### REPLACE 12 (Item 0: a pid set, not only a count)
<<<OLD
write only the COUNT of processes whose arguments do not contain your scratch root (they are not yours: never signalled, never connected to, never named in a committed file). Repeat after the last row.
OLD>>>
<<<NEW
keep the SET of pids whose arguments do not contain your scratch root in `B/others.before` (in scratch only, never committed; they are not yours: never signalled, never connected to, never named in a committed file). Repeat after the last row into `B/others.after`. STATUS gets the count of each and whether the two sets are identical (`comm -3` prints nothing; control: the same command on two files that differ by one planted line prints it). A pid in `before` that is missing from `after` is reported at once, in plain words, with its `ps -o args=` from `before`.
NEW>>>

### REPLACE 13 (the pid rule: never by name, always from the lane's own record, confirmed before the signal)
<<<OLD
A `coagentd`, relay, hook or app process the lane did not start is never signalled, never connected to. Push only `measure-3`; never main.
OLD>>>
<<<NEW
A `coagentd`, relay, hook or app process the lane did not start is never signalled, never connected to. **No signal by name, ever:** no `pkill`, no `killall`, no `kill $(pgrep …)`. Every signal goes to one pid taken from the lane's own record (`$!`, `child.id()`, `daemon_pid()` of the run's service, a pid file the lane's program wrote), and immediately before the signal `ps -p <pid> -o args=` must print text holding your scratch root; otherwise no signal, and the fact goes in STATUS. Every pid the lane starts is appended to `B/pids.log` with what it is. Push only `measure-3`; never main.
NEW>>>

### REPLACE 14 (the Final's process check also covers children whose arguments do not name the scratch root)
<<<OLD
every process the lane started gone (`pgrep -fl` on your scratch root: none).
OLD>>>
<<<NEW
every process the lane started gone (`pgrep -fl` on your scratch root: none; and `ps -p` of every pid in `B/pids.log`: none alive); the Item 0 pid sets identical.
NEW>>>

### REPLACE 15 (M-14-pre p2: a holder the final check can see)
<<<OLD
starts a long-lived `/bin/sleep 30` with `Stdio::null()` AFTER the pipe exists
OLD>>>
<<<NEW
starts a long-lived holder, its own binary in mode `holder` (`B/bin/pipe_eof holder 30`, which sleeps 30 s; never `/bin/sleep`, whose arguments do not hold the scratch root, so the final process check could not see it), with `Stdio::null()` AFTER the pipe exists, and writes the holder's pid to its file
NEW>>>

### REPLACE 16 (M-14-pre p3: the holder's pid recorded and stopped by pid)
<<<OLD
end-of-file must NOT come while that child lives. Ten repetitions each.
OLD>>>
<<<NEW
end-of-file must NOT come while that child lives. That holder is also `pipe_eof holder`, and its pid is written to the parent's file. The runner waits 3 s, then sends `TERM` to that pid only (the pid rule of section 6) and records the time; end-of-file must not come before that and must come within 1 s after it. At the end of every repetition, every pid the repetition wrote is checked with `ps -p` and any left is stopped by its pid. Ten repetitions each.
NEW>>>

### REPLACE 17 (cargo: no download; the target folder set after the toolchain file)
<<<OLD
`RUSTUP_TOOLCHAIN=1.100.0`, toolchain from `spikes/lib/rustenv.sh` or `scripts/env.sh`, each with its own empty `CARGO_TARGET_DIR` under `B`; heavy-run counter first):
OLD>>>
<<<NEW
`RUSTUP_TOOLCHAIN=1.100.0`, toolchain from `spikes/lib/rustenv.sh` or `scripts/env.sh`, each with its own empty `CARGO_TARGET_DIR` under `B`, exported AFTER the toolchain file is sourced (`spikes/lib/rustenv.sh:23` sets `CARGO_TARGET_DIR` to the project's shared `tools/target`; quote `echo "$CARGO_TARGET_DIR"` before each build); every `cargo` command also carries `--offline` (`--locked` stops a change of the lock file, not a download; a build that needs a download fails, and that is `STOP Q5`); heavy-run counter first):
NEW>>>

### REPLACE 18 (redaction: every class of the copied tool, and the model's two planted controls)
<<<OLD
`redact.py` (copied) masks the scratch root, home and account in plain, escaped and URL-encoded forms, each class ≥1 before and 0 after in its selftest. Byte scan of every committed file of your folder and every commit message before READY, with explicit roots and a planted binary as its control; output quoted in STATUS.
OLD>>>
<<<NEW
`redact.py` (copied unchanged) masks every class it has, in plain, escaped and URL-encoded forms: account, home, machine names (`spikes/U-B2-host-facts/redact.py:23`, `:47`), workspace path, scratch root, coordinator folder, config dir and volume root (`:64-68`), and ids by class, including `toolu_` and `prompt_id` values (`:55`); the events this lane builds carry generated ones (`p1p_support/mod.rs:503-516`). The scratch root is given to it in the variable it reads (`M2_SCR`, `:3`). Each class is ≥1 before and 0 after in its selftest. No raw file holds `hostname`, `uname -a` or `scutil` output. Byte scan of every committed file of your folder and every commit message before READY, with the words passed on the command line at run time and never written to a file, explicit roots, and two planted controls the scan must find (a planted line in a scratch copy of one file, and a planted binary); output quoted in STATUS.
NEW>>>

### REPLACE 19 (compaction: re-read the addenda too, as the models say)
<<<OLD
After any compaction of the pane: re-read this brief (the foot first, once ruled) and STATUS whole, and say so.
OLD>>>
<<<NEW
After any compaction of the pane: re-read this brief (the foot first, once ruled), every addendum beside it in Friday's `briefs_drafts`, and STATUS whole, and say so.
NEW>>>

### REPLACE 20 (M-14-pre: a NO defined)
<<<OLD
**Answers:** YES if p1 and p2 all give end-of-file within 1000 ms (quote min/median/max) and p3 gives none until its holder exits. If p3 shows end-of-file anyway, the method is blind: `STOP Q3`.
OLD>>>
<<<NEW
**Answers:** YES if p1 and p2 all give end-of-file within 1000 ms (quote min/median/max) and p3 gives none until its holder exits. If p3 shows end-of-file anyway, the method is blind: `STOP Q3`. NO (with p3 read the right way) if any p1 repetition gives no end-of-file within 5 s, or any p2 repetition gives none while p1 did: quote the repetition. A p2 NO means the holder kept a copy of the write end, which bears on M-23-pre; write that in STATUS at once.
NEW>>>

### REPLACE 21 (M-17: every other outcome named)
<<<OLD
Record the time of n3.
OLD>>>
<<<NEW
Record the time of n3. Any other result (an exit other than 0 and 2, another stderr line, or stdout not empty with exit 2): M-17 = NOT SHOWN, the case and its output quoted in STATUS at once; never YES.
NEW>>>

### REPLACE 22 (section 5: a wrong-reading control gives NOT SHOWN, never NO)
<<<OLD
A row whose control reads the wrong way is not answered (`STOP Q3`).
OLD>>>
<<<NEW
A row whose control reads the wrong way is NOT SHOWN, never NO (`STOP Q3`).
NEW>>>

### REPLACE 23 (socket arithmetic: 100 bytes, not 97)
<<<OLD
(at most 40 bytes with a tag of 5 characters) + 57 (`/Library/Application Support/CoAgent/data/ipc/daemon.sock`) = at most 97, under the daemon's bound of 103
OLD>>>
<<<NEW
(at most 43 bytes with a tag of 5 characters: 25 + `/sv/` 4 + the tag 5 + a run number of up to 4 digits, `sv_support/mod.rs:22-24` + `/home` 5) + 57 (`/Library/Application Support/CoAgent/data/ipc/daemon.sock`) = at most 100, under the daemon's bound of 103
NEW>>>

### REPLACE 24 (4.1 b: a surer first candidate for "not allowed")
<<<OLD
(a Write outside the run's work folder is the drafter's first candidate [DR]; if the real daemon allows it, pick another and say which)
OLD>>>
<<<NEW
(first candidate: a `Bash` call such as `echo m3`, since in APPROVE every shell command asks, `docs/DAEMON.md:1125-1126`; second: a Write outside the run's work folder [DR]; if the real daemon allows both, pick another and say which)
NEW>>>

### REPLACE 25 (owner, M-19: name the safe button; no "Cancel" may exist)
<<<OLD
He is asked to click Cancel. It tells us whether a look-alike copy of the app can run beside the real one.
OLD>>>
<<<NEW
He is asked to close the warning without acting: on recent macOS its buttons read "Done" and "Move to Trash" (UNVERIFIED); he clicks "Done", never "Move to Trash". It tells us whether a look-alike copy of the app can run beside the real one.
NEW>>>

### REPLACE 26 (owner, M-12: the program the sheet names is not known)
<<<OLD
(expected `osascript` or his terminal app)
OLD>>>
<<<NEW
(which program it names, the test program, `osascript` or his terminal app, is UNVERIFIED)
NEW>>>

## FOR THE COORDINATOR TO RULE (raised by this read)
- **C1. x3b (moving the lock file aside).** Recommend IN (REPLACE 9): it is within the same-user rights the row is about, and without it x3's refusal reads as a defence it is not.
- **C2. An "M-16-remove" variant.** The name is taken away rather than renamed, and the stand-in answers `status` itself with D's pid (read from the record, which the same user can read). It shows the takeover without the forward. Recommend OUT: rename is enough to show F1, and the forward keeps the app's view honest. Name it in RESULT's "Not measured".
- **C3. `ran.log` times** "with offset" (draft:38) put the machine's time zone in a committed file. Recommend UTC (`date -u +%FT%TZ`), as no earlier lane is known to this reader to have ruled it (NOT ESTABLISHED).
- **C4. `{{BASE}}`** is still a placeholder in 9 places; fill it with `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` at issue (ls-remote at this read).

## NOT READ / NOT ESTABLISHED
**Read at d3f9f3f:** `crates/coagent-hook/src/main.rs` whole; `apps/desktop/src-tauri/src/service/mod.rs:140-300, :470-720, :745-1030` and `git grep`; `service/daemon.rs:25-80, :140-175, :236-500`; `service/relay.rs:335-379`; `client.rs:225-300`; `tests/sv_support/mod.rs` whole; `tests/sv_stranger_never_running.rs:1-35, :85-140`; `tests/sv_adopt_only_protected.rs:1-20, :55-75`; `crates/coagent-ipc/src/unix.rs:200-300, :330-475`; `crates/coagent-daemon/src/main.rs:1-30, :340-400`; `engine.rs:405-470, :1555-1610`; `datadir.rs:455-475`; `p1p_support/mod.rs:495-560`; `docs/DAEMON.md:198`, `:1118-1130`; `BACKLOG.md:2181-2185, :2242-2246`; `apps/desktop/README.md:95-126`; root `Cargo.toml:1-25`; app `Cargo.toml` by `grep`; `spikes/lib/rustenv.sh` whole; `spikes/U-B2-host-facts/redact.py` by `grep`; spike listings. Outside: the draft whole; DRAFTER-COMMON; 35b `:25-80`; GATE-BIND brief `:150-200`; MEASURE-2 brief by `grep`; `fleet/heavy_runs.sh:1-30`.
**NOT READ:** note 35 itself; 35b beyond `:25-80` (F5, F6, F10, rows 7 and 17); `service/state.rs`; `service/record.rs` beyond its public names (whether `record::write` is atomic); `service/login.rs` and `uninstall.rs` beyond the lines cited; `commands.rs` beyond `:137-165` by `grep`; `tests/as_daemon/mod.rs`; `sv_seam_is_test_only.rs`; the app's `build.rs` (whether a debug `cargo test` of the app reaches anything outside its folders); `crates/coagent-daemon/src/watch.rs` beyond `:476`; `gate.rs` (which decision a fresh gated daemon gives a `Bash` or an outside Write, and which mode it starts in); the WIZARD and APP-NOTES briefs; the earlier MEASURE-2 addenda and check verdicts.
**NOT ESTABLISHED:** whether macOS `ps -o args=` shows argv[0] as set by `exec -a` for a native binary (M-18 a measures it); whether `fake` mode's text substitution hits the top-level `pid` (REPLACE 6 makes it visible); whether the audit or pairing objects of a status answer hold a key named `pid`; every owner-facing prompt wording (UNVERIFIED); whether a debug build of the app crate or a scratch `coagentd --gate` can raise any macOS dialog (by reading nothing on the path listens beyond loopback or asks for a keychain item, but this was not run).

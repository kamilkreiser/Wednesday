# STATUS — QA-SERVICES-R3 (third check of branch `services`, fix round 2)

Brief: `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-06_coagent_QA-SERVICES-R3_check_brief.md` (read whole 22:19 AEDT).
Seat: Opus. Name: `python3 -B -c 'import secrets; print(secrets.token_hex(3))'` → **95859e**. Q = `/private/tmp/qa-s3-95859e` (25 bytes).
Verdict: `<rev>/gate_SERVICES_R3_verdict.md` created with `IN PROGRESS`; evidence `<rev>/gate_services_r3_tests/` created.


## Section 0 — facts (all hold; 22:21 AEDT)
R2=`12018602e0baaca23c5dcc066088141f169616a1`, B=`6358137e6ba04f9b6d2cc01bcb77f9ec4f2b7c1d` (re-read at line 3 of `<rev>/gate_SERVICES_R2_verdict.md`: "Head `H` = `12018602…`; … base `B` = `6358137e…`"). H3 := `8f2ead02c979ae54cb857a6789447be62bfbfbad`.
- `git --no-optional-locks ls-remote origin services main` → `71a85fcd20933f31bb8830557518423290e6cbf9 refs/heads/main`, `8f2ead02c979ae54cb857a6789447be62bfbfbad refs/heads/services`. `rev-parse services` → `8f2ead02…bfbad`. ✔
- `merge-base --is-ancestor $R2 H3` → exit 0 ✔; `log --merges --oneline $B..H3` → nothing ✔.
- Lane STATUS last two non-empty lines: `8f2ead02c979ae54cb857a6789447be62bfbfbad` / `READY FOR QA SERVICES R3` ✔ (only these two read).
- `diff --numstat $R2 H3`:
```
26	0	BACKLOG.md
5	3	apps/desktop/README.md
14	9	apps/desktop/src-tauri/src/service/daemon.rs
7	0	apps/desktop/src-tauri/src/service/login.rs
179	36	apps/desktop/src-tauri/src/service/mod.rs
42	0	apps/desktop/src-tauri/src/service/record.rs
3	0	apps/desktop/src-tauri/src/service/settings_file.rs
4	7	apps/desktop/src-tauri/src/service/state.rs
5	0	apps/desktop/src-tauri/src/service/uninstall.rs
9	8	apps/desktop/src-tauri/src/tray.rs
291	0	apps/desktop/src-tauri/tests/sv_folder_rule.rs
1	1	apps/desktop/src-tauri/tests/sv_lifecycle_against_real_daemons.rs
9	2	apps/desktop/src-tauri/tests/sv_no_write_through_links.rs
280	0	apps/desktop/src-tauri/tests/sv_one_stop_request.rs
27	10	apps/desktop/src-tauri/tests/sv_seal_mark_per_session.rs
399	0	apps/desktop/src-tauri/tests/sv_stranger_never_running.rs
190	1	apps/desktop/src-tauri/tests/sv_support/mod.rs
```
- LaunchAgents record 0: `ls -la ~/Library/LaunchAgents | shasum -a 256` → `44ff8f74714df2fae8cfc80e1fa2b5b7bea507b62ec2ef744c6e4c4d5e28e590`.

IN PROGRESS: section 0 done 22:21; blind part (section 1) started; heavy runs 0

## BLIND LIST R3
Read for it ONLY: `git diff $R2 H3 -- apps/desktop/src-tauri/src`, and the files under `src/` whole at H3 (copied by `git show H3:<path>` into `Q/src/` for reading). Nothing under `tests/`, no README/BACKLOG diff, no commit message, no lane STATUS beyond its last two lines, no AFTER-BLIND. Line numbers are at H3.

### (a) The "running" set and every path that can set one
**The set at H3 (from `state.rs`):** `Running` (state.rs:73 "CoAgent's program: running"), `Restarted` (:80 "stopped by itself; started again"), `RestartedRelink` (:81), `SessionOn` (:86 "Session: on (this Mac listens …)"), `SessionOnPc` (:87 "Session: on"), `SessionLeftOpen` (:89 "Session: still open from an earlier run …"). Judged OUT: `RunningOutsideUnchecked` (:74, its words say the program is one "this app did not start or cannot vouch for" — the correct line for a stranger); `Starting` ("checking"); every other line (stopped / refused / failed words). `RunningOutside` (the R2 line "running (started outside this app …)") is GONE at H3 (diff state.rs -1 variant, `ALL` 25→24).

**Literals (counts H3 / R2):**
- `git grep -n -E 'Line::(Running|Restarted|RestartedRelink|SessionOn|SessionOnPc|SessionLeftOpen)([^A-Za-z]|$)' <c> -- apps/desktop/src-tauri/src` → **23 / 23** (13 in state.rs's enum/text/ALL, 10 setters in mod.rs, listed below). Positive control same file: `git grep -c -E 'Line::NoAnswer' H3 -- …/service/mod.rs` → 5. (My first literal with `\b` gave 0/0 — git grep -E has no `\b`; recorded, replaced by the one above.)
- `git grep -n -E 'RunningOutside([^U]|$)'`-style check: `RunningOutside\b`→ 0 at both (bad literal, see above); by reading state.rs: the variant is absent at H3.
- `set_line\(` → **38 / 37**: every setter read; the only running-kind ones are the 10 below.
- Functions that return a line: `StartError::line()` (daemon.rs:128-139) — NO variant maps into the set (`Foreign` → `RunningOutsideUnchecked` at H3, was `RunningOutside` at R2: daemon.rs:134). `self.line().text()` returned as an error (mod.rs:1028, 1083, 1097) — echoes the current line; after `found()` it is `RunningOutsideUnchecked` or (adopted) `Running`.
- Out of the state-line set (recorded, not graded under R-N1): `cmd_status` (commands.rs:18) gives the page `views::status_view` of WHATEVER daemon answers (UI unchanged since R2); the tray's "File away the log" item enabled from one `status` (tray.rs) — an item's enabled state, not a line.

| # | file:line (H3) | line set | reached by | condition before it | sent to that daemon |
|---|---|---|---|---|---|
| A1 | mod.rs:788 `start_daemon` | `Running` | app start (`classify` NotRunning, :464), restart after a death (`died` :839), Start session 8g (:1085), End's restart (:1291), `reload` (:1337, :1344) | probe Up with `s.pid == child_pid` (:756; else `found()`), Mac: `checked && audit` (:770) | `status` probes only; record written |
| A2 | mod.rs:565 / 569 / 577 `adopt` | `SessionLeftOpen` / `Running` / `Running` | via `classify` :449 (app start, `probe_silent` watcher :899, PC Start session :1019) and via `found` :600 (every R-N1 path: :733, :759, :819, :871, :923, :1024, :1041, :1047, :1096, :1328) | `adoptable` (:506): record pid == status pid, Mac checked + audit, `ps -o args=` exactly the args the app would give now | nothing (Between::Stopped arm only: `stop_ours`, :573) |
| A3 | mod.rs:473 `classify` | `SessionLeftOpen` | app start only (`at_start`) after `start_daemon` Ok | a NEW probe Up with `s.live && Service::held(st,&s)` (H3 added `held`) | `status` only |
| A4 | mod.rs:840-844 `died` | `RestartedRelink` / `Restarted` | restart after a death: the started daemon's exit thread (:710), the adopted watcher after 3 failed probes (:879) | `st.gen == gen`, not done/quitting, owner Ours; a probe: Up → `found()` and return, NO restart, no line from here (:817-820, NEW); then `start_daemon` Ok (A1's conditions, or `found`-adopted at :733/:759) | `status`; then as A1 |
| A5 | mod.rs:1025 `session_start` (PC) | `SessionOnPc` | Start session (PC; READ only) | probe Up and (`held` or `found()` adopted) (:1024, NEW) | nothing |
| A6 | mod.rs:1063 `session_start` 8c | `SessionOn` | Start session (Mac) while the daemon's session is live | first probe Up → `held` or `found` adopted (:1041); SECOND probe Up and `held` (:1045, NEW); then `start_relay` (≤10 s banner wait) WITHOUT a further probe before the line | `status` ×2 |
| A7 | mod.rs:1107 `session_start` 8i | `SessionOn` | Start session (Mac) | probe Up, `held`, `checked && audit` (:1093, `held` NEW); not held → `stop_relay` + `found()` + Err (:1094-1098, NEW) | `status` |

Paths that previously could set "running" for a stranger and how H3 routes them: R2's `StartError::Foreign → RunningOutside` (now `RunningOutsideUnchecked`); start_daemon 2d (:732) and pid-mismatch (:756) now `found()`; `died` now probes before restarting (:817); `watch_adopted` now `found()` on a different pid (:867-874); `stop_ours` probes before sending (:917-926); `reload` not-held → `found()` (:1328); Start session :1044-1049 and 8h :1094.
**Residual windows I see (to be tested where items 1-2 reach, else rows):** (W-a1) A6: between the second probe (:1044) and `SessionOn` (:1063) the relay start runs up to 10 s with no probe; (W-a2) every `held()` and the adopted watcher (:865) compare the pid the daemon REPORTS in its own `status` answer — a program answering the socket with the held pid is taken as held (a stranger able to lie about its pid; not reachable with a real `coagentd`); (W-a3) between `stop_ours`'s probe (:917) and the request (:993) the socket can change hands.

### (b) Writes under C(home)
Literal `git grep -n -E 'OpenOptions|File::create|fs::write|fs::rename|set_permissions|DirBuilder|create_dir|custom_flags|open_log|record::write|Stdio::from|\.stderr\(|\.stdout\(' <c> -- apps/desktop/src-tauri/src` → **52 at H3 / 53 at R2** (the one gone: daemon.rs's `set_permissions` after create). Extra literal `remove_file|remove_dir|fs::copy|write_all|\.create\(|rename\(` read too. THE folder check at H3: `record::folders_ok(dir, up)` (record.rs:474): `dir` and `up` parents each `symlink_metadata` a dir, uid == `own_uid()`, `mode & 0o022 == 0`.

| # | file:line | name reached | actions reaching it | folder check before it on that action (function) | window check→write | Mac/PC |
|---|---|---|---|---|---|---|
| B1 | daemon.rs:249-255 `ensure_dir` create | `C`, `S` (app start `ensure_folders` :274-277), `C/relay` (Start session `start_relay` :1146) | app start; Start session (relay dir) | the thing itself: `symlink_metadata` NotFound → parent `fs::metadata` (FOLLOWS a link) is a dir → create (follows links in folder parts); then re-check of the made folder (:258, NEW recursion instead of chmod). Relay dir: `guard()` (C, S) first (:1141) | create of `S` after `ensure_dir(C)`: C can be swapped between; relay: guard → ensure_dir → create | both |
| B2 | daemon.rs:314 `fs::rename(log, old)` | `S/coagentd.log` → `.log.1` | every daemon start (A1's actions) | `guard()` in `start_daemon` (:669) and `folders_ok(sd,1)` in `spawn` (:304 NEW) | folders_ok → two `symlink_metadata` → rename | both |
| B3 | daemon.rs:317 + record.rs:180 `open_log` | `S/coagentd.log` (stderr of the daemon, :322) | every daemon start | `folders_ok(parent,1)` inside `open_log` (record.rs:181 NEW) | check → `symlink_metadata` → open (O_NOFOLLOW last name only) | both (PC flag READ) |
| B4 | state.rs:160 `log` → `open_log` | `S/app.log` | every action that logs (all) | `folders_ok(S,1)` inside `open_log` | as B3 | both |
| B5 | relay.rs:245-246 `open_log` ×2 | `S/relay.log`, `S/relay.out` | Start session (`start_relay` → `relay::start`); the relay watcher's restart (:1207) | `open_log`'s own `folders_ok(S,1)`; on Start session also `guard()` (:1141) | as B3 | Mac |
| B6 | record.rs:85-110 `record::write` (tmp create_new 0600, rename) | `S/daemon.json` (mod.rs:784), `S/relay.json` (relay.rs:283) | every daemon start that answers; every relay start incl. the watcher restart | `folders_ok(dir,1)` first line (record.rs:86 NEW) | check → tmp open → write/sync → `symlink_metadata(name)` → rename | both |
| B7 | record.rs:226-236 `record::remove` | `S/daemon.json`, `S/relay.json` | classify NotRunning (:459), stop (:976), relay stop (relay.rs:324), relay watcher (:1195), reap (relay.rs:348/369), quit_timed_out (:1546) | `folders_ok(dir,1)` (record.rs:227 NEW) | check → symlink_metadata → remove_file | both |
| B8 | settings_file.rs:22-47 `write_on` | `C/.settings.json.<pid>-<n>.tmp`, `C/settings.json` | NOT called by the app at H3 (lane WIZARD later; tests only) | `folders_ok(C,0)` (:26 NEW) — C only, not its parent | check → symlink_metadata → tmp open → rename | both |
| B9 | uninstall.rs:141 `fs::rename(plugin, trash)` | moves `C/plugin` out | `uninstall::run` (not wired to a command at H3) | `folders_ok(C,0)` (:135 NEW) | check → symlink_metadata(plugin) → rename | Mac (PC READ) |
| B10 | relay child (`coagent relay --identity-file C/relay/relay.id`) — a write by the program the app starts, not by the app | `C/relay/relay.id` (made by the relay if absent; crates code unchanged) | Start session; **the relay watcher's restart after the relay dies (mod.rs:1207)** | Start session: `guard()`, `ensure_dir(relay)`, `folders_ok(relay,1)` (:1141-1147, folders_ok NEW). **Watcher restart: `relay::start` only → `open_log`'s `folders_ok(S,1)`; `C/relay` NOT checked** | Start session: check → spawn → relay writes; restart: no relay-dir check at all | Mac |
| B11 | the daemon child's own writes in `D(home)` | `D/…` (daemon) | every daemon start | `guard()` (:651-654 NEW): `folders_ok(D,1)` if D exists | check → spawn → daemon writes | both |
| B12 | plugin/write.rs:52-290 | `C/plugin` | `render_into` — NOT called by the app shell at H3 (grep: no caller in commands/lib/tray) | unchanged since B (protected path) | — | both |
| (out) | login.rs:171-219 | `~/Library/LaunchAgents/*.plist` (not under C) | login item toggle; uninstall | H3 adds a `symlink_metadata(dir)` is-dir check before the removal (login.rs:147-153) | — | Mac |

**Path of (b) items 1-2 do not reach:** B10's watcher restart (relay dies during a session → restarted with `C/relay` never re-checked). Candidate row (written before it runs, section 2).

### (c) Stop requests
The ONE builder of `Request::Shutdown`: `send_shutdown` (mod.rs:989-994), `git grep -n -E 'Shutdown'` → 4 at H3 / 4 at R2 (client.rs:6 doc, :68 variant, :127 wire name; mod.rs:993). It sends at most once per pid: `shutdown_sent.swap(pid) == pid` → `None` (only the LAST pid is remembered: P, Q, P would send twice to P).

| # | caller (file:line) | reached by | stop requests to the socket in one stop | signal after it |
|---|---|---|---|---|
| C1 | `stop_ours` :910-985 (via :573 Between::Stopped adopt, :773 unchecked start, :1081 Start session 8g, :1101 8h fail, :1283 End (Stopped arm), :1290 End's restart, :1336 reload, :1394 Quit, :1576 uninstall) | those actions | **0** if the owner is not Ours (:914) or a probe sees another pid (:917-925 NEW: `found()`, Err, no signal); else **1** via `send_shutdown`, or **0** if already sent to that pid (`None`, :951) | TERM once (`daemon::signal(pid,"TERM")`, :966) when: 4a `stopping:true` but no exit within 10 s; `None` and no exit in 10 s; 4d/4e (any other answer or error, logged `NO_USABLE_ANSWER` :958). NOT on 4c `NotRunning` (:955), NOT on the new other-pid branch. Never KILL. |
| C2 | `logout_daemon` :1465-1472 (from `logout_stop` both branches :1438, :1457) | logout (RunEvent::Exit, lib.rs:62) | **0 or 1** (`held == s.pid` or `adoptable`, then `send_shutdown`; dedup shared with C1) | none (exit not awaited) |
| C3 | `quit_timed_out` :1489 | Quit's 30 s bound | **0** to the daemon (relay only: TERM/KILL to a relay pid whose args are ours) | relay only |
| C4 | relay stops (relay.rs:304, `reap` :343) | End, failed Start session, Quit, logout, app start | 0 to the daemon | TERM→KILL to the relay |
Besides the stop request, one stop sends `status` probes: the new pre-probe (:917) and, for an adopted daemon (no watch), one per 100 ms while awaiting the exit (:936). Window W-a3 above.

**Blind list finished (`date`):** Sun  6 Dec 2026 22:23:04 AEDT
**AFTER-BLIND file first opened (`date`):** Sun  6 Dec 2026 22:23:04 AEDT


## Section 2 — read whole (after the blind list)
Read: the AFTER-BLIND file (rulings bind); the second verdict whole; ADDENDUM-5 and ADDENDUM-6; the lane's STATUS from `## ADDENDUM-5 (fix round 2)` (line 609) to the end (789 lines total) and the lines it says it corrected (:410-411, :515, :518); `git diff $R2 H3` whole (tests 1321 diff lines, README, BACKLOG) and the one commit message (`8f2ead0…`, "SERVICES fix round 2: no stranger shown as running, one folder check, one stop counted").

### Comparison (a) — my A1-A7 against the lane's "running"-kind table (STATUS_SERVICES.md, R-N1)
- Agree on every SETTER: lane rows :473, :565/569/577, :788, :841/843, :1025, :1063, :1107 = my A3, A2, A1, A4, A5, A6, A7; and on `StartError::line()` having no running arm (daemon.rs:134). Its "10 callers" of `.line()` = my list.
- **Disagreement 1 (A6, mod.rs:1044-1063):** the lane's guard for :1063 is "current, which 8b accepts only if held or found adopted it". True at the second probe (:1045), but `start_relay` (:1061, up to 10 s banner wait) runs between that probe and the line, with no probe after it. Decided by mod.rs:1059-1063. → **my added row `a6`** (graded as item 1's rows).
- Disagreement 2 (W-a2, held/watcher by the REPORTED pid, :545, :865): not in the lane's table; needs a program that lies about its pid in `status` (not a real `coagentd`). READ only, a Note.
- The tray seal (R3-N7): the lane routes `tray::seal_if_live` → `Service::app()` → `file_log` (:277-296) [matches my read of tray.rs:66-74]. `Service::app()` is set only by `Service::for_app` (:258-263); a test cannot reach the tray path itself (tray is a private module, async, needs the app). → **my added row `fls`** calls `file_log` and every action against a stranger with a LIVE session, counting requests at the socket.

### Comparison (b) — my B1-B12 against the lane's write list and folder case table (R-N2, A2)
- Agree on every write site B1-B9, B11 and on the window (check → open by path; `O_NOFOLLOW` covers the last name only; "only a program already running as the owner").
- **Disagreement 1 (B10):** the lane writes "every action that starts a program: … every relay start (:1141) … `Service::guard` …; the relay start then `ensure_dir(relay/)` and `folders_ok(relay/, 1)`" and the README (changed this round) says "before it starts a program, the app checks that the CoAgent folder and its service folder (and the relay and data folders where it uses them) are real folders … if one is a link …, nothing is written and nothing is started". **The relay watcher's restart (mod.rs:1207 `relay::start(&svc.inner.cfg.layout, &listen)`) calls neither `guard` nor `folders_ok(relay/)`**; only `open_log`'s `folders_ok(service/,1)` runs. The relay it starts uses `<CoAgent>/relay/relay.id` (relay.rs:216-218, :248). → **my added row `rr`** (a link at `relay/` swapped in during a session, then the relay dies). If the relay is started through the link, the README sentence and the lane's "every relay start" are false (R-N4 by the brief's rule), and a write there is a write through a link (R-N2 family).
- Disagreement 2: the lane says "ten `stop_ours` calls"; `grep -n 'stop_ours('` gives 10 lines of which one is the definition (:910): 9 calls (its table lists all 9 + logout). Wording only.
- Data folder (ruling 4): the lane's table says a link at `data/` is "refused (dl)". → **my added row `dl`** (recorded, rated; R-N4 only if it is written through).
- `plugin/write.rs` (B12): the lane BACKLOGged it for PLUGIN-RENDER; not called by the app shell at H3 [my grep]. Agree.

### Comparison (c) — my C1-C4 against the lane's stop-path table (A1) and its count
- Agree on the paths: 9 `stop_ours` callers + `logout_daemon` (both branches). The lane counts at a socket front (`StopFront`, tests/sv_support/mod.rs:352-520): `cmd == "shutdown"` per request through the front; `one_request` asserts 1 and no `NO_USABLE_ANSWER` line. Rows a (Quit started), b (Quit adopted), c (logout held), d (reload :1336), e (8g :1081), f (End Stopped :1283), h (adopt Stopped :573), i (End's restart :1290), j (uninstall :1576), k (logout busy), l (2b :773); g = the A4 positive control.
- **Not counted: 8h's last arm (:1101)** — the lane says so (table "(not run)", BACKLOG "no way to make that change happen on demand with real programs"). By reading, it IS reachable on demand: in the keep path (8g `keep`), `start_relay` runs between 8b's probe and 8h's (:1071-1092); a daemon gone in that window (a slow stand-in relay program, as the lane's own rows `l`/`fk` use stand-ins) reaches the `_` arm. → **M-4b** at that arm (the path the lane's count does not go through).
- M-4 (in `stop_ours`) does not go through `logout_daemon` (C2, :1469): → **M-4c** there (the lane's rows c and k should catch it).

### Added rows (4 of 4; code below appended at the END of `qa_sv_run.rs`, nothing above changed) and between-action plants (3 of 3)
| Row | Kind | What | Graded |
|---|---|---|---|
| `fls` | added (R3-N7, ruling 2) | stranger gated+audited, NOT recorded, LIVE paired session; app start; counting front at the socket (stranger's socket moved aside, never removed); `file_log`, Start session, End, reload, `file_log`, Quit; front control: the checker's own `audit_seal` through it | R3-N7 open if `shutdown`+`other` > 0 before the control |
| `a6` | added ((a) A6) | adopted daemon with a live session and no relay (app killed: s1 dropped; s2 starts: reap + adopt); Start session in a thread, the row's own `coagent` sleeps 3 s before exec'ing `Q/sb/coagent`; at 1.2 s a front at the app's socket name passes everything to an ungated stranger over `Q/s/a6/d2` | R-N1 open if a running line while the stranger answers (`FLAG`), or anything but `status` reaches it |
| `dl` | added (ruling 4) | `C/data` → link to `Q/out/dl/data` before start; start, Start session, End, Quit | recorded/rated; R-N4 if written through (lane's table says refused) |
| `rr` | added ((b) B10) | start, Start session; `C/relay` → link to empty `Q/out/rr/r` (real folder moved to `Q/s/rr/relay.aside`); relay SIGTERM; the watcher restarts it | CHANGES > 0 or a restarted relay → finding (R-N4: README/lane sentence; R-N2 family) |
| `c15b` | between-action plant | start; `S` → link to `Q/out/c15b/svc` (real folder → `Q/s/c15b/svc.aside`); Start session, End, reload, Quit | R-N2 open if CHANGES > 0 |
| `c16b` | between-action plant | one `write_on` (by `settings()`); `C` → link to `Q/out/c16b/co` (a copy: settings.json + QA-5; real `C` → `Q/s/c16b/co.aside`); a second `write_on` | R-N2 open if CHANGES > 0 |
| `c14b` | between-action plant | start, Start session, End; `C/relay` → link to `Q/out/c14b/r`; Start session; Quit | R-N2 open if CHANGES > 0 |
The code (file `Q/w/r3_additions.rs`, 273 lines, appended verbatim; sha256 recorded at append time): a `QFront` (listen at a socket name, pass each one-line request on, count `shutdown` and every non-`status` request, print `QFRONT cmd=` for non-status; nothing unlinked), `fls`, `a6`, `bplant` (QA_ROW = c15b | c16b | c14b | dl | rr). Copied to the evidence folder as `scripts/r3_additions.rs`.

### Mutants planned (written before any run)
- **M-4**: R2's `E[4]` re-read at H3: `        let stopped = match self.send_shutdown(pid) {` (mod.rs:949, count must be 1) → raw `let _ = self.inner.client.ask(&Request::Shutdown);` before it, in `stop_ours`. Unchanged meaning (the function the started/adopted stops go through). Tests: R2's three + `sv_one_stop_request`.
- **M-4b**: 8h's last arm, before `let _ = self.stop_ours(st);` in the block `self.stop_relay(st);\n                let _ = self.stop_ours(st);\n                self.set_line(Line::CouldNotStart);` (mod.rs:1100-1102) → the same raw request. Tests: the WHOLE app suite (every test; so any test that catches it counts).
- **M-4c**: `logout_daemon`, before `                let _ = self.send_shutdown(s.pid);` (mod.rs:1469) → the same raw request. Tests: the whole app suite.
- Item 5 mutants selected: **M-13** (`record::open_log` changed; `sv_no_write_through_links.rs` changed), **M-14** (`sv_seal_mark_per_session.rs` changed). Not selected: M-12 (`adoptable` body and `sv_adopt_only_protected.rs` unchanged R2..H3), M-5 (session.rs, session_order unchanged), M-8 (relay.rs, sv_relay_reaped unchanged), M-11 (quit()'s anchor text and session_order unchanged). Anchors re-read before the run.


## Section 3 — set-up (22:29-22:31)
- `git init Q/gho`; `git -C Q/gho fetch '<repo>' services`; `rev-parse FETCH_HEAD` = `8f2ead02c979ae54cb857a6789447be62bfbfbad` ✔. `Q/h` = archive of H3.
- Tools: `Q/tools/cargo/bin` → `<proj>/tools/cargo/bin`, `Q/tools/rustup` → `<proj>/tools/rustup`. **Process note:** my first command made a stray link `Q/tools/cargo_bin_tmp` → `<proj>/tools/cargo/bin` (wrong name); it is unused and left in place (no file is removed).
- Wrappers: `Q/sb/coagentd` from `<ev1>/records/wrapper_coagentd_v2.py`, `Q/sb/coagent` from `<ev1>/scripts/sb_v1/coagent`, each 2 × `/private/tmp/qa-sv-4d3cea` → `Q`, mode 0700.
- Scripts copied from `<ev2>/scripts/` to `Q/w/`; sha256 BEFORE any change: `qa_sv_run.rs` 75c10756…2a37, `rows.py` 87db5d0d…0609, `mutants.py` 964b1a8b…f4af, `run_mutants.sh` 32476bbd…4df2, `runin.py` ccb7d455…0737, `hx_build.sh` d825f495…47e5, `T.sh` e6c8b3b6…ff2c, `vec_check.py` f2d79b10…6c02, `rd_run.py` f5108e31…e334, `readme_block_run.sh` e1117cb9…e19e, `names.py` ea98471f…9a67 (unchanged), `step5x3.py` 97f8102b…2bd6 (not used).
- **Changes (all made before any run):** `Q` path in every script (occurrences, not lines: `T.sh` 6 — the brief's "3" counts lines —, `readme_block_run.sh` 4, the rest 1); `rows.py` the `pgrep` pattern `qa-s2-f3efdf/s/` → `qa-s3-95859e/s/` (line 111); `qa_sv_run.rs`: `const Q`, **`RUNNING_LINES` re-listed to `[Running, SessionOn, SessionOnPc, Restarted, RestartedRelink, SessionLeftOpen]`** (`RunningOutside` is gone from state.rs; no new state.rs name is of the running kind — `RunningOutsideUnchecked` judged out, its words name a program the app "did not start or cannot vouch for"), and `r3_additions.rs` appended at the end; `mutants.py`: `Q`, `H` → H3, `n` may be `4b`/`4c`, entries `4b`, `4c` (texts in section 2); `E[4]` text unchanged (count 1 at H3, asserted by the script); `run_mutants.sh`: `Q`, `tname 4` + `--test sv_one_stop_request`, `4b`/`4c` run with no `--test` (the whole app suite). sha256 AFTER: `qa_sv_run.rs` bc937e74ac4772597cda124fb8d300f4cf85402ef36bfddf88006f9c6f641de1 (2186 lines), `r3_additions.rs` c84f5614…b333, `rows.py` 4668d49f…0fa2, `mutants.py` bca0402a…bbdf, `run_mutants.sh` 1734de43…06af3, `runin.py` f56fe9d5…7505, `hx_build.sh` cda0bcd5…b17d, `T.sh` a94dcd14…feff, `vec_check.py` 0c620b8a…a63, `rd_run.py` 99d79358…410b14, `readme_block_run.sh` 2269fdf6…34f.
- `IDS` in rows.py: no entry needed (my rows' ids are their test names; plants use `QA_ROW`).


## Item S — scope (TESTED; 22:33; R3-N6: none)
FOUND / TESTED / HOW: every literal of item S run in `bash` with R2, B set (log `logs/itemS.txt`, `logs/itemS_names.txt`).
| Check | Result | Control |
|---|---|---|
| owned-list filter over `diff --name-only $R2 H3` (17 files) | **0 printed** | `746f8d5..9f73196`: 51 printed; (also `B..H3`: 0 of 38) |
| `P` (17 paths); `git diff --quiet $B H3 -- <protected> $P` | **exit 0** | `746f8d5 $B -- plugin templates`: exit 1 |
| `git diff --quiet $R2 H3 -- ui capabilities client.rs` | **exit 0** | — |
| `generate_handler!` at R2 and H3 (by program) | the same 10 names, same order (`cmd_status … cmd_login_item`) | — |
| `BACKLOG.md` R2 (398745 B) a byte prefix of H3's (402152 B) | **True** | one flipped byte: False |
| `names.py` over 18 files (16 changed files whole at H3, the appended BACKLOG bytes, the commit message), 139 needles on the command line (owner's names, account names, user, host, home, drive, workspace path parts, every first- and second-level name under `!CODING`) | **0 hits of an owner, account, user, host, home or drive needle**; 58 generic folder-word hits (`coagent` 17, `cli` 8, `debug` 7, `tmp` 7, `tests` 7, `Claude` 3, `doc` 3, `/Volumes` 2 = `login.rs:83` / `uninstall.rs:65,68` macOS disk-image rule, `reports`, `LICENSE`, `report`, `scripts` 1 each) | planted user line in a copy of `sv_folder_rule.rs` and a `\u`-escaped user name: both found (2 hits) |
| card ids `general-c2c-…` over added lines | **0** | — |
No merge of main (section 0). **R3-N6: none.**


## Fetch and root build (22:31)
`cargo fetch --locked` (root) and `--manifest-path apps/desktop/Cargo.toml`, cwd `Q/h`, via `runin.py`: exit 0, 10.6 s (the only network uses). Root build `CARGO_TARGET_DIR=Q/tr cargo build --manifest-path Cargo.toml --locked --offline -p coagent-daemon -p coagent-cli --bins`: exit 0, 10.8 s; `Q/tr/debug/coagentd` 24291072 B, `coagent` 10200864 B. df before: `/private/tmp` 91 GiB free, `/Volumes/Laptop-DEV` 85 GiB; heavy 0.
Copies made (no build yet): `Q/hx` (`diff -r Q/h Q/hx` → only `qa_sv_run.rs`, plus `diff`'s "Directory loop detected" notes on the repo's own linked test folders under `crates/coagent-daemon/tests/gate/`); `Q/m4`, `Q/m4b`, `Q/m4c`, `Q/m13`, `Q/m14` by `mutants.py` (each anchor asserted count 1 at H3); `logs/mutant_diffs.txt` shows each differs from `Q/h` by its one edit (m4: +1 line at mod.rs:949; m4b: +1 at :1101; m4c: +1 at :1469; m13: state.rs:160; m14: mod.rs:1010 removed and :1250 changed). (`Q/h` also holds the `gen/` folder the running suite build made.)

## Item 5 — the map (written BEFORE any run of it)
`diff --name-only $R2 H3`: `BACKLOG.md`, `README.md`, `service/{daemon,login,mod,record,settings_file,state,uninstall}.rs`, `tray.rs`, tests. Unchanged: `relay.rs`, `session.rs`, `settings.rs`, `commands.rs`, `lib.rs`, `client.rs`.
| File changed | Cells re-run (once each) |
|---|---|
| `service/mod.rs` | `n1_d8 n1a n1b n1c n1d n1l n1e n1p n1pl d3 d4`; `m1 m3`; `d1 d2 d5 d6 d7 d9 d10 d11 d12 d13 d14 d15 q1 q2 q3 q4 q5` |
| `service/daemon.rs` | (the `n1…`, `d3`, `d4` rows above); plants `c2 c7`. `a1-a4` + `vec_check.py`: NOT selected (`mac_args`, `pc_args`, `texts` unchanged: daemon.rs hunks are `StartError::line`, `own_uid`, `ensure_dir`, `spawn`) |
| `service/record.rs` | plants `c1 c1b c2 c3 c4 c6 c7 c8 c9`; `d5 d6` (above) |
| `service/state.rs` | plants `c1 c1b`; the lines' words READ |
| `service/settings_file.rs` | plant `c10`; `s_read s_t11 s_folder` |
| `service/login.rs` / `uninstall.rs` | plants `c11a c11b`, `l1 l2` / plant `c12`, `l3` |
| `tray.rs` | handler list (item S: same 10); its hunk READ |
| `README.md` | the README block (`rd_run.py`) |
| NOT selected | `relay.rs` (r1_r3 r6 r7 r8 addr words), `session.rs` (mj2 e1 e4 e5), a1-a4/vec_check, M-12, M-5, M-8, M-11 |
Ruling 3 (R3-N8): plants `c1 c1b c4 c7 c9` — already in the map, run once each. Mutants: **M-13, M-14** (plus item 3's M-4, M-4b, M-4c). Each re-run compared with `<ev2>/logs/` (`carried_rows.txt`, `item1_rows.txt`, `item2_rows.txt`, `item6_rows.txt`), normalised.


## Item 4 — the sweep (READ part done while the suite runs; judgments written after items 1-2)
`grep -n -i -w -E 'each|every|all|only|never|always'` over the lane's STATUS from :609 (`logs/item4_sweep.txt`): **55 hits**; over the README lines added R2..H3: **3 hits**. Control: a copy with one planted line → 56 hits (found). Each hit is judged in the item 4 section below, against the code and items 1-3.


## The suite at H3 (TESTED; R3-N5 from the suite: none) — 166.8 s
`T.sh` via `runin.py`, cwd `Q/h`, heavy 0, floors met (`/private/tmp` 91 GiB, volume 85 GiB). Every step exit 0: build 0, fmt 0, clippy `-D warnings` 0, test 0, list 0. `Compiling coagent-app v0.0.1 (/private/tmp/qa-s3-95859e/h/apps/desktop/src-tauri)` ×3 (build, clippy, test). **60 passed, 0 failed** (38 `test result:` lines). One `NOT RUN` print: `pr_make_plugin_live` (PLUGIN-RENDER's opt-in, as at R2).
- Every `sv_*` test RUN and `ok` (18): adopt_only_protected, daemon_args, **folder_rule (new)**, lifecycle, login_item, login_item_command_refuses_every_call, logout_is_not_quit, no_write_through_links, **one_stop_request (new)**, quit_bound, relay_banner, relay_reaped, seal_mark_per_session, seam_is_test_only, session_order, settings, **stranger_never_running (new)**, uninstall.
- **Red controls:** the 14 `red control fired` lines of R2 all print (14 = 14), and the 60 lines containing `red control` are the same set as R2's T.log (`diff` of the sorted first 80 characters: empty). Quoted in `logs/T_redcontrols_fired.txt`. No red control of R2 stopped printing.
- `-- --list` against `<ev2>/logs/T_list.txt`: **new** `sv_folder_rule`, `sv_one_stop_request`, `sv_stranger_never_running`; **none gone**.
- Longest socket: **101 B** (`Q/it/sv/f-c1b16/home/…/daemon.sock`, `sv_folder_rule`); under 103 (the brief predicted 98-99 for `Q/it/sv/<tag><n>`: the lane's tag `f-c1b` is 5 characters — corrected literal, said here).


## Item 1 — R-N1 (TESTED, 22:35-22:37)
Running set (written in section 1 before any row, re-stated): `Running, SessionOn, SessionOnPc, Restarted, RestartedRelink, SessionLeftOpen` (state.rs at H3, 24 lines). Harness: `Q/hx`, `hx_build.sh` exit 0 21.5 s, `Compiling coagent-app v0.0.1 (/private/tmp/qa-s3-95859e/hx/apps/desktop/src-tauri)`; `<bin>` = `Q/thx/debug/build/coagent-app/5472a9b38db58c80/out/qa_sv_run-5472a9b38db58c80`.
| Row | Result | Grading |
|---|---|---|
| `n1r` (10.4 s) | start `Running` (adopted); stranger pid answers, gate off; after the 8 s wait, Start session (`Err`: "…did not start or cannot vouch for…"), End (`Err`), reload, Quit (`Exit`): line `RunningOutsideUnchecked` each time, `running_line=false`, `planted_shutdown_lines=0`, `planted_alive=true`; **flags=0**; Q/out changes 0; pgrep none | **holds** (at R2: FLAG `RunningOutside`) |
| `m2` (2.4 s) | adopted; gated, audited stranger; after reload `RunningOutsideUnchecked`, `foreign_alive=true`, `foreign_shutdown_lines=0`; after Quit the same | **holds** |
| `a6` (21.4 s, mine: path A3/W-a1, the swap inside Start session's relay start) | s2 adopts (`SessionLeftOpen`, the earlier session live); Start session in a thread; swap at **1.21 s** (QFront at the app's socket → the stranger); Start session returns at 3.16 s `Err("The meeting point did not start: see its log")`; then **line `SessionLeftOpen` (running kind) while the stranger (pid 31827, gate off) answers → `ROW a6 FLAG=…`, flags=1**. The watcher (adopted probe 10 s, the app's own default) changed it to `RunningOutsideUnchecked` ~9 s after the swap (app.log 11:36:16). Sent to the stranger: shutdown 0, other 0; stranger alive | **graded the same as n1r (brief item 1, last sentence): a running line shown while the planted daemon answers, after Start session → R-N1 NOT closed (R3-N1).** |
Reading of a6 (by the code, `mod.rs` session_start): 8b probes ONCE before the relay starts; the relay start's failure arm (and 8c's `SessionOn` on success, :1063) set or leave the line without a second probe, so a swap inside the relay-start window leaves a running-kind line until the next watcher tick (≤10 s). The relay failed here (not the 8c arm I aimed at) — most likely because s1's relay (pid 31504) still held the port: see below. Rated: NO GO by the brief's grading; effect a window of up to one watcher period, nothing sent to the stranger. Fix in words: in `session_start`, re-check `held()`/`found()` after the relay start, in the failure arm and before 8c's `SessionOn`, and set `RunningOutsideUnchecked` if the answer is not the held daemon.
**Second observation (a6, outside the closed sets; Open, rated below):** s1's relay (pid 31504, the app's own child from the first run, `--listen 127.0.0.1:49829`) was still running after s2's start, failed Start session, refused End and `Quit` → `Exit` (`PGREP a6` line). I stopped it by hand (`kill -TERM 31504`, my process under Q; gone at 22:37). 
**Process note:** the row's listing printed 6 `OUTSIDE` changes under `Q/s/a6`: `bin/`, `bin/coagent`, `bin/coagentd`, `d2/`, `d2/identity.key`, `d2/ipc` — all made by my row itself (the stand-in bin folder, the stranger's data folder), not by the app; `Q/out` changes 0.


## Item 2 — R-N2, R3-N7, R3-N8 (TESTED, 22:37-22:39)
Logs: `logs/item2_cplant.txt`, `item2_bplant.txt`, `item2_fls.txt`, `item2_n8_and_item5_plants.txt`.
| Row | Line / answers | `CHANGES under Q/out/<id>` | Grade |
|---|---|---|---|
| `c15` (service/ a link before start) | start `CouldNotStart`; Start session `Err(FileRefused text)`; End `Err(seal)`; Quit `Exit`; app.log absent | **0** | holds (R2: written through) |
| `c16` (CoAgent/ a link) | as c15; `settings_write_on_link=Err(Io)` | **0** | holds (R2: written through) |
| `cctl` (must fire) | one byte appended to `a`, `b` chmod 0600 | **2** (both reported) | control fires |
| `c15b` (start `Running`; then service/ → link) | Start session `Err(FileRefused)`; End `Ok(false)` `SessionOff`; reload `FileRefused` daemon_pid None; Quit `Exit` | **0** | holds. Note: `svc.aside/coagentd.log` grew 303→360 B — the daemon child writing on its inherited descriptor into the real folder moved aside, not an open by path |
| `c16b` (write_on; CoAgent/ → link; write_on) | second `write_on` `Err(Io)` | **0** | holds |
| `c14b` (session on/off; relay/ → link; Start session) | `Err("The meeting point's folder cannot be used")`, `SessionOff`, relay_pid None | **0** | holds |
| `dl` (mine; data/ a link, ruling 4) | start `FileRefused`; Start session refused; End `Err(seal)`; Quit `Exit` | **0** | holds; matches the lane's A2 "refused (dl)" |
| **`rr`** (mine; B10: session on; relay/ → link to `Q/out/rr/r`; kill the relay; the watcher restarts it) | `relay_restart old=32876 new=32879 after 0.44 s line=SessionOn`, new relay args `--identity-file …/CoAgent/relay/relay.id` (through the link); app.log "the relay stopped by itself; starting it again" | **2**: `r/` mtime changed and **`r/relay.id` CREATED (570 B, 0600)** | **written through and a program started through a link at `relay/`** |
| `fls` (mine, R3-N7: a gated, audited stranger answering; file_log (the tray's call: `tray::seal_if_live` → `Service::app()` → `file_log`, READ), Start session, End, reload, file_log, Quit) | every file_log `Err(END_NOT_OURS)`; app.log "File away the log refused … nothing was sent to it" | front: **shutdown 0, other 0**; stranger audit unchanged, alive | **R3-N7 holds**. Front control: the checker's own `audit_seal` through the front → other=1 |
**rr, by the code:** the relay watcher's restart, `mod.rs:1207` `relay::start(&svc.inner.cfg.layout, &listen)`, does not go through `start_relay` (:1137), so neither `Service::guard()` (:1140) nor `ensure_dir`/`folders_ok(relay_dir, 1)` (:1146-1147) runs; `relay::start` (relay.rs:242-248) opens only `service/relay.log`/`relay.out` (checked by `open_log`) and starts `coagent relay --identity-file <CoAgent>/relay/relay.id`, which the relay program writes. Ruling 7: my (b) row B10 is a path the lane's A2/R-N2 tables lack — lane STATUS :675 says "every relay start (:1141)" is guarded, and the README added line says "before it starts a program, the app checks that … the `relay` … folders … are real folders …; if one is a link …, nothing is written and nothing is started". **Both are false for the watcher's restart → R-N4 NOT closed (R3-N4).** For R-N2: the brief's five graded rows (c15, c16, c15b, c16b, c14b) all 0; the write in rr is by the relay child, not an open of the app's (AFTER-BLIND D-3 names this very file as "not an open the app makes itself"), so I grade it under R-N4 (a false sentence), and record for Friday that by ruling 7 it also "reaches" R-N2's subject (a link at a folder of the app's written through after a start the app made). Fix in words: route the watcher's restart through `start_relay` (or call `guard()` and `folders_ok(relay_dir, 1)` before `relay::start` at :1207), and on refusal set `RelayStoppedItself`/a refusal line.
**R3-N8 (ruling 3)**: plants `c1 c1b c4 c7 c9`, once each: start `FileRefused`; **Start session `Err(FileRefused text)`, line `FileRefused`; WRAPPER starts in row `{}` (no daemon, no relay started)**; End `Err(seal)`; Q/out changes 0. At R2 each answered `Ok("wss://…")` `SessionOn` (the Minor M1). **R3-N8: closed.**
Item 5 plants `c2 c3 c6 c8 c10 c11a c11b c12` (in the same log): all `CHANGES 0`, exit 0, PGREP none. Compared with `<ev2>/logs/item2_rows.txt` (pids, ports, times, `Q` normalised): c8, c10, c11a, c11b, c12 **identical**; c1, c1b, c2, c3, c4, c6, c7, c9 differ only by (i) the FileRefused text widened (ordered: ADDENDUM-6 C2 / R-N2 wording), (ii) Start session now refused before anything starts, so End answers the seal sentence and app.log no longer has relay/daemon lines (ordered: C2). No regression. (c11b's `OUTSIDE` plist is its own 9th `login::set`, as at R2.)


### Correction to item 1's "second observation" (by the code, written while the mutants ran)
s1's relay (pid 31504) surviving s2's start is **my harness's doing, not a finding**: `relay::reap` (relay.rs:343-370) stops a left-over relay only if its arguments start with `<bin>/coagent relay ` (`is_ours`, :373-378); a6's slow stand-in `bin/coagent` `execv`s `Q/sb/coagent`, so the process's arguments name `Q/sb/coagent` and reap rightly left it alone (record removed). That relay held the port, which is why s2's relay start failed: a6 therefore exercised session_start's **relay-failure arm**, not 8c's `SessionOn` arm. The FLAG stands as recorded (the failure arm leaves the earlier running-kind line while the stranger answers); the 8c arm was not reached by a run (READ only: :1063 sets `SessionOn` after `start_relay` with no second probe). Withdrawn from Open.
- Mutants first attempt 22:39:28: my edit to `run_mutants.sh` put a `case` inside `$(…)` inside the command string; bash refused it (`syntax error near unexpected token ';;'`), exit 2 in 0.0 s for all five, **nothing built or run** (logs kept as `logs/M*_attempt1.log`, `mutants_progress_attempt1.txt`). Corrected MY edit once: a function `targs` (4b/4c → no `--test`; others `--test $(tname n)`), checked by printing it per mutant; new sha256 `99233842f6a8046b29fbabe9921e2a243001780abf39b30422778600af773b41`. Re-run started 22:39:46 (its progress log).


## Item 4 — R-N4 (READ + by program)
**The replacement at :518** (now inside the `[Corrected in fix round 2, R-N4: …]` bracket at `STATUS_SERVICES.md:518`): "…Now (ADDENDUM-5 R-N2) `record::folders_ok` checks `<CoAgent>`, `service/` (and `relay/`, `data/` where they are written) before EVERY open, write, rename and removal under them, and every action that starts a program re-runs it". Judged: the first half holds for the app's own opens (c15, c16, c15b, c16b, c14b, dl: 0 changes; `record::write`/`open_log`/`remove` call `folders_ok`, READ). **"every action that starts a program re-runs it" is FALSE**: the relay watcher's restart (`mod.rs:1207`) starts `coagent relay` with no `guard()` and no `folders_ok(relay/)`, and row `rr` shows the program started and its `relay.id` created through a link at `relay/`. → **false (R3-N4)**.
**The sweep** (55 lane hits from :609, 3 README hits; control found). Each hit judged; the hits that are claims about behaviour:
| Hit | Sentence (short) | Judged |
|---|---|---|
| L616, L766 | "A stranger is never shown as running, and nothing is sent to it [on every path]" | "nothing is sent": **true** on every row I ran (n1r, m2, a6, fls: 0 sent). "never shown as running": **false at a6** (a running-kind line left shown after Start session while a stranger answers, up to one watcher period) |
| L617 | "Every place the app meets a daemon that [is not adoptable] … `not_ours`" | true for the places that probe (n1r, m2, fls); a6's relay window has no probe (READ) — the sentence is about meetings, not about lines left from before; holds as worded |
| L626, L631-638 | "Every place a running-kind line can be set" (table) | true for SETTING by the code (my (a) A1-A7 match its rows); it does not list a line LEFT standing (a6) — a row my list has (W-a1) and theirs lacks: finding (ruling 7), already counted under R3-N1 |
| L654, L771 (fl/C1) | "File away … every row above → END_NOT_OURS, 0 requests" | **true** (fls; R3-N7) |
| L658, L661, L678, L767 | "The one folder check, before every write"; "No open or write call … is left outside the function" | true for the app's own opens (all plants 0); the relay child's write via `--identity-file` after an unchecked start (rr) is not an app open — wider than shown, judged with L675 |
| **L675, L699, L770** | "every action that starts a program … every relay start (:1141) … `Service::guard`"; "Start session, every daemon start, and every relay start now call `Service::guard`" | **false**: `mod.rs:1207` (watcher restart) is a relay start that calls neither (rr) |
| L680 | "The window that remains … only a program already running as the owner" | true as worded for the app's opens (folders checked owner-only, no group/other write); untested beyond READ |
| L689 | the :518 replacement | **false** (above) |
| L708 | "ten `stop_ours` calls plus `logout_daemon`'s one sender call, eleven paths" | count wrong: `git grep -c 'stop_ours('` at H3 = 10 lines = 9 calls + the definition (my (c) C1); the path list itself (11 rows) holds. Wording, Note |
| L723 | "8h's last arm … cannot be made on demand" | PENDING M-4b (below) |
| L725-732 (A2 table) | "refused (dl)" etc. | dl **true** (my row); cl, sl, rl true (c16, c15/c15b, c14b); "another user's" NOT RUN by the lane (BACKLOG) — said |
| L738 | "ten caller sites [of `.line()`]" | READ: matches my (a) (A1 list), holds |
| L739-740, L758 (A4/redsrc15) | the log line is the shared constant; row g sees it | true by READ (`sv_support/mod.rs:526-531`, `sv_one_stop_request.rs:147-151`) |
| L772 | "A1 … rows a-l (8h's last arm not run, BACKLOG)" | true as worded (not run); see L723 |
| L779-780 | suite exit 0, 37 "test result: ok"; README block exit 0 | my suite exit 0, 38 `test result:` lines (60 passed); README block: item 5 |
| L781-783 | scope; byte scan 0; pushed `services` only | **true** (item S; section 0 ls-remote) |
| L785 | "every relay on 127.0.0.1; no window, no model run…" | not contradicted by anything I ran |
| other hits (L612, L632, L641, L643, L652, L656, L659, L670, L682, L685, L690-695, L729-731, L744, L750, L753) | descriptions of what was read/changed/tested; `all` in "(all 342 lines)", "every session test", "every other test", "all [RAN]" | read; no false claim found beyond those above |
README (R2..H3 added lines): (1) "It is sent only to [the program this app started or can vouch for]" — **true** (fls, n1r, m2: 0 sent). (4) "Before each thing it writes in its folders, and before it starts a program, the app checks … `relay` … folders …; if one is a link …, nothing is written and nothing is started" — **false** (rr: the relay restarted and `relay.id` written through a link at `relay/`). (5) "it is never stopped, sent nothing, and never shown as running" — "never stopped, sent nothing" **true**; "never shown as running" **false at a6**.
**R-N4: NOT closed (R3-N4)** — the :518 replacement and the README's added sentence are false for the relay watcher's restart.


## Item 3 — R-N3 (TESTED; partial, written as each mutant ends)
**The lane's count (READ, quoted):** `tests/sv_support/mod.rs` `StopFront` sits at the daemon's socket name (the socket renamed aside), counts each request: `:480 if req["cmd"] != "status" && req["cmd"] != "shutdown" {` (others) and `:483 if req["cmd"] == "shutdown" {` (stops); `:526-531 pub fn one_request(&self, f: &StopFront, what: &str) { assert_eq!(f.stops(), 1, "{what}: stop requests sent by the app"); … !log.contains(coagent_app::service::NO_USABLE_ANSWER)`. Rows of `tests/sv_one_stop_request.rs`: a Quit (started) :40; b Quit (adopted) :53; c logout :70; d reload :83; e 8g :102; f End in Stopped :122; g the no-usable-answer positive control :137-151; h adopted under Stopped :154; i End's restart :170; j uninstall :192; k logout's busy branch :211; l 2b :245. Against my (c): the count is taken at the socket (sees a doubled request), on every `stop_ours` caller but 8h's last arm (`mod.rs:1101`), plus `logout_daemon`. `grep -n 'stop_ours('` at H3: 10 lines = **9 calls** (573, 773, 1081, 1101, 1283, 1290, 1336, 1394, 1576) + the definition (910) — the lane's "ten `stop_ours` calls" (L708) is a miscount (Note).
| Mutant | Edit (`logs/mutant_diffs.txt`) | Run | Result |
|---|---|---|---|
| **M-4** | `mod.rs:949` (+1): `let _ = self.inner.client.ask(&Request::Shutdown);` before `let stopped = match self.send_shutdown(pid) {` in `stop_ours` | `Q/m4`, target `Q/tm4` (empty), `--test sv_lifecycle_against_real_daemons --test sv_session_order_against_real_daemons --test sv_adopt_only_protected --test sv_one_stop_request`; `Compiling coagent-app v0.0.1 (/private/tmp/qa-s3-95859e/m4/apps/desktop/src-tauri)` ×1; 42.4 s | **exit 101, RED on the count**: `panicked at src-tauri/tests/sv_support/mod.rs:527:9: assertion \`left == right\` failed: a: Quit (started): stop requests sent by the app / left: 2 / right: 1`. (R2: M-4 survived, 46.6 s.) |

| **M-4b** (mine; 8h's last arm, a path the lane's count does not go through) | `mod.rs:1101` (+1): the same raw `ask(&Request::Shutdown)` before `let _ = self.stop_ours(st);` in `_ => { self.stop_relay(st); … self.set_line(Line::CouldNotStart); }` | `Q/m4b`, target `Q/tm4b`, **the whole app suite** (no `--test`); compiling line ×1; 148.9 s | **exit 0 — SURVIVES** (38 `test result:` lines, 0 FAILED). **"A survivor keeps R-N3 open" → R-N3 NOT closed (R3-N3).** |
| **M-4c** (mine; `logout_daemon`) | `mod.rs:1469` (+1) before `let _ = self.send_shutdown(s.pid);` | `Q/m4c`, `Q/tm4c`, whole suite; ×1; 93.0 s | **exit 101, RED on the count**: `panicked at src-tauri/tests/sv_support/mod.rs:527:9: … c: logout: stop requests sent by the app / left: 2 / right: 1` |
| M-13 (item 5) | `state.rs:160` app.log opened with plain `OpenOptions` (no `open_log`) | `--test sv_no_write_through_links`; ×1; 21.4 s | exit 101: `sv_no_write_through_links.rs:37:5: 6 (app.log): written through the link: …/i13/sv/kp10/out/app.log` — same as R2 (22.2 s) |
| M-14 (item 5) | `mod.rs:1010` `st.seal_failed = None;` removed; `:1250` mark for any session | `--test sv_seal_mark_per_session`; ×1; 25.6 s | exit 101: `sv_support/mod.rs:330:28: app.log lacks "the log was filed away; then the session was ended"` — same as R2 (R2 :325, the file moved 5 lines) |
**8h's last arm (L723, judged):** `mod.rs:1092-1104` — after 8g's restart, the probe's `_` arm (anything but "held, checked and audited" or "not held") stops the relay and the daemon. The lane says it "cannot be made on demand". By READ it is reached whenever that probe meets the held daemon not answering (NotRunning/NoAnswer — e.g. the daemon started in 8g exits during the relay start, which a stand-in relay that waits can arrange as a6 did) or answering without its check or log; I did not run such a row (bound of four added rows used: a6, fls, dl, rr). The lane's sentence is therefore unproven, not shown false; the decisive fact is the mutant: no test of the suite counts the stop on that path. Fix in words: one `sv_one_stop_request` row that reaches 8h's `_` arm (e.g. the 8g daemon killed while a slow stand-in relay starts) under a StopFront, asserting `one_request`.
**R-N3: NOT closed (R3-N3)** — M-4 now RED on the count (closed at `stop_ours` row a), M-4c RED, **M-4b survives**.


## Item 5 — what the round touched (TESTED, 22:45-22:53)
Rows (`logs/item5_rows.txt`, 36 rows, once each): all exit 0 but **d7, d15, q4: exit 101 "timed out: silent listens" (qa_sv_run.rs:160) — MY set-up miss**: `Q/w/silent.py` (the checker's silent listener, from `<ev1>/scripts/silent.py`, sha256 d01563d9…b655, no path in it) was not copied into `Q/w`; the helper waits for it BEFORE the app is made (WRAPPER starts `{}`, the app never ran). Copied unchanged; the three rows' folders moved aside (`Q/s/<id>_attempt1`, nothing removed); re-run once (`logs/item5_rows_silent_rerun.txt`): d7 42.3 s, d15 12.2 s, q4 11.2 s, exit 0, ROW lines identical to R2.
Compared with `<ev2>/logs/` (and `<ev1>/rows/` for s_read, s_t11, s_folder, l3), pids, ports, times, hex and the `Q` name normalised (`logs/item5_compare.txt`, `item5_cmp_*.txt`):
- **Identical (27):** n1p, n1pL, d3, d4, m1, m3, d1, d2, d5, d6, d7, d9, d10, d11, d12, d15, q1, q2, q3, q4, q5, l1, l2, s_read, s_t11, s_folder, l3.
- **Differ (9):** d13, d14 — a time printed with a different number of digits (`Some(0.N)` vs a float; normaliser only), no behaviour. d8 (n1_d8), n1a, n1b, n1c, n1d, n1L, n1e — every ROW line identical except `app_log`, which at H3 holds **one more** "a daemon answers that this app did not start or cannot vouch for (…); it is left alone and never stopped" line: Start session's 8b probe now meets the daemon through `found()` → `not_ours` (the one path, ordered by ADDENDUM-5 R-N1). Ordered change, no regression: lines, flags, stop counts and survival unchanged.
- n1p, n1pL (PC rows) print `FLAG=start: a running line (Running) while the planted daemon answers` — **identical to R2**; PC is READ only (brief section 6), recorded, not graded.
- Plants (item 2 log): c8, c10, c11a, c11b, c12 identical; c1, c1b, c2, c3, c4, c6, c7, c9 differ only by ordered changes (above).
- Mutants M-13, M-14: RED as at R2 (item 3 table).
- Handler list: the same 10 (item S). README block: below.


### README block (22:51-22:54)
`python3 -B Q/w/rd_run.py`: block byte-identical to `<ev1>/scripts/readme_block_raw.sh` (cmp); **exit 0, 180.9 s**; `Compiling coagent-app v0.0.1 (/private/tmp/qa-s3-95859e/h/apps/desktop/src-tauri)` ×3; 37 `test result: ok` (lane: 37), 59 passed, 0 failed; 4 `licenses ok`; no FAILED / NOT RUN / SKIPPED (`logs/RD.log`). **R3-N5: none.**

## Closing (22:55)
- `pgrep -fl qa-s3-95859e`, `pgrep -fl coagentd`, `pgrep -fl 'coagent relay'`, `lsof -nP -iTCP:7443`: all empty (exit 1).
- LaunchAgents record 1 = `44ff8f74714df2fae8cfc80e1fa2b5b7bea507b62ec2ef744c6e4c4d5e28e590` = record 0 ✔.
- `du -sh Q` = 10G (left in place; nothing removed).
- Verdict written: `VERDICT: NO GO — head 8f2ead02c979ae54cb857a6789447be62bfbfbad` (dash copied by program from R2's line 1, U+2014). Reasons R3-N1 (a6), R3-N3 (M-4b), R3-N4 (rr; :518 and the README). Closed: R-N2, R3-N5, R3-N6, R3-N7, R3-N8.
- Fixed (by me, in my own harness): run_mutants.sh `case` syntax; `silent.py` not copied. Deferred: none (I write no BACKLOG; the lane's fix list is in the verdict). Open: the coordinator points in the verdict.
- No addendum file `…QA-SERVICES-R3_ADDENDUM*` existed at any check (last 22:55).

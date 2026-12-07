NO GO
head b7182a39f572eaa80a2a6360bb192b9b0497ef25

# QA-SERVICES-R5: verdict on branch `services` at `b7182a39f572eaa80a2a6360bb192b9b0497ef25` (fix rounds 4 and 5: ADDENDUM-11, ADDENDUM-12)
Seat QA-SERVICES-R5 (`Q` = `/private/tmp/qa-s5-184b8b`), 2026-12-07, 18:04:45 to about 18:30 AEDT (the machine's `date`). STATUS: `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_SERVICES_R5.md`. Evidence: `gate_services_r5_tests/` next to this file (`MANIFEST.sha256` last). Diff base `H4` = `21374a5e38578211ff076d5cea3a680cbefdc67f`; `A11` = `a2260ed99f2d83bd4d136a63728aaa5c009842e0`.

## BLUF
1. **NO GO, for one reason: R5-W.** The code does what the owner ordered over a foreign program that answers: End, File away and every page command (and the tray's check) refuse it, the line turns to "A CoAgent program is running that this app did not start…", and it is sent one status request and nothing more. But the sentence the owner ruled must become true is still false in part, by READING:
   - README:72 "when another one answers, the line says so" (and the same words at `mod.rs:11-13`, `state.rs:19-20`). Once the owner is `Foreign`, a page check takes the new quiet REPEAT arm (`mod.rs:336-342`): it refuses but never sets the line. Other actions can set another line while the owner stays `Foreign`. The plainest case: **Start session from the tray over a foreign program ends with "Session: could not start; see CoAgent's window or its log"** (`tray.rs:168-172` → `mod.rs:1539-1541`, on any refusal). After that, every page check (screen 6, the Activity poll, the tray hover) meets the foreign program and the line never says so. Also after app start reaps a leftover relay (`mod.rs:498`), Start session's file/settings refusals (`:1120`, `:1139`) and the relay's own stop (`:1334`, `:1350`).
   - `found`'s doc (`mod.rs:654-658`, changed this round): "the ONE path … on every action (… the page's requests …)": a repeat is refused without `found`. `page_ask`'s doc (`:317-320`) "Any other daemon → `found`": the same.
   - Lane STATUS sentences: :1439, :1440 (the three sentences "true"), :1461 (End's sequence "after `session_end`'s own check"), :1384 ("proves (c)'s quiet repeat").
   - **The effect is small**: no running line is ever shown, nothing more is sent, and the window shows the refusal text. The repeat rule was ordered by ADDENDUM-12 1(c) (one of Friday's unreviewed additions), so the order shares the fault. The fix is a few lines (fix list F1-F3).
2. **R5-C passes.** Over a foreign program that answers, End, File away and `page_ask` return with `RunningOutsideUnchecked` (not running-kind) after one status request (rows `se`, `sfa`, `ps`-`pw`, front `(0, 0)`; the status count is READ: one per action). The six commands and `live` go through `page_ask` (source test, seven controls fired). **All four mutants are red where ordered:** `mse` at `se`; `m26` at `sfa`; `mn7` at `n1r: File away the log`; `m27` at `ps`.
3. **R5-S passes.** Scope is clean: each hunk maps to its order; the unnamed functions in `commands.rs` and `tray.rs` are byte-equal; BACKLOG, `state.rs`, `daemon.rs`, `client.rs` and `lib.rs` are unchanged. **The suite passes:** build, fmt, clippy, test, list and the four deny runs all exit 0. 38 binaries, 61 passed, 0 failed; 66 red-control lines; the list = R4's 59 + `sv_page_commands_ask_through_the_check`.
4. **Not graded, for the owner (W-N1):** a holder of the socket name that gives NO usable status answer is not identified as foreign by the code.
   - End then sends it a second status (Mac) or `end` (PC, read only).
   - `stop_ours` sends it the stop request (A7, carried by Friday).
   - So a foreign CoAgent program that is merely slow (over 5 s) could be stopped.
   - If "a program the app does not hold" includes such a holder, this is a further Major under RULED 3.

## Section 0 facts (18:06, read verbs) — ALL MATCH, no STOP Q1
- `ls-remote origin services main`: services `b7182a39f572eaa80a2a6360bb192b9b0497ef25`, main `c2f59eb8d130cb592ea3a9e8f101737b1141abdb`.
- `$H4`, `$A11` ancestors of `$HEAD5` (exit 0, 0); `rev-list --count $H4..$HEAD5` = 2; `merge-base $HEAD5 $M` = `6358137e6ba04f9b6d2cc01bcb77f9ec4f2b7c1d`; no merges in `$B..$HEAD5`.
- Lane STATUS last two lines: `b7182a39f572eaa80a2a6360bb192b9b0497ef25` / `READY FOR QA SERVICES R5` (only these read before the blind list).
- LaunchAgents record 0: `44ff8f74714df2fae8cfc80e1fa2b5b7bea507b62ec2ef744c6e4c4d5e28e590`.

(The blind list and the section 2 comparison follow, copied from STATUS.)

## BLIND LIST R5
Read before writing it: R4 verdict whole; `git diff H4 A11` and `A11 HEAD5` restricted to `src-tauri/src`, README, `ui/` (+ `--stat` names only); at HEAD5 (copied to `Q/src5/`): `mod.rs` 1-370, 410-1105, 1105-1235, 1361-1445, 1445-1730; `commands.rs`, `tray.rs` whole; `session.rs` 60-160; `daemon.rs` probe/status_of/StatusBits; `client.rs` timeouts; `state.rs` 1-30 and line texts; `lib.rs` handlers; `ui/app.js` invokes/poll. NOT read: `tests/`, commit messages, lane STATUS, ADDENDA, AFTER-BLIND.

### (a) `git grep -n 'daemon::probe(\|\.call(\|\.ask('` — HEAD5: **26** hits; control H4: **31** (= 31 - 6 `commands.rs` - 1 `tray.rs:58` + 2 `page_ask` :328, :357). Arm for a daemon the app does not hold (answers status readably, pid != held):

| # | HEAD5 line | arm | gen | owner | watchers | relay | sent to it |
|---|---|---|---|---|---|---|---|
| 1 | daemon.rs:416 | `probe` body (the status request itself) | - | - | - | - | 1 status |
| 2 | mod.rs:59 | `Ask for Client` (transport) | - | - | - | - | - |
| 3 | mod.rs:296 File away | :297-301 `!ours` -> log + **`found`** (NEW) -> `not_ours` | +1 | Foreign | watch_held ends at next wake (gen); `died` returns (gen) | **left running** (not_ours touches no relay) | 1 status |
| 4 | mod.rs:305 | AuditSeal only in arm `Up(s) if s.live` after the `!ours` arm -> held or adoptable | - | - | - | - | 0 (barring a swap after :296) |
| 5 | mod.rs:328 page_ask | :334-347: owner Foreign + not adoptable -> quiet `Err`; else `found` -> not_ours `Err` | quiet: 0; found: +1 | Foreign | as 3 | left running | 1 status |
| 6 | mod.rs:357 | the page's request only after `held` (or adopted) | - | - | - | - | 0 |
| 7 | mod.rs:507 classify | `adoptable` Err -> `not_ours` | +1 | Foreign | ended | untouched | 1 status |
| 8 | mod.rs:683 held_now | `found` -> Stranger | +1 | Foreign | ended | caller stops it (8c/8d/8h/watcher) | 1 status |
| 9 | mod.rs:808 start_daemon ready loop | `s.pid != child` -> `found` | +1 | Foreign | started child's thread: asked=true | untouched | 1 status (earlier loop probes got no Up) |
| 10 | mod.rs:823 child exited (2d) | `found` | +1 | Foreign | - | untouched | 1 status |
| 11 | mod.rs:910 died | log + `found` | +1 | Foreign | - | **left running** | 1 status |
| 12 | mod.rs:963 watch_held | log + `found`, return | +1 | Foreign | this one returns | **left running** (F4, out of scope) | 1 status per period |
| 13 | mod.rs:1002 probe_silent | `!= NoAnswer` -> `classify` -> probes again -> not_ours | +1 | Foreign | - | untouched | **2 status** (background, not an owner action; pre-existing) |
| 14 | mod.rs:1021 stop_ours | `s.pid != pid` -> `found`, Err | +1 | Foreign | asked=true | caller | 1 status |
| 15 | mod.rs:1040 stop_ours exit poll (adopted, `watch` None) | loops `probe == NotRunning && !pid_alive` every 100 ms up to EXIT_WAIT, twice (after TERM): a stranger that takes the name after the adopted one exits gets ~100-200 status | +1 | Ours -> NoAnswer line, new watch_held | new watch_held | caller | many status (race; pre-existing) |
| 16 | mod.rs:1099 send_shutdown | callers: stop_ours (after a probe that is NOT Up-other: NoAnswer -> shutdown to whatever is silent at the name), logout_daemon (held/adoptable) | - | - | - | - | shutdown only to held/adoptable, or to a SILENT program (R4 (c)) |
| 17 | mod.rs:1143 Start session 8b | `!held && !found` -> Err | +1 | Foreign | ended | none started yet | 1 status |
| 18 | mod.rs:1150 8b second probe | Up not held -> `found`, Err | +1 | Foreign | ended | none | 1 status (the first went to the held one) |
| 19 | mod.rs:1370 End | :1371-1375 `!ours` -> log + **`found`** (NEW) -> Err | +1 | Foreign | ended | **left running** | 1 status |
| 20 | mod.rs:1456 reload | log + `found` (no caller in `src/`) | +1 | Foreign | ended | - | 1 status |
| 21 | mod.rs:1501 Quit | `ours` false: no found, line not set, stop_relay, Exit | 0 | unchanged | - | stopped | 1 status |
| 22 | mod.rs:1601 logout_daemon | held/adoptable only | 0 | - | - | (stopped before) | 1 status |
| 23 | mod.rs:1629 quit_timed_out | record pid differs -> exit path | 0 | - | - | stopped by record | 1 status |
| 24 | mod.rs:1697 stop_for_uninstall | live -> SessionLive; `!ours` -> Err(Foreign); no found | 0 | unchanged | - | - | 1 status |
| 25 | session.rs:94 AuditSeal | after end_sequence's OWN `probe(ask)` (session.rs ~90, NOT matched by the grep pattern), which checks live+audit but NOT the pid | - | - | - | - | 0 unless swapped between End's probe and this one |
| 26 | session.rs:124 End | after the seal step, to any answerer | - | - | - | - | see (b) |

### (b) End, File away, page_ask at that arm; vs H4
| Action | HEAD5 state at the arm | H4 | Judgement |
|---|---|---|---|
| End (stranger, readable status) mod.rs:1370-1375 | 1 status; log "End refused..." + not_ours's line; gen+1; owner Foreign; line **RunningOutsideUnchecked**; watchers end; relay LEFT; `Err(END_NOT_OURS)` | 1 status; 1 log line; owner/gen/line unchanged (a running-kind line could stand until the periodic probe, ~10 s) | **better** (line set at the action) |
| File away (stranger) mod.rs:296-301 | same as End | same as End's H4 | **better** |
| page_ask (stranger, first meeting) :328-347 | 1 status; found -> not_ours; 2 log lines; line set; page's request NOT sent | H4: no check: the page's request (Invite, Join WITH THE BLOB, Activity, VerifyStart, VerifyConfirm WITH THE WORDS, Status) sent straight to whoever answered; line untouched | **better** |
| page_ask (repeat, owner already Foreign) | 1 status; no log; line not set; Err with the RunningOutsideUnchecked text | as above | better; but see K8 (the standing line may by then be another non-running line) |
| End over a SILENT / unreadable program (status_of None or timeout -> `_ => 0`) | Mac: End's probe + end_sequence's probe = **2 status**, then Err(Seal NoAnswer); **line unchanged** (a running-kind line standing stays); PC: status + **`end`** | same | **same** (pre-existing). Whether a silent/unreadable answerer is "a program the app does not hold" is for the AFTER-BLIND; READ only |
| End, swap between End's probe (held) and end_sequence's probe | AuditSeal + End to the stranger (end_sequence checks live+audit, not the pid) | same | same (TOCTOU, ms window) |

### (c) Commands and `live`
| Entry | via page_ask? | sent to a stranger (readable) |
|---|---|---|
| cmd_status | yes (reply reused: 1 request total when held) | 1 status |
| cmd_invite | yes | 1 status |
| cmd_join | yes (blob never sent) | 1 status |
| cmd_activity | yes (poll 500 ms on error, `wait_ms` otherwise) | 1 status per poll |
| cmd_verify_start | yes | 1 status |
| cmd_verify_confirm | yes (words never sent) | 1 status |
| tray `live` (refresh_seal: pointer enter/click, after file_log) | yes (`spawn_blocking`) | 1 status |
| cmd_end | no: `session_end` (own check) | 1 status (silent/unreadable: 2, PC +`end`; see b) |
| cmd_audit_seal, tray file_log | no: `seal_if_live` -> `Service::app()` -> `file_log` (own check) | 1 status |
| cmd_session_start, tray Start session | no: `session_start` (own check) | 1 status (Mac). The PC path (classify, then held_now) would send 2, but the page never invokes `cmd_session_start` (not in app.js) and the PC tray has no Start item |
| cmd_login_item | no daemon contact | 0 |
| tray Quit | `quit` | 1 status, then exit |

`generate_handler!`: the same ten names. `cmd_end`/`cmd_audit_seal` still take `State<Client>` and ignore it.

### (d) page_ask branches
| Branch (lines) | Sent | Line | app.log | Lock held for |
|---|---|---|---|---|
| broken (:322) | 0 | unchanged | - | not taken |
| status Err (:328-331): NotRunning / NoAnswer / timeout / NoDataDir | <=1 status | **unchanged** (a running-kind line over nothing stands; `held_now` would fix it, page_ask does not) | - | connect + up to `ANSWER_TIMEOUT` 5 s (silent program), plus a new current-thread runtime |
| unreadable (:332-334) | 1 status | unchanged | - | one round trip |
| held (:335 false) | status; then the page's request once, AFTER unlock (Status: reply reused) | unchanged | - | one status round trip; Join's 610 s is outside the lock |
| not held, owner Foreign, no record / not adoptable (:336-342) | 1 status | not set | - | round trip + record read (+ `/bin/ps` only if the record pid matches) |
| not held -> found -> not_ours (:343-346) | 1 status | RunningOutsideUnchecked | 2 lines (not_ours's + "a request of the page was refused...") | + adoptable |
| not held -> found -> adopt (held after) | status + request | adopt's line (Running / SessionLeftOpen; `Running` over a standing `SessionOn`) | "adopted..." | + ps |
| adopt, then not held (Between::Stopped, not live: adopt's stop_ours) (:347-349) | status + shutdown (to an adoptable = ours) | WaitsForSession | - | + stop wait <= 2x10 s; test-only arm (the app is Running) |

### (e) Attacks
| # | Attack | Lines | Run by |
|---|---|---|---|
| K1 | End over a stranger before the periodic probe: line at return, requests | mod.rs:1370-1375 | row `se`; mutant `mse` |
| K2 | File away over a stranger | :296-301 | row `sfa`; mutants `m26`, `mn7` |
| K3 | each page command + `live` over a stranger, first meeting: refused, line set, 1 status, request not sent | :328-347, commands.rs, tray.rs:57-64 | rows `ps pi pj pa pv pw`; mutant `m27`; source test |
| K4 | the same, held daemon (twin): the request reaches it | :335, :357 | control `pg` (read after blind) |
| K5 | repeat over a stranger (owner Foreign): quiet arm | :336-342 | read the rows (no own row allowed) |
| K6 | a command routed around page_ask (`.call(` left in commands/tray) | grep (a) | source test with seven red controls; item S |
| K7 | End over a silent / unreadable program: 2 status (Mac) or status + `end` (PC), line unchanged | session.rs ~90, :124; mod.rs:1377 | READ only (no row within bounds) |
| K8 | Foreign line overwritten (tray Start session -> `note_session_not_started` -> SessionNotStarted; app start with a reaped relay -> LeftoverRelayStopped), then page refusals take the quiet arm and never say so | tray.rs:168-172; mod.rs:494-498, :336-342 | READ only |
| K9 | TOCTOU: page_ask held -> swap -> request (Join blob) to the stranger; End probe held -> end_sequence probe stranger -> seal + end | :357; session.rs:90-124 | READ (inherent race) |
| K10 | stop_ours exit poll of an ADOPTED daemon meets a stranger: many status requests | :1037-1048 | READ (pre-existing, race) |
| K11 | Activity window + silent program: each 0.5 s poll holds the service lock up to 5 s | :325-331, app.js:156-171 | READ |
| K12 | relay left listening after End / File away / page meet a stranger (F4 class, now reachable from End too) | not_ours :644-652 | READ (F4 out of scope) |
| K13 | each of the seven red controls changes only its own body | test file | item R (read) |
| K14 | the four mutants red at the named rows | - | item M |

Blind list finished: Mon  7 Dec 2026 18:10:10 AEDT (`date`).
AFTER-BLIND first opened: Mon  7 Dec 2026 18:10:11 AEDT (`date`).


## Set-up (18:11-18:13)
- `Q/gho` (git init + fetch `services` from `<repo>`, FETCH_HEAD = HEAD5); `Q/h5` = `git archive HEAD5` untarred.
- Tools: `Q/tools/cargo/bin` -> `<proj>/tools/cargo/bin`, `Q/tools/rustup` -> `<proj>/tools/rustup`; dirs `Q/tools/home`, `Q/tools/tmp`, `Q/logs`.
- `Q/w/runin.py` sha256 before ac925054f3f5e18c766548f5ac3949a72b9f71c4e1c559935a305dccc223fe23, after 80adb18c32751a6410bca9486b569304b68a5ab8a2db747e64c826acf44773b7. Changes: `Q = '/private/tmp/qa-s4-2bd51c'` -> `qa-s5-184b8b`; `/h/scripts/env.sh` -> `/h5/scripts/env.sh`.
- `Q/w/T.sh` sha256 before a8eb07bfdf17c3217e59649e57b862da6231a32cda4003e8783cae893b9449d2, after c4793328f4e10359057fc9c4e76ca39dfd81b0a387ee7f9d6bcd9805e7eb53d8. Changes: `qa-s4-2bd51c` -> `qa-s5-184b8b` (5 places); the `deny` loop (brief section 4, verbatim) appended as the last line.
- `cargo fetch --locked` (+ `--manifest-path apps/desktop/Cargo.toml`): exit 0, 11.6 s. Floors 46/19 GiB; heavy_runs.sh printed 1.
- `Q/tr` build (`-p coagent-daemon -p coagent-cli --bins`): exit 0, 13.7 s.


## Item S — scope (TESTED, 18:14) — PASSES
- `diff --name-only H4 A11`: `service/mod.rs`, `tests/sv_stranger_never_running.rs` (= ADDENDUM-11 FILES). `A11 HEAD5`: `README.md`, `commands.rs`, `service/mod.rs`, `tray.rs`, `tests/sv_stranger_never_running.rs` (= ADDENDUM-12 FILES).
- `diff -U0` hunks, mapped: H4..A11 mod.rs `-293 +293,2` lock form (item 1), `-296 +297` `&st`->`st` (item 1), `+299` found in file_log (item 1), `-606,2 +608,3` found's doc (item 1), `+1325` found in session_end (item 1); test `+31,7` table, `+432,49` se_rows (item 2). A11..HEAD5: README `-57,2 +57,3` (item 4 case ii, lines 55-60); commands.rs 10 hunks, all inside the six commands or cmd_activity's doc (item 2 / item 4 case i); mod.rs `+312,48` page_ask (item 1), `-608,3 +656,3` found's doc (item 1); tray.rs 5 hunks in `live` / `refresh_seal` and their docs (item 2 / case i); test `+38,16` table, `+449` call, `+678,187` page_rows + source test (item 3).
- Functions the orders do not name, byte-equal H4 vs HEAD5 (script `Q/w/strip_named.py` removes the named fns with their docs and compares the rest): commands.rs rest 4199 B = 4199 B, `cmp` equal (line, cmd_end, off_thread, cmd_audit_seal, cmd_session_start, cmd_login_item, both login_item, `use` lines); tray.rs rest 7624 B = 7624 B, equal (show_main, show_activity, seal_if_live, build, consts, `use`). Controls: leaving `cmd_verify_confirm` in -> cmp exit 1; leaving `refresh_seal` in -> cmp exit 1. (My first attempt compared two EMPTY files — zsh read `$c:a` as a path modifier — and "passed"; the control caught it; redone with `${c}`.)
- `diff --quiet H4 HEAD5 --` BACKLOG.md, state.rs, daemon.rs, client.rs, lib.rs: all exit 0. Control mod.rs: exit 1.

## Mutant copies (18:14), by `Q/w/mutate.py` (anchor asserted found exactly once)
`diff -r Q/h5 Q/<m>` (full output `Q/logs/mutant_diffs.txt`; the only other lines are diff's "Directory loop detected" for the two symlinked fixture folders under `crates/coagent-daemon/tests/gate/`, present identically in both trees):
- m26: `299d298 <                 self.found(st, s);` (file_log)
- mse: `1373d1372 <                 self.found(st, s);` (session_end)
- mn7: `297c297` `Probe::Up(s) if !self.ours(st, &s, rec.as_ref()) => {` -> `Probe::Up(s) if false && !self.ours(st, &s, rec.as_ref()) => {` (file_log's guard)
- m27: `335c335` `if !Service::held(st, &s) {` -> `if false && !Service::held(st, &s) {` (page_ask)
Predictions (by reading, before any run): m26 red at `sfa` (line SessionOn at not_running); mse red at `se` (same); mn7 red at `sfa: the action` (File away falls to `_ => Err(NO_SESSION_TO_FILE)`, the stranger has no session); m27 red at `ps: the page's request was not refused`.


## Section 2 — read whole (18:10-18:20, after the AFTER-BLIND open)
Read: AFTER-BLIND (rulings bind); ADDENDUM-11; ADDENDUM-12; lane STATUS from `## ADDENDUM-11 (fix round 4)` (:1226) to the end (:1514, copied to `Q/lane_status_tail.md`, lines below cite that copy as `L:<n>`); `git diff H4 HEAD5` whole (src, README, tests); both commit messages (`a2260ed` parent `21374a5`; `b7182a3` parent `a2260ed`). Everything the lane writes = CLAIM.

### My (a)-(d) against the lane's lists, with the deciding lines
- **Send sites (lane L:226-236 vs my (a)).** The lane greps only `\.call(\|\.ask(` (8 hits); mine adds `daemon::probe(` (26 hits at HEAD5, 31 at H4). On the 8 shared hits: AGREE, except one: lane L:236 "`session.rs:94, :124` … End's sequence, after `session_end`'s own check (`ours`)". **DISAGREE in part:** `session_end` (mod.rs:1370-1377) reaches `end_sequence` (mod.rs:1389) also from its `_ => 0` arm, i.e. after a probe that got NO usable answer, with no `ours` check; and `end_sequence`'s own probe (session.rs:91) checks live+audit, not the pid. So on the Mac a holder that does not answer status usably gets 2 status (End's + end_sequence's) and nothing else; on the PC it gets status + `end` (session.rs:124). My K7. Neither grep pattern sees session.rs:91 (`probe(ask)`).
- **Per-action list (lane L:47-59 vs my (a) rows 3-24).** AGREE on start, Start session (Mac), End, File away, reload (uncalled: `git grep` finds no `.reload(` in `src/`, only tests), Quit, logout, quit_timed_out, stop_for_uninstall (only caller `uninstall.rs:127`; `uninstall::run` is called only from tests: `sv_one_stop_request.rs:204`, `sv_uninstall.rs`). Mine adds: PC Start session sends 2 status when the owner is None/Silent (classify :507 then held_now :683) — unreachable (app.js never invokes `cmd_session_start`; the PC tray has no Start item); probe_silent (:1002) 2 status (background); stop_ours's exit poll for an ADOPTED daemon (:1037-1048) many status to a stranger that takes the name after it exits (race, pre-existing).
- **(b) End / File away vs the second reader's B table (AFTER-BLIND §2).** AGREE on every row, re-read at HEAD5 (`ours` :612-614, `found` :659-676, `not_ours` :644-652, `died` gen check :897-903, watch_held gen check :957-961). The 2g row (NOTE 8): AGREE (start_daemon :839-848 keeps owner Ours with no watch_held; a `found` bumps gen; `died` :897 then returns; no restart; the line stays `RunningOutsideUnchecked` over nothing until an action — and page_ask's error arm :329-331 does not fix it).
- **(c) Commands (lane L:145-154 vs my (c)).** AGREE: the six + `live` go through `page_ask`; `cmd_end`/`cmd_audit_seal`/`cmd_session_start`/`cmd_login_item` untouched (byte-equal, item S).
- **(d) page_ask branches (lane L:127-139 vs my (d)).** AGREE on every branch. The lane's waits (L:141-143): for the app (BETWEEN = Running, mod.rs:76) a page check holds the lock for one status exchange (<= 5 s, client.rs:34, applied at client.rs:256 — lane cites :255) plus `found` (record read, `/bin/ps`); the adopt-then-stop arm (A4c) exists only under `Between::Stopped`, which only tests build. AGREE with the figures for the app; the general statement is not the longest.
- **Repeat arm (A4a) — DISAGREE with the lane's L:159 and L:214.** `set_line` sites reachable while the owner STAYS Foreign (grep `set_line(` 39 lines): :498 LeftoverRelayStopped (app start, after classify's not_ours); :1120 FileRefused and :1139 `e.line()` (Start session's guard / 8a, before its probe); :1334/:1350 RelayStoppedItself (the relay left running after a stranger, Open 1); :1540 SessionNotStarted (the tray's Start session on ANY Err, tray.rs:168-172 — so a tray Start session over a stranger ENDS with "Session: could not start; see CoAgent's window or its log"). After any of these, every page check takes the quiet arm (:336-342) and the line never says a foreign program answers (until End, File away or Start session meets it again, and the tray click overwrites that too). No running-kind line results, nothing is sent.
- **Added rows from the comparison:** none (no own rows allowed). The K-attacks the rows cannot reach stay READ.

### The sentences the AFTER-BLIND names (§5) — at source
1. L:143 `client.rs:255`: the timeout call is at `client.rs:256` (`let v = tokio::time::timeout(req.timeout(), exchange)`). Trivial; the sentence's claim is true.
2. L:143 "bounded as a whole by ANSWER_TIMEOUT": true for the app (Running); not for the test-only `Between::Stopped` adopt arm (adopt :634-637 → stop_ours waits up to 2 x EXIT_WAIT under the lock).
3. L:129 "the tray's session check answer[s] …NoFolders…": `live` returns that `Err`, but `refresh_seal` discards it (`tray.rs:84` `unwrap_or(false)`): the owner sees the item off, not the words. Imprecise; Note.
4. L:159 "This proves (c)'s quiet repeat": it proves the same refusal, app.log byte-identical and the line's VALUE; `set_line` with the same value is not visible to the row. Over-claim (see W).
5. L:21 the red copy's test differed by a `cargo fmt` reflow of one `println!` argument: no assertion changes; does not matter.
6. L:210 leftovers: the test harness explains it: `Run`'s `Drop` (sv_support/mod.rs:335-337) sends `Shutdown` to whatever answers at the app's socket name; in a red row the stranger sits behind the swapped front, so the panic's unwinding stops the stranger. I check this in my mutant runs (pgrep after each).
7. L:235 `stop_ours (:1014-1050)`: the function is :1014-1091, probe :1021, `send_shutdown` call :1053, sent :1099. Minor citation.
8. L:214 "Quit, logout and the 30 s timer send nothing and the app exits": confirmed at source (Quit `ours` :1502 false → no stop_ours; logout_daemon :1601-1605 held/adoptable only; quit_timed_out :1629-1700 sends nothing beyond its status). A7: stop_ours's own probe (:1021) only refuses Up-other; NoAnswer → shutdown (:1053).
9. `stop_for_uninstall` / `reload` unreachable from `src/`: confirmed by `git grep` (above).


## The suite (TESTED once, 18:13-18:16, cwd `Q/h5`, `Q/logs/T.log`, 206.8 s) — PASSES
- `STEP build exit 0`, `STEP fmt exit 0`, `STEP clippy exit 0` (`--all-targets --locked -- -D warnings`), `STEP test exit 0`, `STEP list exit 0`, `STEP deny aarch64-apple-darwin exit 0`, `STEP deny x86_64-apple-darwin exit 0`, `STEP deny x86_64-pc-windows-msvc exit 0`, `STEP deny aarch64-pc-windows-msvc exit 0`.
- Counts: `Compiling coagent-app v0.0.1 (/private/tmp/qa-s5-184b8b/h5/apps/desktop/src-tauri)` 3 times. 38 `test result` lines: 61 passed, 0 failed, 0 ignored. 66 "red control … fired" lines (= the lane's 66: 59 + 7). One `NOT RUN`: `pr_make_plugin_live` (PLUGIN-RENDER opt-in, not this lane's).
- `--list`: 60 tests; against `<ev4>/T_list.txt` (59): the sorted diff is exactly `+ sv_page_commands_ask_through_the_check: test`. None gone.
- Longest socket path: 101 bytes (suite), 98-99 bytes (mutant runs): all <= 103.

## Item R — rows, read in the suite's output (TESTED by the suite; READ for "own body")
Quoted from `T.log`:
```
se: End met a stranger: RunningOutsideUnchecked at its return; nothing sent
sfa: File away the log met a stranger: RunningOutsideUnchecked at its return; nothing sent
ps: the page's request status met a stranger: refused, RunningOutsideUnchecked at its return; nothing sent
pi: the page's request invite met a stranger: refused, RunningOutsideUnchecked at its return; nothing sent
pj: the page's request Join { blob: <53 bytes, not shown> } met a stranger: refused, RunningOutsideUnchecked at its return; nothing sent
pa: the page's request activity met a stranger: refused, RunningOutsideUnchecked at its return; nothing sent
pv: the page's request verify_start met a stranger: refused, RunningOutsideUnchecked at its return; nothing sent
pw: the page's request verify_confirm met a stranger: refused, RunningOutsideUnchecked at its return; nothing sent
pg ps: status -> Ok(status, pid 30497); sent 0
pg pj: Join { blob: <53 bytes, not shown> } -> Err(Refused("invite_refused")); sent 1
pg pa: activity -> Ok(Object {"dropped": Number(0), "last": Number(0), "lines": Array [], "more": Bool(false), "next": Number(0), "start": String("6051cdb8bc855dbbc3d10feda0edda1d")}); sent 1
pg pv: verify_start -> Err(Refused("no_session")); sent 1
pg pw: verify_confirm -> Err(Refused("no_session")); sent 1
pg pi: invite -> Ok(<an invitation, 3 keys>); sent 1
pg: Quit refused (A link to the other computer is being made: cancel it or let it finish first, then quit CoAgent.); the app's daemon stopped by SIGTERM
pg: the six requests through page_ask to the app's own daemon: each sent once (status: the check's own read); 0 stops; line Running
red control 1 fired: cmd_status: does not ask through page_ask alone
red control 2 fired: cmd_invite: does not ask through page_ask alone
red control 3 fired: cmd_join: does not ask through page_ask alone
red control 4 fired: cmd_activity: does not ask through page_ask alone
red control 5 fired: cmd_verify_start: does not ask through page_ask alone
red control 6 fired: cmd_verify_confirm: does not ask through page_ask alone
red control 7 fired: live: does not ask through page_ask alone
```
- Each control changes only its own body (READ, test file :795-864: `body` :795-799, `page_check` :812-835, the controls :838-864): `body(file, start)` takes the first `pub async fn <name>(` (or `fn live(`) to the next `\n}\n`; it asserts `page_ask(` occurs once in that body; `file.replacen(b, &b.replace("page_ask(", "client.call("), 1)` replaces that one body's text once, and `page_check` is run on the changed file with the other file unchanged. The named commands are distinct strings, and the check returns at the FIRST failing body in fixed order, so the error names the mutated one only if the earlier bodies pass (they are unchanged): `assert!(e.contains(name))` holds for all seven. CONFIRMED.
- The rows (READ, test file `se_rows` :455-498, `page_rows` :706-792): `se`/`sfa`, `ps`-`pw` assert the refusal, `not_running` at the return (line == RunningOutsideUnchecked), one `PAGE_REFUSED` line (page rows), `(stops, others) == (0, 0)`; `ps` adds the repeat. The front counts neither `status` nor the stop in `others` (sv_support/mod.rs:411-414): **the rows cannot see how many status requests reached the stranger** (AFTER-BLIND A8). Status counts are READ (my (a)/(b)): 1 per action.
- Rows' limits (A13, confirmed): `ps`-`pw` start from owner Ours, line Running, no session; nothing drives owner Foreign from start, owner None/Silent, a broken service, an unreadable reply, an adoption, `Between::Stopped`, the quiet repeat after another line was set (K8), or the tray. `pg` prints inner results and asserts counts and the line.

## Item M — mutants (TESTED, each once, cwd the copy, each its own new empty target; `COAGENT_TEST_BIN_DIR=Q/tr/debug`)
| Mutant | Scratch / target | Time | `Compiling coagent-app v0.0.1 (Q/<copy>/…)` | Result | Leftovers |
|---|---|---|---|---|---|
| mse | `Q/ia` / `Q/tse` | 58.6 s, exit 101 | 1 (`/private/tmp/qa-s5-184b8b/mse/apps/desktop/src-tauri`) | **RED at `se`**: `panicked at src-tauri/tests/sv_stranger_never_running.rs:132:5:` / ``assertion `left == right` failed: se`` / `left: SessionOn` / `right: RunningOutsideUnchecked`. Rows before it (…, `wc`, `wcs`) printed ok. | app's own daemon pid 42911 (`ia/sv/se20`, moved aside): SIGTERM, pgrep empty. The stranger was already gone. |
| m26 | `Q/ib` / `Q/t26` | 59.3 s, exit 101 | 1 (`…/m26/…`) | **RED at `sfa`**: `:132:5:` / ``failed: sfa`` / `left: SessionOn` / `right: RunningOutsideUnchecked`; `se` printed ok in the same build. | pid 48708 (`ib/sv/sfa21`): SIGTERM, pgrep empty. |
| mn7 | `Q/ic` / `Q/tn7` | 33.5 s, exit 101 | 1 (`…/mn7/…`) | **RED at a File away assertion, `n1r: File away the log`** (test :162-166, inside `every_action`, row `n1r` — earlier than `sfa`, so `sfa` never ran): `panicked at …:162:5:` / ``failed: n1r: File away the log`` / `left: Err("There is no live session: nothing to file away")` / `right: Err("CoAgent's program was not started by this app, so this app does not end its session or file its log.")`. My prediction named `sfa`; it fired at the first File away assertion over a stranger in the file (n1r). | none (pgrep empty). |
| m27 | `Q/id` / `Q/t27` | 81.7 s, exit 101 | 1 (`…/m27/…`) | **RED at `ps`**: `panicked at …:718:22:` / `ps: the page's request was not refused: Ok(Object {"contacts": Array [], "gate": String("off"), … "pid": Number(60836), …` (the stranger's own status reached the caller); `se`, `sfa` printed ok before it. | pid 60833 (`id/sv/ps22`): SIGTERM, pgrep empty. |
- Each mutant is red exactly where item M says (mn7: at a File away assertion, named above). The second test `sv_page_commands_ask_through_the_check` passed in each copy (`1 passed; 1 failed`): the commands are unmutated.
- **AFTER-BLIND §5.6 explained:** in every red run the STRANGER was already gone and only the app's own (moved-aside) daemon was left. `Run`'s `Drop` (sv_support/mod.rs:335-337) sends `Shutdown` to whatever answers at the app's socket name, i.e. through the swapped front to the stranger, during the panic's unwinding. The harness, not the app, ended the lane's two strangers.


## Item W — the words (READ against the code at HEAD5) — FALSE sentences found → R5-W
Sweep: `grep -n -i -w -E 'each|every|all|only|never|always|none|any|exactly'` — lane STATUS from `## ADDENDUM-11` (`Q/lane_status_tail.md`): **59 hits** (`Q/logs/sweep_lane.txt`); added doc-comment and README lines H4..HEAD5 (23 lines, `Q/logs/added_doc_lines.txt`): **7 hits** (`Q/logs/sweep_added.txt`). Control: the same grep over the added lines plus one planted line (`+/// planted control: every line here is only a test`) gives **8** = 7 + 1.

### The three sentences (H4 README:71 = HEAD5 README:72; mod.rs:11-13; state.rs:19-20)
| Sentence (part) | HEAD5 | Deciding lines |
|---|---|---|
| README:72 "never stopped and never sent anything" | Under RULED 3 the one status read is the check, not graded. Beyond it: TRUE for every program that ANSWERS status (End, File away, every page request, Start session, start, reload: 1 status, nothing more; se/sfa/ps-pw count 0 others, 0 stops). Not literal (A8: the status read itself). Cases with a holder that gives NO usable answer are below (W-N1). | mod.rs:296-301, :328-347, :1143-1146, :1370-1375 |
| README:72 "The app checks which program answers at each of its actions and, while it holds a program of its own, every 10 seconds" | TRUE (every owner-reachable action probes; watch_held at 10 s) | (a) table |
| README:72 "when another one answers, the line says so" | **FALSE in part.** The page's REPEAT arm (owner already Foreign, not adoptable) returns without setting the line (mod.rs:336-342). While the owner stays Foreign other lines can be set: the tray's Start session ends with `SessionNotStarted` on ANY refusal, the stranger's included (tray.rs:168-172 → mod.rs:1539-1541, after 8b's `found` set the not-ours line at :1147); app start sets `LeftoverRelayStopped` after classify's not_ours (mod.rs:492-499); Start session's guard/8a set `FileRefused`/`e.line()` before its probe (:1119-1121, :1137-1140); the relay left running (Open 1) sets `RelayStoppedItself` (:1334, :1350). After any of these, every page check (screen 6, the Activity poll, the tray hover's `live`) meets the stranger and the line says "Session: could not start; see CoAgent's window or its log" (or the other line), never that a foreign program answers — until End, File away or Start session meets it again (and the tray's Start session overwrites it once more). No running-kind line, nothing sent. READ (the tray cannot be run; no own row allowed). | as named |
| README:72 "so a "running" line shown before stays only until that check" | TRUE: a repeat needs owner Foreign, and every running-kind setter needs owner Ours (adopt :617-640, start_daemon :881, died :933, held_now Yes); End/File away/page's first meeting set the line through found. | (b) |
| mod.rs:11-13 "shown as not the app's from the probe that meets it: every action's own, or the held daemon's periodic one" | **FALSE in part**, the same counterexample: the page's repeat probe meets it and shows nothing. | mod.rs:336-342 |
| state.rs:19-20 "this line, not a running one, from the probe that meets it" | **FALSE in part**, the same. | same |

### Doc and README lines the diff changes
| Line | HEAD5 | Why |
|---|---|---|
| mod.rs:312-313 page_ask "the ONE check before every request of the page (its status, invitation, join, Activity and Verify commands, and the tray's session check)" | TRUE (scope fixed by the parenthesis; the source test pins the six + `live`). Note: End and File away, which the page also reaches, keep their own checks. | commands.rs, tray.rs |
| mod.rs:314-317 "Under the lock, one status request: no usable answer → that answer, nothing more sent. The daemon this app holds (or one it adopts now) → the page's request is sent once, after the lock is released" | TRUE (test-only exception: an adoption under `Between::Stopped` stops it → NotRunning, not sent, :348-350) | :325-357 |
| mod.rs:317-320 "Any other daemon → [`Service::found`]: the "not ours" line, nothing more sent; when it was already not ours before this check, nothing is logged and the line is not set again (the page polls)." | **FALSE in part**: on a repeat `found` is not called (:336-342), and the line standing need not be the "not ours" line (above). The repeat clause itself is accurate to the code. | :336-342 |
| mod.rs:654-658 found's doc "the ONE path for a daemon that answers and is not the one this app holds, on every action (…, End, File away the log, the page's requests, a stop)" | **FALSE in part**: "the page's requests" — a repeat is refused in page_ask WITHOUT found (:336-342). The order added these words (ADDENDUM-12 item 1) and ordered the repeat rule (1(c)). (Pre-existing and outside the parenthesis: Quit :1501-1502, logout_daemon :1599-1605, quit_timed_out, stop_for_uninstall meet a not-held answer without found — R4 W3.) "never sent anything": as README:72. | :336-342 |
| `// A repeat: adopted only if it has become adoptable; else refused quietly.` (:337) | TRUE | :338-342 |
| commands.rs:72-74 cmd_activity "after the page's check, one request from the cursor's `after`" | TRUE | :80-84 |
| tray.rs:55-56 `live` "by one `status` request through the page's check" | TRUE | :57-64 |
| tray.rs:79-80 refresh_seal "(off when the daemon is not there, or is not this app's)" | TRUE (also off when the service is broken) | :84 |
| README:57-59 "once before each other request of the page (so at each poll of an open Activity window)" | TRUE for the page's own daemon requests (the six through page_ask). Note: End (`cmd_end`), a service action the page triggers, sends 2 status on the Mac (mod.rs:1370 + session.rs:91); the list also omits each action's probe and the 10 s periodic probe (pre-existing). | |
| README:59-60 "the others, with no session and no waiting pairing, postpone an idle exit" | TRUE (Verify's status runs in a live session, where the README says there is no idle exit) | |

### Lane sentences (per-action list, send-site table, AFTER-BLIND-named, sweep hits) — judged; the false ones
| Lane line (copy) | Sentence | HEAD5 |
|---|---|---|
| L:214 (STATUS_SERVICES.md :1439) | "With the page behind the check, every action the owner can reach now checks. Start, Start session, End, File away (ADDENDUM-11) and every page request refuse over a stranger with the line." | **FALSE in part**: "every page request … with the line" fails on the repeat after another line (W1); "Start … with the line" fails when a leftover relay was reaped (:498 overwrites); the tray's Start session ends with SessionNotStarted. |
| L:215 (:1440) | "`mod.rs:11-12` and `state.rs:19-20`: the same reading; true." | **FALSE in part** (W1). |
| L:236 (:1461) | "`service/session.rs:94, :124` … End's sequence, after `session_end`'s own check (`ours`)" | **FALSE in part**: `session_end`'s `_ => 0` arm (mod.rs:1377) reaches `end_sequence` with no `ours` check after a probe with no usable answer; end_sequence's own probe (session.rs:91) does not check the pid. |
| L:159 (:1384) | "This proves (c)'s quiet repeat; it adds no row." | **FALSE in part** (over-claim): it proves the same refusal, app.log unchanged and the line's value, not that the line was "not set again" (a `set_line` of the same value is invisible to the row). |
| L:242 (:1467) | "Is there an owner-reachable action that sends a stranger more than a status request…? No, apart from the window above and the `stop_ours` case Friday carries." | TRUE for answering strangers, with the End two-probe window (K9) and K7's PC `end` to a non-answering holder unnamed. Note. |
| L:143 (:1368) | `client.rs:255` | the call is at `client.rs:256`. Trivial (Note). |
| L:129 (:1354) | "the six commands and the tray's session check answer …NoFolders…" | `live` returns it; `refresh_seal` discards it (tray.rs:84): the owner sees the item off. Imprecise (Note). |
| L:235 (:1460) | `stop_ours … (:1014-1050)` | function :1014-1091, probe :1021, send at :1053 → :1099. Minor citation (Note). |
| L:47-59 per-action table; L:61; L:63-65; L:68-69 (A11-era) | — | TRUE at A11 for the service's actions (the page then STOPped as Q10); L:64 "true of every `Service` action … the app exits in the three that do not change the line" TRUE at the service level (the tray's overwrite is outside `Service`). |
| L:21, :30, :72-77, :80-103, :125, :134, :138, :142, :147-154, :160, :171, :183, :217, :224, :226, :230, :238, :240, :245-253, :259-286 | process and code claims | TRUE where checkable at source or by my runs (scope, suite counts 61/66/38, red controls, mutant shapes); the rest are process CLAIMS of the lane I cannot see (B folder, its scans) — not graded. |
| L:3, :125 "re-read, whole" | process claim | not checkable; not graded. |

### W-N1 (a holder that gives no usable answer) — rated, not graded under RULED 3
- End over a holder that answers status unreadably or not at all (mod.rs:1370-1377 `_ => 0`): Mac 2 status (End's + end_sequence's, session.rs:91), then the seal-failed words; the line UNCHANGED (whatever stood, a running-kind one included — the F3 class, out of scope); PC: status + **`end`** (session.rs:124). READ.
- A7: stop_ours (mod.rs:1021-1053) refuses only an Up-other answer; after NoAnswer it sends the stop request. Owner-reachable: Start session's 8h last arm (:1218-1222; the held daemon gone/silent during the relay start and a holder at the name) and Quit (:1501-1528, with a swap between its probe and stop_ours's). A FOREIGN CoAgent program that is merely slow (> 5 s) would be stopped. READ.
- Why not graded as R5-C / RULED 3: the README's class is defined by facts only a status answer gives (pid, gate, audit, arguments); a holder with no usable answer is the code's own separate case (`Owner::Silent`, `Line::NoAnswer`); the R4 check read it the same way (its (c) table, `ss` Minor). **If Friday or the owner reads "a program the app does not hold" to include a holder that gives no usable answer, W-N1 is a further Major under RULED 3** — it does not change the line-1 verdict (already NO GO).

## Findings against the lane
| # | Rating | Where | Reproduction (one command, READ) | Fix in words |
|---|---|---|---|---|
| F1 | **NO GO (R5-W)** | README.md:72; `service/mod.rs:11-13`; `service/state.rs:19-20` — false through `mod.rs:336-342` (the repeat arm sets no line) with `tray.rs:168-172`/`mod.rs:1539-1541`, `mod.rs:498`, `:1120`, `:1139`, `:1334`, `:1350` | `git -C '<repo>' show "b7182a39f572eaa80a2a6360bb192b9b0497ef25:apps/desktop/src-tauri/src/service/mod.rs" \| sed -n '336,342p;1539,1541p'; git -C '<repo>' show "b7182a39f572eaa80a2a6360bb192b9b0497ef25:apps/desktop/src-tauri/src/tray.rs" \| sed -n '164,174p'` | In `page_ask`'s repeat arm, when `self.line() != Line::RunningOutsideUnchecked`, set it (no log line: the repeat stays quiet in app.log). Then every page check and the tray's hover check make the line say so. Also, so that the tray's own click ends true: in `tray.rs`'s `start_session` arm, do not replace a `RunningOutsideUnchecked` line with `SessionNotStarted`; and at app start do not set `LeftoverRelayStopped` over a not-ours line (log it only). Add a row: owner Foreign, another line set (`note_session_not_started()`), then `page_ask` → line `RunningOutsideUnchecked`, app.log unchanged. |
| F2 | **NO GO (R5-W)** | `mod.rs:654-658` (`found`'s doc, "the page's requests"); `mod.rs:317-320` (`page_ask`'s doc, "Any other daemon → found") | `… show "b7182a3…:…/service/mod.rs" \| sed -n '317,320p;654,658p'` | `found`'s list: "the page's first request over it (a repeat is refused in `page_ask` without it)". `page_ask`'s doc: "Any other daemon: the first time, `found` …; a repeat over a program already not ours: the same refusal without `found`, nothing logged" (and, with F1, "the line set again only if another line stands"). |
| F3 | **NO GO (R5-W)** | lane STATUS `STATUS_SERVICES.md` :1439, :1440, :1461, :1384 | `sed -n '1384p;1439,1440p;1461p' '<proj>/5_Project_History/STATUS_SERVICES.md'` | Correct each in place: :1439/:1440 name the repeat case (or cite F1's fix); :1461 "after `session_end`'s own check (`ours`) when its probe got an answer; after a probe with no usable answer, with no check (Mac: `end_sequence` probes again and stops; PC: `end` is sent)"; :1384 "proves the same refusal, app.log unchanged and the line's value; not that the line was not set again". |
| F4 | Minor (READ; not graded under RULED 3, see W-N1) | `mod.rs:1377` (`_ => 0`) → `session.rs:91`, `:124`; `mod.rs:1021-1053` (A7) | `… sed -n '1370,1389p'` of mod.rs; `sed -n '80,128p'` of session.rs | End: on a probe with no usable answer, refuse without `end_sequence` (or have `end_sequence` require the held pid). stop_ours: decide (Friday's ruling) whether a stop request may follow a probe with no usable answer. |
| F5 | Minor (words, outside section 4's set) | README.md:47-49 (Activity window: "when another daemon answers …, `RESTARTED_TEXT`, then the new daemon's lines") | READ: over a foreign program `cmd_activity` is now refused (`commands.rs:84` → `page_ask`), so its lines are never shown | Add "(a program this app does not hold is refused, with the line)" — outside ADDENDUM-12's allowed README lines. |
| F6 | Note | `mod.rs:329-331` (page_ask's error arm leaves a running-kind line over nothing; `held_now` would fix it) | READ | Not worse than H4 (the page never touched the line). |
| F7 | Note | `mod.rs:325-331` + `ui/app.js:156-171` (A4c, A6, K11): each check holds the service lock across its status ask (<= 5 s); with a silent holder the Activity poll keeps it busy ~5 s of every 5.5 s; each tray Enter/Click adds a blocked thread | READ | The lane's figures hold for the app (`BETWEEN` = Running); the adopt-then-stop wait exists only under `Between::Stopped` (tests). |
| F8 | Note | `mod.rs:839-848`, `:897` (A1, state 2g) | READ | A `found` from End/File away/the first page check disarms `died`: no restart, a stale `RunningOutsideUnchecked` over nothing until Start session. Rare. |
| F9 | Note | `mod.rs:357`; `mod.rs:1370` + `session.rs:91` (A10, K9) | READ | The window between check and request (the lane's one sentence is true); End's own two probes give a second such window (seal + `end` to a program swapped in between). |
| F10 | Note | lane STATUS :1368 (`client.rs:255` → :256), :1354 (the tray "answers" NoFolders: it discards it, `tray.rs:84`), :1460 (`stop_ours (:1014-1050)` → :1014-1091, send :1053 → :1099) | READ | Correct the citations. |
| F11 | Note | A3, A5, A9 | READ | A3: End/File away send to an ADOPTABLE daemon without adopting, `page_ask` adopts it: both fit README:72 (an adoptable program is one the app "can vouch for"). A5: a status reply without `pid` now gives `Unreadable` on the page (ordered, 1(b)); only a program that is not a CoAgent daemon of this protocol sends one. A9: a page read can stop an adopted daemon only under `Between::Stopped` (tests). |

**Closed fix list for this NO GO (complete): F1, F2, F3.** Nothing else is a stop reason. F1 needs one row (above). F4 waits on Friday's ruling (W-N1). F5 needs a FILES widening.

## Findings against the coordinator (both orders)
1. **ADDENDUM-12 1(c), the quiet REPEAT (Friday's unreviewed addition 1): its "the status line is not rewritten" is the cause of F1.** It conflicts with option b ("the status line says so") whenever another line was set while the owner stayed Foreign. Reachable: the tray's Start session, app start's reap, Start session's guard/8a refusals, the relay's own stop. The repeat's other parts hold: no app.log line (proven by `ps`), and adoption on a repeat (by reading; no row drives it). A4a (ii): an owner made Foreign by another path (start, End, File away, a watcher) means the page NEVER writes its own log line for that program. That is within the order's words; Note.
2. **ADDENDUM-12 item 1 ordered "the page's requests" into `found`'s doc** while 1(c) routes repeats around `found`: the order made the doc false (F2).
3. ADDENDUM-12 item 1(d) (Friday's addition 3, "the longest wait, both directions"): the lane's answers are true for the app. The adoption-then-stop case exists only under `Between::Stopped`, which only tests build. Asking for "the longest" in general overreaches the code the app runs; Note.
4. ADDENDUM-12 item 4 (Friday's addition 2): case (i) and case (ii) were each done with the smallest true edit (`cmd_activity`, `live`, `refresh_seal`; README 57-59). But the order limited README edits to lines 55-60, and the same round made README:47-49 false for a foreign program (F5).
5. **ADDENDUM-11 item 3's list omits `quit_timed_out`** (H4 `mod.rs:1571`, probe :1577), and "logout" names two functions (`logout_stop` :1496, `logout_daemon` :1547, probe :1549): CONFIRMED at H4. The lane listed `quit_timed_out` anyway (lane STATUS :1283).
6. **ADDENDUM-11 item 4's reason "both have their own red control here" was false** (CONFIRMED): only `file_log`'s arm had a mutant (`m11_26`), `session_end`'s had only the red-first copy. RULED 1 calls it a fault of the order. My `mse` is now that control: red at `se`.
7. The narrowing (AFTER-BLIND §4). Round 4's reason is TRUE in part: the changed lines are the two arms, and `mn7` (the earlier `m8_12`) is red at `n1r: File away the log`, so the suite's earlier assertion still guards File away's arm. Its "both have their own red control" is false (item 6). Round 5's reason ("the suite's own rows still cover" the earlier fixes): the other 15 earlier mutants have been re-run by no one in rounds 4-5. My bounds did not allow it: NOT CHECKED.
8. **A7 was carried by Friday out of the lane's round with no ruling** (ADDENDUM-12 item 4: "listed and is not a Q11 this round: Friday carries it"). It is reachable by the owner (Start session's 8h last arm; Quit in a race) with a holder that gives no usable answer. It needs a ruling (W-N1, F4).
9. The lane brief's section 7(c) (README "Build and test" from a fresh target) is named by neither order. It stays NOT CHECKED. It matters little here: no Cargo, lock, manifest or `crates/` file changed in `H4..HEAD5` (`diff --name-only`).
10. The orders' line numbers fit the code: ADDENDUM-11 at H4 (`file_log` :289, `session_end` :1310, arms :296/:1320, lock :1314-1315, 8b :1096/:1102, `found`'s doc :604-607), and ADDENDUM-12 at A11 (`file_log` :290-294, `held` :558, `found` :611, 8b :1099-1103, `found`'s doc :606-610, commands :18/:28/:35/:72/:95/:102, `off_thread` :57, `live` :56, `spawn_blocking` :71). One cite is loose: `reload` ":1405-1411" names the arm, and the function starts at :1393.
11. The brief's item M wording for `mn7` ("RED … at a File away assertion") was met at `n1r`, not at the round-4 row `sfa`: `n1r` comes first in the file. Note.
12. RULED 3 and R5-C say "a program the app does not hold" (AFTER-BLIND RULED 2: "a foreign program"). Neither says whether a holder that gives no usable answer counts. I graded it as not counting (W-N1) and say so; a ruling is needed.

## Findings against me (process)
1. My first byte-equal comparison in item S compared two EMPTY files: zsh read `$c:a…` as a path modifier, so `git show` failed. The control (leaving one command in) caught it. Redone with `${c}`; the controls then fired (`cmp` exit 1). Nothing else was affected.
2. My blind prediction for `mn7` named `sfa`; it fired earlier, at `n1r`'s File away assertion. That is still a File away assertion as item M asks.
3. STATUS heading times written from memory were corrected to the machine's `date` (18:11-18:14).
4. No `cd` was used. Nothing outside `Q`, STATUS, this verdict and the evidence folder was written.

## For the owner, in plain words
End, File away and every page command now refuse a foreign CoAgent program, send it nothing but the one status check, and turn the line to "a program this app did not start". The tests and four deliberately broken copies prove this. One gap stays: if something else changes the line while that program is still there (for example "Start session" in the menu, which then says "could not start"), later page checks keep refusing but no longer put the warning back on the line. So "the line says so" is still not always true. The fix is a few lines.

## NOT CHECKED
- The window, the tray, any real Tauri command (the tray's `live`, `refresh_seal`, Start session's tray overwrite and F1 are READ only); the app launched.
- The PC (End's `end` to a holder with no usable answer, PC Start session: READ only).
- The README "Build and test" block from a fresh target (lane brief 7(c)).
- A holder that gives no usable answer (W-N1, A7): READ; no row within the bounds.
- The quiet repeat after another line (F1), the "has become adoptable" repeat, owner Foreign/None/Silent at a page check, a broken service, an unreadable reply, `Between::Stopped`: no row drives them (A13).
- The lane's earlier 15 mutant copies; the lane's red-first copies and its B folder; its byte scans.
- How many status requests reached the stranger in the rows (the front does not count status, A8): READ.
- Rows cut for time: none (about 26 minutes by the machine's clock). `m26` was run.
- Home-network listening (only 127.0.0.1 and Unix sockets under `Q`).

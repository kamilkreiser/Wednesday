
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

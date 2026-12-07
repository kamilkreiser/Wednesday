BLOCKERS 2, FIXES 3, NOTES 4

# ADDENDUM-13, second reader's findings (for Friday)
Code read at `b7182a39` by `git show`; nothing run. "Line N" = a line of the order.

## BLOCKER 1 (lines 9, 39-40): the tray guard can show a false line. VERIFIED AT SOURCE (read, not run)
Fault: the guard keeps the line whenever `RunningOutsideUnchecked` stands, whatever the refusal was. Path: the owner is Foreign and the line is R.O.U., then the foreign program exits. The owner presses Start session. 8b gets `NotRunning` (`mod.rs:1162`), so `current` is None. In 8d, `start_relay` fails (for example `listen_addr` with Wi-Fi off, `:1241`). `held_now` gets `NotRunning`, and R.O.U. is not running-kind (`state.rs:101-111`), so the line is kept (`:692-700`). `started?` (`:1192`) then returns the relay's words. With the order's guard the tray then keeps "A CoAgent program is running that this app did not start…" while nothing runs, and the real failure is never shown. Today the tray shows `SessionNotStarted`, which is true.
Replace (line 9) old: `which the new row uses to set the other line;`
new: `which the new row uses to set the other line; the guard keys on the refusal's WORDS, not on the line standing (this narrows F1's tray clause): `Err(e) if e == crate::service::state::Line::RunningOutsideUnchecked.text()` → nothing more; any other `Err` → `note_session_not_started()` as now;`
Replace old: `| B1 | tray Start session refused | `RunningOutsideUnchecked` | kept (CHANGED) |` new: `| B1 | tray Start session refused with the words of `RunningOutsideUnchecked` (`:1148`, `:1154`, or `self.line()` after `found`) | that line | kept (CHANGED) |`
Replace old: `| B2 | tray Start session refused | any other | `SessionNotStarted` (same) |` new: `| B2 | tray Start session refused with any other words | any | `SessionNotStarted` (same) |`

## BLOCKER 2 (lines 14, 50): with "watcher unchanged", `died` restarts a daemon over the holder, and row `m` races. REASONED (not run)
Fault: the old `NoAnswer` path ran on to `:1078` `st.gen += 1`. That bump is what disarms a `died(gen)` already waiting on the lock. The new early return skips the bump. Row `m` (`sv_one_stop_request.rs:291-322`): the child `d` is KILLed during the relay's start, while Start session holds the lock. Its watcher thread (`mod.rs:795-803`, `asked` still false) calls `died(gen)`, which waits on the lock. 8h's last arm then calls `stop_ours`, which returns early without the bump. `died` then passes its gen check (`:897`), sets owner None, and probes the front: `NoAnswer`, not `Up` (`:910`). It logs "starting it again" and calls `start_daemon` (`:932`) with the session's relay flags. So, in the background after the row's `CouldNotStart`, a coagentd is spawned over the holder, and `set_line` races the row's line assert (`:313`). The app does the same whenever its child has died and a silent holder sits at the name. The old code's `:1086` also set line `NoAnswer`, and the new arm sets no line. So `:1203` returns whatever line stands (e.g. "CoAgent's program: running") as Start session's refusal.
Replace (line 14) old: `owner, record and watcher unchanged; each caller's own arm then runs as now.`
new: `then, as the left-running tail (`:1078`, `:1085-1088`) without its send or signal: the held watch marked asked (as `:1023-1025`), `st.gen += 1`, line `Line::NoAnswer`, `self.watch_held(st.gen, pid, watch.is_none())`; owner and record unchanged; each caller's own arm then runs as now (without the gen bump, `died` of a child that already exited, as in row `m`, starts a daemon over the holder after the caller returns).`
Replace (line 50) old: `| `Err(())`, one app.log line, no signal; each caller's` new: `| `Err(())`, one app.log line, no signal; gen+1, line `NoAnswer` (callers that set their own line still do), watcher renewed, `died` disarmed; each caller's`

## FIX 1 (line 20): a row for C1 can be built from existing support and is red on the old code. REASONED (helpers read at source)
`StopFront::swap` is pub (`sv_support/mod.rs:405-410`). Given a `real` path where nothing listens, the front fails its connect (`:493-495`) and closes each connection, so the holder gives no usable answer. That is row `m`'s mechanism, without a kill, so `died` never fires. The front counts `end` in `others` (`:480-482`), and `r.pc()` exists (`:164-177`). On the old Mac code, `end_sequence` probes `NoAnswer` and the session is 0, so End answers the seal-failed words (`mod.rs:1394-1396`): red on the words. On the old PC code, `end` is sent: `others` is 1. Own `#[test]`: `pl`'s failure ends the other test first. Friday ruled (a); this is for that ruling only.
Replace (line 20) old: `* End's new arm: no row this round; list C1 as UNTESTED with why (brief section 7(d)).`
new: `* End's new arm: a NEW `#[test] fn sv_end_silent_holder` in `sv_stranger_never_running.rs`, rows `pe` (`r.mac_probe(Between::Running, port, Duration::from_secs(600))`) and `pep` (`r.pc()`): start, line `Running`; `d = s.daemon_pid()`; `StopFront::swap(&r, scratch("<row>x").join("none.sock"))` (nothing behind it: a holder with no usable answer); `s.session_end()` → `Err(Line::NoAnswer.text().to_string())`; line still `Running`; `(f.stops(), f.others()) == (0, 0)`; Quit → `Exit`; `f.close()`; `kill(d, "TERM")`, `until` gone. Their rows in the module's table. In `m13_1` quote its third failure, `pe` (the seal-failed words).`
And (line 60) old: `(row `pl` and its table row only)` new: `(row `pl`, the test `sv_end_silent_holder` with rows `pe`, `pep`, and their table rows only)`

## FIX 2 (line 16): `M_STOPS` = 0 loses one thing the old row caught. VERIFIED AT SOURCE (read)
Fault: the old 1 also proved that `stop_ours` ran at 8h's last arm. With 0, deleting `let _ = self.stop_ours(st);` at `mod.rs:1220` stays green: the row's other asserts (`:312-315`) still hold. The order's "nothing the old form saw is lost" is false.
Replace old: `The old 1 caught a doubled stop (2); 0 catches any stop, so nothing the old form saw is lost.`
new: `After the count's assert, assert that `r.app_log()` holds item 4(a)'s fixed line exactly once (a positive assert; it cannot pass emptily). The old 1 caught a doubled stop and proved the stop path ran; 0 catches any stop, and the app.log assert keeps the second.`
And (line 60) old: `(`M_STOPS` and its doc only)` new: `(`M_STOPS`, its doc and that one assert in `row_m` only)`

## FIX 3 (lines 44, 51): two tables are not whole. VERIFIED AT SOURCE (read)
C4 leaves out `Probe::NoDataDir` at `:1021`: it reaches `send_shutdown` and, on failure, 4b's signal, as now. B6 leaves out other setters that can run while the owner is Foreign: `quit_timed_out` `:1638-1641` (when the record cannot be read), `:1649` and `:1660`.
Replace old: `| C4 | `stop_ours`, `Up` other pid / held pid / `NotRunning` |` new: `| C4 | `stop_ours`, `Up` other pid / held pid / `NotRunning` / `NoDataDir` |`
Replace old: `| B6 | `:1120`, `:1139`, `:1334`, `:1350` |` new: `| B6 | `:1120`, `:1139`, `:1334`, `:1350`, `quit_timed_out` `:1638-1641`, `:1649`, `:1660` |`

## NOTE 1 (line 48): C1 leaves out two changes. VERIFIED AT SOURCE (read)
On the Mac, End's words were `seal_failed_words_no_session` (`:1396`). The failed-filing mark was cleared (`:1394-1395`); the early return keeps it.
Replace old: `refused with `Line::NoAnswer.text()`; Mac: no 2nd status (CHANGED);` new: `refused with `Line::NoAnswer.text()` (CHANGED on the Mac: the seal-failed words, `:1396`); failed-filing mark kept (CHANGED: `:1394-1395` cleared it); Mac: no 2nd status (CHANGED);`

## NOTE 2 (line 14): the "FOR THE OWNER" cost leaves out End. REASONED
The app's own daemon that is busy for more than 5 s: today, on the Mac, End's second probe (`session.rs:91`) may get an answer, and on the PC `end` goes. After this round End is refused at once.
Replace old: `is left running by the app.` new: `is left running by the app, and End over it is refused until it answers again.`

## NOTE 3 (line 57): 2b's comment and log line, so the seat does not STOP on them. VERIFIED AT SOURCE (read)
`:862` "never left running without its check or its log" and `:863` "…; stopped": after `stop_ours` gives `Err` (`:864`), the unchecked child stays held (owner Ours), and app.log reads "stopped" and then "not sent". At `b7182a3` this is already the case when the 4b stop fails. It is not this round's change.
Replace old: `Any other false sentence: `STOP Q12` with the lines; do not reword.` new: ``mod.rs:862-863` (2b, already untrue at `b7182a3` when the stop fails): list them, no STOP, no edit. Any other false sentence: `STOP Q12` with the lines; do not reword.`

## NOTE 4: no replacement needed
- An adopted daemon that hangs: `watch_held` counts 3 misses and then `died` restarts over it (`:978-983`, `:932`). Pre-existing; now likelier. A6 under `Between::Stopped`: `stop_ours` → `Err`, then `WaitsForSession` over a daemon that still runs. Both are only for tests.

## Checked and found true
- The F1, F2 and F3 quotes match verdict :271-273 character for character (a python comparison of the order's lines 8, 11 and 12 against the last cell of each verdict line: True ×3). :15-19 = W-N1, :274 = F4, :275 = F5, :283 = the closed list.
- Every cited line of items 1-5 and tables A-C opened: each says what the order says. `grep -n 'stop_ours('`: the 9 callers named, plus the definition.
- Row `pl` can be built from what exists (`stranger`, `StopFront::swap`, `not_running`, a `pub` `note_session_not_started`), and it is red on the old code at its second `not_running` (repeat arm `:336-342`). Row `m` is red on the old code at 1 (front counts the stop, `sv_support/mod.rs:483-484`).
- Other tests: in tests/, `SessionNotStarted` gives 0 hits; for a positive control, the same `git grep -c -F` gives `LeftoverRelayStopped` 1 hit (`sv_relay_reaped.rs:62`, B5, which is not R.O.U.). Every other `session_end()` (23 hits, 9 files) meets a daemon that answers. The `garbled` and `slow` fronts pass `status` through, so their `stop_ours` probe answers `Up`. No other test goes red by reading.

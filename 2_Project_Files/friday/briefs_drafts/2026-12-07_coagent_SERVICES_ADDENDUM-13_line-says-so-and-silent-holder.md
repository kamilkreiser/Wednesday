ADDENDUM-13 to the SERVICES brief, from Friday, 2026-12-07. Seat SERVICES only. Reply in your STATUS under "## ADDENDUM-13 (fix round 6)". Your pane may have compacted: first re-read your brief (`2026-12-06_coagent_SERVICES_brief.md`), ADDENDUM-1 to ADDENDUM-12, this file and your STATUS whole, and say so. Do the same after any compaction during this round.

YOUR FIFTH CHECK: `…/m1_review/gate_SERVICES_R5_verdict.md`, NO GO for one reason, R5-W. Its closed fix list is F1, F2, F3 (verdict :283). Scope, suite and all four mutants passed.

WHAT THIS ROUND RESTS ON: the owner's ruling of 7 Dec 2026 on the fifth check's result, verbatim: "One more short round, then a check of those lines". Friday's ruling on the check's W-N1/F4 (verdict :15-19, :274), binding, inside the owner's earlier ruling that a program the app does not hold is refused: a holder of the socket name that gives no usable answer counts as NOT OURS and is never sent a stop or an `end`. It joins this round. Name no card or question id in anything you commit.

IN THIS ROUND (closed list; nothing else). Lines are at `b7182a39`; follow the code where it differs and say so.
1. F1, verbatim (verdict :271): "In `page_ask`'s repeat arm, when `self.line() != Line::RunningOutsideUnchecked`, set it (no log line: the repeat stays quiet in app.log). Then every page check and the tray's hover check make the line say so. Also, so that the tray's own click ends true: in `tray.rs`'s `start_session` arm, do not replace a `RunningOutsideUnchecked` line with `SessionNotStarted`; and at app start do not set `LeftoverRelayStopped` over a not-ours line (log it only). Add a row: owner Foreign, another line set (`note_session_not_started()`), then `page_ask` → line `RunningOutsideUnchecked`, app.log unchanged."
   Places: repeat arm `mod.rs:336-342`; tray arm `tray.rs:164-174` (the guard goes in `tray.rs`, not in `note_session_not_started` `mod.rs:1539-1541`, which the new row uses to set the other line; name the line by its full path, as `tray.rs:100` does, so `tray.rs`'s `use` lines stay); app start `mod.rs:495-499`.
   SUPERSEDES ADDENDUM-12 item 1(c)'s words "and the status line is not rewritten". THE QUIET-REPEAT RULE IS RETRACTED BY NAME in that part only: a repeat still writes no app.log line, is still refused with the same words, and is still adopted when it has become adoptable.
2. F2, verbatim (verdict :272): "`found`'s list: "the page's first request over it (a repeat is refused in `page_ask` without it)". `page_ask`'s doc: "Any other daemon: the first time, `found` …; a repeat over a program already not ours: the same refusal without `found`, nothing logged" (and, with F1, "the line set again only if another line stands")." Places: `mod.rs:654-658`, `mod.rs:317-320`.
3. F3, verbatim (verdict :273): "Correct each in place: :1439/:1440 name the repeat case (or cite F1's fix); :1461 "after `session_end`'s own check (`ours`) when its probe got an answer; after a probe with no usable answer, with no check (Mac: `end_sequence` probes again and stops; PC: `end` is sent)"; :1384 "proves the same refusal, app.log unchanged and the line's value; not that the line was not set again"." Mark each "[Corrected in fix round 6, ADDENDUM-13: …]". Where item 4 changes what :1461 describes, the correction says "at `b7182a3`" and cites item 4.
4. THE RULING. "No usable answer" = `Probe::NoAnswer` (`daemon.rs:390-391`, `:415-424`: accepts but times out, closes, refuses status, or a reply `status_of` cannot read).
   (a) `stop_ours` (`mod.rs:1014-1091`): its probe (`:1021`) giving `NoAnswer` → nothing sent and NO signal either (not 4b's SIGTERM to the held pid): return `Err(())` before `send_shutdown` and before any signal; one fixed app.log line in the shape of `:1026`; owner, record and watcher unchanged; each caller's own arm then runs as now. Known cost, which you write in STATUS under "FOR THE OWNER" in one plain sentence: the app's own daemon that has stopped answering is left running by the app.
   (b) `session_end` (`mod.rs:1370-1378`): a `NoAnswer` arm before `_ => 0` returns before `end_sequence` (`:1389`), nothing more sent, as Start session 8b (`:1160`) and `stop_for_uninstall` (`:1712`) already do; words `Line::NoAnswer.text()` (`state.rs:83`), as 8b answers; no new owner-visible words. `NotRunning` and `NoDataDir` stay in `_ => 0`. `session.rs` is not changed.
   (c) The test this forces: row `m` (`sv_one_stop_request.rs:285-322`) asserts `M_STOPS` = 1 stop at 8h's last arm (`:316-319`, `:324-329`), sent after a probe with no usable answer. Set it to 0 and make its doc (`:324-328`) true. The old 1 caught a doubled stop (2); 0 catches any stop, so nothing the old form saw is lost.
5. TESTS, red first.
   * Row `pl` in `sv_stranger_never_running.rs`, beside `ps` (`page_rows`, `:706-751`), its shape: start, line `Running`; `stranger`; `StopFront::swap`; `page_ask(&Request::Status)` refused, `not_running`; `s.note_session_not_started()`; assert line `SessionNotStarted` (the other line stands); `page_ask(&Request::Status)` → `Err(Line::RunningOutsideUnchecked.text())`; `not_running(&s, "pl")`; app.log byte-identical across that call; front `(0, 0)`; Quit and clean-up as `ps`. Its row in the module's table (`:38-48`). `ps`'s repeat (`:722-732`) stays as it is.
   * RED FIRST, `m13_1`: `git archive b7182a39f572eaa80a2a6360bb192b9b0497ef25` into the new empty folder `B/m13_1` plus the two test files as this round changes them, `diff -r` against the fixed tree shown, own new empty target `B/t13_1`, `COAGENT_TEST_SCRATCH=B/it13r` (new, empty), `--no-fail-fast`. Quote `Compiling coagent-app v0.0.1 (/private/tmp/sv-42f31e/m13_1/apps/desktop/src-tauri)` and both failures: `pl` (line `SessionNotStarted`), and row `m` (count 1, expected 0; this is ADDENDUM-8 item 3's "show that the red control counts 1"). Leftover daemons: SIGTERM, then `pgrep` empty, as round 5.
   * End's new arm: no row this round; list C1 as UNTESTED with why (brief section 7(d)). The tray guard and the app-start guard have no row: list each as UNTESTED with why (brief section 7(d)).

CASE TABLES (after this round; copy them into STATUS, each row with its test row or UNTESTED; "same" = as at `b7182a39`).
A. A page check (`page_ask`: the six commands, the tray's `live`).
| # | At the name | Owner before | Line before | Sent | Line after | app.log |
|---|---|---|---|---|---|---|
| A1 | service broken | any | any | nothing | same | nothing |
| A2 | nothing / no data folder | any | any | 1 status attempt | same | nothing |
| A3 | holder, no usable answer | any | any | 1 status | same | nothing |
| A4 | the held daemon | Ours | any | status, then the request once (Status: reply reused) | same | nothing |
| A5 | not held, adoptable | not Foreign | any | status; adopted; the request | adopt's line | "adopted…" |
| A6 | as A5, adoption stops it (`Between::Stopped`) | not Foreign | any | status, stop | `WaitsForSession` | same |
| A7 | not held, not adoptable | not Foreign | any | 1 status | `RunningOutsideUnchecked` | 2 lines |
| A8 | not held, adoptable now | Foreign | any | as A5 | as A5 | as A5 |
| A9 | not held, not adoptable | Foreign | `RunningOutsideUnchecked` | 1 status | not set | nothing |
| A10 | not held, not adoptable | Foreign | any other | 1 status | SET `RunningOutsideUnchecked` (CHANGED) | nothing |
B. Other setters while the owner is Foreign.
| # | Action | Line at that moment | Line after |
|---|---|---|---|
| B1 | tray Start session refused | `RunningOutsideUnchecked` | kept (CHANGED) |
| B2 | tray Start session refused | any other | `SessionNotStarted` (same) |
| B3 | tray Start session `Ok` | - | same |
| B4 | app start, relay reaped | `RunningOutsideUnchecked` | kept; log line kept (CHANGED) |
| B5 | app start, relay reaped | any other | `LeftoverRelayStopped` (same; `sv_relay_reaped.rs:62`) |
| B6 | `:1120`, `:1139`, `:1334`, `:1350` | any | same; the next page check is A10 |
C. A holder with no usable answer, by action.
| # | Action (probe) | Sent | Result |
|---|---|---|---|
| C1 | End `session_end` (:1370) | 1 status | refused with `Line::NoAnswer.text()`; Mac: no 2nd status (CHANGED); PC: no `end` (CHANGED); owner, line same |
| C2 | End, `NotRunning`/`NoDataDir` | same | same |
| C3 | `stop_ours` (:1021), any caller: `:635`, `:864`, `:1201`, `:1220`, `:1417`, `:1424`, `:1470`, `:1528`, `:1710` | 1 status, no stop (CHANGED) | `Err(())`, one app.log line, no signal; each caller's own `Err`/ignore arm as now |
| C4 | `stop_ours`, `Up` other pid / held pid / `NotRunning` | same | same |
| C5 | page check | A3 | same |
| C6 | File away (`:296`, `_` arm `:308`) | 1 status | same |
| C7 | Start session 8b (`:1143`, `:1157`, `:1160`) | 1-2 status | same |
| C8 | Quit (`:1501`), logout (`:1601`), uninstall (`:1712`), reload (`:1482`), watchers, `quit_timed_out` | status only | same |

6. THE WORDS. Re-read README:72, `mod.rs:11-13`, `state.rs:19-20` and the doc comments of `stop_ours` (`:1012-1013`, `:1020`) and `session_end` (`:1360`) against the new code; leave each if true; a doc comment of those two functions this round makes false: smallest edit, quoted before/after. README:47-49 (the check's F5, verdict :275): add "(a program this app does not hold is refused, with the line)", smallest edit, at most one added line, quoted before/after. Any other false sentence: `STOP Q12` with the lines; do not reword. Then the R-N4 sweep over what you write.
7. THE SUITE, as ADDENDUM-12 item 5, `COAGENT_TEST_SCRATCH=B/it13` (new, empty). Earlier mutant copies (this SUPERSEDES ADDENDUM-12's "for this round too" and binds this round only): re-run each earlier copy whose mutated lines lie in a function this round changes (`stop_ours`, `session_end`, `page_ask`, `start`), and `mse`; list in STATUS every earlier copy by name as RE-RUN (with its red line) or NOT RE-RUN (with the function it mutates).

FILES YOU MAY CHANGE: `service/mod.rs` (`page_ask`'s repeat arm and doc; `start`'s lines 495-499; `found`'s doc; `stop_ours`; `session_end`'s probe match; the two doc comments of item 6); `tray.rs` (the `start_session` arm only); `apps/desktop/README.md` lines 47-49 only; `tests/sv_stranger_never_running.rs` (row `pl` and its table row only); `tests/sv_one_stop_request.rs` (`M_STOPS` and its doc only); your STATUS. Any other file or line (`session.rs`, `state.rs`, `daemon.rs`, `client.rs`, `lib.rs`, `commands.rs`, `BACKLOG.md`, the rest of README included): `STOP Q12`, change nothing. A sibling place you think needs the same fix: list it and `STOP Q12`. Open 1 stays.

STILL BINDING: the brief's section 4 rules and traps (`tray.rs` included), its scope list and forbidden set (section 5), section 6 with its controls, and ADDENDUM-1 to 12 where not superseded here; your folder B; network 127.0.0.1 only; no `cd`; no removal; the byte scan with a planted control; ONE commit on top of `b7182a39f572eaa80a2a6360bb192b9b0497ef25`; push only `services`. DO NOT MERGE MAIN; your base stays `6358137e6ba04f9b6d2cc01bcb77f9ec4f2b7c1d`. ADDENDUM-10's merge-main round is not this round: Friday orders it after the sixth check. That SUPERSEDES ADDENDUM-11's "after your FIFTH check". No deploy, no landing.

THE CHECK: QA SERVICES R6, diff base `b7182a39f572eaa80a2a6360bb192b9b0497ef25`. Last lines when done: the head's full SHA, then exactly `READY FOR QA SERVICES R6`.

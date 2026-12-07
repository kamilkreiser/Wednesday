FOR FRIDAY: the drafter's notes behind `2026-12-07_coagent_SERVICES_ADDENDUM-12_page-commands-behind-the-check_DRAFT.md` (not for the seat). 2026-12-07.

Instruments. [READ] = read by `git -C '<repo>' show 'a2260ed99f2d83bd4d136a63728aaa5c009842e0:<path>'` (or a file in B by `cat`/Read). [RAN] = a read verb I ran. [REASONED] = my reasoning, not run. `<repo>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files`. Line numbers are at `a2260ed` unless named. Nothing was built or run.

## Facts [RAN]
- `git -C '<repo>' ls-remote origin services main`: `c2f59eb8d130cb592ea3a9e8f101737b1141abdb refs/heads/main`, `a2260ed99f2d83bd4d136a63728aaa5c009842e0 refs/heads/services`.
- `git -C '<repo>' log --oneline -3 services`: `a2260ed SERVICES fix round 4: …`, `21374a5 SERVICES fix round 3: …`, `8f2ead0 …`. `git rev-parse 'a2260ed…^'` = `21374a5e38578211ff076d5cea3a680cbefdc67f`.
- Read whole: the brief (340 lines), ADDENDUM-8, -10, -11, STATUS_SERVICES.md from `## ADDENDUM-11 (fix round 4)` (:1226) to the end (:1346), the R5 check brief draft and AFTER-BLIND draft. NOT read: ADDENDA 1-7 and 9, the R5 FOR-FRIDAY file.

## 1. The one check: `Service::page_ask` in `service/mod.rs`
- Why there [READ]: it needs `St`, `held` (:558, private), `found` (:611, private) and the service's own client (`Inner.client`, :241; made at :336 from the same data-folder rule as the page's `Client`: `lib.rs:24` `Client::new(client::data_dir())`; `daemon.rs` `Layout::from_env` → `plugin::paths_with` → `client::data_dir_from`, `plugin/mod.rs:179-183`). `commands.rs` cannot hold it: `lib.rs:10` `mod commands;` is private, so no test can call anything there.
- How commands reach `Service` [READ]: `Service` is in Tauri state beside `Client` (`lib.rs:24-25`). `cmd_end` takes `service: State<'_, Service>` (commands.rs:49), clones it (:52, cheap: `Arc<Inner>`, mod.rs:248-251) and runs the blocking step on its own thread (`off_thread`, :57-66). The tray reaches it by `app.state::<Service>()` (tray.rs:134, :163) or the global `Service::app()` (tray.rs:68; mod.rs:278-283, `APP_SERVICE` :1716).
- Is the probe a send? [READ] `daemon::probe` sends one `status` request (daemon.rs:415-416) on a new connection (client.rs:10-11, :232-269). So a stranger IS sent `status` at every check. By the code's own definition that is not "sent anything": the test front counts only requests other than `status` and the stop (sv_support/mod.rs:411 "Requests other than `status` and `shutdown`", :480-482), and the test says "the front counting no request other than status" (sv_stranger_never_running.rs:405-406); `mod.rs:11-12` names the probe as the way the stranger is met. **Flag [REASONED]:** README:71's literal "never sent anything" is not literally true of `status`; it holds only under that definition. The order asks the seat to say so (item 4), no rewording.

## 2. Status reads (cmd_status, tray): REAL CHOICE C1, C2
Today [READ]: `cmd_status` = one `status` (commands.rs:18-24). The page calls it when screen 6 shows and once a second for up to 120 s during the three-word wait (ui/app.js:43-46, :108-113; README:56-57 says the same). The tray's `refresh_seal` → `live` = one `status` per pointer Enter or Click on the icon (tray.rs:56-61, :77-85, :201-205). `cmd_activity` runs every 500 ms while the window is visible (app.js:157-171; README:51).
- **Shape A (gate them too):** a status read becomes two `status` requests (check, then read). Doubles that traffic; the check and the shown answer are two replies, with the race between them.
- **Shape B (the status read IS the check), DEFAULT:** one request as today; its reply is checked and, if ours, shown. No added traffic, no race for status (the reply shown is the reply checked). The order is written for B.
- **C2, the tray, DEFAULT: included (B).** Alternative: leave `tray.rs` (its read sends only `status`, which is the check's own kind); then the "File away the log" item may be enabled over a stranger, and clicking it is refused by `file_log` (mod.rs:296-300). Leaving it also keeps `tray.rs:58` a `.call(` site the order's "no `.call(`" line would have to exempt.
- Consequence under A and B alike [REASONED]: every other page request now sends `status` first, so the Activity window sends a `status` every 500 ms. README:55: "Every request but `activity` counts as activity for the daemon's idle exit". So an open Activity window now postpones an idle exit, which it did not. The app's own daemons run `--idle-exit-secs never` (README:59-60; brief W-1, T2), so the effect is on a daemon with an idle exit: a stranger or one started by hand. README:56-57's list of when `status` is sent becomes incomplete; I read it as not false (no "only"). **C5, DEFAULT: the seat re-reads README:55-60 (order item 4) and STOPs Q11 if false.** Alternative: Friday gives the words now (README is outside the round's files either way).

## 3. The race: probe says ours, the stranger swaps in before the request
[READ] The service actions do not bound it beyond elapsed time. Every request is a new connection (client.rs:10-11). `session_end` probes (mod.rs:1322), then `end_sequence` probes again (session.rs:90), then sends `audit_seal` (:94) and `end` (:124). `file_log` probes (:296), then sends `audit_seal` (:305). No reply is checked for the daemon's pid. The `st` mutex (mod.rs:242) orders the app's own steps only, not a program outside. The page commands get the same shape: the same window, plus the lock released before the request (order 1(d)), which adds no exposure (the lock never stopped an outside swap). Under B status has no window. Closing it would need a reply that names the daemon, or two requests on one connection (client.rs:10 forbids that in the app; whether the daemon accepts it: NOT READ). **Default: the seat states it in one sentence; not closed** (order item 4).

## 4. Refusal text (C7)
- **DEFAULT `Line::RunningOutsideUnchecked.text()`** (state.rs:74): "A CoAgent program is running that this app did not start or cannot vouch for; it is left alone, and Start session is refused until it is gone". Already owner-visible as Start session's refusal (mod.rs:1100, :1106). No new words.
- Alternative `END_NOT_OURS` (mod.rs:1691): "…so this app does not end its session or file its log." Wrong subject for invite or join.
- On the other arms no new words either: probe errors keep the `ClientError` texts the page shows today (client.rs:184-193); a broken service answers `Line::NoFolders` as `file_log` does (mod.rs:290-292).
- **C4, DEFAULT: held OR `found` adopts** (8b's shape, :1099; `found` is "the ONE path", :606-611). Alternative: `ours` (held or adoptable, no adoption; End's shape, :1323, :564-566). A page read through `found` can adopt: that starts a watcher, may set line `Running`, and under `Between::Stopped` stops the adopted daemon (`adopt`, :569-592, :586-589). That is a side effect of a read; 8b has the same one.
- **C3, the lock, DEFAULT: `blocking_lock` for the check only.** [REASONED] from mod.rs:97-104, :1005-1029: a page command can now wait behind a service step. Start session waits up to 10 s for the relay (brief 8f) plus 15 s `READY_WAIT`. A stop waits up to `EXIT_WAIT` twice (20 s). Quit is bounded at 30 s. So the Activity window or the status line may stall for tens of seconds during those steps; the seat states the figure. Alternative: a held-pid copy outside the mutex. That is a new mechanism, not proposed.
- **C8, DEFAULT: no filter on the request kind in `page_ask`.** `Request::Shutdown` cannot be written in `commands.rs` (pinned by as_client_has_six_commands step 8, brief Item 2 (a)), so brief §9 N5 holds. Alternative: `page_ask` sends only the six page kinds. That needs a refusal for the others and so a text.

## 5. Tests
- [READ] The integration tests cannot call the commands. `mod commands;` is private (lib.rs:10), and the commands take `tauri::State`, which needs a running Tauri app (whether `tauri`'s test feature is on: NOT READ; Cargo files are forbidden anyway). So the rows drive `page_ask`. A source test pins the wiring, with seven text red controls inside (one per command, one for `live`): that is "one mutant per command must fail at that command's row" without seven builds. One built mutant (`m12_2`) covers `page_ask`'s own check.
- Red first needs a pass-through `page_ask` in the copy: the function does not exist at `a2260ed`, and the bare new test would fail to compile, which is not red.
- Row names avoid the existing ones (`n1r m2 dd qs ss pc fk fl a6 a6x a6d a6f rb wc wcs se sfa`; `pc` is taken, :358). Stranger tags `<row>s` are 3 bytes, under `a6xs`/`sfas`.
- `pj`'s blob: as_join_blob_not_logged.rs:24-25. That test asserts the daemon refuses it as `invite_refused` (:79) [READ, not run], so `pg`'s join is answered at once rather than waiting `JOIN_TIMEOUT` 610 s (client.rs:36).
- The front: `StopFront::swap` (sv_support/mod.rs:405-409), `new` (:369), `others`/`stops` (:412, :504); `stranger` (sv_stranger_never_running.rs:87-104), `not_running` (:114-129), `gone` (:154-163).

## 6. Every send site. Both greps RUN-BY-ME at the sha, not in the worktree
`git -C '<repo>' grep -n 'client.call\|\.call(&' a2260ed99f2d83bd4d136a63728aaa5c009842e0 -- apps/desktop/src-tauri/src` (the order's pattern as given to me):
```
commands.rs:20  .call(&Request::Status)        cmd_status        no check
commands.rs:29  client.call(&Request::Invite)  cmd_invite        no check
commands.rs:39  client.call(&req)              cmd_join          no check
commands.rs:79  client.call(&req)              cmd_activity      no check
commands.rs:96  client.call(&Request::VerifyStart)   cmd_verify_start   no check
commands.rs:108 .call(&Request::VerifyConfirm{..})   cmd_verify_confirm no check
tray.rs:58      .call(&Request::Status)        live (refresh_seal) no check
```
That pattern MISSES the service's own sends. The wider `git -C '<repo>' grep -n '\.call(\|\.ask(' a2260ed… -- apps/desktop/src-tauri/src` adds:
```
service/daemon.rs:416  ask.ask(&Request::Status)       the probe itself
service/mod.rs:59      rt.block_on(self.call(r))       the Ask impl (the mechanism)
service/mod.rs:305     .ask(&Request::AuditSeal)       file_log, after its probe :296
service/mod.rs:1051    .ask(&Request::Shutdown)        send_shutdown, after stop_ours' probe :973
service/session.rs:94  ask.ask(&Request::AuditSeal)    end_sequence, after its probe :90 (session_end's :1322 first)
service/session.rs:124 ask.ask(&Request::End)          end_sequence
```
The order gives the seat the wider pattern. **Note [READ], outside this round:** `stop_ours` refuses only on `Probe::Up(s)` with another pid (mod.rs:973-982). On `NoAnswer` (something holds the name and does not answer `status`) it goes on to `send_shutdown` (:1005). The seat's site list will meet it. Whether that is a Q11 ("sends a stranger more than status") is for Friday: by the code, the arm's subject is a program that does not answer, not "a stranger answering".

## 7. Files (closed): `service/mod.rs`, `commands.rs` (six commands), `tray.rs` (only because of C2), the test file, STATUS. No merge of main. The suite as ADDENDUM-11 item 4, with a new scratch `B/it12`. The R5 diff base is `21374a5`.

## Brief and addendum sentences this order meets or supersedes
- Brief §5 Owned, verbatim: "`…/src/commands.rs` (`cmd_end`'s body and the tail)". **CONTRADICTION**: the six commands' bodies are outside it. **Superseded by name** for this round (order, FILES).
- Brief Item 3 (c): "`commands.rs`: `cmd_end`'s body (RULING 3, T9); appended at the END: `cmd_session_start`, `cmd_login_item`". Covered by the same supersession; the order leaves those three untouched.
- Brief §5: "`…/src/tray.rs`" (owned whole, no qualifier); "new `apps/desktop/src-tauri/src/service/**`"; "new `…/tests/sv_*.rs`". Met.
- Brief RULING 3: `cmd_end` "keeps its name and signature (… `client: State<'_, Client>` …, plus a `State<'_, Service>`)". Met: not touched.
- Brief RULING 1: "a `tokio::sync::Mutex` that serialises every start, stop and session step". Met: the check runs under it; the page's request does not (C3).
- Brief RULING 10: "a CLOSED set of fixed lines". Met: no new line, no new text (C7).
- Brief §5: "Tests that must stay green unedited: … `as_join_blob_not_logged`, … `as_activity_follows_watch` …". Met, named in order item 2. Their pins, [READ]: as_activity_follows_watch.rs:389-397 (`Request::Activity{after:cursor.after}` in `cmd_activity`'s body); as_handler_list_is_closed.rs:48-77 (`pub async fn <name>(` and no `serde_json::Value)` in commands.rs).
- Brief §4 traps (wire names once; refused words such as gate in any quote, comments included; step 5; step 7). Met, named.
- Brief Item 2: "Tests first (each shown failing before its code exists, or carrying its red control inside, quoted)". Met: red-first copy `m12_1` and in-test red controls.
- Brief §4 "no card id, in any committed file or commit message". Met, named.
- Brief §7 (f) "exactly `READY FOR QA SERVICES`". Superseded, as ADDENDUM-8 and -11 did, by `READY FOR QA SERVICES R5`.
- Brief §9 N5 and N8. Met (C8; order item 4).
- ADDENDUM-8: "THEN: the whole suite with every red control". **Superseded by name** for this round (order item 5), as ADDENDUM-11 item 4 did for round 4.
- ADDENDUM-10: merge-main "after your fourth check". Already moved by ADDENDUM-11 to after the fifth; restated, unchanged.
- ADDENDUM-11 FILES: "Any other file, `state.rs` and the README included: `STOP Q10`". Replaced by this order's own list with `STOP Q11`. ADDENDUM-11 "BACKLOG is not touched this round": kept. Its item 3 "do not reword": kept. Its item 4 scratch `B/it10`: a new `B/it12` (fresh scratch, no tag collision with earlier runs) [REASONED].
- Owner's ruling "then one short check of that point only. You do nothing further": this round goes past "that point". It rests on Friday's default while the owner's question is open, and is withdrawn by name if he rules otherwise. The order says so.

## Command literals in the order
UNRUN by me: every `cargo` build and test, `diff -r`, `pgrep`, `heavy_runs.sh` (path checked with `ls -d` only), and `git -C '<worktree>' grep -n '\.call(\|\.ask(' -- apps/desktop/src-tauri/src` in that form.
RUN-BY-ME (the same pattern at the sha, in `<repo>`): the two greps of section 6.

## Not established
- Whether `Client::ask` (a new current-thread runtime and `block_on`, mod.rs:55-61) and `blocking_lock` work on a tokio `spawn_blocking` thread (the tray's path). There is a precedent (tray.rs:71 → `file_log` → `ask`), but no test runs the tray.
- `pg`'s answers: `invite` with no relay flags, and `verify_start`/`verify_confirm` with no session. The front counts each as sent whatever the answer.
- Whether the daemon would take two requests on one connection (the race closure). NOT READ.
- The run time of the seven new rows (each starts two daemons; `se_rows` is the shape).
- ADDENDA 1-7 and 9 not read: a rule of theirs may bear on this round.
- Whether the owner reads "the foreign program is sent no request" as excluding the check's `status` (section 1 flag).

## What the R5 short check must now also cover (exact additions)
To `2026-12-07_coagent_QA-SERVICES-R5_check_brief_DRAFT.md`:
1. Title and owner block: add Friday's default, verbatim, and the line "this round rests on it while the owner's question is open; if he rules otherwise it is withdrawn by name: then `STOP Q<n>`". `<HEAD5>` = the head after fix round 5. **Ordered (CLOSED):** add ADDENDUM-12 items 1-4 in one paragraph. **Out of scope:** keep, and add C3's lock redesign and the race's closure.
2. Section 0: add `merge-base --is-ancestor a2260ed99f2d83bd4d136a63728aaa5c009842e0 $HEAD5` exit 0 and `rev-list --count $H4..$HEAD5` = 2 (expected).
3. Blind list: (c) becomes "each command in `commands.rs` and the tray's `live`: does it reach `page_ask`, and what does it send a stranger". Add (e): `page_ask`'s arms against each probe outcome (error, unreadable reply, held, adoptable, stranger), what is sent, the line, the lock.
4. Section 2: read the ADDENDUM-12 order whole and STATUS from `## ADDENDUM-11 (fix round 4)` to the end (both rounds).
5. Section 3: copy `Q/a11` (`a2260ed`), and mutant `Q/m27` = `<HEAD5>` with `page_ask`'s refusal arm removed by a script asserting its anchor once (`diff -r`: that arm only). Target `Q/tm27`, scratch `Q/im2`. Bounds: suite, `h4n` must-fire, `m26`, `m27` once each.
6. Section 4 S: `diff --name-only $H4 $HEAD5` = `mod.rs`, the test file, `commands.rs`, `tray.rs` (if C2 = included). Each `mod.rs` hunk named: `file_log`, `session_end`, `found`'s doc, `page_ask`. `commands.rs` hunks only in the six commands and `use` lines (`cmd_end`, `cmd_audit_seal`, `cmd_session_start`, `cmd_login_item` byte-equal). `tray.rs` hunks only in `live` and `refresh_seal`. `diff --quiet $H4 $HEAD5 -- BACKLOG.md apps/desktop/README.md apps/desktop/src-tauri/src/service/state.rs apps/desktop/src-tauri/src/service/daemon.rs apps/desktop/src-tauri/src/client.rs apps/desktop/src-tauri/src/lib.rs` exit 0.
7. New item 2b (TESTED): rows `ps pi pj pa pv pw` and `pg` quoted from the suite; `Q/m27` RED at `ps`; the source test and its seven red-control lines quoted (the red controls themselves are the lane's claims; read each replaces exactly its command's call).
8. Item 4 (words): add README:55-60. Add the site grep `git grep -n '\.call(\|\.ask('` at `<HEAD5>`, with control at `H4` (7 hits in commands.rs + tray.rs expected there: RUN-BY-ME at `a2260ed`, whose two files equal `H4`'s: [RAN] `git diff --quiet 21374a5 a2260ed -- …/commands.rs …/tray.rs` exit 0, control `…/service/mod.rs` exit 1; `--name-only` = `mod.rs` and the test file). Each hit judged. Also the seat's window sentence, its "status to a stranger" sentence, and its longest lock wait.
9. Section 5: R5-C also covers "at the return of `page_ask` over a stranger a running-kind line stands, or a request other than status reaches it; a page command or `live` not through `page_ask`; `Q/m27` not red at `ps`". R5-W also covers README:55-60.
10. NOT CHECKED: add a real Tauri command call (only `page_ask` and the source text are tested), the tray path, the race window, the lock stall, and the Activity window's idle-exit effect.
11. Time aim: about eighty minutes, not sixty [REASONED: one more mutant build, seven more rows].
To `…_AFTER-BLIND_DRAFT.md`: section 1, the ADDENDUM-12 order as a second order judged by name. A new section with the drafter's readings above: §1 flag, §2 consequence, §3, C3, C4 side effects, the §6 `stop_ours` note. New attacks: A5 `page_ask`'s error arms send nothing more (a silent holder); A6 adoption through a page read (:569-592); A7 the request after the lock is released; A8 the tray on `spawn_blocking` (no test runs it). RULED: Friday's choices C1-C8.

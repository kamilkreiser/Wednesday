0 blockers, 9 fixes, 7 notes. Second read of ADDENDUM-12 DRAFT, 2026-12-07. Code read at a2260ed99f2d83bd4d136a63728aaa5c009842e0 (present locally, `cat-file -t` = commit; equals `origin/services`). Nothing built or run. Each old text below was counted in the draft: exactly 1.

## BLOCKERS
None. Every cited line holds what the draft says (N1), the rows can pass and the red copies can fail as ordered (N7).

## FIXES

F1. 8b's re-probe is missing (C4).
OLD: `the shape of Start session 8b (:1099).`
NEW: `the shape of Start session 8b (:1099-1103): after an adoption, check again that the daemon is held (`Service::held(st, &s)`); if it is not (the adoption stopped it), answer `Ok(Err(ClientError::NotRunning))`, nothing more sent.`
WHY [READ]: `adopt` stops the daemon it adopts when it is a Mac service with `between == Stopped` and no session (mod.rs:586-589, `stop_ours`). 8b probes again for this reason (:1102-1110). Without that, a status read shows a stopped daemon as running, and any other request goes to nothing.

F2. The log grows on every poll over a stranger.
OLD: `log one fixed line naming no request content;`
NEW: `log one fixed line naming no request content, only when the owner was not already Foreign before this check (no `found`, no log, no line change on a repeat; refuse the same way);`
WHY [READ]: `found`→`not_ours` writes a line to app.log every time (mod.rs:596-603). `state::log` has no size limit (state.rs:173-177). The Activity window polls every 500 ms (app.js:156-171) and screen 6 polls once a second (app.js:103-113). Over a stranger that is 2 lines a second with no end. [REASONED] Skipping `found` when the owner is already Foreign does not change the line: it was set when the owner became Foreign.

F3. A broken service now refuses the page. Say so.
OLD: `(a) `broken` → `Err(Line::NoFolders.text())`, as `file_log` (:290-292).`
NEW: `(a) `broken` → `Err(Line::NoFolders.text())`, as `file_log` (:290-292). This is a change: today the page's own `Client` (lib.rs:24) still reaches a daemon when the service is broken; after it the six commands and the tray answer this line. Say so in STATUS.`
WHY [READ]: `broken` is set when the folders or programs cannot be found (mod.rs:312-332). Today the page's six commands do not look at it (commands.rs:18-112). Unless the order names this change, the check will find it as a regression.

F4. The source test has no delimiter for `live`, and it does not cover the whole file.
OLD: `and `live`'s body contains `page_ask(` and neither `.call(` nor `.ask(`.`
NEW: `and `live`'s body (from `fn live(` to `\n}\n`; it is not `pub` today) contains `page_ask(` and neither `.call(` nor `.ask(`; and the whole of `commands.rs` and `tray.rs`, comments aside, holds no `.call(` and no `.ask(`.`
WHY [READ]: tray.rs:56 is `async fn live(client: &Client)`. It is not `pub`, so the order's `pub async fn <name>(` cannot find it. [REASONED] A check on the bodies alone does not see a new helper in the same file that calls `client.call` for a command. The order's own line "neither `commands.rs` nor `tray.rs` holds `.call(`" is not pinned by any test.

F5. In the red copy the source test is red too.
OLD: `and its first failure (expected: `ps`).`
NEW: `and both failures: the row test at `ps`, and the source test naming `cmd_status` (the copy's commands still call `client.call`).`
WHY [READ]: the red copy holds a2260ed's commands.rs, where every command calls `.call(` (commands.rs:20, 29, 39, 79, 96, 108). The new source test therefore fails there, and with no daemons it may fail first. As written, "first failure (expected: ps)" misleads.

F6. pg's join needs a named blob.
OLD: `each of the six through `page_ask`: outer `Ok`;`
NEW: `each of the six through `page_ask`, join before invite, join with `pj`'s marker blob: outer `Ok`;`
WHY: FOR-FRIDAY §5 counts on the marker blob being refused at once (as_join_blob_not_logged.rs:78-81); the order gives it to `pj` only. [REASONED] Another blob could wait up to 610 s (client.rs:36). Join before invite: no invitation waiting, as in that test.

F7. Friday has not ruled on `stop_ours`. The seat will meet it and stop.
OLD: `If an action the owner can reach still sends a stranger more than a status request`
NEW: `(`stop_ours` sending the stop request after a probe that got no answer, mod.rs:973-1005, is listed and is not a Q11 this round: Friday carries it.) If an action the owner can reach still sends a stranger more than a status request`
WHY [READ]: FOR-FRIDAY §6 leaves this to Friday. The wider grep finds mod.rs:1051; the arm runs on `NoAnswer` with no pid check (mod.rs:973-982). Unruled, the round predictably ends at STOP Q11.

F8. The doc comments the change touches are not in the re-read.
OLD: `and README:55-60 (when the app sends `status`) against the new code; leave each as it is if true.`
NEW: `README:55-60 (when the app sends `status`), the doc comments of the six commands, of `live` and of `refresh_seal`, and commands.rs:1-3, against the new code; leave each as it is if true.`
WHY [READ]: `cmd_activity`'s comment says "one request from the cursor's `after`" (commands.rs:68-70). After this round it sends two. `refresh_seal` says "off when the daemon is not there" (tray.rs:76); after this round it is also off for a stranger. FILES allows only parameters, bodies and `use` lines, and brief §9 N8 makes a sentence the code contradicts a NO GO.

F9. Pin the activity literal's trailing comma.
OLD: `` `Request::Activity { after: cursor.after }` stays in `cmd_activity` (`as_activity_follows_watch.rs:389-397`). ``
NEW: `` `Request::Activity { after: cursor.after }` stays in `cmd_activity` (`as_activity_follows_watch.rs:389-397`), laid out as now with `after: cursor.after,` on its own line (red control 4 replaces exactly that text, :468-471). ``
WHY [READ]: red control 4 is `s.replace("after: cursor.after,", …)` with `expect_err`. If the literal is written on one line with no comma, that red control does not fire and a test the brief says must stay unedited goes red.

## NOTES
N1 [READ] Every citation matches at a2260ed: mod.rs 290-292, 293-294, 558, 606-610, 611, 1099, 1100, 11-12; commands.rs 18, 28, 35, 47-54, 57-66, 72, 95, 102; tray.rs 56-61, 71; daemon.rs 397; client.rs 36; sv_stranger 438-481; sv_support 411-414 and 480-482; as_join 24-25; as_activity 389-397; README 55-60 and 71; state.rs 19-20.
N2 [READ] Moving to `State<'_, Service>` breaks no pin. as_handler_list_is_closed.rs:60-75 checks only `pub async fn <name>(` and the absence of `serde_json::Value)`. sv_seam_is_test_only.rs:69-77 checks only that no signature names Config or Listen. lib.rs:24-25 already manages `Service`, and the handler list does not change. [REASONED] clippy `-D warnings` will flag any `use` left unused (tray.rs:13 `ClientError` if `live`'s type changes).
N3 [READ] README:55-59 lists when `status` is sent and says what postpones an idle exit. Now every Activity poll sends `status`, which counts, so an open Activity window postpones an idle exit. A STOP Q11 under C5 is likely. Friday may want to rule now.
N4 [REASONED] cmd_status now passes through `status_of`, which needs `pid` (daemon.rs:362-371, 397-398). A status reply without `pid` used to be shown; now it is `Unreadable`.
N5 [READ] The lock works both ways. A program that holds the name and never answers keeps each page check under the lock for up to `ANSWER_TIMEOUT` 5 s (client.rs:34), and Activity polls again 500 ms after each failure. So a service step can wait about 5 s behind a page check. The seat's "longest wait" should give both directions.
N6 [REASONED] Each tray Enter (tray.rs:201-204) now queues a blocking task behind the lock.
N7 [READ] The arithmetic holds. `ps`: the front does not count `status` (sv_support:480-482), so (0,0) holds after the check's one status. In the pass-through copy `page_ask(&Status)` answers `Ok`, so the row is red at `ps`. m12_2 likewise. The `\n}\n` delimiter already works on this file (as_activity_follows_watch.rs:389). `Request` is owned and `Send`, so `off_thread(move || s.page_ask(&req))` builds; `Inner.client` is mod.rs:241.

## Friday's rulings C1-C8
| | Carried? | Draft's words |
|---|---|---|
| C1 | Yes | "the status read IS the check: one request, as today" |
| C2 | Yes | "The tray's `live` (`tray.rs:56-61`) asks `page_ask(&Request::Status)` the same way" |
| C3 | Yes | "Under the lock"; "Say in STATUS the longest time a page command can now wait for the lock" (see N5) |
| C4 | Partly | "held (`Service::held`, :558) or `self.found(st, s)` (:611) adopts it: the shape of Start session 8b"; 8b's re-probe is missing (F1) |
| C5 | Yes | "Re-read … README:55-60 (when the app sends `status`) … a sentence above is false: `STOP Q11`" |
| C7 | Yes | "`Err(Line::RunningOutsideUnchecked.text())`, the words Start session already refuses with (:1100). No new owner-visible words." |
| C8 | Implicit | "Any other: release the lock, then send `req` once"; no filter is named. Adding "no filter on the request kind" would remove any doubt |
The draft departs from the FOR-FRIDAY choices list nowhere. FOR-FRIDAY items the order does not carry: the `stop_ours` reading (F7) and pg's join blob (F6).

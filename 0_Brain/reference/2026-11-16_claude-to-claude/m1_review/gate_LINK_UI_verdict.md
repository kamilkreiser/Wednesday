VERDICT: NO GO — head 113217d39a05075a82efba41a4e833835ac74500
Check: QA-LINK-UI, independent check of lane LINK-UI (`git diff M H`, M = `82617aeec08413eade5180d3596ca2eebd44e22b`), against `<lb>` with `<a1>`, `<a2>`, the AFTER-BLIND file and ADDENDUM-1 (slot rule). Seat log: `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_LINK_UI.md` (every run, edit, wait and correction with its time). Evidence: `gate_link_ui_tests/` beside this file (`MANIFEST.sha256` last). Nothing of the project was edited; no window, no app run, no dialog, no model run, no network but section 0's `ls-remote`.

## BLUF
1. **The code does NOT stay secret by test on every path.** The product itself leaked it nowhere I could find: P-1 found no code after a successful pairing, a failed key exchange, a dead code, a dead port, a refusal before any network action, or session_active. Tauri's logging of arguments is not compiled. But two required mutants that put the code into a log and into the window title passed EVERY lane test (X-2b: the Mac's press prints the code; X-3b: `document.title = code`). Each is a NO GO item (N2).
2. **The Mac's screen can lie, once, in a narrow race.** If the PC finishes pairing in the code's last ~2 seconds, the Mac shows "The link did not complete. Make a new code." on a link that is made. It stops checking and never corrects itself, and "Make a new code" then ends that link (N3/N7). Otherwise it never says "answered" before `connected` (30 combinations run) and never calls a forming link failed for any status the daemon at M produces.
3. Scope is clean (N1 none): 22 paths, all OWNED or granted; `app.js` and `wz_words.rs` differ in exactly their one granted line each.
4. The suite is green: (T1) every STEP 0, 72 result lines, 164 passed, deny 4×0. (T2) green twice. Fourteen required mutants (X-1 to X-10 with their a/b parts) and the X-11 loosenings were run: 11 mutants killed, X-2b and X-3b survive, X-9b survives (Minor).
5. Fixes are small and all in tests and one page function: see the closed fix list.

## Section 0 facts (TESTED 20:13:31)
`ls-remote origin link-ui main`: link-ui = `H`, main = `M`; `cat-file -t H` = commit; `merge-base M H` = `M`; 6 commits `M..H`, each one parent, 19:21:52-19:38:19 (all after the 19:14:31 resume); `<ls>`'s last two lines `H` / `READY FOR QA LINK-UI`. `Q` made 20:13. LaunchAgents record 0 sha256 `1a499ed27da127da1ed3b5be6c163b5910874a967218c9c140fee2a35de6667c`. df 268 GiB / 36 GiB; ncpu 12, load 2.88. Longest socket path 102 bytes (≤ 103).

## BLIND LIST
Written 20:20:01, in STATUS by 20:20:56; AFTER-BLIND opened 20:21:01. BL-1 to BL-10 and both comparison lists are in STATUS (section "BLIND LIST" and the two lists under it). In short, the lane tests held what my list did not: one page context and id check, the words-in-place test, the R4 table, mismatch and unreadable replies, the wire lines, n-3, and the `app.js:83` pin. My items the lane did not test: scans after success, failed PAKE and dead code, and of the Mac's press; page routes by attribute, title and URL; unknown word with no session; the countdown race; what "Make a new code" ends; a silent blank code; `disabled` on the buttons and upper-case `DISABLED`; the truth of PC_CODE_REFUSED; the check button before a link; X-11 loosenings with no control.

## (D) Scope — TESTED 20:22:17 (< 1 s each)
22 paths, all OWNED or GRANTED (A.1 `link.rs`, A.2 `wz_words.rs`, D.2 `app.js`); the allowed-pattern filter prints nothing (control on the WIZARD lane: 19). The forbidden-set form prints only `wz_words.rs` and `app.js` (control 18). `app.js` differs in line index 46 only and `wz_words.rs` in 302 only, by program (control: 2 lines). Pinned-test hunks: all permitted; Notes: `as_client_has_six_commands` changed two comment lines inside `check` ("nine" → "eleven"), and `as_ipc_against_a_real_daemon`'s doc was rewritten more widely than "eight requests corrected" (comment/doc only). No old check of a pinned test was dropped; I compared each old assertion of `as_short_code_is_inert` with its place in the replacement. `client.rs`: 16 hunks, each mapped to an R1 clause. `commands.rs`: `use crate::link;` plus two commands at the end. `lib.rs`: one module line and two names. `index.html`: screen 1's two sentences, section 6 and one script line. BACKLOG: append only. **No N1.**

## (S) The secret
- **Hops at H:**
  - `link.js:151-152`: read, then cleared at once.
  - `link.js:159`: sent with `invoke`.
  - `commands.rs:294`: the String is moved into `Zeroizing`; no copy.
  - `link.rs:396-399`: `join_press`; the address is refused before anything is sent.
  - `client.rs:172-190`: one `Zeroizing<Vec>`, sized `(code+url)*6+256`, never grows. `write_all` goes to an unbuffered socket (`coagent-ipc/src/stream.rs:20-24,52-58`).
  - Mac: the client's `Value` is not wiped (BACKLOG 1, said in `link.rs:20-21`). `InviteView` derives no `Debug`: its `Debug` is hand-written (`:286-297`) and its `Drop` wipes the code (`:299-303`).
  - No `#[derive(Debug)]` is on any type holding the code. No print or log site in `src/` formats a request or an answer.
- **P-1** (TESTED 21:51:24-21:51:55, 31 s; probe `tests/qlk_probe.rs` in `Q/p1`):
  - Children joined through `link::join_press` and the real client. The child's whole output and every file under the run folder (daemon data, logs and homes) were scanned for the code and for its words joined.
  - Outcomes covered: (a) paired, then both connected; (b) pairing failed with the words turned round ("pairing FAILED" is in the joiner's log); (e) dead code; (f) dead port; (c) address refused before any network action; (d) session_active.
  - **0 hits.** Control: a planted line and a planted file, 2 hits.
  - Lane scans exist for the marker (i), the dead port (ii) and the inviter (iii) only. **(a), (b), (e) and (d) are scanned by no lane test: Minor** (RULED 2), and a finding against the lane brief (Item 3 ordered (i)-(iii) only).
- **P-2** (READ): body-recording spans exist in tauri 2.13.0 (`ipc/protocol.rs:64-71,191-197`) and wry 0.58.2 (`wry_web_view_delegate.rs:63`). All are `#[cfg(feature = "tracing")]`. The app enables `["tray-icon"]` only; in `Cargo.lock`, tauri's dependencies list `log` and not `tracing`, and `tracing` is optional in wry. No logger or subscriber is installed: `git grep` exit 1, with a control hit. **Route closed as built.** Note: turning on tauri's `tracing` feature later would record the code, and nothing pins that.
- **P-3** (TESTED, harness probe): the code sits only in `code-show.value` while waiting, cleared on connected, finishing, expiry and a new press; on the PC only in `code-entry`, cleared at the press, and in the one `invoke` argument. No page global holds it (54 names dumped).
  - Not visible to the harness: the JS local `code` across the `await`, the web view's own copies. The promise "the page holds it only in the one field that shows it" is wider than the page can guarantee on the PC (the local and the invoke payload): **Note**.

## (P) The screen's truth (harness TESTED 20:25:43-20:26:20; scenarios and outputs in `pc/`)
- **Truth table:** state (waiting, done, failed, confirming, absent) × session (absent, live, ended) × connected. The full table, with each row marked as producible at M or not and engine.rs lines, is in STATUS.
  - No row shows the answered line before `connected`.
  - The failure line appears for (done, absent): not producible, since `self.sess` is set before `Done` (`engine.rs:2776`, then `:2781`).
  - The failure line also appears for (unknown, absent/ended): not producible at M → **D.4 met for every status the daemon at M produces. The unknown word without a session reads as failure: Minor (RULED 3).** `lk_page` tests "confirming" only with a session.
- **Countdown race: CONFIRMED** (`pc/race_0s_timed.json`).
  - Scenario: waiting until page time T+598, then (done, live) as a PAKE completes in the code's last 2 s.
  - Result: "The link did not complete. Make a new code." only; zero status reads after that; still not corrected when `connected` became true; "Make a new code" then sent `cmd_end` (`Service::session_end`: ends the session and stops the relay, `service/mod.rs:1398-1460`) and a second `invite_code`.
  - Control (done from T+596): finishing, then answered.
  - Producible at M: the daemon's 600 s run from `started` (`engine.rs:1928`), set before the answer reaches the page, and `Done` with a live session is set at any time up to 600 s (`:2776-2782`, `:3291`).
  - **N3, and N7 (counted once).**
- **The wait:** 60 s in both places. At 30 s and 59 s: finishing, button hidden. At 61 s and 66 s: did-not-finish, button shown.
- **Presses:**
  - A double click while a request is outstanding sends one request on each machine.
  - A click after a refusal sends a second request (intended).
  - A blank code sends nothing and shows nothing (Note).
  - An empty address sends `cmd_join_code` with `address: ""`; Rust refuses it before anything reaches the daemon.
- **Fields and buttons as loaded:** no `disabled` on any of them (read).
  - X-9a (`code-entry`) was killed by `as_short_code_is_inert` (f).
  - The buttons' `disabled` is read by no test (X-9b survives).
  - `has_attr` is case-sensitive, so a `DISABLED` would pass (read).
  - The harness models no `disabled`.
- **Refusals → sentences:** the table is in STATUS. Mac: every sentence TRUE.
  - PC: PC_CODE_REFUSED is also shown for "pairing failed" sent for a 600 s time-out, the owner's own End (`engine.rs:2451`) and the Mac leaving: "not accepted" is **wider (Minor)**.
  - `state_not_saved` after the welcome (`:2826-2842`) shows a refusal and Link again on a link that is made: **Minor**.
  - PC_NO_LINK is reachable only beyond 610 s, since the daemon answers at 600 s.
- **Check words:** `verify-start` is never hidden. A click before any link sends `cmd_verify_start` on both machines → `<lb>` R7 does not hold as built, and no test pins it: **Minor** (RULED 2). It shows the daemon's refusal, so it does not mislead.
- **Local-only:** shown from the answer's own field only, both ways by scenario.

## (M) Mutants (every run: own copy and empty target, load gate, home in Q; times, loads and first failing lines in STATUS; logs and diffs in `m/`)
| mutant | property | expected red | went red (first failing line) | verdict |
|---|---|---|---|---|
| X-1 eprintln in `join_press` | PC code not logged | as_join_code_not_logged (i) | `as_join_blob_not_logged.rs:256:5` "(i) the marker is in the child's output" | killed (56 s) |
| X-2a println in `invite_view` | Mac code not logged | (iii) | `:244:9` "(iii) the code is in the inviter child's output" | killed (30 s) |
| **X-2b println in `invite_press`** | Mac code not logged | survives (RULED 9) | none: 6/6 named tests pass; the WHOLE suite on the copy: 72 ok, 164 passed, and the log holds 2 printed codes (one from a real daemon) | **SURVIVES → N2** |
| X-3a `localStorage.setItem` | not stored | inert | `as_short_code_is_inert.rs:286:15` "ui/link.js: localstorage"; lk_page red by crash (harness has no localStorage) | killed (28 s) |
| **X-3b `document.title = v.code`** | not stored or shown elsewhere | (none expected) | none: inert, web_view_rules, lk_page pass; the WHOLE suite on the copy: 72 ok, 164 passed | **SURVIVES → N2** |
| X-4 `Debug` prints the code | redacted Debug | client tests | `client.rs:413:9` (debug_never_shows_the_blob) and `as_join_blob_not_logged.rs:188:5` | killed (29 s) |
| X-5 size by code alone | buffer never grows | the_line_buffer_never_grows | `client.rs:392:9` "the line's buffer grew" | killed (47 s) |
| X-6 answered on session_live | no false linked | lk_page | `lk_page.rs:295:48` "done: no finishing line" | killed (26 s) |
| X-7 `link.js:116` branch off | unknown word not failure | lk_page | `lk_page.rs:295:48` "done: the failure line was shown" (the `confirming` check comes next in the same test) | killed (25 s) |
| X-8a PC Link not hidden (copy `x8b`) | one send | lk_page | `lk_page.rs:506:25` "cmd_join_code calls: [two]" | killed (25 s) |
| X-8b Mac button not hidden (copy `x8a`) | one send | lk_page | `lk_page.rs:465:28` "2 cmd_invite_code for two clicks" | killed (47 s) |
| X-9a `disabled` on code-entry | field usable | inert (f) | `as_short_code_is_inert.rs:286:15` "code-entry is disabled" | killed (24 s) |
| X-9b `disabled` on `code-link` | button usable | (none expected) | none | survives → Minor (N5) |
| X-10 `app.js:46` writes Linked | no false linked | lk_page pin | `lk_page.rs:170:5` ["Linked"] | killed (25 s) |
The X-8 copies were named the other way round from the brief; the labels are corrected (said in STATUS before judging).

**X-11** (one shared copy `Q/x11`, allowed by RULED 5; my grep showed no test reads the seven test files except `pk_identifier_one_place`, which walks `apps/desktop` for the identifier, and no loosening wrote it):
- as_short_code_is_inert: RED by its own control 9, "did not fire".
- as_join_blob_not_logged (scan (iii) skipped): **SURVIVES**. This attacks the secret's guard: by N5's literal words → N2. The product is clean there (X-2a killed by the unloosened test), so I grade it as written and flag N5's ambiguity to the coordinator.
- as_ipc_against_a_real_daemon (check-words assert dropped): SURVIVES, Minor.
- as_client_has_six_commands, as_handler_list_is_closed, as_web_view_rules: RED on their main comparison (constants, not controls).
- wz_words: SURVIVES, Note against the coordinator's grant.

## (T) The suite
**(T1)** 20:48:35-20:53:36 (301 s; `t1/suite.log`, sha256 `d42c2523ae5eb990b9b9f9bea260d9ad60f33a48cc5cd9624bab3e15f76688b7`, 141,412 bytes).
- Steps and tools:
  - STEP root/build/fmt/clippy/test 0; deny on four targets 0, offline.
  - `rustc 1.100.0 (0ef1bc386 2026-11-09)`; node `/opt/homebrew/bin/node` v26.8.1.
  - `Compiling coagent-app v0.0.1 (/private/tmp/qlk-113217d/h/apps/desktop/src-tauri)` ×3.
- Counts:
  - 67 `Running` lines (65 test files + lib + main) and 1 Doc-tests.
  - 72 `test result: ok` lines = 68 + 4 child lines printed by `as_join_blob_not_logged`.
  - **164 passed, 0 failed, 0 ignored** (160 counted once per binary).
  - Every lk_ test passed: address 5, invite_view 6, join_words 5, page 10, words 1.
- Controls:
  - Rule A (`control [^ ]+ fired`, any case): H 134, M 139.
  - Rule B (`control.*fired`, any case): **H 208, M 191**. The difference of +17 is the replaced inert (12 vs 6), lk_page 6 and lk_words 5. Rule A drops because inert now prints "red control <n> (…) fired".
  - `did not fire`: 0.
- Other lines:
  - 2 panics, both `wz_start` (meant, as at M).
  - Warnings: `rand_core` ×2 lines, carried.
  - The same 3 SKIPPED / NOT RUN / NOT checked lines as M. No lane test skipped itself.
  - Code-shape hits in the log: 4, none a code (a crate name and a target name).
  - The leftover hand-over file `it/jc0-code` sits inside the test scratch: Note (RULED 7).
- RULED 6: the owner's CoAgent folder does not exist before or after (`exists 1`), so no listing was made. `pgrep` of Q is empty after.
| figure | M (`<r2>`) | H (mine) | lane (c5, began 19:38:53, after 19:14:31) | placed |
|---|---|---|---|---|
| result lines | 64 | 72 | 72 | +5 lk files, +3 child lines |
| passed | 132 | 164 | 164 | +29 new tests, +3 child passes |
| files | 60 | 65 | "…that is 23" | 65 true; "23" false as written |
| controls | 139 A / 191 B | 134 A / 208 B | 210 (no rule) | not comparable |
| panics / warnings | 2 / 2 | 2 / 2 | 2 / — | same |
**(T2)**: run 1 (`--test-threads=1`) 20:56:24-20:57:01 green; run 2 (no flag) 22:00:35-22:01:08 green. No rebuild either time, and the binaries are (T1)'s. A first attempt at 20:55 was VOID: my shell passed the four flags as one word, and cargo refused them before building. **No N6.**

## (R) The real daemon
- `as_ipc_against_a_real_daemon` (`:125-189`): two real scratch daemons. `invite_code` on C, `join_code` on D; both connected; check words equal (`suite.log:795` "short code: paired; check words […] on both; verified on both"). It asserts nothing about output.
- `lk_invite_view::lk_invite_press_against_real_services`: two real `Service`s (Mac on loopback through the test seam), paired, both connected.
- `lk_join_words::lk_j1_j3_j4_against_real_daemons`: real daemons give session_active, all five `invite_refused` messages (read with `coagentd ctl`, log `:938-946`) and paired.
- `lk_join_holds_no_service_lock`: a status answered in 0.52 ms in (T1) and 1.4 ms in (T2) while the join waited on a SIGSTOPped inviter.
- R4/R5 rows: named as the lane's table says.
  - lk-j2 is stand-in only, honestly unreachable: a real success always answers `paired: true`.
  - lk-j9 is stand-in only, and needs an empty relay set.
  - lk-j6 is a constant only: honest. But at M the daemon answers at 600 s, so PC_NO_LINK is effectively unreachable (see (P)).

## (N) Names — TESTED 20:33:41
- Scope: 3,110 lines scanned (3,092 added lines, 157 of them blank, plus 18 lines of commit messages); needles on the command line only. There are no binary files in the diff.
- **0 hits for any person, account, user, host, home or drive name.** 27 hits come from three folder-name needles that are ordinary words: "Claude", "debug", "report".
- Code shape: 1 hit, `lk_invite_view.rs:84` `"123456789-qxa-qxb-qxc"`, a misshaped stand-in (Note).
- Control: both kinds fired. Card ids were not scanned (I have no form for them). **No N8.**

## (W) The words
- The full table is in STATUS.
- Seat-written labels: ADDRESS_SHOW_HEAD, ADDRESS_ENTRY_HEAD and CODE_LEFT; naming is fine (Note at most).
- No "three words" for the code, and no claim word on any PC sentence.
- One FALSE sentence on its path: "The link did not complete. Make a new code." in the countdown race (N3/N7, above).
- Wider sentences: PC_CODE_REFUSED (Minor), and the `state_not_saved` line on a made link (Minor).
- Changed old sentences are fine: the check heading and button, the long line's summary, and `app.js:46` "CoAgent's program is running (placeholder)".

## AFTER-BLIND points weighed
- **(a) The secret:** the product is clean on every route I ran. Two test holes let a leak pass: the Mac's press output, and page routes other than storage, sinks and console (X-2b, X-3b: N2 each). Four join outcomes are unscanned by the lane (Minor).
- **(b) D.4:** met for every status the daemon at M can produce, and tested with a session. An unknown word without a session reads as failure: Minor. The separate countdown race IS producible at M (N3).
- **(c) PC fields and buttons:** usable as loaded. A `disabled` on a field is caught (X-9a). On a button it is not (X-9b), and an upper-case `DISABLED` on a field would pass (read).
- **(d) Check words before a link:** reachable, untested, not misleading: Minor.
- **(e) Counts:** placed in the table above. The lane's 164 and 72 match mine. Its "23" is false as written, and its 210 has no rule.

## Findings against the lane
1. **NO GO (N2)**: X-2b survives. `link::invite_press`'s output is scanned by no test (`lk_invite_view.rs:135-257` calls it but scans nothing; the scanning child calls `invite_view`, `as_join_blob_not_logged.rs:146-150`). Repro: `cargo test --manifest-path Q/x2b/apps/desktop/Cargo.toml --locked --offline --no-fail-fast` (edit in `m/x2b.diff`), which is all green. Fix: scan the output of a child that runs `invite_press` (with a real daemon and stand-in `start`), with a planted control, as scan (iii) does.
2. **NO GO (N2)**: X-3b survives. `as_short_code_is_inert` bans storage, console, clipboard and HTML sinks only. Repro: the same command on `Q/x3b` (`m/x3b.diff`). Fix: in `link.js` the code may be assigned only to `$("code-show").value`; check that positively (every use of `v.code` and of the PC's `code`), or add needles for `document.title`, `.title=`, `setAttribute`, `dataset`, `location`, `history` and `window.name`, each with a red control.
3. **NO GO (N2, by N5's literal words)**: X-11 on `as_join_blob_not_logged`: skipping scan (iii)'s output check goes unnoticed. Fix: a control that runs the inviter child with a planted print and asserts (iii) fails.
4. **NO GO (N3 / N7)**: the countdown race, `ui/link.js:76-90`. Repro: `pc/race_0s_timed.json` through `tests/lk_support/page.js`. Fix: at the deadline, read the status once more before failing (or let the deadline only stop the countdown text). Keep polling after `linkFailed` until a status says not waiting and no session. Only then show the failure line and "Make a new code". Add an lk_page case: waiting until T+598, then (done, live).
5. Minor: no lane scan after a successful join, a failed key exchange, a dead code or session_active. P-1 found nothing. Fix: add those scans.
6. Minor: no test reads `disabled` on `code-link`, `code-start`, `code-new` or `verify-start`, and `has_attr` is case-sensitive (`as_short_code_is_inert.rs:92-95`). Fix: check them, comparing names case-insensitively, each with a control.
7. Minor: the check button is reachable before any link (`index.html:110`, R7). Fix: put `hidden` on `verify-start` in `index.html` and test it.
8. Minor: an unknown state word with no session reads as failure (`link.js:127`; RULED 3). Fix: the view carries the word, or the page treats an unknown word as forming until the countdown ends.
9. Minor: PC_CODE_REFUSED says "not accepted" for a time-out, the owner's own End and the Mac leaving. A `state_not_saved` after the welcome shows a refusal and Link on a made link. Fix: a sentence that covers "the link was not made" without blaming the code; for `state_not_saved`, a line saying the link may be on and to check the Mac.
10. Minor: `as_ipc_against_a_real_daemon`'s new part has no red control (X-11 survivor).
11. Notes:
    - A blank code is silent.
    - If every status read fails, the countdown still ends with the failure line.
    - The promise's "only in the one field" is wider on the PC.
    - The stand-in `lk_invite_view.rs:84` is code-shaped by an unbounded pattern.
    - The hand-over file `it/<run>-code` is left in the scratch (RULED 7).
    - Two comment/doc hunks are wider than Item 3's words.
    - Lane STATUS "…that is 23" is false; "210 control lines" has no rule.
    - Carried: `app.js:83`, `rand_core`, the README's ten-command list (not re-read).

## Findings against the coordinator
- The lane brief's Item 3 ordered output scans (i)-(iii) only, which left X-2b, the success and failed-PAKE routes, and the X-11 survivor open. Its needle list has no attribute, title or URL route (X-3b).
- ADDENDUM-1's file name holds `_check_ADDENDUM-1`, while brief §1 names addenda `QA-LINK-UI_ADDENDUM-<n>`. I applied it as ADDENDUM-1.
- ADDENDUM-1 says to read the load with `uptime`, which is not on §7's program list. I read the same 1-minute figure with `sysctl -n vm.loadavg`.
- Brief §5 N5, "unless the property is the secret, then N2", is ambiguous for a test loosening where the product is clean (X-11 on as_join).
- The brief cites `wz_words.rs:16-38` for the claim words. The list is `:16-27`; `:29-38` is `claim_in`.
- `wz_words.rs:303`'s stale "want 6 and 7" stands under the A.2 grant, and that clause has no control (X-11 survivor): Note.

## For the owner, in plain words
- **On the Mac:**
  1. Screen 1 says: "To link the two machines, this Mac shows a short code and its address; you type both on the PC."
  2. On screen 6 you press "Start a session and show the code".
  3. You see the code, the address under "Address to type on the other machine", and "Time left for this code: m:ss". If the address works only on this Mac you also see "This address works only on this Mac: the PC cannot reach it. Linking from the PC will fail."
  4. When the PC links you see "The PC is finishing the link. Wait here.", then "The PC answered. Now compare the check words on both screens."
  5. If the PC does not finish within 60 seconds: "The PC did not finish the link. Look at the PC's screen: if it does not say the Mac answered, end the session here and make a new code."
  6. If the code runs out: "The link did not complete. Make a new code."
- **On the PC:**
  1. Screen 1 says: "To link the two machines, you type the code and the address the Mac shows."
  2. You type the code, then the address, under the note "Whoever answers at the address you type sees this PC's CoAgent name and identity, even with a wrong code. Type only the address your Mac shows.", and press Link.
  3. You see "Linking: this can take up to 10 minutes while the Mac answers.", then "The Mac answered. Now compare the check words on both screens."
  4. Or, if it fails, "The code or the address was not accepted. Check the address; if it is right, make a new code on the Mac and type that one."
- **What I would not sign:**
  - Two kinds of code leak would go unnoticed by the tests: the Mac printing it, and the page putting it in the window title.
  - If the PC links in the last two seconds of a code, the Mac says it failed and its button ends the good link.
- **What no one has seen:** the screen in a real window, anything on the PC (UNSEEN by this check), a home-network address, the firewall dialog, and the 60-second wait measured.

## What was NOT checked
- A real window or the real web view (including how it treats `hidden` and `disabled`).
- The PC and every `cfg(windows)` line: UNSEEN.
- A home-network address and the firewall or local-network dialog.
- A live 610 s join, and the 600 s time-out run live.
- The 60 s wait measured.
- Tauri's buffers in a build with its `tracing` feature on (P-2 is closed only as built).
- Card ids (no form given).
- An upper-case `DISABLED` run (read only).
- The README's ten-command list (carried, not re-read).
- Any lane landing on main after `M`.

## End of run
- LaunchAgents record 1 = record 0 (sha256 `1a499ed2…667c` both; no `coagent` name).
- `pgrep -fl /private/tmp/qlk-113217d`: nothing. `pgrep -fl coagentd`: other seats' processes only (under `/private/tmp/kt-4b5453` and `<tools>/target/daemon-leftovers`), none of mine.
- `Q` holds 19 GiB: trees, targets, scratch and logs. After a restart empties `/private/tmp`, every TESTED figure here would need a re-run to be re-shown. The logs are kept in the evidence folder.
- Time: work 20:13 to about 22:12. Waits not counted: 20:14:45-20:47:33 (slot) and nine 5-minute load waits (`m/mdrive.log`, STATUS). Within RULED 8's three hours.

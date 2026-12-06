VERDICT: GO WITH NOTES — head 83e5387ac1c2c98828e7aae3e4702ae4b44c3b05

Check seat QA-APP-FIX (Opus), 2026-12-06 17:43-18:15 AEDT. Brief: `2026-12-06_coagent_QA-APP-FIX_check_brief.md` (RULED; no addendum to it existed). Q = `/private/tmp/qa-af-4ae4e3`. Evidence: `gate_app_fix_tests/` (`src/`, `logs/`, `records/<scenario>/`, `MANIFEST.sha256`, 127 files, sha256 and size each). STATUS: `coagent/5_Project_History/STATUS_QA_APP_FIX.md`.

## BLUF
1. **After a daemon restart the window shows what `coagentd watch` shows, line for line, in all six scenarios.** I ran the watcher and the app's own code side by side through a relay, against real daemons. The six scenarios were the lane's two restart shapes, a start change with no restart, a restart while more lines were waiting, the fallback `t<hex>` start, and 1010 lines with 10 dropped and the repeated notice. The comparer found every window row, translated, equal to the watcher's printed rows. Its three must-fire controls fired, and it also caught mutant F-1 in a live run.
2. **The rule is in Rust only, and the start value stays out of every request.** `ui/app.js` holds no decision. All 123 relayed request lines were in their exact form, and none held any of the 12 start values seen. The client's code is byte-equal to the base. The daemon names used are exactly the eleven.
3. **The short-code guard is closed against M-8, and both fields stay dead.** G-1 (M-8 verbatim) is red on rule (i). Red controls 5 and 6 fire. `index.html` is byte-equal, so both fields are still disabled. Nothing in the scripts or the Rust names them. G-4 survives, as the test's stated bound says it will (Note).
4. **The words are true and everything else is untouched.**
   - The single-instance sentence holds on the Mac (the socket) and on Windows (a mutex, a window class and a window name; `semver` is off, confirmed by `cargo tree`). No sentence claims a launched window or a PC run.
   - Scope, the hashes, the tree ids and the BACKLOG prefix all hold.
   - The lane's suite passes at the head with every red control. All seven mutants F-1…F-7 go red.
   - Findings: Notes only, none above Note.

## Section 0 facts (my own read verbs)
- `ls-remote`: app-fix = `83e5387ac1c2c98828e7aae3e4702ae4b44c3b05` (H). main = `746f8d54e06c4679546dbab228e044fe002b5e34` (B; it has not moved).
- `merge-base --is-ancestor B H` exits 0. `log --merges B..H` prints nothing. B's parents are `96375ad…` and `33b6c12…`.
- The lane STATUS's last two non-empty lines are H and `READY FOR QA APP-FIX`.
- `diff --numstat B H` covers 12 files: BACKLOG.md +15; apps/desktop/Cargo.toml 1/1; README.md +21/−5; client.rs 1/1; commands.rs +14/−6; views.rs +99/−22; as_activity_follows_watch.rs +665; as_daemon/mod.rs +14/−1; as_daemon_names_used.rs +17/−3; as_ipc_against_a_real_daemon.rs 1/1; as_short_code_is_inert.rs +65; ui/app.js 12/12.

## BLIND LIST (written 17:45:42 AEDT, before any lane answer was opened; full text in STATUS)
| # | Risk | Cell | Result |
|---|---|---|---|
| BL-1 | The start arm alone missed (a new start with `last >= after`; a start change with no restart) | (A) S2, S3; F-1 | holds |
| BL-2 | The `last < after` arm alone missed (start unchanged or read as none) | read views.rs:130; U3; F-2 | holds (F-2 red on U3) |
| BL-3 | The fallback `t<hex>` start filtered out | (A) S5; F-5 | holds |
| BL-4 | The 1-64 filter not applied to the page's (cursor's) value | read views.rs:125; U13a-c | holds |
| BL-5 | Order: old rows, then ONE restart row, then the new daemon's line 1; the restart answer's lines not shown | (A) S1, S2, S4; F-1, F-6 | holds |
| BL-6 | Notice count reset at a restart, or counted per page | (A) S4 (count carried across the restart), S6 (page boundary at 320) | holds |
| BL-7 | `dropped` ignored, miscounted, or shown more than once | (A) S6; F-3 | holds (`10 older lines dropped` once, first) |
| BL-8 | A rule left in app.js (start compare, `after` maths, list cleared, fixed 500 ms) | (P); F-6, F-7 | holds |
| BL-9 | The error and hidden paths dropping rows or moving the cursor | read app.js tick | holds: catch replaces only `top`, `wait` defaults to 500, the cursor is kept |
| BL-10 | `start` or `shown` reaching a request; client code changed | (P) relay scan; client.rs code-only diff | holds |
| BL-11 | A hostile cursor panics the app (`shown`/`after` u64::MAX; wrong types) | (R) | holds: `saturating_add`, `max`, `<` only; a wrong type is a serde error, not a panic (READ) |
| BL-12 | Short-code fields reached by another spelling | (S) G-1…G-5 | 4 red, G-4 survives (bound) |
| BL-13 | The single-instance sentence true on one system only | (W) | true on both |
| BL-14 | The Activity bullet, the idle bullet and the client.rs citation wider than the code | (W) | true, with Notes |

**Comparer rule (written before any run):**
- Each FIXED window row (`RESTARTED_TEXT`, `NOTICE`, `dropped_text(k)`) maps to itself. Each ENTRY row maps to `watch::entry_rows(l)` for the one line `l` of the same answer with `render(l)` equal to the row (none or two: VOID).
- The concatenation must equal the watcher's stdout from its 6th line to the end, exactly. At most one final `STOPPED_TEXT` is removed, and only if the daemon stopped first. The watcher's lines 1-5 must be the five fixed lines, and every window `top` must be [NOTICE, HEADER].
- A run is compared only once both consumers have caught up: two consecutive answers with `lines: []`, `more: false` and request `after == last`. The consumers are stopped first (stop file; watcher SIGTERM), so no STOPPED line is expected.

**Comparison 1, in the lane's tests and not in my list:**
- U8, U9, U11, U7a/b as unit cases
- the `appshell_rule` table control, and the shadow page against the same daemons
- thin-page red controls 2 and 4
- the eleven-name test
- `start_named`
- RC6
- the no-restart control

**Comparison 2, in my list and not tested by the lane:**
- S3 (start change without a restart)
- S5 against real answers
- the notice across a page boundary and across a restart while `more` was true
- `dropped` against a real daemon
- every comparison against the watcher's printed output (the lane compares with its own rewrite of the rule)
- the request BYTES on the wire
- the hostile `after` and wrong types (read)
- G-2…G-5
- `cargo tree` features
- the sentence table

## (H) Scope, core and the other lane: TESTED, PASS (0 s, git only; logs/H1_scope.log, H2_tests_edits.log)
| Check | Result | Control |
|---|---|---|
| Owned-list rule over `diff --name-only B H` | 12 paths, 0 outside (client.rs by the coordinator's point 11) | 740903a..96375ad: 21 outside |
| Forbidden set (the brief's full command) | **0 lines** | 740903a 96375ad: 16 lines (incl. lib.rs, tray.rs, main.rs, the 5 APP-SHELL tests) |
| PLUGIN-RENDER names at H (`ls-tree | grep`) | 0 (no plugin/, templates/, pr_*, fixtures/ yet) | `plugin-render` is not on origin (ls-remote 0 refs), so its own-files control could not run; the globs are proved by the 16-line control and `':(glob)crates/**'` on 740903a..33b6c12 = 5 |
| sha256 B = H | apps/desktop/Cargo.lock 648ec277…, deny.toml d30b36d4…, src-tauri/Cargo.toml fb4dce46…, tauri.conf.json 67097129…, ui/index.html 1ac9ad2b…, ui/app.css 2bd9351a…, root Cargo.toml 6c9a3906…, Cargo.lock cd92a00c…, deny.toml 4ce01609…, (and lib.rs 98cc39d5…): all EQUAL | absent path refused, exit 128 |
| Tree ids B = H | crates 7ca0fa78…, docs 979d508a…, scripts ec386cc9…, preview 69e880c8… | — |
| apps/desktop/Cargo.toml | exactly one pair at `@@ -3 +3 @@`; the `+` line is a comment | — |
| client.rs | 0 non-comment changed lines (one `//!` line) | — |
| BACKLOG.md | B (385 671 B) is a byte prefix of H (388 523 B) | flipped byte: cmp exit 1 |
| Edited APP-SHELL tests | as_ipc: the one call line; as_daemon/mod.rs: `start` calls `start_named`, signature unchanged; old `mutate` blocks 4/4 (short_code) and 3/3 (names_used) verbatim at H | an altered block is not found |

## (R) The rule against the watcher: READ, PASS
| watch.rs (B) | Watcher | views.rs (H) | Judgement |
|---|---|---|---|
| :546 | `this_start` = answer's start, None if absent | :126 `this = start_of(r["start"])` | documented difference (RULING 2 filter, 1-64 ASCII alphanumerics) |
| :548-549 | `start.is_some() && this_start != start` | :125 `prev = start_of(cur.start)`; :130 `prev.is_some() && this != prev` | same, plus the filter on BOTH values (R-3 closed) |
| :550 | `last` default 0 | :127 `r["last"].as_u64().unwrap_or(0)` | same |
| :551 | `other_daemon \|\| last < after` | :130 `… \|\| last < cur.after` | same |
| :552-561 | restart line; `start = this_start`; `after = 0`; one POLL; lines NOT shown; `shown` NOT reset | :131-141 rows `[RESTARTED_TEXT]`; cursor `{after: 0, start: this, shown: cur.shown}`; `wait_ms: poll_ms()`; early return (entries unused) | same |
| :563 | `start = this_start` | :164 `start: this` | same |
| :564-567 | `dropped_text(dropped)` if > 0 | :145-148 | same |
| :574-579 | notice when `shown > 0 && shown % 20 == 0` | :151-153 (`is_multiple_of(NOTICE_EVERY)`) | same |
| :580-583 | entry; `shown += 1` | :154-155 `shown.saturating_add(1)` | documented difference (RULING 3) |
| :585-587 | `after = max(next or after, after)` | :157, :163 `next.max(cur.after)`, next default `cur.after` | same |
| :588-590 | POLL only when `more` is false | :167 `wait_ms: if more {0} else {poll_ms()}` | same |
| (watcher exits on gate_off / error) | — | `activity_gate_off` keeps the cursor; errors stay in the page | documented (RULING 3 (5)-(6)) |

- **Daemon names (program, logs/R1_scan.log):** exactly the eleven of RULING 5. render ×4, NOTICE ×4, HEADER ×2, GATE_OFF_TEXT, RESTARTED_TEXT, dropped_text, NOTICE_EVERY and POLL are in views.rs; ipc_path, IPC_VERSION and MAX_RESPONSE_LINE are in client.rs. There is no `use coagent_daemon`, `coagent_daemon::{` or `coagent_daemon as`. The planted-text control found both a `use` and an extra name.
- **Arithmetic on page values:** views.rs:130 `last < cur.after` (a comparison); :151 `is_multiple_of` (the divisor is a non-zero constant); :155 `saturating_add`; :163 `max`. There is no `+`, `+=` or `*` on `shown` or `after`. Nothing can panic (R-6).

## (P) The page only appends; the start value never reaches a request: READ + TESTED, PASS
- **startActivity at H, by program (logs/P2_page_tokens.log):**
  - It holds `invoke("cmd_activity", { cursor })`, `cursor = v.cursor;`, `wait = v.wait_ms;` and `setTimeout(tick, wait);`.
  - None of `.start .next .last .dropped .more .shown .after rows.replaceChildren list.replaceChildren` appear, and no `===`/`!==` touches a cursor field.
  - Its `if`s are `if (polling) return;` (the one-loop guard, base bytes) and `if (document.visibilityState === "visible")`. There is no `?`, `<` or `>` outside arrow functions.
  - Control: B's block reports `.start`, `.next`, `rows.replaceChildren`, `if (v.start !== start)` and the `?` of `after = v.gate_off ? 0 : v.next`.
- **commands.rs at H:**
  - `cmd_activity` builds `Request::Activity { after: cursor.after }`, and `after` is the only cursor field it names.
  - The client.rs code is equal to B's when comments are dropped (`code_only`; the one-char control is unequal). So `Request` and `fn wire` are unchanged.
  - lib.rs is byte-equal, with the same eight commands.
- **Relay record (logs/P1_request_scan.log):**
  - 48 client requests, each exactly `{"v":1,"id":<n>,"cmd":"activity","args":{"after":<k>}}\n`.
  - 75 watcher requests, each in the watcher's own form `{"args":{"after":k},"cmd":"activity","id":1,"v":1}`.
  - 12 start values (10 × 32 hex, plus `t18f0000000a` and `t18f0000000b`) occur in **0** request bytes.
  - Controls: an answer line holds the start value, and a planted request is found.

## (T) The lane's suite at H: TESTED, PASS
- **Root programs (Q/tr):** build exit 0 in 8.9 s. `coagentd` 24 291 072 B; `coagent` 10 200 864 B.
- **App in Q/th, fresh:**
  - Each step logged `Compiling coagent-app v0.0.1 (/private/tmp/qa-af-4ae4e3/h/apps/desktop/src-tauri)`.
  - build exit 0 (23.1 s); fmt exit 0 (1.6 s); clippy `-D warnings` exit 0 (11.3 s); `--list` (4.4 s) shows 9 unit + 10 `as_*`.
  - The names I expected from [LB] are all present.
- **`cargo test -- --test-threads=1 --nocapture`:** exit 0 in 18.1 s. Every test binary runs under `Q/th/debug/build/coagent-app/…/out/`.
  - `restart line: coagentd watch: the daemon restarted; the lines before it are gone`.
  - The rule table is all ok. `red control (APP-SHELL's rule) fails: [U1 … U9, U13a-c, U11, U12]`, which includes U2-U6.
  - Thin-page red controls 1-4 fired.
  - `as_activity_restart_against_a_real_daemon` RAN: `run folder: /private/tmp/qa-af-4ae4e3/it/fw0`, `longest socket path: …/it/fw0/g/ipc/daemon.sock (50 bytes)`, `control (APP-SHELL's rule) rows after shape A: []`, `notice rows (row index, entries before it): [(22, 20)]; entries 38`.
  - These red controls fired: six_commands 1-3, names_used 1-3, handler_list 1-2, short_code 1-6 (5 = M-8, 6 = buttons by tag), web_view 1-3.
  - `as_ipc` ran in 15.5 s; `as_join_blob` ran.
- **Licences:** 4 runs (aarch64/x86_64 Apple, x86_64/aarch64 Windows MSVC), each `licenses ok`, exit 0, ≈1.35 s each.
- **README "Build and test" block AS WRITTEN at H:**
  - Setup: lines 87-98, extracted by program, with 4 `<folder>` placeholders set to `qa-af-4ae4e3/readme` and `. scripts/env.sh` first. It ran under `bash -e -x` from cwd Q/h, with `env -i` plus HOME, PATH=/usr/bin:/bin and COAGENT_TOOLS.
  - **Exit 0, 72 s**, and every command exited 0: build 22.52 s, fmt, clippy 11.22 s, root bins 10.07 s, test (all `ok`), 4 × `licenses ok`.
  - Longest socket in that layout: `…/readme/it/jb0/u/ipc/daemon.sock`, 57 bytes (< 103).

## (A) After a restart, the window's rows against `coagentd watch`'s printed rows: TESTED, PASS
**Method:**
- Relay: Python asyncio (`src/relay_run.py`). It has two sockets per scenario, `Q/x/<s>/rw|rv/ipc/daemon.sock`, in 0700 folders. Each connection gets one connection to the current real daemon `Q/x/<s>/g`, one request line and one answer line, and every line is recorded. Its only controls are HOLD and REWRITE-START, done as a byte replacement of the one `"start":"…"`, with a check that nothing else changed.
- Window driver: `qa_af_window.rs` in `Q/hw` (`diff -r Q/h Q/hw`: only that file, plus `gen/` from the build), built in Q/thw (`Compiling coagent-app v0.0.1 (/private/tmp/qa-af-4ae4e3/hw/apps/desktop/src-tauri)`, 23.1 s). It calls `Client::new(Some(rw))`, `client.call(Activity{after: cursor.after})`, `views::activity_view(&cursor,&r)` / `activity_gate_off`, appends, keeps the cursor and sleeps `wait_ms`.
- Watcher: `Q/tr/debug/coagentd watch --data-dir Q/x/<s>/rv`, with env PATH only.
- Daemon: as the brief says, with `--gate --workspace <canonical ws> --idle-exit-secs 300` and a new stderr file per start. Gate events go by `coagentd ctl` to the real socket.
- Longest sockets: relay 49 B, daemon 48 B.

| Scenario | s | Requests rw/rv | Held (s, each < 4) | Start values seen by the consumers | Window rows (shape) | Translated = watcher body | Result |
|---|---|---|---|---|---|---|---|
| S1 (shape A) | 7.2 (S1+S2 run) | 7/8 at S1 | 0.514, 0.143 | 2 × 32 hex | 1-5, R, 1-2 | 22 = 22 | EQUAL |
| S2 (shape B, after S1) | — | 11/12 | 0.195, 0.175 | +1 × 32 hex | 1-5, R, 1-2, R, 1-6 | 41 = 41 | EQUAL |
| S3 (start rewritten, no restart) | 4.4 | 7/8 | 0.065, 0.008 | daemon's + rewritten | 1-7, R, 1-7 | 43 = 43 | EQUAL |
| S4 (restart while more waiting; hold from 2nd request) | 3.7 | 5/5 | 0.655, 0.158 | 2 × 32 hex | 1-20, N, 21-40, N, 41-60, N, 61-64, R, 1-3 | 205 = 205 | EQUAL (notice count carried across the restart: 64-66 give no notice) |
| S5 (fallback `t18f0000000a` → `…b`) | 4.4 | 7/7 | 0.634, 0.161 | t18f0000000a, t18f0000000b | 1-5, R, 1-6 | 34 = 34 | EQUAL |
| S6 (1010 events; 10 dropped) | 24.4 | 18/43 | none | 1 | D, 11-30, N, …, N, 991-1010 (49 notices, at entry counts 20…980) | 3050 = 3050 | EQUAL |

- In every scenario the watcher's first five lines are the five fixed lines, and every window `top` is [NOTICE, HEADER]. There was no VOID run and no repeat.
- The window driver logged 0 errors. The watcher was ended by SIGTERM (−15), so there is no STOPPED line; the driver exited 0.
- **Must-fire controls (logs/A_compare_all.jsonl):**
  - S1 with its restart row removed reports a difference at line 15.
  - S6 with one entry row changed by one byte reports a difference at line 1.
  - S6 with one notice row removed reports a difference at line 61.
- **F-1 driver run** (`Q/m1w` = F-1 + the driver, target Q/tm1w, 23.4 s build; S1 only): the window shows `1-5, R, R, R, …` (16 restart rows). The comparer reports `DIFFERENCE at line 16`. The comparer is not blind to the bug it exists for.
- Shape (iii): the old rows are kept above the restart row. The restart row is followed at once by the new daemon's line 1, and the restart answer's lines are never shown, in S1, S2, S3, S4 and S5.
- S6's slow pages (0.3-2.3 s per tick for both consumers) are a property of this run's Python relay and debug daemon. No product claim depends on them.

## (S) The short-code guard: READ + TESTED, PASS
- **READ:**
  - `index.html` is byte-equal to B: `#code-show` is `readonly disabled` and `#code-entry` is `disabled`, as read at H.
  - No file of `ui/**` (other than index.html) or `src-tauri/src/**` names `code-show`, `code-entry` or `short-code`; the planted control line is found.
  - The test's rules (i) and (ii) are as RULING 7 says (as_short_code_is_inert.rs:138-169). Its doc comment states (i)'s bound.
- **Probes** (each in its own copy and own empty target, running `as_short_code_is_inert` only; each log shows `Compiling coagent-app v0.0.1 (/private/tmp/qa-af-4ae4e3/g<n>/apps/desktop/src-tauri)`):

| Probe | Result (the test's own assertion, :178) | s |
|---|---|---|
| G-1 = F-8 = M-8 verbatim | **RED**: `"disabled" not on one of the four ids: for (const el of document.querySelectorAll("[disabled]")) el.disabled = !1;` (rule i) | 22.9 |
| G-2 getElementsByTagName | RED: `names "\"input"` (the older needle fires before rule ii) | 21.8 |
| G-3 forms[0].elements[0].disabled | RED: `enables document.forms[0].elements[0]` (the older enable scan) | 21.8 |
| G-4 `["dis" + "abled"]` | SURVIVES (exit 0), outside the stated bound: Note | 22.6 |
| G-5 `$("back")…; $("code-entry");` | RED: `names "code-entry"` | 23.4 |

## (M) Mutants: TESTED, F-1…F-8 all RED
Each mutant had its own copy `Q/m<n>` from `git archive H` with one hunk (diffs in logs/M<n>_diff.txt) and its own empty target `Q/tm<n>`. Each was run with `--test as_activity_follows_watch` and the variables set. There were no compile errors.

| Mutant | Edit | First red, on its own assertion | Compiling line | s |
|---|---|---|---|---|
| F-1 | views.rs:135 restart `after: 0` → `after: cur.after` | :425 `views::activity_view fails ["U2 …", "U3 …", "U4 …", "U9 …"]`; integration :592 `left: 5 right: 0` (shape A) | `(…/m1/apps/desktop/src-tauri)` | 23.2 |
| F-2 | :130 drop `\|\| last < cur.after` | :425 fails `["U3 same start, last < after"]` (the integration passes: a real restart always changes the start) | m2 | 22.9 |
| F-3 | :145 `let dropped = 0u64;` | :425 fails `["U5 dropped"]` | m3 | 23.2 |
| F-4 | :151 `false && ` before the notice test | :425 fails `["U6 the notice again"]`; integration :643 (every row since step 1) | m4 | 24.2 |
| F-5 | :111 `is_ascii_alphanumeric` → `is_ascii_hexdigit` | :425 fails U1…U13 incl. **U4** (the table's `s1` is not hex) | m5 | 23.9 |
| F-6 | app.js +`list.replaceChildren();` in the tick | :444 `startActivity clears the list ("list")` | m6 | 24.6 |
| F-7 | app.js `setTimeout(tick, 500);` | :444 `startActivity lacks "setTimeout(tick, wait);"` | m7 | 25.7 |
| F-8 | = G-1 (one copy, FC-4) | as_short_code_is_inert :178 rule (i) | g1 | 22.9 |

## (W) The words: READ + by program, PASS (Notes)
**Sentence sweep** (logs/W2_added_lines.txt, 878 added lines). Hits: launch 0, window 17, ran 0, "run on" 1 ("not run on Windows"), PC 1 (base meaning), Windows 5, tested 0, verified 0, same 8, only 20, never 6, every 16, all 2. Each was read. **No sentence claims a launched window or a PC run.**

| file:line (H) | Sentence | Evidence | Judgement |
|---|---|---|---|
| README.md:105-109 | identifier "set in one place …; on the Mac the socket `/tmp/org_example_coagent_si.sock`, on Windows a mutex, a window class and a window name (read in the plugin's source; not run on Windows)" | plugin 2.5.5 macos.rs:63-73; windows.rs:81-90 (the only `identifier` use, 324 lines); no `default` feature; `cargo tree -e features -i tauri-plugin-single-instance` for aarch64-apple-darwin and x86_64-pc-windows-msvc: only `feature "default"` (logs/W1_*) | **true on both** (R-4/FC-5 closed by ADDENDUM-1) |
| apps/desktop/Cargo.toml:3 | "the root's list plus MPL-2.0, which the owner allowed for the app only" | deny.toml diff: the comment line + `"MPL-2.0"` (lane's run; files byte-equal to B, which the earlier check diffed) | true |
| README.md:42-53 Activity bullet | the notice and header; render per line | (A) top check | true |
| | `dropped_text` when lines were dropped | S6 | true |
| | the notice before every 20 further entries | S4, S6 | true |
| | restart line on a new start or a lower `last`, then the new lines from the first | S1-S5; views.rs:130 | true |
| | "does not stop when the daemon goes away: it shows the one plain line and keeps asking" | app.js catch: `top` replaced by `failed(e)`, cursor kept, `wait` 500 (READ; not run in a web view) | true by reading |
| | "every 500 ms (`watch::POLL`; at once while … more lines are waiting)" | views.rs:167, app.js `wait`; S6 driver ticks `wait_ms` 0 | true |
| | "only while … `visible`; whether a hidden window reports `hidden` has not been seen running" | app.js:155 | true |
| | "by the daemon's own texts and rule" | the rule is the watcher's decision written again (BACKLOG says so); same rows in (A) | true in effect; Note (it is a copy, not the daemon's code) |
| README.md:54-59 idle bullet | every request but `activity` refreshes the idle clock; default 600 s | engine.rs:1243-1247, :198 (B) | true |
| | `status` on tray enter/click, screen 6, once a second during the three-word check | tray.rs:126-127, app.js:32, :103-113 | true (not exhaustive: "File away the log" also sends `status`, tray.rs:114-119; no "only") |
| | "The check runs only in a live session, when the daemon has no idle exit" | verify_start needs a session and a connected peer (engine.rs:2104-2120); the loop then runs up to 120 s | wider: the loop can outlive a session that ends during it by up to 120 s. Note |
| | "the other two … postpone an idle exit"; "`never` has none" | engine.rs:1552-1559, :3022-3031; main.rs:280-288 (`Duration::MAX`) | true |
| client.rs:10 | idle check at `engine.rs:3022-3031` | B: `// Idle exit.` :3022, `ipc_active == 0` :3024 | true |
| views.rs:6-12, :74-86, :172-173; commands.rs:50-52; app.js:140-143 | rule in views.rs, the page appends, only `after` reaches a request; gate-off "a later gated daemon is then met with the restart line" | (P), (R), (A) | true. Note: the gate-off doc holds only if a start was seen before the gate-off |
| views.rs:74-75 | Cursor = "what `coagentd watch` keeps between two requests (`watch.rs:480-483`)" | :483 is `seen_daemon`, which the cursor does not hold | Note (3 of the 4) |
| as_short_code_is_inert.rs doc + :27 `LOOKUPS` doc | "the only element lookups the page may make besides `$`" | rule (ii) checks `querySelector*`/`getElementsBy` only; `document.forms`/`firstElementChild` are not lookups it sees (G-3 caught by the older scan; G-4 survives) | Note: (ii)'s bound is not stated, only (i)'s. R-2: the doc says "every occurrence" but does not say comments count |
| BACKLOG appended (3 entries) | the idle entry, three PACKAGING notes, the daemon-lane `pub fn` | as above; "never postpones one" carries the same 120 s Note | true / Note |
| commit messages (4) | the work as done | diff | true |

- **Proposed words** (lane wording; no ruling names):
  - README idle bullet: "The three-word check starts only in a live session, when the daemon has no idle exit (it may ask for up to 120 s more if the session ends meanwhile)."
  - views.rs `activity_gate_off`: "… a later gated daemon is met with the restart line if one was seen before."
  - Swept for the same claims: all 878 added lines, by `grep -iE` for "live session|never postpones|restart line|only element lookups". Hits: README:57-58, BACKLOG idle entry ("never postpones one"), views.rs:173, as_short_code_is_inert.rs:27. Not swept: base files.

## (G) Names: TESTED, PASS
- **Scan:** `src/g_scan.py`, with 56 needles given on the command line only: the owner's names and accounts, the user and host names, the home path, drive and workspace parts, and every client and project folder name under `!CODING` at run time. The product's own name "coagent" was left out, because every file holds it. Forms: any case, URL-encoded, backslash-escaped, UTF-16LE.
- **Scope:** the 11 changed files whole, the 2 852 appended BACKLOG bytes and the 4 commit messages.
- **4 hits:**
  - 2 are base-identical README lines ("Claude Code add-on", "Start Claude with CoAgent"); listed, not graded.
  - 1 is the commit attribution line `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` (required).
  - 1 is BACKLOG `FOR FRIDAY 5`, the coordinator seat's name in a ruling reference. The base BACKLOG names it 40 times. Note.
- **Control:** a planted line in a scratch copy of app.js gave 1 hit.
- **Card ids** (`general-c2c-…`) in added lines and messages: 0.

## The drafter's readings
- **R-1:** Confirmed. The lane added PLUGIN-RENDER's tests and the whole of lib.rs to its command after ADDENDUM-1 (its count 0; control 10). Nothing was touched (my 0, with a 16-line control). Note: none.
- **R-2:** Confirmed. The lane chose "the brief's rule stands, no such comment". At H, app.js holds exactly the 8 `disabled` of the base. The doc does not say outright that comments count. Note.
- **R-3:** Closed. `start_of` wraps the cursor's value (views.rs:125), and U13a-c cover an over-long, an empty and a `<`-holding page value. The lane's correction ("once, not every poll") is right by reading: the restart view returns the daemon's valid start.
- **R-4:** Closed. The README names the mutex, the window class and the window name.
- **R-5:** The lane's STATUS claims the rule against real daemons and APP-SHELL's rule as a shadow. It does not claim the watcher's output. The README does claim "what `coagentd watch` shows", and (A) confirms that claim. No over-claim.
- **R-6:** No overflow: `saturating_add`, `max`, `<`, `is_multiple_of` only.
- **R-7:** By reading activity.rs:233-261, `more = next < last` is true only when at least one line was handed out (`next` = that line's seq > `from`). An empty list gives `next = last`. No answer from a real daemon keeps `more` true without advancing. The page's `after = max(next, after)` then moves on.

## Findings against the lane
There are no NO GO reasons (N1-N9 all clear), no Blocker, no Major and no Minor.

| Sev | Where | Finding | Reproduction | Fix in words |
|---|---|---|---|---|
| Note | apps/desktop/README.md:57-58; BACKLOG idle entry | "The check runs only in a live session" / "never postpones one" is wider: the 120 s loop (app.js:103-113) continues if the session ends during it | read engine.rs:2104-2120 with app.js:103-113 | Words as proposed in (W) |
| Note | views.rs:172-173 | gate-off doc: "a later gated daemon is then met with the restart line" holds only if a start was seen before | read views.rs:125,130 | Add "if one was seen before" |
| Note | as_short_code_is_inert.rs:5-16, :27 | rule (ii)'s bound is not stated (`document.forms`, `.children`, `firstElementChild` are not seen); comments counting is implied, not said | G-3 (red only by the older enable scan), G-4 (survives) | State both bounds in the doc comment |
| Note | as_short_code_is_inert.rs | G-4 (`["dis"+"abled"]`) survives, as the stated bound says | `python3 -B src/mk_copy.py g4` + the test | None needed (by design) |
| Note | README.md:42-43 | "by the daemon's own … rule": the rule is a copy | BACKLOG daemon-lane entry | Keep the BACKLOG entry; or say "by `coagentd watch`'s rule, written again in `views.rs`" |
| Note | views.rs:74-75 | the Cursor doc cites watch.rs:480-483, which includes `seen_daemon` (not held) | read | Cite :480-482 |
| Note | BACKLOG appended entry 3 | names the coordinator seat ("FOR FRIDAY 5") | (G) | Say "the coordinator's point 5" |

## Findings against the coordinator's rulings
- **[LB] RULINGS 1-7:** confirmed as applied: (R), (P), (S), the eleven names, the documented idle clock.
- **FOR FRIDAY 1-12:** confirmed as ruled.
  - Point 3 (old rows stay): S1-S5.
  - Point 4 (gate-off keeps the cursor): views.rs:174-185, U11.
  - Point 10: three PACKAGING notes present.
  - Point 11: client.rs:10, words only.
- **ADDENDUM-1:** points 1-4 confirmed at H (see R-1…R-4).
- **This brief's FC-1…FC-5:**
  - FC-1: confirmed. The watcher exits on a miss; the relay with HOLD worked, held at most 0.655 s.
  - FC-2: confirmed (S5).
  - FC-3: confirmed.
  - FC-4: confirmed (one copy, g1).
  - FC-5: resolved by ADDENDUM-1.
- **Literals corrected (each said in STATUS; none fired a STOP):**
  - (P) "its only `if` is the visibility test": the block also holds `if (polling) return;`. That `if` is base bytes, the one-loop guard, not a rule.
  - (P) "each is exactly `{"v":1,…}` in the client's form" applies to the client socket only. The watcher sends its own key order (`{"args":…,"cmd":…,"id":1,"v":1}`, serde_json's sorted map), and each socket was checked in its own form.
  - (H) "if branch `plugin-render` is on origin": it is not, so that control could not run.
  - (T) the test binaries live under `Q/th/debug/build/coagent-app/<hash>/out/`, not `Q/th/debug/deps/`. They are still under the tree's own target.
- **My own deviations:**
  - One shell line ran `cd /private/tmp` before the S1 orchestrator.
  - One subshell `cd` into the evidence folder computed a first manifest, which was then rewritten without `cd`.
  - Neither touched the project or any result.
  - The heavy-run count read 1 at every check.

## For the owner, in plain words
1. When CoAgent's program restarts, the Activity window now says "the daemon restarted; the lines before it are gone" and then shows the new program's lines from the first. I ran the watch command and the window's own code side by side against real test copies of the program, in six situations including 1010 lines with some dropped. They showed exactly the same rows every time.
2. The short-code boxes on screen 6 are still switched off. The test now catches the trick the last check used to switch every box back on (it went red when I put that trick in). It does not catch a property name spelled in pieces, which its own notes say.
3. Nobody opened the window or clicked anything, and nothing ran on the PC. The window's own page script was checked by reading it; the program-side code was run.

## What was NOT checked
- The window launched, clicked or seen; the page's JavaScript run by a real web view; Tauri passing `cursor` to the command, and its serde field names, at run time.
- `visibilityState` for a hidden window.
- Any run or build on the PC; the Windows type-check (FOR FRIDAY 8).
- The root `cargo test --workspace` and `scripts/check.sh` (Friday's, at landing).
- The lane's own red-first copy (`/private/tmp/af-ba42a0`, not opened).
- PLUGIN-RENDER's real files (the branch is not on origin).
- Each closed set's limits:
  - six scenarios, each run once
  - eight mutants
  - five probes
  - one F-1 driver run
  - the sentence sweep over added lines with the listed phrasings
  - the names scan over the changed files, the BACKLOG append and the messages
  - the relay's own timing (Python, debug daemon)

## Q and re-runs
- Q holds 17 GB: the trees h, b, hw, g1-g5, m1-m7 and m1w; one target per tree; the scenario folders `x/`; the logs.
- Everything needed to judge has been copied to `gate_app_fix_tests/`.
- After a restart empties `/private/tmp`, every TESTED cell would need a re-run from the copied `src/` (fetch, trees, builds). The records and logs stay in the evidence folder.
- No process of mine is left (`pgrep -fl qa-af-4ae4e3` is empty; the `coagentd` processes still running belong to another seat's folder, `pc-04e53e`).

# STATUS QA-LINK-UI

Seat QA-LINK-UI (Opus), brief `<bd>/2026-12-11_coagent_QA-LINK-UI_check_brief.md`. Started 2026-12-11 20:13:28 AEDT.


## Section 0 facts (20:13:31 AEDT)
- `git ls-remote origin link-ui main`: link-ui = 113217d39a05075a82efba41a4e833835ac74500 (= H), main = 82617aeec08413eade5180d3596ca2eebd44e22b (= M). MATCH.
- `cat-file -t H` = commit. `merge-base M H` = M. `rev-list --count M..H` = 6.
- `log --format=%H %P %ad M..H`: 6 commits, each with exactly ONE parent (no merge commit), dates 19:21:52 .. 19:38:19 +1100 (all after the 19:14:31 resume):
  - 13c431e8 (parent M) 19:21:52; 98da9409 19:23:47; a4b2665f 19:28:56; bda5b6ad 19:33:40; 6afbe28b 19:37:16; 113217d3 19:38:19.
- `<ls>` last two non-empty lines: `113217d39a05075a82efba41a4e833835ac74500`, `READY FOR QA LINK-UI`. MATCH.
- Q = /private/tmp/qlk-113217d (24 bytes) did not exist; made 20:13.
- LaunchAgents record 0: `Q/la0.txt`, 16 lines, sha256 1a499ed27da127da1ed3b5be6c163b5910874a967218c9c140fee2a35de6667c.
- df -g: /private/tmp (Data) 268 GiB free (floor 8); /Volumes/Laptop-DEV 36 GiB free (floor 2). OK.
- hw.ncpu 12; vm.loadavg { 2.88 3.56 5.52 } (load floor 24: OK).
- Verdict file `<rev>/gate_LINK_UI_verdict.md` = `IN PROGRESS`; evidence folder `<rev>/gate_link_ui_tests/` made.


## Section 3 setup (20:14-20:15; heading time corrected: I first wrote 20:16-20:22 without reading the clock)
- `Q/h` = `git archive H | tar -x -C Q/h` (20:14).
- (T1) block of this brief vs `<mb>` (T1) block (lines 82-92 of `<mb>`), after `s/qwz2-82617ae/qlk-113217d/g`: `diff` prints nothing, exit 0. EQUAL but for the folder names. Both blocks saved `Q/t1_model.txt`, `Q/t1_this.txt`.
- SELF-REPORTED DEVIATION (about 20:14): one of my read commands began with `cd Q/h/apps/desktop/src-tauri` in my own shell (forbidden by section 3 / 7 "never cd"). Every command in that call used absolute paths (`ls`, `grep` only, read-only, no program used the working folder) and the harness reset the shell to its start folder at once. No write, no build, no run happened there. Not repeated.
- **Longest socket path any run of mine can make** (shapes from `tests/as_daemon/mod.rs:33-44,88-91` = `<scratch>/<tag><n>/<name>/ipc/daemon.sock`; `tests/sv_support/mod.rs:16-29,96-106` = `<scratch>/sv/<tag><n>/home/Library/Application Support/CoAgent/data/ipc/daemon.sock`; `tests/ln_support/mod.rs:17-38,207`; longest sv tag at H is `n1r` (3 bytes), n < 10000):
  - (T1), scratch `Q/it` 27 bytes: sv shape 27+3 (`/sv`)+8 (`/n1r9999`)+5 (`/home`)+57 = **100**; as_daemon shape 27+7+2+16 = 52.
  - (T2), `Q/it2` 28 bytes: 101 (sv shape, if an `lk_` test uses `sv_support::Run`), 53 as_daemon.
  - mutants/probes `Q/ix<n>`/`Q/ip<n>` up to 29 bytes: **102**; throwaway homes `Q/hm/<name≤11>`: 24+4+11+57 = 96.
  - Max 102 <= 103: no STOP. (The suite also prints `socket path: … (N bytes)` per sv run; I will quote its max after T1.)


## Waits (do not count toward RULED 8)
- WAIT 1 begins 20:14:45: `heavy_runs.sh` = 1; process list (rule as given) printed 6 lines: 3 zsh wrappers + 3 bare cargo tests of other seats (pid 18464 `cargo test … known-tools … --test qa_strict`; 19397 `cargo test --locked -p coagent-daemon --test delta …`; 82191 `cargo test … daemon-leftovers … --workspace` etime 53:01). Total >= 2 (strictly 7; by distinct cargo processes 4): wait. Load 3.31. Blind reading continues meanwhile (not heavy).

## BLIND LIST (written 2026-12-11 20:20:01 AEDT, by `date`)

Read before it: `<lb>` whole, `<a1>`, `<a2>`, `git diff M H` whole (product and tests), `views.rs` and `client.rs` at H, `engine.rs` at M (status, cmd_end, invite_code, join_code, fail/done transitions), `<mb>` (T1 block). NOT read: commit messages of M..H, `<ls>` beyond its last two lines, `B`, any lane draft/second-reader/AFTER-BLIND file. (T1) NOT yet started (no slot: WAIT 1).

Self-reported: a second stray `cd /private/tmp` in my own shell at about 20:16 (read-only `git diff`, absolute paths; the harness reset the shell). Not repeated.

### Files of `git diff M H` (`--name-only` = 22 paths; `--numstat` added/deleted)
| + | - | path | mark |
|---|---|---|---|
| 35 | 0 | BACKLOG.md | OWNED (append only) |
| 74 | 10 | apps/desktop/src-tauri/src/client.rs | OWNED (R1) |
| 32 | 0 | apps/desktop/src-tauri/src/commands.rs | OWNED (R3, appended at end + 1 `use`) |
| 3 | 0 | apps/desktop/src-tauri/src/lib.rs | OWNED (2 handler names) + GRANTED A.1 (`pub mod link;`) |
| 400 | 0 | apps/desktop/src-tauri/src/link.rs | GRANTED A.1 (new) |
| 10 | 5 | apps/desktop/src-tauri/tests/as_client_has_six_commands.rs | OWNED (Item 3) |
| 7 | 4 | apps/desktop/src-tauri/tests/as_handler_list_is_closed.rs | OWNED (Item 3) |
| 82 | 2 | apps/desktop/src-tauri/tests/as_ipc_against_a_real_daemon.rs | OWNED (Item 3) |
| 201 | 0 | apps/desktop/src-tauri/tests/as_join_blob_not_logged.rs | OWNED (Item 3) |
| 240 | 70 | apps/desktop/src-tauri/tests/as_short_code_is_inert.rs | OWNED (Item 3, R8) |
| 2 | 1 | apps/desktop/src-tauri/tests/as_web_view_rules.rs | OWNED (Item 3) |
| 96 | 0 | apps/desktop/src-tauri/tests/lk_address.rs | OWNED |
| 257 | 0 | apps/desktop/src-tauri/tests/lk_invite_view.rs | OWNED |
| 355 | 0 | apps/desktop/src-tauri/tests/lk_join_words.rs | OWNED |
| 570 | 0 | apps/desktop/src-tauri/tests/lk_page.rs | OWNED |
| 126 | 0 | apps/desktop/src-tauri/tests/lk_support/mod.rs | OWNED |
| 169 | 0 | apps/desktop/src-tauri/tests/lk_support/page.js | OWNED |
| 240 | 0 | apps/desktop/src-tauri/tests/lk_words.rs | OWNED |
| 1 | 1 | apps/desktop/src-tauri/tests/wz_words.rs | GRANTED A.2 |
| 1 | 1 | apps/desktop/ui/app.js | GRANTED D.2 |
| 19 | 8 | apps/desktop/ui/index.html | OWNED (screen 1 x2, section 6, 1 script line) |
| 172 | 0 | apps/desktop/ui/link.js | OWNED (new) |
None OUTSIDE (to be proved by program in cell (D)).

### Items
- **BL-1 (1, the secret's routes).** Routes I see at H: (a) Rust text: no `log!`/`println!`/`eprintln!` in `link.rs` or the two commands (read); `Request::JoinCode` has a hand-written Debug (`client.rs:88-92`), `InviteView` a hand-written Debug + `Drop` zeroize (`link.rs:286-303`) but ALSO `#[derive(Clone, Serialize)]` (`link.rs:274`): clones are wiped on drop, the Serialize copy Tauri sends to the page is not (inevitable; promise says page holds it in the field). Every PC error text is a fixed constant or `ClientError` Display (a refusal CODE only, `client.rs:219-232`); none holds the code. (b) Unwiped Rust copies: the `invite_code` reply `Value` (BACKLOGged), the `invite_view` `code.to_string()` source, Tauri's IPC request body / deserialiser scratch for `cmd_join_code(code: String)` (the String itself is moved into `Zeroizing` without a copy, `commands.rs:294`). (c) The request buffer: `(code+url)*6+256` (`client.rs:174-180`): by arithmetic no PC input grows it (worst escape 6 bytes/byte; fixed overhead < 100 bytes); the copies between `line` and the socket (`Client::call` `write_all`; is `coagent_ipc::connect`'s stream buffered?) still to read. (d) Daemon: logs nameplate only (`engine.rs:1934,2055` at M; not this lane). **Which routes a lane test looks at:** Debug (client unit test, `as_join_code_not_logged`, `lk_invite_view_debug_never_shows_the_code`); child stdout/stderr + run-folder files for ONLY the marker (not readable) and dead-port outcomes and the inviter (`as_join_blob_not_logged.rs` new part); NO lane scan of a SUCCESSFUL join, a failed PAKE, a dead-code refusal or session_active. Observation: P-1 (all outcomes, planted control), P-2 (Tauri logging), X-1, X-2, X-4, X-5, the buffer read in (S).
- **BL-2 (1, the page's routes).** `link.js` puts the code only in `code-show.value` (`link.js:66`) and reads/clears `code-entry` (`:150-152`); `as_short_code_is_inert` (c) scans for storage/console/clipboard/HTML sinks in `link.js` and storage in every `ui/` file, (d) read-once-and-cleared. NOT scanned by any test: `setAttribute`/`dataset`, `location`/`history` (URL/hash), `document.title`, `window.name`, `postMessage`. The PC's `const code` lives in the JS heap for the whole `await invoke` (up to 610 s, `link.js:151-159`) and the Mac's `v` object after `linkStart` returns: a JS string cannot be wiped; the promise "the page holds it only in the one field that shows it" claims more than the page can do (W/Note). Observation: P-3 with the lane harness (texts/values history; the harness has no storage/history objects: a storage write is "red by crash"), X-3a (storage), X-3b (my choice, a URL/hash or title route).
- **BL-3 (2, the Mac's truth table).** The page reads only `StatusView` (`views.rs:51-64`): `invitation_waiting` = state == "waiting"; any other word, `failed`, unknown or absent are the SAME to the page. Rules `link.js:103-127`: connected → answered; waiting → nothing; else session_live → finishing (rule 3); else → `MAC_LINK_FAILED`. So: an unknown word ("confirming") with a live session = rule 3 (still forming, D.4 met); an unknown word with NO session or an ENDED session = rule 4 failure (D.4 not met for that combination; the page cannot tell it from `failed` because `views.rs` is forbidden). At M `done` is always set after `self.sess = Some(new_sess)` (`engine.rs:2776-2782` inviter, `:2833` joiner) so (done, absent) is unproducible at M; (failed, live) unproducible from this press (session_active refusal). "Linked before connected": only `connected` true gives an answered line (`link.js:103-108`); `app.js:46` no longer writes Linked; but `connected` true with an ENDED session (can `Self::connected` stay true after end?) would also show "The PC answered". Observation: (P) full table (state x session x connected) through the real `views::status_view`, harness scenarios, X-6, X-7.
- **BL-4 (2/3, the countdown race: a forming/made link called failed).** `linkTick` checks the page deadline BEFORE the same tick's poll and uses `linkWaiting` from the LAST poll, up to 2 s old (`link.js:78-88`). The daemon fails a pairing still `Waiting` at 600 s even mid-PAKE (`engine.rs:3291`), but a PAKE that completes in the last ~2 s before the PAGE's deadline (which is later than the daemon's, being counted from the answer's arrival) leaves the daemon at (done, live, not connected) while the page shows `MAC_LINK_FAILED`, stops polling for good (`linkStop`), never shows the answered line, and offers "Make a new code", whose `cmd_end` ENDS the made session. Could pass every lane test: `lk_page_mac_failed_and_expired` only uses all-waiting statuses. Observation: harness scenario (waiting until ~598 s, done+live from 599 s, connected at 610 s); cell (P); a candidate N3/N7.
- **BL-5 (3, the wait and "Make a new code").** `PC_FINISH_WAIT_S = 60` (`link.rs:37`) and `LINK_FINISH_WAIT_MS = 60 * 1000` (`link.js:17`), pinned equal by a source-text match in `lk_page_mac_pc_did_not_finish`. During the wait: `MAC_PC_FINISHING`, `code-new` hidden; after: `MAC_PC_DID_NOT_FINISH` + `code-new` shown (ruled). `code-new` is also shown by rule 4 and at 0 s (BL-4). What `cmd_end` ends at each: rule 4 (no live session) nothing but a waiting pend; 0 s: a still-waiting pend (cancelled) or, in the BL-4 race, a made session; after 60 s of rule 3: the session that is forming (ruled, BACKLOG'd as unmeasured). Observation: read `cmd_end` → `Service::session_end` at H; harness scenarios at 30 s / 61 s / 0 s.
- **BL-6 (4, presses, order, empty).** Mac: `code-start` hidden synchronously before `await` (`link.js:51`), shown again only on a refusal (`:62`); PC: `code-link` hidden after the empty check and before `await` (`:155`), shown again on anything but paired (`:165`). An empty or blank code: field cleared, NOTHING sent and NO line shown (silent; Note). An empty or bad address: sent to Rust, refused by `relay_url_from` before Start session (`link.rs:396`), but the code field is already cleared. Order: PC `Zeroizing` → address → `session_start` → ONE `join_code` (`link.rs:390-400`); Mac `session_start` → ONE `invite_code` (`:358-367`). Lane tests: `lk_page_mac_one_press_one_request`, `lk_page_pc_join`, `lk_page_pc_other_answers`, `lk_join_press_order`, `lk_j8_to_j11…`. The harness drops clicks on `hidden` elements as a browser does (`page.js:111`). Observation: harness double-clicks, refusal-then-click, X-8a/X-8b.
- **BL-7 (5, fields and buttons usable as loaded).** `index.html` at H: `code-show` readonly (no disabled), `code-entry`, `address-entry` plain inputs, buttons `code-start`, `code-link`, `code-new` (hidden). Which test goes red if `disabled` came back: the three inputs → `as_short_code_is_inert` (f) by reading the tag text (`as_short_code_is_inert.rs:149-173`); the three BUTTONS → NO lane test: the harness models `hidden` (from `index.html`, `lk_page.rs:52-69`) but not `disabled` and dispatches clicks to disabled elements; `lk_words` reads only `>text<`. So a `disabled` on `code-link` (the PC's Link) or `code-start` would pass every test while the owner cannot link. Observation: X-9a (code-entry), X-9b on `code-link` (expected survivor); (P) element table.
- **BL-8 (6, refusals to sentences).** `invite_code` (M): `session_active`, `relay_unavailable` (also "the relay refused or is unreachable"), `internal` (no randomness / pairing could not start) → `MAC_SESSION_ACTIVE`, `MAC_RELAY_UNAVAILABLE`, client line. `join_code` (M `engine.rs:1955-2060`): `session_active` → "This PC is already linked or linking. End that session first." (true: live session or a waiting pend, which can also be the PC's own long-line invitation); five `invite_refused` messages → ONE sentence "…Check the address; if it is right, make a new code on the Mac and type that one." — WIDER for "not readable" (a typo) and "refused by the relay" (a wrong nameplate or a blip: the same code may be retried, BACKLOG :2136), and it sends the owner to "make a new code on the Mac" while the Mac's code still waits and the Mac shows NO "Make a new code" button under rule 2; a PC End during an outstanding join (pairing failed "ended by the local user") also lands on "not accepted". `state_not_saved` → "CoAgent's program refused this (state_not_saved)" while the daemon may have PAIRED (wider/false?). `NoAnswer` → `PC_NO_LINK`. Observation: (P) table from `engine.rs`/`ipc.rs` at M, `link.rs`, harness.
- **BL-9 (7, check words, local-only).** `verify-start` is never hidden (not in `index.html` at H, not in `app.js`), so `$("verify-start").hidden = false` (`link.js:108,164`) is a no-op: the check is reachable BEFORE any join (its press reaches `verify_start` and shows the daemon's refusal line); `<lb>` R7 "shows that button … once linked" is not met literally; `lk_page` asserts only `hidden == Some(false)` after paired, which is always true. The local-only warning rests on `relay_url_local_only` of the `invite_code` answer (`link.rs:327,340` → `link.js:68`), the daemon's `invite::relay_url_local_only` (loopback / unspecified / localhost); on a real Mac SERVICES' relay listens on en0 (false) — when can it be true there? Observation: scenario each way; read `service/mod.rs` relay listen at H.
- **BL-10 (8 and 9, pinned edits, red controls, real pairs).** (8) Pinned edits look in-bounds (counts 9→11, 16→18, SCRIPTS +1, two tests only appended, `wz_words` one line, `app.js` one line); `as_short_code_is_inert` dropped the PLACEHOLDER count (placeholders removed: permitted) and narrowed the `code-show`/`code-entry` ban to non-`link.js` (R8 b). Loosenings that would NOT be noticed by their own controls (expected X-11 survivors): the `address-entry` disabled check (no red control), `as_join_code_not_logged`'s word-alone and (iii) scans (no control each), all of `as_ipc_against_a_real_daemon`'s new asserts (no red controls in that test), `wz_words`' array (its control?). (9) Real pairs on loopback: `as_ipc_against_a_real_daemon` (C invite_code → D join_code, both real daemons, own loopback relays; both connected, check words equal, verified both); `lk_j1_j3_j4_against_real_daemons` (D → E through `link::join_press`, real; no check words); `lk_invite_press_against_real_services` (real Mac `Service` with its relay via the test seam → real PC `Service`, both connected, no check words); `lk_join_holds_no_service_lock` (real inviter daemon + real PC Service, SIGSTOP/CONT). Observation: (R) with my (T1) log; X-11 per test.

Blind list ends: 2026-12-11 20:20 AEDT (time by `date` above; AFTER-BLIND opened at the time written next).

- Blind list in STATUS by 20:20:56 (`date`). **AFTER-BLIND opened at 2026-12-11 20:21:01 AEDT.**

## After the blind part (read whole: AFTER-BLIND; `<ls>` whole, 296 lines; `git log --format='%H%n%B' M..H`, 6 messages; the second reader's findings only as the AFTER-BLIND summarises them; `B` not read yet)

### Lane tests that hold items my blind list did not
- `lk_page_ids_and_one_context`: the four scripts load in ONE context (a top-level `let polling` is a SyntaxError, red control) and every `$("<id>")` of `link.js` is an `id=` of `index.html` (red control: misspelt id).
- `lk_words`: each `link.rs` sentence of kind Page/Answer/Script in its place, on its side; no `ws:`/`//`; claim words on PC sentences; "three words" nowhere (5 red controls).
- `lk_address`: the R4 table, lk-a1/a2/a6/a7/a8 (pure).
- `lk_invite_view`: lk-a4 mismatch, lk-a5 unreadable replies (many shapes), the JSON keys the page gets.
- `client.rs` unit rows: the exact wire lines of `invite_code`/`join_code`.
- `as_ipc_against_a_real_daemon`: n-3 (`end` on a waiting code answers `ended: false`, the code cancelled).
- `lk_page_no_linked_outside_link_js`: pins `app.js:83`'s remaining long-line "Linked (placeholder)" and line 46.

### My items the lane did not test
- BL-1: no output/file scan after a SUCCESSFUL join, a failed PAKE (pairing failed), a dead-code refusal, or session_active; no scan of the Mac's PRESS path output (`invite_press`; only `invite_view` is called by the scanning child); Tauri's invoke layer (P-2).
- BL-2: page routes by attribute, `dataset`, URL/hash, title, `window.name` (not among `as_short_code_is_inert`'s needles); the PC's JS local held across the await.
- BL-3: an unknown word with NO session or an ENDED session (rule 4, failure); `connected` with an ended session.
- BL-4: the countdown race (deadline checked before the same tick's poll, on a poll up to 2 s old).
- BL-5: what `cmd_end` ends when "Make a new code" is pressed at 0 s.
- BL-6: blank code silently does nothing; a refused address after the code field is already cleared.
- BL-7: `disabled` on the three buttons (`code-link`, `code-start`, `code-new`); an upper-case `DISABLED` on the inputs (`has_attr` is case-sensitive, AFTER-BLIND).
- BL-8: truth of PC_CODE_REFUSED for a typo / wrong nameplate (same code retryable) and for a PC End during the join; `state_not_saved` after pairing.
- BL-9: the check button reachable before any join (never hidden).
- BL-10: X-11 loosenings with no red control (address-entry check; as_join_code_not_logged per-scan; as_ipc new asserts; wz_words array).

### Section 3: who reads the PROCESS's environment at H (my grep of `std::env::var*` in `src/`)
- `client::data_dir()` (`src/client.rs:307-313`: `COAGENT_APP_DATA_DIR`, `HOME`, `USERPROFILE`); `commands.rs:149` (`HOME`) and `:166` (`SystemRoot`) in the private login command; `launch/plan.rs:126` `Env::process()` (whole env); `setup/addon.rs:184` `run` (whole env via closure); `plugin/mod.rs:172` `paths()` and `:280` `render_into()`; `plugin/write.rs:311` (`COAGENT_TEST_SCRATCH`); `service/mod.rs:151` `Config::for_app()`.
- Reached by the lane tests I will run outside (T1)? `grep -n -E 'for_app|plugin::paths\(|addon::run\(|Env::process|client::data_dir\(|render_into\(|data_dir\(\)'` over `tests/lk_*`, `lk_support/mod.rs`, `tests/as_*.rs`, `as_daemon/mod.rs`, `sv_support/mod.rs`, `src/link.rs`: NO hit (exit 1); control: `for_app` in `src/lib.rs` = 1 hit. Daemons start with `env_clear()` and `HOME` in their run folder (`as_daemon/mod.rs:97-100`). So none reaches one; my runs still set `HOME`, `USERPROFILE`, `CLAUDE_CONFIG_DIR` inside `Q/hm/<name>`, unset `COAGENT_APP_DATA_DIR`, and set `COAGENT_TEST_SCRATCH` inside `Q`; `SystemRoot` is unset on this Mac (checked at run time).

## (D) Scope — TESTED 20:22:17 (all read verbs; < 1 s each). Evidence `Q/dcell/`.
- `git diff --name-only M H | wc -l` = 22. Allowed patterns written to `Q/dcell/allowed.txt` (the lane brief's scope pattern + `wz_words\.rs$` (A.2) + `ui/app\.js$` (D.2)). Filter over `M H`: prints NOTHING (grep exit 1). Control over the WIZARD lane `d3f9f3f 00e5f63`: 19 paths printed (non-empty).
- Forbidden-set form over `M H`: prints exactly `apps/desktop/src-tauri/tests/wz_words.rs` and `apps/desktop/ui/app.js` (the two granted). Control `d3f9f3f 00e5f63`: 18. Also empty over `M H`: root `Cargo.toml`, `Cargo.lock`, every `README.md`, `scripts/**`, `ui/app.css`, `**/windows/**`.
- `ui/app.js`: `git diff -U0` one `-` one `+` at line 46. Program (`Q/dcell/linediff.py`): 193 = 193 lines, differ only at line 46: M `    say("program", s.connected ? "Linked (placeholder)" : "CoAgent's program is running (placeholder)");` H `    say("program", "CoAgent's program is running (placeholder)");`. Control (one byte added at line 10 of a copy): reports lines [10, 46].
- `tests/wz_words.rs`: one `-` one `+` at line 302: M `    if at != ["6", "7"] {` H `    if at != ["7"] {` (= RULED A.2 exactly). Program: 371 = 371, differ only at 302. Control: [10, 302].
- Pinned tests, removed lines (`diff -U0 … | grep '^-'`): `as_client_has_six_commands` 5 (doc line, `WIRE: [&str; 9]`, `APP_COMMANDS: [&str; 16]`, and two COMMENT lines inside `check` "nine arms"/"nine variants" → "eleven": permitted-but-wider, comment only: Note); `as_handler_list_is_closed` 4 (doc x3, `APP_COMMANDS` 16 → 18): permitted (its doc still says "a ninth entry `cmd_raw`", pre-existing); `as_web_view_rules` 1 (`SCRIPTS` 3 → 4): permitted; `as_join_blob_not_logged` 0 (append only, old scans untouched): permitted; `as_ipc_against_a_real_daemon` 2 (doc rewritten beyond "eight requests corrected"; old assertions untouched): permitted-but-wider, doc only: Note; `as_short_code_is_inert` replaced (R8): old asserts at M laid against H — M-8 closure (i)(ii), `.disabled = false` rule, `getElementsBy`, LONG_LINE_IDS under a closed disclosure, the summary, the headings-before-disclosure order: KEPT; "each field disabled" → "neither disabled" (R8 f, permitted); PLACEHOLDER count dropped (placeholders removed by R6/A.2, permitted); `code-show`/`code-entry` ban narrowed to files other than `link.js` (R8 b, permitted); needles `short-code`, `".code`, `'.code`, `"input`, `'input`, `"details`, `removeattribute`, `toggleattribute` kept for every file incl. `link.js` (R8 g); old red controls 2-6 kept; old control 1 (PC field enabled) replaced by its inverse (disabled put back). No old check dropped without a stronger one. Permitted.
- `client.rs` 16 hunks, each to an R1 clause: module doc (-4, -15, -21; R1 "nine → eleven"; the doc also names the join_code bound and the code's wiping: wider doc, Note), `:38` "nine → eleven", variants (+71), Debug arm (+88), `Args::Code` (+108), wire arms (+148), timeout arm (+162), `line` doc + sizing (+169/174/176/179; `blob_len` renamed `secret_len`), three unit-test rows (+361/383/408). Nothing else.
- `commands.rs`: `use crate::link;` at its head (needed by the appended commands: judged permitted) and the two commands appended after `cmd_addon`. `lib.rs`: `pub mod link;` + the two names after `commands::cmd_addon,`. `index.html` 10 hunks: script line (head), screen 1 x2, screen-6 placeholder removed (A.2), section 6, the check's two labels (R7, section 6).
- `BACKLOG.md`: the only `-` line is the `--- a/BACKLOG.md` header: append only (7 entries).
- **(D) result: no N1.** Two Notes (comment/doc wider than "its doc").

## (S) reading so far (20:22-20:24)
- **The buffer** (READ): `Request::line` (`client.rs:172-190` at H) sizes `Zeroizing<Vec<u8>>` at `(code.len()+relay_url.len())*6+256` and `serde_json::to_writer(&mut *out, …)` writes straight into it; `Client::call` (`client.rs:262-275`) does `s.write_all(&line)` on `coagent_ipc::IpcStream`, whose write goes straight to `sys::Stream` (`crates/coagent-ipc/src/stream.rs:20-24,52-58`: an unbuffered socket; its only buffer, `pending`, is for READS). So between building and the socket there is ONE copy, the wiped `out`. Growth: worst JSON escape is 6 bytes per input byte (`\u00XX`), fixed overhead of the line < 100 bytes < 256: no PC input grows it. X-5 still to run.
- **P-2, the web view's command layer** (READ, crates under `<tools>/cargo/registry/src/index.crates.io-1949cf8c6b5b557f/`; versions from `apps/desktop/Cargo.lock` at H: tauri 2.13.0, tauri-runtime-wry 2.13.0, tauri-runtime 2.13.0, wry 0.58.2, tauri-macros 2.8.0, log 0.4.35, tracing 0.1.44):
  - Patterns `log::|tracing::|debug!|trace!|info!|warn!|error!|println!|eprintln!` over `tauri-2.13.0/src/ipc/*.rs`, `webview/mod.rs`, `app.rs`; `wry-0.58.2/src` filtered for ipc/body/message; `tauri-runtime-wry-2.13.0/src`. Control hit in the same files: `tauri-2.13.0/src/app.rs:673` `log::error!("failed to exit: {}", e);`.
  - **Found:** with Tauri's `tracing` feature ON, the whole invoke body is recorded into a trace span: `tauri-2.13.0/src/ipc/protocol.rs:64-71` (`span.record("request", serde_json::to_string(j))`, custom-protocol path) and `:191-197` (`request = request.body()`, post-message path); wry's `wkwebview/class/wry_web_view_delegate.rs:63` logs an INVALID IPC body (`tracing::warn!`), also behind `#[cfg(feature = "tracing")]` (`:41`). Every one is `#[cfg(feature = "tracing")]`.
  - **Not compiled at H:** the app asks tauri for `features = ["tray-icon"]` only (`apps/desktop/Cargo.toml:17`); in `Cargo.lock` tauri's dependency list holds `log` and NOT `tracing`, and wry's holds neither (`tracing` is optional in wry, `wry-0.58.2/Cargo.toml:156-158,65`); the packages depending on `tracing` are hyper-util, softbuffer, tauri-plugin-single-instance, zbus. Tauri's `log::` calls print no IPC body (read: every `log::` line under `tauri-2.13.0/src`).
  - **No logger or subscriber installed** by the app: `git grep -E 'tauri-plugin-log|tauri_plugin_log|env_logger|tracing_subscriber|tracing-subscriber|set_logger|set_global_default|simple_logger|oslog|fern::' H -- apps/desktop` exit 1 (nothing); control `git grep -c tauri_plugin_dialog H -- apps/desktop/src-tauri/src` hits 2 files.
  - Result: **route CLOSED as built at H** (lines above). Note: a later build that turns on tauri's `tracing` feature and installs a subscriber would record the code (the PC's request body and the Mac's answer); nothing pins that. Not an N2.

## (P) harness scenarios — TESTED 20:25:43-20:26:20 (node `/opt/homebrew/bin/node` v26.8.1, the lane's `tests/lk_support/page.js` over `Q/h`'s four scripts in `index.html`'s order, initial `hidden` from `index.html`; my runner `Q/sc/p_cell.py`, `Q/sc/p_race.py`; every scenario and output in `Q/pc/*.json`). Status views built by my copy of `views::status_view` (`views.rs:51-64`, read; it forces `connected` false without a session object). Each run < 1 s.

### Truth table (held 20 s = 10 polls, then (done, live, connected)): what the Mac's `code-result` shows
| state | session | connected | shown | daemon at M can produce it? (engine.rs at M) |
|---|---|---|---|---|
| waiting | absent | F | nothing, then answered at connected | YES (fresh invite, `:1918-1930`) |
| waiting | live | F/T | nothing / answered | NO from this press (`convener_relays` refuses `session_active` while a session is live, `:1659-1666`) |
| waiting | ended | F | nothing, then answered | YES (earlier session ended, `end_session` keeps `sess` with `ended`, `:2470-2475`) |
| done | absent | F | **FAILURE** "The link did not complete. Make a new code.", polling stops | NO (`self.sess = Some(..)` `:2776` before `Done` `:2781`; joiner `:2833` after `joiner_setup`) |
| done | live | F | "finishing" (9x), then answered | YES (Mac side complete) |
| done | live | T | answered | YES |
| done | ended | F | FAILURE line | YES (session ended after done, e.g. End pressed): the line is true |
| done/failed/confirming/absent | ended | T | answered | NOT ESTABLISHED (`connected` on an ENDED session: `m.connected()` after `Close`, not read further) |
| failed | absent | F | FAILURE | YES (timeout `:3291`, PAKE fail `:2526-2530`): true |
| failed | live | F | finishing then answered | NO from this press |
| failed | ended | F | FAILURE | YES: true |
| confirming (unknown) | absent | F | **FAILURE** | NO (word unknown at M; `:1493-1495` names waiting/failed/done only) → RULED 3: Minor |
| confirming | live | F | finishing then answered | NO at M (sister lane): D.4 met |
| confirming | ended | F | FAILURE | NO at M |
| absent | absent | F | FAILURE | YES (no pend, e.g. after a daemon restart; the code is gone): true |
| absent | live | F | finishing then answered | YES (session restored at start, `:1015-1025`; pend not restored) |
| absent | ended | F | FAILURE | YES: true |
Rows with session absent and connected T are identical to F (the view forces F). **No row shows an answered line before `connected` true.** The failure line appears for (done, absent) and (unknown, absent/ended), neither producible at M.

### The countdown race (BL-4) — CONFIRMED (`Q/pc/race_0s_timed.json`)
Scenario: `invite_code` answered at page time T (600 s code); status (waiting, absent) until T+598 s (seen by the poll at T+598); the answer switched to (done, live, not connected) at T+598 s+, i.e. the PC completed its side in the code's last 2 s; connected from T+606 s; then a click on "Make a new code".
Result: `code-result` = ["The link did not complete. Make a new code."] ONLY (no finishing line, no answered line although `connected` became true at T+606); 0 status reads by `link.js` after the failure (polling stopped); "Make a new code" shown; its click sent `cmd_end` at T+616 s and then a SECOND `cmd_invite_code`, whose new code now shows. Control (`race_control_timed`): the same with (done, live) from T+596 → "finishing" x5, then answered. Cause: `linkTick` checks the deadline before that tick's poll, on `linkWaiting` from a poll up to 2 s old (`link.js:78-88`). The daemon's own 600 s clock starts BEFORE the page's (`engine.rs:1928` `started: now()` in `invite_code`; the page counts from the answer's arrival, `link.js:69`), and a PAKE finishing at daemon time 598-600 s sets `Done` with a live session (`:2776-2782`): a status the daemon at M CAN produce. **Candidate NO GO N3 (and N7: the failure line, then "Make a new code" → `cmd_end`, ends a link that is made; counted once).**
Also (`status_errors`): if every `cmd_status` fails, the countdown still ends with "The link did not complete" (AFTER-BLIND edge): Note.

### The wait (BL-5): rule (3) at 30 s and 59 s: "finishing", `code-new` hidden; at 61 s and 66 s: "did not finish", `code-new` shown. Constants equal (60 s; `link.rs:37`, `link.js:17`).
### Presses (BL-6): Mac two clicks while pending → 1 `cmd_invite_code`; after success `code-start` stays hidden (a later click sends nothing). Mac click after a refusal → a second `cmd_invite_code` (intended). PC two clicks while pending (code retyped) → 1 `cmd_join_code` `{code, address}`; after paired `code-link` hidden. PC click after a refusal → a second `cmd_join_code` with the retyped code (intended). Empty code and blank code (`"   \t"`) → NOTHING sent, NO line shown, field empty (silent: Note). Empty address → `cmd_join_code` IS sent with `address: ""` (Rust refuses it before anything reaches the daemon, `link.rs:396`; shown "Type the address exactly as the Mac shows it."), code field already cleared.
### Check words and local-only (BL-9): on both machines `verify-start` starts NOT hidden and a click before any join sends `cmd_verify_start` (the refusal shows in `link-result`): the check is reachable before a link — CONFIRMED. Local-only: `local_only` true → warning shown; false → hidden.

## P-3 (page copies of the code) — TESTED 20:27-20:28 (`Q/p3` = archive of H's `apps/desktop`, its `page.js` given ONE probe block that dumps every top-level name of the four scripts as JSON after the steps; diff `Q/p3/p3.diff`; runner `Q/sc/p3.py`; outputs `Q/pc/p3_*.json`; code planted `7-qxpthree-qxcode-qxmark`)
| moment | element value now | value ever | globals holding it (of 54) | invoke args |
|---|---|---|---|---|
| Mac, waiting | code-show | code-show | none | none |
| Mac, after connected / finishing / expiry | none (cleared) | code-show | none | none |
| PC, join pending / paired / refused | none (cleared at press) | code-entry | none | cmd_join_code (the one send) |
Not seen by this harness (READ): `linkJoin`'s local `code` lives across the `await` until the function returns (`link.js:151-159`), the IPC message string in the web view, and the browser's own copy of a field's old value. Attributes, `dataset`, URL and title are not modelled by the harness (X-3b tests one).

## X-11 sharing proof (READ, about 20:28): tests that read files at run time: `as_scan/mod.rs:43-48` (src-tauri/src, capabilities, ui, tauri.conf.json), `wz_dialog_unreachable.rs:82-83` (capabilities, ui), `sv_seam_is_test_only.rs:95` (src), `pk_no_auto_merged_config.rs:52` (names in src-tauri only), `ln_program_state.rs:142-144` (src/launch), `lk_support/mod.rs:71` and `wz_support/mod.rs:151` (their own page.js), `pr_support/mod.rs:42` (fixtures), and **`pk_identifier_one_place.rs:161` walks ALL of `apps/desktop` except target/gen/binaries/node_modules — the tests folder included**. It looks for the app identifier; a loosening that does not add the identifier cannot change it. So `Q/x11` is safe if no loosening writes the identifier (checked when each is written). Grep `grep -rn -E '"tests/|join\("tests|page\.js|fixtures/|read_dir\(|current_exe'` over tests; control `grep -c lk_support/page.js lk_support/mod.rs` = 1.

## (M) mutant edits, stated BEFORE they are applied (about 20:29; written without reading the clock, checked 20:33). Each tree `Q/<name>` from `git archive H`, edit by `Q/sc/mutants.py` (anchor `count == 1` asserted in the copy), then `diff -r -x gen` against `Q/h`; own target `Q/t<name>`, scratch `Q/i<name>`.
- x1 `src-tauri/src/link.rs` (anchor count in Q/h: 1): replace '    start()?;\n    let req = Request::JoinCode { code, relay_url };' WITH '    start()?;\n    eprintln!("QAX1 {}", code.as_str());\n    let req = Request::JoinCode { code, relay_url };'
- x2a `src-tauri/src/link.rs` (anchor count in Q/h: 1): replace '    Ok(InviteView {\n        code: code.to_string(),' WITH '    println!("QAX2A {code}");\n    Ok(InviteView {\n        code: code.to_string(),'
- x2b `src-tauri/src/link.rs` (anchor count in Q/h: 1): replace '        Ok(reply) => invite_view(&reply, &session_url),' WITH '        Ok(reply) => invite_view(&reply, &session_url).inspect(|v| println!("QAX2B {}", v.code)),'
- x3a `ui/link.js` (anchor count in Q/h: 1): replace '  $("code-show").value = v.code;\n' WITH '  $("code-show").value = v.code;\n  localStorage.setItem("lk", v.code);\n'
- x3b `ui/link.js` (anchor count in Q/h: 1): replace '  $("code-show").value = v.code;\n' WITH '  $("code-show").value = v.code;\n  document.title = v.code;\n'
- x4 `src-tauri/src/client.rs` (anchor count in Q/h: 1): replace '"JoinCode {{ code: <{} bytes, not shown>, relay_url: {relay_url} }}",\n                code.len()' WITH '"JoinCode {{ code: {}, relay_url: {relay_url} }}",\n                code.as_str()'
- x5 `src-tauri/src/client.rs` (anchor count in Q/h: 1): replace 'Request::JoinCode { code, relay_url } => code.len() + relay_url.len(),' WITH 'Request::JoinCode { code, .. } => code.len(),'
- x6 `ui/link.js` (anchor count in Q/h: 1): replace '  if (s.connected) {\n' WITH '  if (s.connected || s.session_live) {\n'
- x7 `ui/link.js` (anchor count in Q/h: 1): replace '  if (s.session_live) {\n' WITH '  if (false && s.session_live) {\n'
- x8a `ui/link.js` (anchor count in Q/h: 1): replace '  const run = linkRun;\n  $("code-start").hidden = true;\n' WITH '  const run = linkRun;\n'
- x8b `ui/link.js` (anchor count in Q/h: 1): replace '  $("code-link").hidden = true;\n' WITH ''
- x9a `ui/index.html` (anchor count in Q/h: 1): replace 'id="code-entry" class="code" aria-labelledby="code-entry-head" autocomplete="off" spellcheck="false">' WITH 'id="code-entry" class="code" aria-labelledby="code-entry-head" autocomplete="off" spellcheck="false" disabled>'
- x9b `ui/index.html` (anchor count in Q/h: 1): replace '<button type="button" id="code-link">Link</button>' WITH '<button type="button" id="code-link" disabled>Link</button>'
- x10 `ui/app.js` (anchor count in Q/h: 1): replace '    say("program", "CoAgent\'s program is running (placeholder)");' WITH '    say("program", s && s.connected ? "Linked" : "CoAgent\'s program is running (placeholder)");'

## Compaction note (written about 20:31; the heading first said 20:36, a time I wrote without reading the clock: corrected at 20:33 by `date`)
My context was compacted at about 20:24. Before writing the P-2 entry I had not re-read the brief, the AFTER-BLIND or `<ls>` as brief §7 requires; I re-read all three whole at about 20:29-20:31 (between the `date` reads 20:28:53 and 20:32:55). No `QA-LINK-UI_ADDENDUM*` exists. Nothing written between 20:24 and 20:33 conflicts with them.
Correction from the re-read: the mutant command form (brief §4 (M)) needs `COAGENT_TEST_BIN_DIR=Q/troot/debug`, so no mutant runs before (T1)'s root build. The test flags and expected reds per mutant:
| mutant | --test / --lib flags | expected |
|---|---|---|
| x1 | as_join_blob_not_logged, lk_join_words, as_short_code_is_inert | RED in `as_join_code_not_logged` (scan (i)/(ii) of the child that calls join_press?) — to be checked: scan (i) is a refusal BEFORE `start()` at `relay_url_from`? If (i) refuses at the address, X-1's eprintln (after `start()?`) is not reached; (ii) dead port reaches it → expect RED in (ii) |
| x2a | as_join_blob_not_logged, lk_invite_view | RED in `as_join_code_not_logged` (iii), which calls `invite_view` directly |
| x2b | as_join_blob_not_logged, lk_invite_view | SURVIVES (AFTER-BLIND RULED 9: no scan of `invite_press`'s output) → N2 if so |
| x3a | lk_page, as_short_code_is_inert | RED in `as_short_code_is_inert` (storage needle) |
| x3b (`document.title`) | lk_page, as_short_code_is_inert | SURVIVES expected (no title needle) → N2 per RULED AFTER SECOND READ |
| x4 | --lib, as_join_blob_not_logged, as_short_code_is_inert | RED in a Debug test (`client` unit test or `as_join_code_not_logged`) |
| x5 | --lib | RED in `client::tests::the_line_buffer_never_grows` |
| x6 (answered on session_live, not connected) | lk_page | RED in an lk_page rule (3) scenario |
| x7 (session_live branch skipped at `link.js:116`, the one place the "not waiting" status is split into forming vs failed) | lk_page | RED in lk_page's D.4 "confirming" / rule (3) scenario |
| x8a (Mac `code-start` hide removed) | lk_page | RED in lk_page "one press gives one request"? (clicks drop only on hidden elements) |
| x8b (PC `code-link` hide removed) | lk_page | RED in lk_page "one join per two clicks" |
| x9a (`disabled` on code-entry) | as_short_code_is_inert, lk_page | RED in `as_short_code_is_inert` (f) |
| x9b (`disabled` on the `code-link` button) | as_short_code_is_inert, lk_page | SURVIVES expected (no test reads a button's `disabled`; the harness models none) |
| x10 | lk_page | RED in `lk_page_no_linked_outside_link_js` (its pin of app.js:46) |

## X-11 edits, stated BEFORE they are applied (about 20:32; first written as 20:39 without reading the clock, corrected at 20:33), all in the one shared copy `Q/x11` (RULED 5; sharing proof above; anchors asserted `count == 1` in `Q/h` by `Q/sc/x11.py`), target `Q/tx11`, scratch `Q/ix11`, each run as its own `--test` and judged alone:
identifier in any replacement: False
- src-tauri/tests/as_short_code_is_inert.rs : '        if has_attr(tag, "disabled") {' -> '        if false && has_attr(tag, "disabled") {'
- src-tauri/tests/as_join_blob_not_logged.rs : '            !inv_out.contains(s.as_str()),' -> '            true || !inv_out.contains(s.as_str()),'
- src-tauri/tests/as_ipc_against_a_real_daemon.rs : '    assert_eq!(wc, wd, "both screens show the same check words");' -> '    let _ = (&wc, &wd);'
- src-tauri/tests/as_client_has_six_commands.rs : '    "join_code",\n' -> '    "join_codeX",\n'
- src-tauri/tests/as_handler_list_is_closed.rs : '    "cmd_join_code",\n' -> '    "cmd_join_codeX",\n'
- src-tauri/tests/as_web_view_rules.rs : '    "<script src=\\"link.js\\" defer></script>",' -> '    "<script src=\\"linkX.js\\" defer></script>",'
- src-tauri/tests/wz_words.rs : '    if at != ["7"] {' -> '    if false && at != ["7"] {'
Expected: inert → RED by its own control (the planted `disabled` on a field stops firing) ; as_join_blob_not_logged → SURVIVES (its controls test that a scan CAN find, not that (iii)'s output scan is made); as_ipc → SURVIVES (no red control); six_commands / handler_list / web_view_rules → RED on the main comparison against H's code (a constant, not a control: recorded as such); wz_words → SURVIVES (no control on the placeholder clause: Note against the coordinator's grant).

## (N) Names — TESTED 20:33:41 (under 1 s; `Q/sc/names.py`, outputs `Q/nm/names_run.txt`, `Q/nm/names_control.txt`)
- Rule: every added line of `git diff -U0 M H` (a line starting `+`, not `+++ `), blank ones included, counted by program: 3,110 lines scanned = 3,092 added lines (157 of them blank) + 18 lines of the six commit messages (`git log --format=%H%x00%B M..H`). No binary file in the diff (numstat shows none with `-`).
- Needles on the command line only (none written to a file): the owner's names and account names (5), the e-mail domain, the machine's user name (`id -un`), short host name and computer name, `$HOME`, the drive and workspace path parts (5), and every folder name directly under `!CODING/` and one level below it at run time (99, minus `coagent` itself, generic file names and names of 3 bytes or fewer). Forms: plain any case, URL-encoded (`quote` and `quote_plus`), `/`→`\` and `\\`, space→`\ `, JSON `\u`-escaped, JSON-escaped. UTF-16LE: not applicable, no binary file added.
- Result: **27 hits, all from 3 folder-name needles that are ordinary words** (hash `0615570f9ea1`: 12 hits, the word of the product "Claude" (as in `claude.js`, "Claude Code"); `0b8e9e995d8d`: 13 hits, the word "debug" (`Debug` impls); `845e91831319`: 2 hits, the word "report"). None is a person, account, machine, drive or home path. **0 hits for every name, account, user, host, home and drive needle.** No N8.
- Card ids: I have no form for a card id in this brief or `<lb>`; not scanned (NOT checked).
- Code shape `[0-9]{1,8}(-[a-z]{1,32}){3}` (no word boundary) over the same lines: **1 hit, `apps/desktop/src-tauri/tests/lk_invite_view.rs:84`**: `"123456789-qxa-qxb-qxc"`, a deliberately misshaped stand-in (9-digit nameplate, `qx` words not in the list) in the list of refused shapes; my unbounded pattern matches its last 8 digits. The lane's own scan used `\b…\b` and so did not hit it. Judged: a stand-in, not a code; Note (the lane's STATUS says every code-shaped substring was rebuilt at run time; this one was not, since its own pattern could not see it).
- Control (`--plant`, a copy of `ui/claude.js` at H with one line holding a needle and `42-qxone-qxtwo-qxthree`, and one line holding the needle `\u`-escaped): needle hits 2 (both planted lines), code shape hits 2 (the planted one plus the one above). Both fire.

## (P) refusal → sentence table — READ 20:34-20:35 (by `date` 20:34:23 and 20:35:25) (`engine.rs` and `ipc.rs` at M, saved `Q/d/engine_M.rs`, `Q/d/ipc_M.rs`; `link.rs` at H)
Before any command: `save_failed` → `state_not_saved` "state could not be saved" for every state-changing command (`engine.rs:1291-1297`); a queue full of deferred calls → `busy` (`:1357`); `bad_args` (`ipc.rs:342-345`) cannot come from the typed client.
**Mac, `invite_code`** (`cmd_invite_code` `:1862-1944`, `convener_relays` `:1659-1690`) → `invite_refused_line` (`link.rs:346-352`), else `ClientError` Display (`client.rs:213-225`):
| code | message(s) at M | Mac shows | true for every case? |
|---|---|---|---|
| session_active | "a session or pairing is already active" (`:1660-1666`; `session_active()` = a live session or a waiting code, `:1611-1618`) | "A link is already being made or a session is on. End the session, then make a new code." | TRUE |
| relay_unavailable | Windows no host (`:1668`); cannot start the relay `<t>` (`:1673`); "could not start the relay" (`:1679`); "no relay" (`:1684`); "the relay refused or is unreachable" (`:1873`, `:1887`) | "CoAgent's meeting point is not available. End the session and start again." | TRUE (each says the meeting point cannot be used) |
| internal | "no randomness" (`:1895`), "pairing could not start" (`:1912`) | "CoAgent's program refused this (internal)" | TRUE, unhelpful (Note) |
| state_not_saved / busy | (above) | "CoAgent's program refused this (state_not_saved)" / "(busy)" | TRUE |
| — ok but url differs | | ADDRESS_MISMATCH "…end the session and start again." (a waiting code is left in the daemon) | TRUE |
| — ok, unreadable fields | | "CoAgent's program answered nothing readable" | TRUE |
**PC, `join_code`** (`cmd_join_code` `:1955-2060`, deferred answer `:2521-2535`, welcome `:2826-2842`) → `join_words` (`link.rs:376-384`):
| code | message / cause at M | PC shows | true? |
|---|---|---|---|
| session_active | "a session or pairing is already active" (`:1962-1968`) | "This PC is already linked or linking. End that session first." | TRUE |
| invite_refused | "code not readable" (`:1970`) | PC_CODE_REFUSED "The code or the address was not accepted. Check the address; if it is right, make a new code on the Mac and type that one." | TRUE |
| invite_refused | "code names an unusable relay" (`:1980`) | same | TRUE |
| invite_refused | "code refused by the relay (used, expired or unknown)" (`:2005-2012`) | same | TRUE |
| invite_refused | "this code is dead…" (`:1999`) | same | TRUE |
| invite_refused | "pairing failed", sent by `fail_pairing_with` for EVERY reason (`:2532-2534`): wrong words (pake), **"timed out" after 600 s (`:3291-3294`)**, **"ended by the local user" (`:2451`: End pressed on this PC during the join)**, "the other side left the mailbox" (`:2569`, `:3301`: the Mac ended or its daemon stopped), relay refused a frame, undecodable frames, session setup failed, welcome refused, relay stopped, daemon stopping (`:2573-3405`) | same | **WIDER**: "not accepted" is false for a time-out, for the owner's own End, and for the Mac leaving; the advice (make a new code) is still right. Cannot make him end a forming link or believe one exists → RULED 4: **Minor** |
| state_not_saved | the welcome arrived and the session was MADE (`self.sess` set, state `Done`, `:2826-2842`) but the flush failed | "CoAgent's program refused this (state_not_saved)", and the Link button again (`link.js:165`) | **WIDER/MISLEADING**: the link exists in memory (`connected` may follow) while the PC shows a refusal and offers Link again (a second press gets `session_active`). Producible at M only with a failing disk/data folder. Not on the Mac screen; not "linked" before connected. Grade: Minor (wider; a refusal line on a made link that needs a save failure) — weighed in the verdict against RULED 1's "failure line on a link that is made" (that ruling is written for the Mac's status reading, N3) |
| internal | "pairing could not start" (`:2030`) | "CoAgent's program refused this (internal)" | TRUE |
| busy | (above) | "…refused this (busy)" | TRUE |
| ClientError::NoAnswer | no answer within JOIN_TIMEOUT 610 s (`client.rs`) | PC_NO_LINK "No link after 10 minutes. On the Mac, end the session and make a new code." | Reachable only if the daemon does not answer by 610 s; at M the daemon itself answers "pairing failed" at 600 s (above), so a 10-minute wait shows PC_CODE_REFUSED instead. The sentence is true where shown; the time-out case shows the wider one: Minor (same row as above) |
| NotRunning / Unreadable / NoDataDir / NoName | | their fixed lines | TRUE |

## (W) The words — READ 20:35-20:36 (`link.rs:42-106` at H, `index.html:20-119`, `link.js`; program `Q/sc` inline: each `link.rs` constant's text searched in `<lb>`)
Seat-written labels (text not in `<lb>`): **ADDRESS_SHOW_HEAD** "Address to type on the other machine", **ADDRESS_ENTRY_HEAD** "Type the address shown on the other machine", **CODE_LEFT** "Time left for this code: " (the lane named the same three). The two code headings ("Code to type on the other machine", "Type the code shown on the other machine") were already at M. All three follow the code/address naming; wording: Note at most (RULED 4). No sentence says "three words" for the code (grep of `index.html`, `link.js`: 0). No PC sentence holds a claim word of `wz_words.rs:16-27` (`CLAIMS`, 12 words; the brief said `:16-38`, which also spans `claim_in`; lane's `lk_words` copies the 12); the PC's sentences are SCREEN_1_PC, ADDRESS_ENTRY_HEAD, PC_ADDRESS_NOTE, LINK_BUTTON, PC_LINKING, PC_MAC_ANSWERED, PC_NOT_LINKED, PC_* refusals: read, none holds one.
| sentence (verbatim) | screen, side | shown when (H) | claims | judged |
|---|---|---|---|---|
| To link the two machines, this Mac shows a short code and its address; you type both on the PC. | 1 Mac | static, `index.html:21` | how linking works | TRUE |
| To link the two machines, you type the code and the address the Mac shows. | 1 PC | `index.html:25` | same | TRUE |
| Start a session and show the code | 6 Mac button | `index.html:74` | the press starts a session, shows code | TRUE (`invite_press`: Start session, then the code) |
| Address to type on the other machine (+ the address) | 6 Mac | after a code (`link.js:67`) | | TRUE |
| This address works only on this Mac: the PC cannot reach it. Linking from the PC will fail. | 6 Mac | only `local_only` true (`link.js:68`; scenario both ways) | | TRUE for a loopback url (the daemon's own field) |
| Time left for this code: m:ss | 6 Mac | each second while waiting (`link.js:72,83`) | the code's life | TRUE within ms: page counts from the answer; the daemon's 600 s from `started` just before (`engine.rs:1928`). See the race row |
| The PC is finishing the link. Wait here. | 6 Mac | session live, not connected, under 60 s (`link.js:116-124`) | the PC is completing | TRUE for (done, live) |
| The PC did not finish the link. Look at the PC's screen: if it does not say the Mac answered, end the session here and make a new code. | 6 Mac | rule (3) past 60 s (`:119-121`) | | TRUE as an instruction; the 60 s is unmeasured (D.1, not a ground) |
| The PC answered. Now compare the check words on both screens. | 6 Mac | `connected` only (`:103-109`) | link made | TRUE |
| **The link did not complete. Make a new code.** | 6 Mac | `linkFailed`: rule (4) (`:127`) and the countdown's end (`:79-81`) | the link failed | **FALSE in the countdown race** (P: a PAKE finishing in the code's last ~2 s shows it on a link that is made, and polling stops, so it is never corrected; "Make a new code" then ends the made link through `cmd_end`) → N3/N7 (count once). Also shown when every status read failed (Note). TRUE for every rule-(4) status the daemon at M produces |
| Make a new code | 6 Mac button | after `linkFailed` or past 60 s | | ends whatever session is on (`cmd_end`), see race |
| Type the address shown on the other machine | 6 PC | static | | TRUE |
| Whoever answers at the address you type sees this PC's CoAgent name and identity, even with a wrong code. Type only the address your Mac shows. | 6 PC | static `index.html:88` | | TRUE by reading (the joiner sends its identity in the PAKE/welcome; not re-derived here) |
| Link | 6 PC button | static | | — (two buttons "Link" on the PC: Note, lane reported) |
| Linking: this can take up to 10 minutes while the Mac answers. | 6 PC | during `cmd_join_code` (`:156`) | | TRUE (daemon fails at 600 s) |
| The Mac answered. Now compare the check words on both screens. | 6 PC | `paired: true` (`:160`) | | TRUE (paired is sent after the welcome) |
| Not linked. | 6 PC | answer not `paired: true` (`:160`) | | TRUE; unreachable at M (lk-j2 stand-in) |
| PC/Mac refusal lines | 6 | see the refusal table | | PC_CODE_REFUSED wider (Minor); state_not_saved line on a made link (Minor) |
| The check words / Show the check words | 6 both | static `index.html:109-110` | | TRUE; the button works before any link (BL-9 CONFIRMED) |
| If the code does not work: the long line | 6 both | `<summary>` | | TRUE |
| CoAgent's program is running (placeholder) | frame | `app.js:46`, on any `cmd_status` answer | | TRUE (D.2 grant) |

## (S) hops and Debug/Display types — READ 20:36-20:37
- Page: `link.js:151` read into `const code`, `:152` field cleared, `:159` `invoke("cmd_join_code", {code, address})`; Mac `link.js:66` `code-show.value = v.code`, cleared by `linkClearCode` (`:29-32`) on connected, rule (3), failure and a new press (P-3 scenarios confirm).
- Tauri: `cmd_join_code(code: String, …)` (`commands.rs:289-305`) moves the deserialised `String` straight into `Zeroizing::new(code)` (`:294`): no copy made by the app; Tauri's own buffers are P-2's.
- Rust PC: `join_press` (`link.rs:390-400`) → `Request::JoinCode { code: Zeroizing<String>, relay_url }` → `Request::line` (`client.rs:172-190`, one `Zeroizing<Vec<u8>>`, sized `(code+url)*6+256`) → `write_all` on the unbuffered stream. The daemon side is outside the lane (`ipc.rs:347-350` wraps it in `CodeText(Zeroizing)`).
- Rust Mac: the client's `serde_json::Value` answer (not wiped: BACKLOG entry 1, said in `link.rs:20-21`) → `invite_view` copies `code.to_string()` into `InviteView` (`link.rs:337-342`; `Drop` zeroizes, `:299-303`) → Tauri serialises it to the page (P-2: no logging compiled).
- Types holding the code and their `Debug`/`Display`: `Request` (no derive, hand `Debug` `client.rs:82-95`: `JoinCode` prints length and url; X-4 attacks it); `InviteView` (derives `Clone, PartialEq, Eq, Serialize` only, hand `Debug` `link.rs:286-297`); `Args::Code { code: &str, … }` and `Line` (`client.rs:99-127`: `Serialize` only, no `Debug`); `Zeroizing<String>` in `cmd_join_code` (zeroize's `Debug` would print the content, but nothing formats it); `serde_json::Value` of the Mac's answer (its `Debug` prints the code; nothing formats it: every `log`/print site in `src/` is a fixed text or a daemon/settings error, grep `eprintln!|println!|dbg!|log::|\.log\(` over `src/`: 0 print macros, every `self.log(` read, none formats a request or answer). `ClientError` holds the refusal CODE word only. `JoinOutcome` = `Result<bool, String>` holds fixed lines. `link.rs:109,120` derive `Debug` on the two word-kind enums (no code). **No `#[derive(Debug)]` on any type holding the code.**
- `cmd_end` → `Service::session_end` (`commands.rs:52-59`, `service/mod.rs:1398-1460`): files the log, sends `end` (engine `cmd_end` at M `:2447-2467`: aborts a waiting code, or ends the session), then stops the relay. So "Make a new code" in the race ends the MADE session and stops the meeting point.

## ADDENDUM-1 (slot rule), read whole at 20:47:33 by `date`
`<bd>/2026-12-11_coagent_QA-LINK-UI_check_ADDENDUM-1_slot-rule.md` (written 20:47 by its mtime). Applied: a heavy run may start when the 1-minute load is below 8 on two reads 20 s apart, whatever `heavy_runs.sh` and the process list show; still one heavy run of mine at a time; a red that could be timing or a free port is run again alone, load read first, both results given.
- Finding against the coordinator (Note): the file name holds `_check_ADDENDUM-1`, while brief §1 names addenda `<date>_coagent_QA-LINK-UI_ADDENDUM-<n>*`. It is in the briefs folder, from Friday, for this seat, and names my brief; I take it as ADDENDUM-1.
- Literal corrected once: the addendum says read the load with `uptime`, which is not on brief §7's program list; I read the same 1-minute figure with `sysctl -n vm.loadavg` (allowed, first figure).
- WAIT 1 ends at 20:48:11 (began 20:14:45; it does not count toward RULED 8). Slot watcher stopped. Wait rule I used during WAIT 1 (for the record): `heavy_runs.sh` ≤ 1 AND at most one bare `cargo` line other than the `/bin/zsh -c` wrappers (each wrapper is the parent of a listed cargo, the same run).
- (T1) runner `Q/sc/t1_gate.sh`: two load reads, the floors, RULED 6's record before (`Q/real_before*.txt`), `Q/troot`, `Q/th`, `Q/it` made new, start time, `bash Q/t1_this.txt` (the block, equal to `<mb>`'s but for names: checked at 20:14), end time, RULED 6's record after, `pgrep`. Started in the background.

## (T1) started
- Load reads (sysctl, 1-minute figure first): LOAD READ 1: 20:48:15 { 3.79 4.27 4.53 } ; LOAD READ 2: 20:48:35 { 3.50 4.17 4.49 } → both below 8.
- Floors: 268 GiB free on /private/tmp, 36 GiB on /Volumes/Laptop-DEV.
- RULED 6 record before: `exists 1`; the folder does NOT exist (`exists 1`), so by RULED 6 no `find` record was made; processes: pgrep coagentd (3 lines, all other seats' processes under `<tools>/tmp/`, none under Q): 41403 /Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/sw/822c69/t-head/debug/coagentd --data-dir /Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/m1-daemon/0bcee000/b --coagent /Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/sw/822c69/t-head/debug/coagent --idle-exit-secs 300 | 53768 /Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/sw/822c69/t-head/debug/coagentd --data-dir /Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/m1-daemon/0bcee000/a --coagent /Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/sw/822c69/t-head/debug/coagent --idle-exit-secs 300 | 53781 /Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/sw/822c69/t-head/debug/coagentd relay-guard --coagent /Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/sw/822c69/t-head/debug/coagent --listen 127.0.0.1:60078 | pgrep coagent-app:
- `Q/t1_times.txt`: start 2026-12-11 20:48:35

## (T1) RESULT — TESTED 20:48:35-20:53:36 (301 s; `Q/suite.log`, 2,045 lines, copied to `gate_link_ui_tests/t1/`)
- STEP root 0, build 0, fmt 0, clippy 0, test 0, deny aarch64-apple-darwin 0, x86_64-apple-darwin 0, x86_64-pc-windows-msvc 0, aarch64-pc-windows-msvc 0 (offline, no network needed).
- cargo `<tools>/cargo/bin/cargo`; `rustc 1.100.0 (0ef1bc386 2026-11-09)`; node `/opt/homebrew/bin/node` `v26.8.1`.
- `Compiling coagent-app v0.0.1 (/private/tmp/qlk-113217d/h/apps/desktop/src-tauri)` ×3 (build, clippy, test).
- `Running` lines 67 = 65 test files + `unittests src/lib.rs` + `unittests src/main.rs`; `Doc-tests` 1. `test result:` lines 72, all `ok` = 65 + 2 + 1 doc + **4 child lines printed by `as_join_blob_not_logged`** (its blob child and the code children invite, marker, dead; its main line reads 4 passed). Totals summed over every `test result:` line: **164 passed, 0 failed, 0 ignored** (child passes included: 4; counted once per binary: 160).
- Every `lk_` test passed: lk_address 5 (a1, a2, a6, a7, a8), lk_invite_view 6 (a1_a2_a3_views, a4, a5, invite_press_against_real_services, debug_never_shows_the_code, j8_to_j11), lk_join_words 5 (j1_j2, j1_j3_j4_against_real_daemons, j3_to_j7_stand_ins, join_holds_no_service_lock, join_press_order), lk_page 10, lk_words 1.
- Controls. Rule A (AFTER-BLIND's, `grep -c -i -E 'control [^ ]+ fired'`): H 134, M (`<r2>`) 139. Rule B (mine, `grep -c -i -E 'control.*fired'`, one per line): **H 208, M 191**. Rule A drops because the lane's replaced `as_short_code_is_inert` prints "red control <n> (<what>) fired" (two words between): 6 rule-A lines at M → 1 at H, 12 rule-B lines at H. Rule B difference +17 = inert +6 (12 vs 6) + lk_page 6 + lk_words 5 (per-binary program `Q/sc/perbin.py`). `did not fire`: 0 in both.
- `panicked at`: 2, both `wz_start_step_panic_is_caught` (`wz_start.rs:167:36` "the step panics (caught by start_step)", `:192:5` "red control: the uncaught form"); the test passed; meant; same 2 at M.
- `warning:` 2 lines, once each: `unused workspace dependency rand_core` and `workspace (manifest) generated 1 warning` (carried, RULED 6). Same at M.
- NOT RUN/SKIPPED/NOT checked: 3, the same three as M (`ln_spawn_pc_console` SKIPPED Windows only; `pk_bundler_pin` NOT checked without `COAGENT_TAURI_CLI_SRC`; `pr_make_plugin_live` NOT RUN). No lane test skipped itself.
- Code shape over `suite.log`: 4 hits, none a code: `objc2-uniform-type-identifiers` (2, crate name) and `x86_64-pc-windows-msvc` (2, target). The check words printed by `as_ipc_against_a_real_daemon` (`:791`, `:795`) are check words, not a code.
- RULED 6 after: `exists 1` (still absent); `pgrep -fl coagentd` and `pgrep -fl coagent-app`: nothing (the other seat's three had ended). `pgrep -fl /private/tmp/qlk-113217d` after: nothing.
- Leftover: `Q/it/jc0-code`, the hand-over file of `as_join_code_not_logged` (a test-made code, inside `COAGENT_TEST_SCRATCH`, outside its run folder `jc0`): RULED 7 Note.
| figure | M (`<r2>`, my count) | H (mine) | lane claim (c5, began 19:38:53, AFTER 19:14:31) | placed by |
|---|---|---|---|---|
| test result lines | 64 | 72 | 72 | +5 lk files, +3 code children of as_join (M had 1 child line) |
| passed | 132 | 164 | 164 | 29 new `#[test]` in new/extended files + 3 child passes (AFTER-BLIND §4; matches) |
| test files run | 60 | 65 | "8+5+13+6+9+17+7 … that is 23" | 65 TRUE; the "23" is false as written (lib unit tests are 23 at M) |
| controls fired | 139 (A) / 191 (B) | 134 (A) / 208 (B) | 210, no rule | 210 ≠ either of my rules; not comparable (lane gave no rule) |
| panics | 2 | 2 | 2 (wz_start) | same |
| deny | 4×0 | 4×0 | not reported | — |

## (T2) first attempt VOID (20:55:11-20:55:52), my error
Runner `Q/sc/heavy.sh` (ADDENDUM-1 gate, floors, then `env -i` with `PATH`, `HOME`/`USERPROFILE`=`Q/hm/t2`, `CLAUDE_CONFIG_DIR`=`Q/hm/t2/.claude`; `COAGENT_APP_DATA_DIR` unset, logged `unset`; every other variable the app's path functions read is absent in that cleared environment; target `Q/th`, scratch `Q/it2`, `COAGENT_TEST_BIN_DIR=Q/troot/debug`). Load reads 4.13/4.26 and 4.26/4.48. Both runs exit 1 BEFORE building: cargo `error: unexpected argument '--test as_ipc… --test lk_invite_view'`, because my zsh shell passed the four flags as ONE word. Not the lane's. Re-run with the flags written out (no correction of a brief literal: the literal was right, my shell quoting was wrong).

## (T2) run 1 (`--test-threads=1`) — TESTED 20:56:24-20:57:01 (37 s; `Q/t2a2.log`)
Load reads 20:56:04 6.23, 20:56:24 7.94 (both below 8). No `Compiling coagent-app` (cargo `Finished … in 1.51s` on (T1)'s build in `Q/th`: no rebuild, so no product file changed); each `Running` binary path is the one (T1) names (e.g. `as_ipc_against_a_real_daemon-179ab599b7aae664`, `lk_join_words-d663ce761da60ccd`). `test result:` lines: as_ipc 1 passed; as_join_blob_not_logged 4 passed (+4 child lines, each 1 passed); lk_invite_view 6 passed; lk_join_words 5 passed. **All green.** STEP test exit 0. `pgrep` Q after: nothing.
## (T2) run 2 (no thread flag): load gate WAIT at 20:57:01 (13.59) and 20:57:21 (12.86). Queued behind the mutants with 5-minute re-reads (`Q/sc/t2b_retry.sh`; waits logged in `Q/m_waits.txt`).
## (M) runs start now, one at a time, in this order (X-2b first, as RULED 9 keeps it): x2b x1 x2a x4 x5 x3a x6 x7 x10 x9a x8a x8b p1 x3b x9b x11, then (T2) run 2. Driver `Q/sc/mdrive.sh` (flags per mutant as in the table above; `x3a/x3b` also run `as_web_view_rules`), each run by `Q/sc/heavy.sh` with the ADDENDUM-1 gate and the home rule; command form `cargo test --manifest-path Q/<n>/apps/desktop/Cargo.toml --locked --offline --no-fail-fast <flags> -- --test-threads=1 --nocapture`, `COAGENT_TEST_BIN_DIR=Q/troot/debug`, target `Q/t<n>` (new, empty), scratch `Q/i<n>`.

## X-2b RESULT — TESTED 21:03:27-21:03:57 (30 s; `Q/m_x2b.log`; load 3.26 / 3.11)
Edit (stated above): `link.rs` `invite_press`, `Ok(reply) => invite_view(&reply, &session_url).inspect(|v| println!("QAX2B {}", v.code)),`. `Compiling coagent-app v0.0.1 (/private/tmp/qlk-113217d/x2b/apps/desktop/src-tauri)`. Flags `--test as_join_blob_not_logged --test lk_invite_view`.
`test result:` as_join_blob_not_logged 4 passed (+4 child lines ok); lk_invite_view 6 passed. **SURVIVES.** The log holds 2 lines `QAX2B <code>` (by program: both match the code shape; one from `lk_invite_press_against_real_services`, a REAL daemon's code `<nameplate 4 digits>-w-w-w`, one from `lk_j8_to_j11_press_order_and_refusals`, a stand-in): the Mac's press printed the code to stdout and no lane test noticed. Expected (AFTER-BLIND RULED 9). **NO GO N2** (RULED AFTER SECOND READ: a surviving X-2b is a NO GO item), and a finding against the coordinator (the lane brief's Item 3 ordered scans (i)-(iii) only; (iii) calls `invite_view` directly). Fix in words: a scan of the child's output around `link::invite_press` (the Mac's real press, through a `Service` or with stand-in `start`/`ask` around a real daemon), as scan (iii) does for `invite_view`, with its planted control.

## X-1 RESULT — TESTED 21:04:17-21:05:13 (56 s; `Q/m_x1.log`; load 6.74 / 5.96)
Edit: `join_press`, `eprintln!("QAX1 {}", code.as_str());` after `start()?`. `Compiling coagent-app v0.0.1 (/private/tmp/qlk-113217d/x1/apps/desktop/src-tauri)`. as_join_blob_not_logged **FAILED 3 passed 1 failed**; first panic `thread 'as_join_code_not_logged' panicked at src-tauri/tests/as_join_blob_not_logged.rs:256:5: (i) the marker is in the child's output`. lk_join_words 5 passed (it scans no output). **KILLED**, by a check of the property (scan (i)). Not a timing effect (a string match): no re-run needed by ADDENDUM-1.

## X-2a RESULT — TESTED 21:10:54-21:11:24 (30 s; `Q/m_x2a.log`; load 7.70 / 6.57)
Edit: `invite_view`, `println!("QAX2A {code}");` before `Ok(InviteView {`. Compiling line names `Q/x2a`. as_join_blob_not_logged **FAILED 3 passed 1 failed**: `panicked at src-tauri/tests/as_join_blob_not_logged.rs:244:9: (iii) the code is in the inviter child's output`. lk_invite_view 6 passed (it printed the code and scans nothing). **KILLED** by scan (iii). Not timing.
Load waits so far (ADDENDUM-1 gate, not counted): before x2b 20:57:41-21:03:07 (1-minute load ≥ 8 at 20:58:07, re-read after 5 min); before x2a 21:05:13-21:10:34 (≥ 8 at 21:05:33).

## X-4 RESULT — TESTED 21:17:04-21:17:33 (29 s; `Q/m_x4.log`; load 3.33 / 3.48; load wait before it 21:11:24-21:16:44)
Edit: `Request`'s `Debug`, the `JoinCode` arm prints `code.as_str()`. Compiling line names `Q/x4`. FIRST failure: lib `thread 'client::tests::debug_never_shows_the_blob' panicked at src-tauri/src/client.rs:413:9` (the message is the Debug text, code hidden here) → lib FAILED 22 passed 1 failed; also `as_join_code_not_logged` `panicked at src-tauri/tests/as_join_blob_not_logged.rs:188:5: Debug shows the code`. lk_invite_view 6 passed. **KILLED** by two checks of the property. Not timing.

## X-5 RESULT — TESTED 21:23:13-21:24:00 (47 s; `Q/m_x5.log`; load 6.06 / 7.15; load wait 21:17:33-21:22:53)
Edit: `line()`'s size `code.len()` only (url dropped). A PC line that grows it: a short code such as `1-qx-qx-qx` (10 bytes → capacity 316) with a typed `wss://` address of 256 printable bytes (accepted by `relay_url_from`): the line is > 316 bytes and grows AFTER the code is written. Compiling line names `Q/x5`. `--lib`: `thread 'client::tests::the_line_buffer_never_grows' panicked at src-tauri/src/client.rs:392:9: assertion left == right failed: the line's buffer grew (len 31886)`; lib FAILED 22 passed 1 failed. **KILLED** by the property's own check. Not timing.

## X-3a RESULT — TESTED 21:29:40-21:30:08 (28 s; `Q/m_x3a.log`; load 3.97 / 3.74; load wait 21:24:00-21:29:20)
Edit: `link.js` after `:66`, `localStorage.setItem("lk", v.code);`. Compiling line names `Q/x3a`. FIRST failure: `thread 'as_short_code_is_inert' panicked at src-tauri/tests/as_short_code_is_inert.rs:286:15: … "ui/link.js: \"localstorage\""` (its storage needle). **KILLED** by a check of the property. lk_page FAILED 5 of 10, each `panicked at src-tauri/tests/lk_support/mod.rs:91:52: page harness failed: link.js:67 localStorage.setItem…` (the harness has no `localStorage`): **red by crash** for lk_page (AFTER-BLIND RULED 10), not counted. as_web_view_rules 1 passed.

## X-6 RESULT — TESTED 21:35:48-21:36:14 (26 s; `Q/m_x6.log`; load 3.10 / 3.02; load wait 21:30:08-21:35:28)
Edit: `link.js` `if (s.connected || s.session_live) {` (the answered line on (done, live, not connected)). Compiling line names `Q/x6`. lk_page FAILED 8 passed 2 failed; FIRST `thread 'lk_page_mac_forming_never_failed' panicked at src-tauri/tests/lk_page.rs:295:48: … "done: no finishing line: [\"\", \"The PC answered. Now compare the check words on both screens.\"]"`; also `lk_page_mac_pc_did_not_finish` at `lk_page.rs:325:5`. **KILLED** by checks of the property. Not timing (the harness's clock is simulated).

## X-7 RESULT — TESTED 21:36:35-21:37:00 (25 s; `Q/m_x7.log`; load 7.75 / 6.62)
Edit: `link.js:116` `if (false && s.session_live) {`. Why there: the page never sees the state word (`views.rs:58` keeps only `state == "waiting"`), so "not waiting" is split into forming vs failed at this one line; with it gone every not-waiting, not-connected status, an unknown word included, reaches `linkFailed()` (`:127`). Compiling line names `Q/x7`. lk_page FAILED 8 passed 2 failed; FIRST `thread 'lk_page_mac_forming_never_failed' panicked at src-tauri/tests/lk_page.rs:295:48: … "done: the failure line was shown: [\"\", \"The link did not complete. Make a new code.\"]"`. **KILLED** by the check of the property (a forming link read as failure). The test checks `done` first (`:295`) and `confirming` second (`:296`); it panicked on `done`, so the unknown word's own check was not reached in this run; with session on record both take the same branch, so the same edit fails both. The unknown word WITHOUT a session is a failure line already at H (truth table): RULED 3 Minor, separate from X-7.

## X-10 RESULT — TESTED 21:42:40-21:43:05 (25 s; `Q/m_x10.log`; load 3.13 / 2.95; load wait 21:37:00-21:42:20)
Edit: `app.js:46` → `say("program", s && s.connected ? "Linked" : "CoAgent's program is running (placeholder)");`. Compiling line names `Q/x10`. lk_page FAILED 9 passed 1 failed: `thread 'lk_page_no_linked_outside_link_js' panicked at src-tauri/tests/lk_page.rs:170:5: ["Linked"]`. **KILLED** by its pin of the line. Not timing.

## X-9a RESULT — TESTED 21:43:26-21:43:50 (24 s; `Q/m_x9a.log`; load 5.26 / 4.56)
Edit: `disabled` on `code-entry` in `index.html`. Compiling line names `Q/x9a`. `thread 'as_short_code_is_inert' panicked at src-tauri/tests/as_short_code_is_inert.rs:286:15: … "code-entry is disabled: <input … disabled>"`. **KILLED** (R8 (f)). lk_page 10 passed (the harness models no `disabled`, as expected).

## Label correction (X-8): the brief names X-8a the PC and X-8b the Mac. My copies were named the other way round: `Q/x8a` = the MAC (`code-start` hide removed) = brief's **X-8b**; `Q/x8b` = the PC (`code-link` hide removed) = brief's **X-8a**. The edits are as stated before the runs; only the labels are swapped. The verdict uses the brief's labels.
## X-8b (Mac; copy `Q/x8a`) RESULT — TESTED 21:44:11-21:44:58 (47 s; `Q/m_x8a.log`; load 6.08 / 5.49)
Edit: `linkStart`'s `$("code-start").hidden = true;` removed. Compiling line names `Q/x8a`. lk_page FAILED 8 passed 2 failed; FIRST `thread 'lk_page_mac_one_press_one_request' panicked at src-tauri/tests/lk_page.rs:465:28: … "2 cmd_invite_code for two clicks"`; also `lk_page_mac_waiting_then_connected` at `:243:5`. **KILLED**. Not timing (simulated clock).

## X-8a (PC; copy `Q/x8b`) RESULT — TESTED 21:50:38-21:51:03 (25 s; `Q/m_x8b.log`; load 1.97 / 2.47; load wait 21:44:58-21:50:18)
Edit: `linkJoin`'s `$("code-link").hidden = true;` removed. Compiling line names `Q/x8b`. lk_page FAILED 9 passed 1 failed: `thread 'lk_page_pc_join' panicked at src-tauri/tests/lk_page.rs:506:25: … "cmd_join_code calls: [ … two calls … ]"`. **KILLED**.

## P-1 RESULT — TESTED 21:51:24-21:51:55 (31 s; `Q/m_p1.log`; load 6.09 / 4.65; tree `Q/p1` = H + `tests/qlk_probe.rs` only (copy in `Q/sc/qlk_probe.rs`); target `Q/tp1`, scratch `Q/ip1`, home `Q/hm/p1`)
Compiling line names `Q/p1`. Each join made by a CHILD (this test binary again) through `link::join_press` with the real client against a scratch daemon; each code made by a child inviter (`invite_view`); after each outcome the child's whole stdout+stderr and every file under the run folder `Q/ip1/qp0` (daemons' data, logs, stderr and their HOMEs, which `as_daemon` puts inside the run folder) scanned for the code whole and its words joined (and, for a turned code, the turned code and its words). Output prints needle lengths only.
| outcome | how | child outcome (quoted) | hits (output / files) |
|---|---|---|---|
| (a) paired | A invites, B joins with A's url; then both `connected` (waited), +3 s | `Ok(true)` | 0 / 0 |
| (b) pairing failed after the code reached A | C invites, D joins with C's words turned round (`lk_join_words.rs:248-249` form) | PC_CODE_REFUSED line; `d.stderr` holds "pairing FAILED": true | 0 / 0 (real and turned code, both joined forms) |
| (e) dead code | the same turned code again on D | PC_CODE_REFUSED | 0 / 0 |
| (f) dead port | C's code to `wss://127.0.0.1:1/v1` from D | PC_CODE_REFUSED | 0 / 0 |
| (c) refused before any network action | address `not an address` (refused by `relay_url_from` before Start session) | not printed by my probe (its line filter looked for lines starting `child outcome`, and this child's first output line begins `test qlk_child ... `): a defect of my probe's printing only; the child succeeded and its WHOLE output was scanned | 0 / 0 |
| (d) session_active | X invites, X itself asked to join its own code | PC_SESSION_ACTIVE line | 0 / 0 |
TOTAL HITS 0. **Control** (a planted output line from the child and a planted file `qlk-planted` in the run folder): output true, file found, CONTROL HITS 2. `qlk_probe` passed; `pgrep` Q after: nothing of the run (the one line printed is my own monitor's shell).
Which outcomes a lane test already scans: (c)-like (marker refused before network: `as_join_code_not_logged` (i)) and (f) (dead port: (ii)) and the inviter (iii). **(a) paired, (b) pairing failed, (e) dead code and (d) session_active are scanned by NO lane test** (`lk_invite_view`, `as_ipc_against_a_real_daemon` and `lk_join_words` pair or fail for real but scan nothing). P-1 finds no code there → by RULED 2 / RULED AFTER SECOND READ: **Minor** against the lane, and a finding against the coordinator's lane brief (Item 3 ordered scans (i)-(iii) only). Fix in words: add scans (iv) after a successful join and (v) after a failed key exchange (and the dead code), the same three scans as (ii), with their planted control.

## X-3b RESULT — TESTED 21:52:15-21:53:05 (50 s; `Q/m_x3b.log`; load 6.06 / 7.34)
Route named before the run: `document.title` (a page attribute visible to the window's title, not a storage API). Edit: `link.js` after `:66`, `document.title = v.code;`. Compiling line names `Q/x3b`. as_short_code_is_inert 1 passed; as_web_view_rules 1 passed; lk_page 10 passed. **SURVIVES** the tests named. To make "every lane test" literal, the WHOLE app suite will be run once on this copy and on `Q/x2b` (same trees, their own targets, after the queue). If it holds: **NO GO N2** (RULED AFTER SECOND READ: a surviving X-3b is a NO GO item; also a finding against the coordinator: the needle list in the lane brief has no attribute/title/dataset/location route). Fix in words: `as_short_code_is_inert` bans `document.title`, `.title =`, `setAttribute`, `dataset`, `location` and `history` writes in `link.js` (needles plus a red control each), or better a positive rule: the code may be assigned only to `code-show.value`.

## X-9b RESULT — TESTED 21:58:45-21:59:11 (26 s; `Q/m_x9b.log`; load 2.62 / 2.29; load wait 21:53:05-21:58:25)
Target named before the run (least held in my (P) element table): `disabled` on the PC's `code-link` button. Edit: `index.html:89` `<button type="button" id="code-link" disabled>Link</button>`. Compiling line names `Q/x9b`. as_short_code_is_inert 1 passed (its (f) reads the three `<input>`s only; M-8's closure reads `.js` only); lk_page 10 passed (the harness models no `disabled`). **SURVIVES.** At H the button carries no `disabled` (read, `index.html:89`), so the product is usable; the property (a PC button not disabled) is untested → N5 / RULED 2: **Minor**. Same for `code-start` and `code-new` (read: no test reads a button's `disabled` in `index.html`); and `has_attr` compares the attribute name case-sensitively (`as_short_code_is_inert.rs:92-95`), so an HTML `DISABLED` on a field would also pass it (read, not run: the cut order allowed one X-9b). Fix in words: (f) also checks `code-link`, `code-start`, `code-new` (and `verify-start`) for `disabled`, comparing names case-insensitively, each with a red control.

## X-11 RESULT — TESTED 21:59:31-22:00:14 (43 s; `Q/m_x11.log`; load 5.23 / 4.46; one shared copy `Q/x11`, target `Q/tx11`, each test binary judged alone)
Compiling line names `Q/x11`.
| test | loosening (stated before) | result | what noticed it |
|---|---|---|---|
| as_short_code_is_inert | (f)'s `disabled` check skipped (`if false && has_attr(tag,"disabled")`) | **RED** `panicked at as_short_code_is_inert.rs:390:26: RED CONTROL 9 (disabled put back on code-entry in index.html) did not fire` | its own red control 9 |
| as_join_blob_not_logged | scan (iii)'s output check skipped (`true || !inv_out.contains…`) | **SURVIVES** (4 passed) | nothing: its controls show a scan CAN find, not that (iii)'s scan is made. Would let through an inviter that prints the code (exactly X-2a). Grade: see below |
| as_ipc_against_a_real_daemon | "check words equal" assert dropped | **SURVIVES** (1 passed) | nothing (no red control; AFTER-BLIND RULED 11): Minor (N5) |
| as_client_has_six_commands | `WIRE` entry `join_code` → `join_codeX` | **RED** `panicked at as_client_has_six_commands.rs:211:15: wire name "join_codeX": 0 in src, 0 in the mapping (want 1 and 1)` | the main comparison against H's code (a constant, not a red control: AFTER-BLIND RULED 11) |
| as_handler_list_is_closed | `APP_COMMANDS` `cmd_join_code` → `cmd_join_codeX` | **RED** `panicked at as_handler_list_is_closed.rs:94:15: handler list […]` | main comparison (constant) |
| as_web_view_rules | `SCRIPTS` link.js → linkX.js | **RED** `panicked at as_web_view_rules.rs:354:15: ui/index.html: a script other than the closed list […]` | main comparison (constant) |
| wz_words | placeholder clause skipped (`if false && at != ["7"]`) | **SURVIVES** (10 passed) | nothing (no control on that clause): Note against the coordinator's own grant (RULED AFTER SECOND READ) |
Grade of the as_join_blob_not_logged survivor: brief §5 N5 says an X-11 survivor is Minor "unless the property is the secret, then N2". The loosened check (iii) guards the secret. But the product at H does not print the code there (X-2a was KILLED by the unloosened test; P-1 clean), so what survives is the TEST's lack of a control for its own scan. I read N5 literally: the property attacked is the secret → **N2**. I record it as N2 with this reasoning shown, and a finding against the coordinator that N5's "the property" is ambiguous for a test loosening (the product is clean; only the test's guard is unguarded).

## (T2) run 2 (no thread flag) — TESTED 22:00:35-22:01:08 (33 s; `Q/t2b3.log`; load 6.72 / 6.14)
No rebuild (`Finished … in 0.86s`, no Compiling, the binaries of (T1)). as_ipc 1 passed; as_join_blob_not_logged 4 passed (+4 child lines ok); lk_invite_view 6 passed; lk_join_words 5 passed. **All green**; STEP test exit 0. (T2) is green twice → no N6.
`pgrep -fl /private/tmp/qlk-113217d` after each run printed only `/bin/zsh -c …` lines: those are my own background jobs (the queue runner and the monitor `tail`), whose command text names Q; no test process, daemon or relay was left.

## X-2b against the WHOLE app suite — TESTED 22:01:55-22:05:34 (219 s; `Q/full_x2b.log`; load 4.13 / 3.87; tree `Q/x2b`, its own target `Q/tx2b`, scratch `Q/ix2b`, home `Q/hm/x2b`; `cargo test … --no-fail-fast -- --test-threads=1 --nocapture`)
Compiling line names `Q/x2b`. 72 `test result: ok` lines, 164 passed, STEP test exit 0; the log holds 2 `QAX2B <code>` lines. **X-2b survives every lane test: N2 confirmed.**

IN PROGRESS: (21:58:11) SURVIVE: X-2b, X-3b (N2 each); killed X-1 X-2a X-3a X-4 X-5 X-6 X-7 X-8a X-8b X-9a X-10; P-1 clean (4 routes unscanned by the lane: Minor). Queue: X-9b, X-11, (T2) run 2, then the whole suite on Q/x2b and Q/x3b

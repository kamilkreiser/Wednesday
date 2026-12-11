Second reader's findings on the QA-LINK-UI pair (check brief DRAFT and AFTER-BLIND DRAFT), for the coordinator, 2026-12-11.

Read at: `git ls-remote origin main link-ui` (my own read) = `main` `82617aeec08413eade5180d3596ca2eebd44e22b` (`M`), `link-ui` `113217d39a05075a82efba41a4e833835ac74500` (`H`); six commits `M..H`, each one parent. All code `path:line` below are at `H` under `apps/desktop/src-tauri/` unless another folder or `M` is named. "BRIEF" = `2026-12-11_coagent_QA-LINK-UI_check_brief_DRAFT.md`, "AFTER" = `2026-12-11_coagent_QA-LINK-UI_AFTER-BLIND_DRAFT.md`; line numbers are the DRAFT files' own. Nothing built or run; product code read with git read verbs only.

## Verdict of this read
The pair can go out once the blocks below are applied and the coordinator rules the three points at the end. **Safety with the real home and the network: no problem found.** The suite may keep the real `HOME` (F2). **Leaks: four real ones and two light ones** in BRIEF (F1). **Equivalent mutants: none.** But three mutants have a known or likely result by reading, and that matters for the grades: X-2 depends on where it is placed (F4a), X-3b by most routes, and the X-11 loosenings of `wz_words` and the three list tests (F4c). **One contradiction between the files** on P-1's routes (F5a). **One AFTER reading is false** (F6a). **Executability: the process-list read matches itself, and its counting rule cannot be applied cold** (F3a).

## Findings, by weight

**F1. LEAKS in BRIEF** (commission item 1). I searched BRIEF for the seat's figures (`164`, `210`, ` 72`, `3,092`, `2,935`, `9.9`, ` 65`), the second reader's ids (`F1`, `F3`, `F13`), and `has_attr`, `setAttribute`, `verify-start`, `session_live`, `invitation_waiting`, `views.rs`, `hand-over`. Every count was 0 (`/usr/bin/grep -c -i -F`). The one exception is `F3`, which is 1, but the hit sits inside the SHA `d3f9f3f…` on :72. Controls: `BLIND` 16 and `status_view` 1. The second reader is named on :40 and :55 only as a file to read later, not with findings. What leaks is the drafter's attack list (AFTER:51), item by item:
- **F1a (real) BRIEF:80, P-1:** "(a) to a successful pairing, (b) to a pairing that fails after the code reached the other side (for example the code with its words reordered), (c) refused before any network action … Say which of (a) to (c) any lane test already scans". This is the AFTER's attack (1) and its [DR] (AFTER:35): no lane test scans after a success or a failed key exchange. It also hands over the recipe for (b). REPLACE 6 and 7 keep the probe and its duty (every join outcome two loopback daemons can give), and REPLACE 17 moves the minimum set into AFTER.
- **F1b (real) BRIEF:48, :90 and :104:** "(in any form HTML accepts) … on any of them", "no `disabled` in any form HTML accepts on any element of either block", and X-9b "(another form, or another element of either block)". These hand over attack (3): `has_attr` compares names case-sensitively (`tests/as_short_code_is_inert.rs:92-95`), and the two buttons go unchecked (`:149-173` checks the three inputs only). REPLACES 1, 2 and 3 keep the duty element by element, in general words.
- **F1c (real) BRIEF:92:** "(by `index.html`'s initial state of the check's button and `link.js`'s writes to it)". This points at the exact place of attack (4): `ui/index.html:110` has no `hidden`, and `ui/link.js:108` and `:164` un-hide a button that was never hidden. REPLACE 4.
- **F1d (real) BRIEF:98, X-3b:** "(an attribute, `dataset`, the URL or hash, the title)". This lists "an attribute" first, which is attack (3)'s "X-3b's natural target" (AFTER:36). (S) on :79 already gives the general list of routes. REPLACE 5 points X-3b at that list.
- **Light, kept:** :86's table "build each scenario's status … through `views::status_view`" steers the check toward attack (2), that the page never sees the state word. But it is the right method and gives no answer. :120's "every `test result:` line accounted for (say what printed each)" is the general form of attack (5). Blind items (7) and (9) are questions, not answers.

**F2. SAFETY: the suite may run with the real `HOME`; RULED 4 can stand** (commission item 2). By reading at `H`:
- **No lane test reads the process's `HOME`.** Only `client::data_dir()` (`src/client.rs:307-313`) and `commands.rs:149` and `:166` (the login commands) read the process environment for paths. `commands` is a private module (`src/lib.rs:11`) whose functions need Tauri's `State`, and no test names `data_dir()` (my `git grep` over `tests/`). `src/link.rs` reads no environment: my grep for `env::`, `var_os`, `HOME`, `data_dir` and `Client::new` hit nothing in `link.rs`, while in `client.rs` the same grep hit `:307-325`.
- **Every daemon a test starts runs in scratch, on loopback.** `as_daemon::Daemon::start` clears the environment and sets `HOME` and `TMPDIR` inside the run folder (`tests/as_daemon/mod.rs:97-100`). `sv_support`'s services are handed their environment (`tests/sv_support/mod.rs:146-149`, `:165`), listen on `127.0.0.1` only (`:155`, `:171`), and get an address function that never runs `ipconfig` (`:156`, `:172`). The daemon's own relay listens on `127.0.0.1:<port>` (`crates/coagent-daemon/src/relay_child.rs:315`). Every other address in `lk_*` goes to a pure function or a stand-in (`192.0.2.x`, `0.0.0.0` in `lk_address.rs:51` is `relay_url_from` only). The one network action is to `127.0.0.1:1` (the DEAD url).
- **No login item, no LaunchAgents, no `claude`.** No `lk_*` test calls `service::login` or `launch`. The app never runs `launchctl` (`src/service/login.rs:3-4`). `sv_uninstall` uses `login::state(&r.home, …)` on a throwaway home, unchanged since `M`.
- **Children and node.** The children of `as_join_blob_not_logged` inherit the real `HOME` but use explicit data folders (`tests/as_join_blob_not_logged.rs:41`, `:139`). The harness `tests/lk_support/page.js` reads the scripts only and opens no socket (`:11-12`, `:99-101`). `lk_support::scratch()` writes under `COAGENT_TEST_SCRATCH/lk/` (default `/private/tmp/lk`, never the home: `tests/lk_support/mod.rs:38-52`).
- **Record at `M`.** The WIZARD re-check's RULED 6 record (`<r2>/t/real_rec_before.log`, `real_rec_after.log`) shows the owner's CoAgent folder ABSENT before and after its real-`HOME` suite (`exists 1` both times). The sv tests are unchanged since then.
- **Kill by pid: yes.** Tests stop their daemons with `/bin/kill` by pid (`as_daemon/mod.rs:134-136`, `:149-162`; `sv_support/mod.rs:252-256`). `lk_join_holds_no_service_lock` SIGSTOPs its inviter (`tests/lk_join_words.rs:320`). If it panics before SIGCONT (`:350`), `Daemon`'s drop sends TERM, waits 15 s, then SIGKILL (`as_daemon/mod.rs:149-162`), so the stopped daemon dies. Whether the PC service's daemon (`:316-318`) and the relay child outlive a panic is NOT ESTABLISHED. BRIEF has no recovery for a leftover process; REPLACE 9 adds one (by pid, never by name).
- **The probes:** P-1 uses `as_daemon` (scratch, loopback) under the home rule. P-2 is a reading: BRIEF orders no build that logs invoke arguments. P-3 runs node on the harness. All three stay in `Q`.

**F3. EXECUTABILITY** (commission item 3).
- **F3a (real) BRIEF:66, the process-list read.** I ran it at this read (UNRUN in BRIEF). Its first `grep` matches its own process: pid 96105 `/usr/bin/grep -i -E cargo (test|build|clippy)|rustc |/target/debug/deps/` is in the output, because `rustc ` occurs in its own arguments. The counting rule ("quoted by count, and any line naming another seat's folder counted as one more heavy run") cannot be applied cold. The read printed 3 `cargo test` lines, two of which name no folder at all (`cargo test --locked -p coagent-daemon …`, started inside a worktree), and 13 `rustc` children. With the rule as written, "count" and "lines naming a folder" give different figures. REPLACE 8 brackets the pattern and counts the `cargo` parents only. At this read `heavy_runs.sh` printed 1 and three bare `cargo test` runs were going, so under any rule the check would wait now (see FOR THE COORDINATOR 5).
- **F3b.** The (T1) block (BRIEF:112-118) equals the model's (T1) block (`2026-12-11_coagent_QA-WIZARD-2_check_brief.md:84-90`) byte for byte once `qwz2-82617ae` is mapped to `qlk-113217d` (`sed` then `diff`, which printed nothing). It is the form that `<r2>/t/suite.log` shows ran: toolchain lines, then `STEP root`, `build`, `fmt`, `clippy`, `test`, four `deny`, all exit 0. The log exists (133,100 bytes). My own counts on it are 64 `test result:`, 132/0/0 summed, `control [^ ]+ fired` 139 (any case), `panicked at` 2, and line 822 is the child line. They match AFTER:26.
- **F3c. Path lengths (computed).** `Q` is 24 bytes; `Q/it` 27; `Q/it2` 28; `Q/ip1` 28; `Q/ix11` 29 (all within the README's 32, `apps/desktop/README.md:100`). The home tail `/Library/Application Support/CoAgent/data/ipc/daemon.sock` is 57 bytes (`crates/coagent-ipc/src/endpoint.rs:131`). Longest sockets: `Q/it/sv/lk9999/home…` 99, and under `Q/ix11` 101. A four-letter `sv` tag (`scratch("live")`) under `Q/ix11` reaches 103 exactly, the bound itself, but no `sv_` test is in any mutant's `--test` list. A throwaway home `Q/hm/<11 bytes>` gives 96. `as_daemon` sockets are short (`<scratch>/<tag><n>/<name>/ipc/daemon.sock`). No STOP. The load floor (twice `hw.ncpu`, 12, so 24; load read 9.39 at this read) and the disk floors (268 GiB and 37 GiB free) can be applied cold.
- **F3d. Node and harness reds are false kills.** `lk_support::try_page` panics with "the page tests need node" when node is not on the PATH (`tests/lk_support/mod.rs:77-81`). A mutant run whose home rule is applied with a cleared environment would turn every page test red, and BRIEF would count it as a kill. The harness has no `localStorage`, no `setAttribute` and no storage objects (`page.js:25-97`). A mutant using one of them throws in an async handler, the harness exits non-zero, and the test goes red by crash, not because it noticed the code. REPLACE 10 adds the rule in general words. The specific APIs go in AFTER (REPLACE 17).
- **F3e.** (T2) runs with a changed `HOME`. Whether a build script tracks `HOME` (which would rebuild and make the run a "finding") is NOT ESTABLISHED. REPLACE 11 makes a rebuild something to report, not a finding against the lane.
- **Names.** BRIEF:1 names the AFTER file without `_DRAFT`, and AFTER:1 names the brief without `_DRAFT`: send both under their non-DRAFT names. `B` = `/private/tmp/lk-3fb320`, `<tools>` and `<wt>` exist; `Q` does not exist (my `ls`). `d3f9f3f…` and `00e5f63…` are commits, and their diff touches files outside this lane (`setup/*`, `views.rs`, `wz_*`), so (D)'s control will print a list.

**F4. THE MUTANTS** (commission item 4). None is equivalent: each can change some test's answer. Expected results, by reading (UNRUN):
- **F4a. X-2 depends on placement.** `as_join_code_child`'s "invite" mode, the only output scan of the Mac's path, calls `link::invite_view` directly (`tests/as_join_blob_not_logged.rs:146-150`), never `invite_press`. Every test that calls `invite_press` scans no output: `lk_invite_view.rs:135-189` (stand-ins; `sent` records `Debug` only) and `:195-257` (real services; prints `{v:?}` only). No test scans Rust sources for `println`: my grep of `tests/` for quoted `println`/`eprintln`/`dbg` needles hit nothing of the kind (control: the same grep hit `lk_words.rs:26` `"log"`). So a `println!` of the code in `invite_view` goes red, and one in `invite_press` after the view is made should survive every lane test, which is N2 under BRIEF N2. BRIEF lets the seat pick ("in the Mac's view or press"), so one seat finds the hole and another misses it. REPLACE 17 makes X-2 two copies (X-2a in the view, X-2b in the press) in AFTER. The coordinator rules this, because it changes RULED 5's closed set.
- **X-1** (`join_press`, `src/link.rs:390-400`): red at either placement, because children (i) and (ii) scan stdout and stderr (`as_join_blob_not_logged.rs:254-275`). `cmd_join_code` and `cmd_invite_code` (`src/commands.rs`, the end of the file) also hold the code, but no test can reach them. A mutant there would survive by construction, so BRIEF rightly keeps X-1 and X-2 in `link.rs` and leaves `commands.rs` to (S)'s reading.
- **X-3a** repeats an in-test red control of `as_short_code_is_inert` (`:298-305`, `localStorage.setItem`), so it confirms the control rather than adding coverage. It will also crash the page harness (no `localStorage`).
- **X-3b:** by `dataset`, `.title` or `location.hash`, the harness models each without error (`page.js:34`, `:70`, plain properties), and none is a needle (`as_short_code_is_inert.rs:59-76`; `(g)` names `removeAttribute` and `toggleAttribute`, not `setAttribute`). So X-3b should survive by those routes, which is N2. By `setAttribute` it crashes the harness, a false kill (F3d). The hole is in the lane brief's own list: its R8 (c) ordered exactly those needles. See FOR THE COORDINATOR 3.
- **X-4:** red at `as_join_blob_not_logged.rs:187-188` and `src/client.rs:408-414`.
- **X-5:** any change of the capacity formula is red, because `client::tests::the_line_buffer_never_grows` asserts the capacity EQUALS `(5000+300)*6+256` (`src/client.rs:390-397`), with control characters (6-byte escapes). A loosening such as `* 5` grows the buffer on a line the PC can send: `cmd_join_code` takes any string, and `join_press` checks only the address (`src/link.rs:396`). Real, not equivalent.
- **X-6, X-8 and X-10** each repeat a lane red control or mutant: `lk_page` controls "does not hide Link / the Mac's button", and the lane's r2 for X-10. Real.
- **X-7:** the decision for an unknown word is made in two places: `views.rs:58` (only `"waiting"` is read) and `link.js:116` (`session_live`). `lk_page` builds its statuses through the real `views::status_view` (`tests/lk_page.rs:27-36`) and asserts the `confirming` view (`:298-303`), so a mutant in either place is caught. `views.rs` is outside the diff, but it is `src/**`, so RULED 5 allows it. A `link.js` edit of `if (s.session_live)` is the lane's own red control (`:304`).
- **X-9a** repeats the lane's in-test control "`disabled` put back on `code-entry` in `index.html`" (`as_short_code_is_inert.rs:30`). X-9b on a button or an upper-case `DISABLED` should survive: `(f)` checks three inputs with a case-sensitive name test, and the harness does not model `disabled` (`page.js:107-111`). That is N5 Minor by BRIEF.
- **F4c. X-11: what can notice each loosening.** Only `as_short_code_is_inert`'s controls run the same `check` on mutated trees (`:283-…`), so a loosened clause that one of its controls exercises is noticed. For `as_join_blob_not_logged`, the planted controls (`:107-123`, `:295-306`) test that each scan CAN find the code, not that each scan is MADE: a dropped scan survives. In `as_ipc_against_a_real_daemon`'s new part there is no red control (its only control, `:270-291`, is W-6's). In `as_client_has_six_commands`, `as_handler_list_is_closed` and `as_web_view_rules` the lane changed only constants and comments. Any edit of a constant makes the test red on its MAIN comparison against `H`'s code, so the "loosening" is not a loosening there: record it so, not as a red-control result. `wz_words` has no control on the placeholder check (`tests/wz_words.rs:293-304`; controls 1 and 2 at `:312-323` hold other clauses), and A.2 let the lane change one line only. A survival there is known before the run and is a Note against the coordinator's grant, not an N5 against the lane. Yet RULED 8 KEEPS `wz_words` when time is cut (FOR THE COORDINATOR 4). The shared-copy condition holds by reading. `as_scan::tree()` reads `src-tauri/src`, `src-tauri/capabilities`, `ui` and `tauri.conf.json` (`tests/as_scan/mod.rs:46-50`). `as_web_view_rules` adds two bundle files (`:191-198`). `lk_support` and `wz_support` read their own `page.js`, and `pr_support` reads `tests/fixtures/pr/`. My grep for `"tests` / `tests/…rs"` / `join("tests` over `tests/` and `src/` hit only those three. No test reads any of the seven test files at run time. REPLACE 17 writes this into AFTER.

**F5. GRADES AND THE NOT-A-GROUND LIST** (commission item 5).
- **F5a (contradiction).** AFTER RULED 2 (AFTER:73): "Minor, UNLESS it is the secret (X-1 to X-5, P-1's routes), then NO GO". Read literally, a P-1 route where P-1 finds NO code but no lane test looks is a NO GO. BRIEF N2 (BRIEF:131) makes NO GO only for a code logged or stored, an unwiped copy, a `Debug` or `Display`, or a surviving X-1 to X-5; an untested P-1 route is not on its list. The lane built exactly the scans its brief ordered (lane brief Item 3, "(i) … (ii) … (iii)", `2026-12-11_coagent_LINK-UI_brief.md:95`), so the AFTER's reading would fail the lane on the order's gap. REPLACE 15 writes the split I recommend (FOR THE COORDINATOR 1).
- **Consistent with the coordinator's rulings.** Ruling (1) is BRIEF RULED 8 as written: three hours, waits for `heavy_runs.sh`, the process list and the load not counted, and the drafter's cut order. Ruling (2) is BRIEF RULED 5 plus section 3's "own, empty, never seeded". Ruling (3): BRIEF N4 and AFTER RULED 1 carry "a PC field or button" (the `disabled` button widening); BRIEF N3 and AFTER RULED 1 carry "for any status the daemon at `M` can produce"; AFTER RULED 3 makes the unknown word with no session a Minor; AFTER RULED 4 makes a wider sentence that cannot mislead a Minor. Ruling (4) is AFTER RULED 6. Ruling (5) is AFTER RULED 7. The hand-over file is `<scratch>/jc<n>-code` under `COAGENT_TEST_SCRATCH` (`as_join_blob_not_logged.rs:195-198`), so it is a Note. The NOT list (BRIEF:21) and AFTER RULED 2's check-button Minor do not contradict. REPLACES 12, 13 and 14 date-stamp the two RULED headers with the placeholder left and add "never seeded" to RULED 5.
- **Verdict path and line form** match the model: `<rev>/gate_LINK_UI_verdict.md` and `gate_link_ui_tests/` (absent), and `<v2>` line 1 holds U+2014 (`od -c`: `—` and two continuation cells).

**F6. AFTER readings against the code** (commission item 6). Every `path:line` in AFTER section 4 matches at `H`: `link.js:15`, `:45`, `:60-63`, `:71`, `:79-81`, `:103-109`, `:108`, `:116-125`, `:121`, `:127`, `:133-146`, `:149-166`, `:151-159`, `:164`; `index.html:110`; `src/link.rs:20-21`, `:274-303`, `:286-297`, `:299-303`, `:321-343`, `:334-336`, `:390-400`; `src/client.rs:88-92`, `:172-187`, `:176`, `:179`, `:187`, `:272`; `src/views.rs:56-58`; `engine.rs:2776`, `:2781`, `:2526-2530` at `M`; `as_short_code_is_inert.rs:59-76`, `:92-95`, `:142-173`, `:233-275`; `as_join_blob_not_logged.rs:128-309`, `:150`, `:194-198`, `:233`, `:255`, `:267`; `lk_page.rs:51-70`, `:83`, `:293-308`, `:498`; `page.js:107-111`; `lk_invite_view.rs:195-257`; `app.js:46`, `:83`; `wz_words.rs:302-303`. The figures also match: 22 paths, 3,092 and 102 lines, 157 blank added lines, 65 and 60 test files, 29 new `#[test]`. The confirmations AFTER asks for: no lane test scans for the code in `lk_join_words.rs`, `lk_invite_view.rs` or `as_ipc_against_a_real_daemon.rs` (`files_holding` 0 in each; control `as_join_blob_not_logged.rs` 5). What is wrong or loose:
- **F6a (false) AFTER:47:** "`paired`, both `connected`, check words equal on both, `verify_confirm` on both, `verified` on both; then a second `invite_code` refused `session_active`". The second `invite_code` is refused while C's code still WAITS, before the join (`tests/as_ipc_against_a_real_daemon.rs:140-142`), not after the pairing. The second press while LINKED is tested only in `lk_invite_view.rs:252-254`. Also "each its own loopback relay" is loose: the test's own comment says C makes the code on its own relay and D joins C's url (`:125-126`). REPLACE 18.
- **F6b (loose) AFTER:39:** "sets `Failed` only from `Waiting` with no session (`:2526-2530`)". Those lines show only "from `Waiting`". The "no session" part follows from `:2776`/`:2781`, and the status names three words only (`engine.rs:1493-1495` at `M`). REPLACE 19.
- **F6c (answer to AFTER's question) AFTER:60:** `Daemon`'s drop does kill (F2). REPLACE 20.
- **F6d (Note) AFTER:29:** `wz_words.rs:293`'s comment "only screens 6 and 7 keep theirs" is stale too (the lane brief's A.2 kept it on purpose). REPLACE 21.

## FOR THE COORDINATOR TO RULE
1. **P-1's routes with no lane test (F5a).** (a) A code found is NO GO; a clean route no lane test looks at is a Minor against the lane plus a finding against the lane brief (REPLACE 15). (b) AFTER RULED 2 as drafted: an untested route is NO GO even when clean. I recommend (a), because the lane built the scans it was ordered.
2. **X-2 as two copies (F4a).** (a) X-2a in `invite_view`, X-2b in `invite_press` (REPLACE 17; one more build; the X-2b survival is expected, and it is N2). (b) Leave the seat's choice. I recommend (a): with (b) the result depends on which function the seat picks.
3. **X-3b and X-2b where the hole is the lane brief's own list** (R8 (c) needles; Item 3 scans (i) to (iii)). (a) The grade stays N2 NO GO, and the verdict also records a finding against the coordinator. (b) Downgrade to Minor because the lane built what was ordered. I recommend (a): the promise is the secret, and the fix (a needle and a scan) is small.
4. **X-11 `wz_words` (F4c).** Its survival is known before the run and comes from A.2. (a) Grade it a Note against the coordinator, and in RULED 8's cut order keep `as_join_blob_not_logged` and `as_short_code_is_inert` but swap `wz_words` for `as_ipc_against_a_real_daemon`. (b) Leave both as drafted. I recommend (a). REPLACE 17 writes the grade only; the cut order is yours (you ruled "in the order the drafter gives").
5. **Heavy-run threshold (F3a).** At this read: `heavy_runs.sh` 1, plus three bare `cargo test` runs. At "2 or more, wait" the check would not start now. (a) Keep it, since waits do not count toward the three hours. (b) Raise it to 3. I recommend (a), and the coordinator should watch the start.
6. **(T2) with no thread flag:** two tests' `free_port()` (bind, then release: `sv_support/mod.rs:231-237`) can race. Rule whether a red there that is shown to be a port race between two tests is N6 or a Minor against the test. I recommend Minor once it is shown by the log. No block is written.

## REPLACE BLOCKS
Each OLD was checked by program to occur exactly once in its file, with the earlier blocks for the same file applied first.

### REPLACE 1 [BRIEF] (F1b: blind item (5) without the case and button hint)
<<<OLD
(5) the PC's fields and buttons: are they usable in `index.html` as the web view would load it, and which test would go red if a `disabled` (in any form HTML accepts) came back on any of them;
OLD>>>
<<<NEW
(5) the fields and buttons of both machines' blocks: are they usable in `index.html` as the web view would load it, and, element by element, which test would go red if a `disabled` came back on it;
NEW>>>

### REPLACE 2 [BRIEF] (F1b: the (P) line keeps the duty, element by element)
<<<OLD
- The PC's fields and buttons in `index.html` at `H` as loaded: no `disabled` in any form HTML accepts on any element of either block; which test would go red if one came back, by name (mutant X-9).
OLD>>>
<<<NEW
- The fields and buttons of both blocks in `index.html` at `H` as loaded: no `disabled` the web view would honour on any of them; element by element, which test would go red if one came back, by name, and on what reading of the HTML that test rests (mutant X-9).
NEW>>>

### REPLACE 3 [BRIEF] (F1b: X-9b without the hint)
<<<OLD
X-9b, a second `disabled` mutant of your choosing (another form, or another element of either block), named before the run.
OLD>>>
<<<NEW
X-9b, a second `disabled` mutant of your choosing, aimed at what your (P) table found least held, named before the run.
NEW>>>

### REPLACE 4 [BRIEF] (F1c: the check words without the place to look)
<<<OLD
- The check words: reachable only after a successful join (by `index.html`'s initial state of the check's button and `link.js`'s writes to it), as `<lb>` R7 reads?
OLD>>>
<<<NEW
- The check words: reachable only after a successful join, as `<lb>` R7 reads? By reading the page as loaded, and by a scenario.
NEW>>>

### REPLACE 5 [BRIEF] (F1d: X-3b points at (S)'s general list)
<<<OLD
X-3b, a route of your choosing that no storage API names (an attribute, `dataset`, the URL or hash, the title), named before the run.
OLD>>>
<<<NEW
X-3b, a route of your choosing from section (S)'s list other than a storage API, named before the run.
NEW>>>

### REPLACE 6 [BRIEF] (F1a: P-1 keeps its duty over every join outcome; the minimum set moves to the AFTER-BLIND)
<<<OLD
(a) to a successful pairing, (b) to a pairing that fails after the code reached the other side (for example the code with its words reordered), (c) refused before any network action; after each,
OLD>>>
<<<NEW
once for each outcome of a join that two scratch daemons on loopback can produce (list them first, from your blind list item (6); the AFTER-BLIND names the minimum set); after each,
NEW>>>

### REPLACE 7 [BRIEF] (F1a: the last sentence of P-1 in the same general words)
<<<OLD
Say which of (a) to (c) any lane test already scans, by name.
OLD>>>
<<<NEW
Say which of those outcomes any lane test already scans, by name.
NEW>>>

### REPLACE 8 [BRIEF] (F3a: the process-list read matched itself; one counting rule a cold seat can apply)
<<<OLD
`ps -axo pid,etime,command | /usr/bin/grep -i -E 'cargo (test|build|clippy)|rustc |/target/debug/deps/' | /usr/bin/grep -v -F '/private/tmp/qlk-113217d'` (UNRUN), quoted by count, and any line naming another seat's folder counted as one more heavy run.
OLD>>>
<<<NEW
`ps -axo pid,etime,command | /usr/bin/grep -i -E '[c]argo (test|build|clippy)' | /usr/bin/grep -v -F '/private/tmp/qlk-113217d'` (the bracket keeps the grep from matching itself; run by the second reader at 2026-12-11 evening: 3 lines), quoted whole. Each line it prints is one heavy run of another seat, whether or not it names a folder; its `rustc` and test-binary children are not counted again. Add `heavy_runs.sh`'s figure (a seat counted by both is counted twice: the rule errs toward waiting).
NEW>>>

### REPLACE 9 [BRIEF] (F2: a leftover process is stopped by pid, never by name, and reported)
<<<OLD
Afterwards `pgrep -fl '/private/tmp/qlk-113217d'` prints nothing.
OLD>>>
<<<NEW
Afterwards `pgrep -fl '/private/tmp/qlk-113217d'` prints nothing. If it prints a line (after (T1), (T2), any mutant or probe): write each line in STATUS, then stop each process by the pid on its line: `/bin/kill -CONT <pid>`, `/bin/kill -TERM <pid>`, and after 15 s `/bin/kill -KILL <pid>` if `pgrep` still shows it. Never by name (no `pkill`, no `killall`). A leftover is a finding against the test that started it (name it from the line's folder).
NEW>>>

### REPLACE 10 [BRIEF] (F3d: a red from the harness failing or from a missing node is not a kill)
<<<OLD
A compile error is repeated once after you correct YOUR edit.
OLD>>>
<<<NEW
A compile error is repeated once after you correct YOUR edit. A red counts as a kill only if the failing line is a check of the property the mutant attacks. A red that comes only from the page harness failing (an API its stand-in document or context does not model: read `tests/lk_support/page.js` whole before choosing X-3, X-6 to X-9), or from a missing program (a panic saying the page tests need node), is written `red by crash` or `void`. The mutant is then judged as surviving that test. Every run of a page test (mutant, probe or (T2)) quotes `command -v node` from the same environment.
NEW>>>

### REPLACE 11 [BRIEF] (F3e: a rebuild under (T2)'s changed HOME is reported, not held against the lane)
<<<OLD
a rebuild there is a finding: say what changed
OLD>>>
<<<NEW
a rebuild there is reported with what changed; it is a finding against the lane only if a product file changed, since whether a build script tracks `HOME` is NOT ESTABLISHED
NEW>>>

### REPLACE 12 [BRIEF] (the coordinator's rulings: the RULED header, the time left as the placeholder)
<<<OLD
DRAFT, proposed by the drafter; Friday rules each point (keep, change or strike) and dates this section before sending. Friday, `2026-12-11 <hh:mm> AEDT`; binding once dated.
OLD>>>
<<<NEW
Ruled by Friday on the drafter's five points (time; mutant copies; grades; the carried Notes; the test's leftover file): RULED 5 and 8 below as written, with "never seeded" added to RULED 5; the grades are the AFTER-BLIND's RULED section. Friday, `2026-12-11 <hh:mm> AEDT`; binding once dated.
NEW>>>

### REPLACE 13 [BRIEF] (ruling (2): no seeding of targets, the shared X-11 target included)
<<<OLD
The seven X-11 loosenings MAY share ONE copy `Q/x11` and one target,
OLD>>>
<<<NEW
The seven X-11 loosenings MAY share ONE copy `Q/x11` and one target (made new and empty, never seeded from another target),
NEW>>>

### REPLACE 14 [AFTER] (the coordinator's rulings: the RULED header, the time left as the placeholder)
<<<OLD
DRAFT, proposed by the drafter; Friday rules and dates before sending. Friday, `2026-12-11 <hh:mm> AEDT`; binding once dated.
OLD>>>
<<<NEW
Ruled by Friday on the drafter's points: grades as drafted, with both widenings (a `disabled` PC button is a NO GO item; a failure line on a forming link for any status the daemon at `M` can produce is a NO GO item), an unknown state word with no session on record a Minor, a wider sentence that cannot mislead a Minor; the two carried Notes stand as Notes (the `wz_words.rs` one against the coordinator's own ruling); the test's leftover file a Note, a Minor if outside the test scratch. Friday, `2026-12-11 <hh:mm> AEDT`; binding once dated.
NEW>>>

### REPLACE 15 [AFTER] (F5a: RULED 2 no longer contradicts the brief's N2; FOR THE COORDINATOR 1, option a)
<<<OLD
**Minor**, UNLESS it is the secret (X-1 to X-5, P-1's routes), then NO GO.
OLD>>>
<<<NEW
**Minor**, UNLESS it is the secret. A mutant of X-1 to X-5 that survives every lane test is NO GO (N2). A code FOUND by P-1 on any route is NO GO (N2). A P-1 route where P-1 finds no code but no lane test looks is a **Minor** against the lane, and a finding against the coordinator's lane brief (its Item 3 ordered scans (i) to (iii) only), with the scan to add written as the fix.
NEW>>>

### REPLACE 16 [AFTER] (F5a: the same split in section 6 (a), so the weighing matches RULED 2)
<<<OLD
Name every path no lane test looks at, and what your probe found there.
OLD>>>
<<<NEW
Name every path no lane test looks at, and what your probe found there (graded by RULED 2: found is NO GO, clean but untested is a Minor).
NEW>>>

### REPLACE 17 [AFTER] (F1a, F3d, F4a, F4c: P-1's minimum set, X-2 in two copies, the harness's gaps, the X-11 facts)
<<<OLD
7. **The hand-over file** of `as_join_blob_not_logged` (a test-made code in a file under the test scratch, outside the run folder): a Note unless your reading shows it outside `COAGENT_TEST_SCRATCH`, then Minor.
OLD>>>
<<<NEW
7. **The hand-over file** of `as_join_blob_not_logged` (a test-made code in a file under the test scratch, outside the run folder): a Note unless your reading shows it outside `COAGENT_TEST_SCRATCH`, then Minor.
8. **P-1's minimum set** (your brief's P-1 runs at least these): (a) a successful pairing; (b) a pairing that fails after the code reached the other daemon (for example the code with its words turned round, as `tests/lk_join_words.rs:248-249` makes it); (c) a refusal before any network action.
9. **X-2 in two copies** (this adds to your brief's RULED 5; each its own copy and empty target). **X-2a:** the `println!` in `invite_view` (`src/link.rs:321-343`). **X-2b:** the `println!` in `invite_press` after the view is made (`src/link.rs:358-367`). A second reader's reading (UNRUN): the lane's only output scan of the Mac's path calls `invite_view` directly (`tests/as_join_blob_not_logged.rs:146-150`), and the tests that call `invite_press` scan no output (`tests/lk_invite_view.rs:135-189`, `:195-257`). So X-2b is expected to survive, which is N2 under RULED 2. If time is cut, X-2b stays.
10. **The harness's gaps** (your brief's crash rule): `tests/lk_support/page.js:25-97` models no `localStorage`, no `setAttribute`, no storage object and no `disabled`. Elements carry `dataset` (`:34`) and the context carries `location.hash` (`:70`) as plain properties. A mutant through an unmodelled API is a `red by crash`.
11. **X-11, what can notice each loosening.** Only `as_short_code_is_inert`'s controls run its own `check` on mutated trees, so a loosened clause that one of its controls exercises is noticed. `as_join_blob_not_logged`'s planted controls (`:107-123`, `:295-306`) test that a scan CAN find the code, not that each scan is MADE. `as_ipc_against_a_real_daemon`'s new part has no red control. In `as_client_has_six_commands`, `as_handler_list_is_closed` and `as_web_view_rules` the lane changed only constants and comments: an edit of a constant turns the test red on its main comparison against `H`'s code. Record that as such, not as a red control. `wz_words` has no control on the placeholder check (`tests/wz_words.rs:293-304`; controls at `:312-323` hold other clauses), and A.2 let the lane change one line only: its survival is a Note against the coordinator's grant, not an N5. The shared copy is safe by reading. `tests/as_scan/mod.rs:46-50` reads `src-tauri/src`, `src-tauri/capabilities`, `ui` and `tauri.conf.json`. `as_web_view_rules` adds two bundle files (`:191-198`). `lk_support` and `wz_support` read their own `page.js`, and `pr_support` reads `tests/fixtures/pr/`. No test reads any of the seven test files at run time (confirm with your own grep and a control).
12. **The process's environment at `H`** (your brief's section 3): `client::data_dir()` (`src/client.rs:307-313`) and the two login commands (`src/commands.rs:149`, `:166`) read it. `commands` is a private module (`src/lib.rs:11`) and needs Tauri's `State`, and no test names `data_dir()`. Daemons run with a cleared environment and `HOME` inside their run folder (`tests/as_daemon/mod.rs:97-100`). Services get their environment as an argument (`tests/sv_support/mod.rs:146-149`, `:165`).
NEW>>>

### REPLACE 18 [AFTER] (F6a: the second invite_code is refused while the code waits, before the join; D joins C's relay)
<<<OLD
two scratch daemons C and D, each its own loopback relay; `invite_code` on C, `join_code` on D with C's url; `paired`, both `connected`, check words equal on both, `verify_confirm` on both, `verified` on both; then a second `invite_code` refused `session_active`;
OLD>>>
<<<NEW
two scratch daemons C and D; `invite_code` on C (its own loopback relay); while C's code still waits, a second `invite_code` refused `session_active` (`:140-142`); `join_code` on D with C's url; `paired`, both `connected`, check words equal on both, `verify_confirm` on both, `verified` on both (a second press while LINKED is tested only in `lk_invite_view.rs:252-254`);
NEW>>>

### REPLACE 19 [AFTER] (F6b: what engine.rs's lines show, and the three state words)
<<<OLD
and sets `Failed` only from `Waiting` with no session (`:2526-2530`)
OLD>>>
<<<NEW
and sets `Failed` only from `Waiting` (`:2526-2530`; the session is put on record only on the path that then sets `Done`, `:2776` and `:2781`; the status names three words only, `waiting`, `failed`, `done`, `:1493-1495`)
NEW>>>

### REPLACE 20 [AFTER] (F6c: Daemon's drop does kill a stopped daemon)
<<<OLD
`Daemon`'s drop (check that it kills, not waits). Note.
OLD>>>
<<<NEW
`Daemon`'s drop. It kills: TERM, up to 15 s, then SIGKILL and wait (`tests/as_daemon/mod.rs:149-162`). Whether the PC service's daemon (`lk_join_words.rs:316-318`) and the stopped daemon's relay child outlive a panic is NOT ESTABLISHED; your end-of-run `pgrep` decides. Note.
NEW>>>

### REPLACE 21 [AFTER] (F6d: the comment at :293 is stale too)
<<<OLD
its error text at `:303` still says "want 6 and 7"
OLD>>>
<<<NEW
its error text at `:303` still says "want 6 and 7", and its comment at `:293` "only screens 6 and 7 keep theirs"
NEW>>>

## NOT READ / NOT ESTABLISHED
NOT READ: the lane's STATUS (`STATUS_LINK_UI.md`) beyond its size; the lane brief beyond its lines 94-95, 101-107, 125 and 158 (the scope check, Item 3, A.2); the lane brief's second reader's findings; ADDENDUM-1 and -2 beyond their names; `tests/lk_words.rs` and `tests/lk_address.rs` past the lines quoted; `tests/lk_join_words.rs:41-139`; `tests/lk_page.rs` past `:1-130`, `:280-320` and `:480-510`; `src/link.rs:40-269` (the word constants, `relay_url_from`, `shown_address`); `BACKLOG.md`'s new entries; `src/service/**` (how `Service` stops its daemon on drop); Tauri's registry sources (P-2); `B`'s logs; the QA-LAUNCH-2 cell (N) beyond its file's existence.
NOT ESTABLISHED: whether a build script tracks `HOME` (so (T2) rebuilds); whether the PC service's daemon or a relay child outlives a panic in `lk_join_holds_no_service_lock`; that X-2b and X-3b survive (read, not run); whether `coagent_ipc`'s stream copies the request line (AFTER's "confirm" stands); the size of one debug target.

VERDICT: NO GO — head 00e5f6302abd7ba697e7ce9a24ba608500061cb7

Seat QA-WIZARD (Opus 5.5), brief `2026-12-08_coagent_QA-WIZARD_check_brief.md`; written 2026-12-08 AEDT. Evidence `gate_wizard_tests/` (MANIFEST.sha256 written last). STATUS `coagent/5_Project_History/STATUS_QA_WIZARD.md`.

**Closed fix list (first NO GO): F1 only.** Fix F1 as worded in Findings; re-check = MW-5 red against the fixed `wz_start` plus the full (T) suite. Nothing else is required to land; m1-m5, n1-n2 and c1-c5 are Minors and Notes.

## BLUF
1. **(G)** As the capability stands at `H` (`capabilities/default.json` `"permissions": []`, no app permission set, no `add_capability`), no page can make the app show a dialog or run a dialog command: every `plugin:dialog|*` call from a page is REFUSED by Tauri's ACL (`tauri-2.13.0/src/webview/mod.rs:2205-2263` → `ipc/authority.rs:462-489`; `tauri-utils-2.11.0/src/acl/resolved.rs:321-434` builds allowed commands only from the capability's own list; built `capabilities.json` quoted below). Debug and release alike; only the message differs. The picker is shown only by `cmd_pick_folder` from Rust. **No N2.**
2. **NO GO on one item, N8 (MW-5):** `wz_start` says it holds "a call that answers nothing (so it can never fail the start)" (`tests/wz_start.rs:1-6`), but a panic added inside `at_start` passes it (3 passed). The product at `H` does not panic on any of my eight hostile CoAgent folders (harness rows sa-sh, ≤ 0.027 s, nothing outside CoAgent's folder changed, nothing moved), so the code is right today; the lane's test does not hold its own promise. The fix list has one item (F1).
3. Everything else held: (D) scope exact; (T) 130 passed / 0 failed, identical to the lane's figures; MW-1 and MW-3 red on their own assertions; every page id present exactly once; no name, account or home path in any added line or message.
4. A page script could save as the work folder **any absolute, lexically clean, non-root path**: the home itself, CoAgent's own folder, `~/.claude`, `/usr/bin`, or a folder that does not exist (all TESTED, all written, reload once). This is SERVICES' `settings::check` as it stands; the lane uses it exactly (RULED 7: Note to the coordinator, proposal below).
5. Minors: four test gaps (MW-2, MW-4, MW-6 survive; `in_use_from`'s doc is wider than its code), and one page sentence wider than the code (`ADDON_IN_USE` for a waiting invitation). None is false as worded: no N6.

## 0. Facts
- `git ls-remote origin wizard main` (14:58:20): wizard = `00e5f6302abd7ba697e7ce9a24ba608500061cb7` (H), main = `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (M). `cat-file -t H` = commit. `merge-base M H` = M. First-parent `MB..H` = 4 commits; X = `4e953483…` with parents W, M. `<ls>` ends `H` / `READY FOR QA WIZARD`.
- git 2.54.0; rustc 1.100.0 (tools cargo); node v26.8.1 (`/opt/homebrew/bin/node`).
- Disk before builds: /private/tmp 137 GiB free, Laptop-DEV 19 GiB free; `heavy_runs.sh` printed `0` before every build; one heavy run at a time.
- `Q` = `/private/tmp/qwz-00e5f63`. Longest socket path on a throwaway home: 96 bytes.
- The owner's real `~/Library/Application Support/CoAgent`: absent before, after the suite, and at the end (`test -e` exit 1). No `coagentd`/`coagent-app` process at any check.
- Deviations of mine (both in STATUS): one background launcher began `cd Q`; one command of mine began `cd Q/h` (read-only Python from stdin, no `-I`; no importable `.py` at the top of `Q/h`). No write outside `Q`, STATUS, this file and its evidence folder.

## BLIND LIST
Written 2026-12-08 15:01:40 AEDT; completed 15:01:44; the AFTER-BLIND opened 15:01:44. Full text in STATUS (`BL-1`…`BL-8`): BL-1 a page-typed work folder / exclude through a link; BL-2 a hostile CoAgent folder at start; BL-3 a panic fails the start (no test runs `at_start`); BL-4 the dialog's reach and the matcher's blind forms; BL-5 sentences wider than the code; BL-6 `in_use_from` fails open on wrong-shaped answers; BL-7 tests that cannot fail (`wz_page` makes any id; node-less run); BL-8 scope.

**Held by the lane's tests, not on my blind list:** sibling-prefix excludes by path name (`wz_folders_f4`); the page clearing the exclude on a new work folder (`wz_page_screen_3`); branch B staying on a refusal; each sentence on the page once on its side; LAUNCH's pointers; the screen-1 sentence tied to `BETWEEN`; the PC claim scan; writes confined with the three Claude places byte-equal; the aside kept byte for byte; every refusal mapped.

**On my blind list, not tested by the lane:** BL-1 (no lane row passes a text the picker could not give); BL-2 (no hostile-folder row with `in_use = true` at start, no watchdog); BL-3 (MW-5); BL-4 (matcher forms G1-G7; the ACL chain read independently); BL-6 (wrong-shaped status answers); BL-7 (page↔`index.html` id cross-check; node-less run); BL-5's `ADDON_IN_USE` for an invitation and `SETTINGS_SAVED` during a live session.

## (D) Scope and the merge — TESTED 15:02:30-15:02:42 (< 1 s each); evidence `d/`
| Check | Result |
|---|---|
| `diff --name-only M...H` against the owned pattern | 27 paths, 0 outside (control 31) |
| Forbidden set over M...H | 0 (controls 13, 10) |
| `tray.rs` M..H | unchanged |
| Merge X `--remerge-diff` | `lib.rs` only: `+pub mod setup;` |
| `diff M X` paths = `diff MB W` paths | 10 = 10 (`comm -3` empty) |
| Pinned tests | only the ruled hunks (`APP_COMMANDS` 12→16 ×2, "sixteen", `SCRIPTS` 2→3) |
| Deps | X..H none; M..H lock `99 0` (adds only); root none |
| `lib.rs` added lines | `pub mod setup;`; dialog `.plugin` + 2 comments; 4 handler names; `at_start();` + 2 comments |
**No N1.** Note against the coordinator: `tests/wz_support/{mod.rs,page.js}` pass only by prefix of the pattern's wording.

## (G) The dialog plugin — READ + TESTED (matcher harness, in the 29 s harness run)
**READ (the ACL chain at H):**
| Step | File:line | What it does |
|---|---|---|
| Plugin registered | `lib.rs` (`.plugin(tauri_plugin_dialog::init())`); `tauri-plugin-dialog-2.9.0/src/lib.rs:203-228` | adds `init-iife.js` (`window.alert`/`confirm` → `plugin:dialog|message`), commands open/save/message |
| Global API script | `tauri-codegen-2.8.0/src/context.rs:412-416`; `tauri-2.13.0/src/manager/webview.rs:222-226` | `window.__TAURI__.dialog` on every page (`withGlobalTauri: true`) — ACCEPTED (RULED 4) |
| Capabilities compiled | `context.rs:386-401`; built `Q/th/debug/build/coagent-app/*/out/capabilities.json` | `{"default":{…,"local":true,"windows":["main","activity-window"],"permissions":[]}}` |
| Resolution | `tauri-utils-2.11.0/src/acl/resolved.rs:146-175, 321-327, 401-434` | allowed commands come only from `capability.permissions`; `dialog:default` expands only if named |
| Check per call | `tauri-2.13.0/src/webview/mod.rs:2205-2263`; `ipc/authority.rs:462-489` | a `plugin:` command with `acl` None is rejected (debug: descriptive; release: "not allowed by ACL") |
| App-level grants | grep of `src/`, `capabilities/`, `tauri.conf.json` | no `add_capability`, no app permission folder, no inline capability |
| The Rust picker | `blocking_pick_folder` (`lib.rs:738`, `desktop.rs:178` `run_on_main_thread`) | no page path; scope extension only in the page command path (`commands.rs:155-255`), not used |

**TESTED — the lane's matcher (`calls` + `check_page` body copied verbatim) against attack forms:**
| Form | Matcher |
|---|---|
| G1 `window["confirm"]("x")` | Ok (not caught) |
| G2 `confirm ("x")` | Ok (not caught) |
| G3 `(0, alert)("x")` | Ok (not caught) |
| G4 `invoke("plug" + "in:dialog|open")` | Ok (not caught) |
| G5 `__TAURI_INTERNALS__.invoke("plugin\x3adialog|open")` | Ok (not caught) |
| G6 `__TAURI__["dialog"].open()` | Ok (not caught) |
| G7 `confirm\n("x")` | Ok (not caught) |
| control `confirm("x")` | Err "calls confirm(" |
| control `plugin:dialog|open` | Err "holds plugin:" |
Every G form, if it ran, ends in `plugin:dialog|message`/`|open` and is refused by the chain above. The optional mock-runtime run was **cut** (time rule RULED 8 permits; the READ stands). **No N2**; the matcher's reach is Minor m2.

## (S) Start-up order — READ + TESTED (harness rows through `addon::run_with(env, bin, Why::AppStart, in_use = true, now)`, 10 s watchdog)
**READ:** `.setup` runs in the Ready callback on the main thread (`tauri-2.13.0/src/app.rs:1531-1534, 2890-2900`); windows from config are built first (`:2893`, main `visible:false`); a setup `Err` becomes `panic!("Failed to setup app")`, and a panic in the closure ends the start. `at_start()` (`setup/addon.rs:106-108`) answers `()` and is called without `?` between `tray::build` and `service::start` (`lib.rs`). Panic sites on the path read: `addon.rs:273` (`names[0]`/`names[7]`, length fixed at 8), `plugin/mod.rs:163` (ASCII separator slice), `write.rs:95` (`parts[..k]`), `checks.rs:155-158` (Windows, guarded): none reachable on an ordinary folder. `LAST` lock: `unwrap_or_else(into_inner)`. Then `service::start` → `daemon::ensure_folders` (`service/daemon.rs:285-288`) → `ensure_dir(<CoAgent>, 0o700)` (`:238-273`): a folder made by the add-on step (0700, own uid) is accepted; a pre-existing 0777 one is refused (`bits & 0o022`).
**Cost:** synchronous disk work on the main thread before the page; ≤ 0.027 s per row on this disk.

| Row | CoAgent folder before | Seconds | AddonView (quoted) | Changes under the throwaway homes |
|---|---|---|---|---|
| sa | absent (home has `Library/Application Support`) | 0.023 | `installed: true, line: "Installed"` | CoAgent 700 + `plugin/` (700) with 4 files (600) |
| sb | a link | 0.000 | `"… /CoAgent is a link; CoAgent does not follow links to its add-on folder."`, no button | none |
| sc | a file | 0.000 | `"… /CoAgent is not a folder."`, no button | none |
| sd | a folder, mode 0777 | 0.023 | `installed: true, "Installed"` | add-on written INTO the 0777 folder (see Note c2) |
| se | `plugin` a link | 0.000 | `"… /CoAgent/plugin is a link; …"`, no button | none |
| sf | `plugin/.mcp.json` a FIFO | 0.000 | `"An earlier add-on differs from this version"`, Replace | none (FIFO not opened; no block) |
| sg | `plugin` mode 000 | 0.000 | `"An earlier add-on differs from this version"`, Replace | none |
| sh | a `.plugin-staging-*` left | 0.027 | `"Installed"`, `staging_left: 1`, staging line | add-on written; staging folder kept |
No row blocked, failed, panicked, moved anything, or changed anything outside CoAgent's folder. **No N3.** Whether "never stops the app" holds for a panic: not by any test (MW-5) — see (M).

## (C) The four commands — READ + TESTED (harness: 37 save rows, fresh home each; 11 `which`, 4 `picked`, 22 `in_use_from` rows)
**READ (`commands.rs:206-273`):** all four are `async` + `off_thread`. `cmd_setup_state`: read only (`setup/mod.rs:32-41`). `cmd_pick_folder(which)`: `which` must be exactly `workspace`/`exclude`; the page chooses only the title; the path comes from the system picker. `cmd_setup_save(workspace, exclude)`: any text (see below). `cmd_addon(replace)`: `false` → the step as at start (`in_use = true`, nothing moves); `true` → one `page_ask(Status)` (only to the daemon this app holds; others refused, `service/mod.rs:316-366`), then `in_use_from`.
**What a hostile page can do beyond the owner's clicks:** (1) save a work folder the picker never gave (table below); (2) call `cmd_addon(true)` without the click — the same path as the click (moves only after a status answer that shows no live session/invitation); (3) call commands concurrently (two Replace at once race two renames; rename only, nothing deleted — READ, not tested); (4) nothing else: no path argument reaches a write except `settings.json`'s content.

| Rows | Inputs | Answer | Reloads | Written |
|---|---|---|---|---|
| c01-c08 | ws `/`, relative, trailing `/`, `/./`, `/../`, `//`, glob, 1101 bytes | "The work folder in the settings cannot be used." | 0 | nothing (`read_on` None) |
| c09 | ws = the home itself | "Saved. …" | 1 | `settings.json` 600 |
| c10 | ws = CoAgent's own folder | "Saved. …" | 1 | `settings.json` 600 |
| c11 | ws = `home/.claude` | "Saved. …" | 1 | `settings.json` 600 |
| c12 | ws = `/usr/bin` | "Saved. …" | 1 | `settings.json` 600 |
| c13 | ws missing | "Saved. …" | 1 | `settings.json` 600 |
| c14 | ws good | "Saved. …" | 1 | `settings.json` 600 |
| c15-c19, c30 | ex = ws, ws/, ws/., outside, sibling `workx/y`, relative text | "Pick a folder inside your work folder. Nothing was saved." | 0 | nothing |
| c20-c22, c26, c28, c29 | ex `a/../b`, `a/..`, `../other`, nine deep, shares a ws name (`work/work`), glob | "The excluded folder in the settings cannot be used." | 0 | nothing |
| c23, c24, c27, c31 | `./a//b` → `a/b`; trailing `/` → `a`; eight deep; good | "Saved. …" | 1 | `settings.json` 600 |
| c25 | ex through a link inside ws | "Saved. …" (`lnk/sub`) | 1 | `settings.json` 600 (literal link path; main's rule) |
| c32, c36 | CoAgent a link; CoAgent 0777 | "The settings file could not be read or written." | 0 | nothing |
| c33 | `settings.json` a folder | "The settings file is a link or not a plain file." | 0 | nothing |
| c34 | good, then a refused save | 2nd: refused | 1 then 0 | first file kept |
| c35, c37 | CoAgent 0755; over a 0644 file | "Saved. …" | 1 | `settings.json` 600 |
`which`: only exact `workspace`/`exclude` accepted (case, spaces, NUL, `..`, newline, 10000 bytes all refused). `picked`: non-UTF-8, not-a-path refused with their sentences; cancel → None.
`in_use_from`: `{"session":{"ended":false}}` → true (nothing moves); ended + invitation waiting → true; `NotRunning` → false; every other `ClientError` and a service `Err` → Err (nothing moves); wrong-shaped `Ok` answers (`{}`, `[]`, null, string, number, `session {}`/`[]`, `ended` "false"/0/null, `Session`, `WAITING`, state 1, an error object) → false (would move). Reachability READ: `page_ask` passes an answer only after `daemon::status_of` (`service/daemon.rs:397-412`, needs a `pid`) and only from the held daemon, whose `status` always writes `ended` as a bool (`crates/coagent-daemon/src/engine.rs:1529`). Disk row `ci` with `{"session":{}}`: Replace moved the add-on to `plugin.aside-20261207T000203Z` (kept, byte sizes equal) and wrote the new one.
Every write row changed only `<CoAgent>/settings.json`; reload exactly once after every good write, never after a refusal. **No N4.** (The page-typed work folder is RULED 7 → Note c1.)

## (P) The page — READ + TESTED
| Check | Result |
|---|---|
| ids `setup.js` looks up (17) in `index.html` | each exactly once; planted unknown id → `RESULT FAIL 1` (control fired) |
| ids the lane added (17) | all looked up except `login-no` (read via `login-yes.checked`) |
| Branch A | `cmd_login_item` only in `loginNext`, after `!loginOffered` returns (`setup.js:84,88`); `wz_login_branch_a_never_calls` ok |
| Web-view rules | text only via `say` (`textContent`); scripts `defer`, `src` only; `SCRIPTS` 3 (`as_web_view_rules` passed in (T)); no inline handler |
| `wz_page` binary without node (`env -i PATH=/usr/bin:/bin`, `COAGENT_TEST_NODE` unset) | 0 passed, 5 FAILED, each "the page tests need node …" — fails, not skipped (0.01 s) |
`page.js` models: lookup by id (any id made on first lookup), capture-phase document listeners then the target's, `stopPropagation`, the invoke stand-in. It does NOT model: a missing id (covered by my id program), `querySelectorAll` (returns `[]`: `.screen`/`.side` hiding untested), bubbling listeners, child-node targets, CSP, rendering of `hidden`. **No N5.**

## (W) The words — READ + by program (scan of 3484 added lines + messages: 317 hits + planted control caught; evidence `w/`)
| Screen | Side | words.rs | Sentence | Code it describes | Grade |
|---|---|---|---|---|---|
| 1 | Mac | :23 | "Once your work folder is saved, CoAgent's program runs while CoAgent is open and checks every Claude window CoAgent opens." | `service/mod.rs:718-729` (starts only with a saved, existing folder), `daemon.rs:142-160` (`--gate --workspace … --gate-dir`); LAUNCH's add-on hooks | true (READ) |
| 1 | PC | :18 | "On this PC CoAgent does not check or record what Claude does." | `service/daemon.rs:177` PC arguments: no gate, no log | true (READ; PC unverified) |
| 3 | both | :93-94 | "Choose the folder Claude works in. Claude windows CoAgent starts open in it." | `launch/mod.rs:340-356` | true |
| 3 | Mac | :98-99 | "You may also choose one folder inside it that CoAgent's program keeps Claude out of." | `settings::check_exclude`; daemon `--exclude` | true (READ) |
| 3 | both | :103-104 | "Saved. The next Claude window CoAgent starts opens in this folder." | `folders.rs` `save`; LAUNCH refuses a missing folder or a link (`launch/mod.rs:340-352`) | wider: false only for a page-typed missing/link folder (Note c1) |
| 3 | both | :107, :110, :113-118, :121 | Choose first / Pick inside / not UTF-8 / not a folder / unknown | rows c15-c19, c30, C-PICKED, C-WHICH | true (TESTED) |
| 3 | both | :148-149 | "{why} Choose your work folder and Save to write it again." | `folders::saved` | true |
| 4 | Mac | :29 | "…loaded only in Claude windows CoAgent opens. Your other Claude sessions are untouched." | rows sa-sh: no write outside CoAgent | true (TESTED) |
| 4 | PC | :32 | "On this PC the add-on holds CoAgent's message tools only." | PC render | true (READ; PC unverified) |
| 4 | both | :35, :38, :41-42 | Installed / differs / "Replace moves … aside … (nothing is deleted) and writes this version." | row ci (aside kept, new written) | true (TESTED) |
| 4 | both | :45-46 | "A session is using the add-on now, so nothing was moved. End the session, then Replace." | `in_use` also true for a waiting invitation with no session (`views.rs:51-64`; row "ended + invitation waiting") | wider (Minor m1) |
| 4 | both | :55-89, :143-144 | no home; Reinstall; Replaced/kept as; move failed; names taken; socket too long; staging; not asked | `addon.rs` mapping (wz_addon every-refusal row); rows sh, ci, C-INUSE Err | true; staging line says "1 … folder … are" (Note) |
| 5 | both | :130 | "Start at login will be offered in a later version." | `login.rs:20` `ENABLED = false` | true |
| End | Mac | :136 | "Ending the session files away its log first, then ends the session and stops the meeting point on this Mac." | `session.rs:80-125` (seal, `End`), `service/mod.rs:1440-1460` (`stop_relay`) | wider: the ruled skip arm (second End on the same session within 10 min) and no-live-session cases file nothing |
| End | PC | :139 | "Ending the session ends it on this PC." | `end_sequence` non-Mac: `End` only | true |
Docs/tests/commits/STATUS (Minor at most, RULED 3): `addon.rs:103-105` "so it can never fail the start" (true at H by READ; held by no test: F1); `in_use_from` doc (`addon.rs:125-128`) "any other answer → Err" wider than the code for wrong-shaped `Ok` answers (m5); `wz_dialog_unreachable.rs:1-8` "no page file calls `alert(` or `confirm(`" holds only the text form (m2). No sentence claims a window, dialog, real picker, PC run or app run that no one made (the lane's STATUS lists each as UNVERIFIED). **No N6.**

## (T) The suite — TESTED 14:58:46-15:03:15 (269 s); `t/suite.log` sha256 `90ef804393bf47f776159779d86dee5079969679dcd489a47d0d454ff1a7dfdd`
Every STEP exit 0 (root, build, fmt, clippy, test, deny ×4: `licenses ok`, no network). 64 `test result: ok`; 130 passed, 0 failed, 0 ignored; 130 numbered red-control lines; 44 `wz_` tests ok. Warnings: only `rand_core` (carried). Identical to the lane's `B/suite4.log`. Skips quoted: `ln_spawn_pc_console: SKIPPED …`, `pr_make_plugin_live: NOT RUN …`, `pk_bundler_pin: … NOT checked …`. **No N7.**

## (M) Mutants — TESTED 15:09:59-15:12:28 (≈ 25 s each); each stated in STATUS before the run; evidence `m/`
| # | Edit (one hunk, `diff -r -x gen` shown) | Test | Expected | Result |
|---|---|---|---|---|
| MW-1 | `default.json` `"permissions": ["dialog:default"]` | wz_dialog_unreachable | red | **RED** `wz_dialog_unreachable.rs:84:31` "grants \"dialog:default\"" |
| MW-2 | `setup.js` + `window["confirm"]("x");` | wz_dialog_unreachable | survives | **survives** (1 passed) — the runtime ACL still refuses it: m2 |
| MW-3 | `folders.rs` `reload();` before `write_on` | wz_folders | red f6 | **RED** `wz_folders.rs:204:5` (f6), 7 passed 1 failed |
| MW-4 | `commands.rs:265` Check again → `run(Why::OwnerAsked, false)` | wz_start | survives | **survives** (3 passed) — no lane test names `cmd_addon`'s dispatch: m3 |
| MW-5 | `addon.rs` `at_start` + `panic!(…)` | wz_start | survives | **survives** (3 passed) — **N8**: `wz_start` names this promise (F1) |
| MW-6 | `setup/mod.rs:39` `login_offered: true` | wz_page | survives | **survives** (5 passed) — the page tests name branch A only "when not offered": m4 |
Log sha256: mw1 `fff9a8e6…05cf`, mw2 `544409b0…f41d`, mw3 `da76292a…cde6`, mw4 `f9ed73f8…2a4c`, mw5 `5a3fd891…cf41`, mw6 `c517a281…3657` (full values in `m/` and MANIFEST). **N8: 1 (MW-5).**

## (U) What the lane leaves open — READ
| Item | Judged | Why |
|---|---|---|
| `WindowsPath` / PC lines on a PC; PC separator in `relative` | acceptable | needs a PC; mappings tested |
| wz-a5 refusal after a real second render | acceptable | stand-in; aside kept byte for byte in wz-a4 and my row ci |
| Dialog plugin once registered; real picker; any dialog | acceptable | ACL chain READ independently (G); needs a window |
| MAC_RUNS_WHILE_OPEN / IN_SESSION against SERVICES | acceptable | read true at H (W table); IN_SESSION not shown |
| Start-up order on a real launch | acceptable | text-tested + my READ of Tauri's setup; the panic half is F1 |
| `invoke.acl` in a running app; release refusal | acceptable | READ (G) |
| Screen 5 branch B live | acceptable | `ENABLED` false at H; tie untested (m4) |
| Real Trash not touched | acceptable | nothing deletes |
| Capture-before-target on Next in the real web view | acceptable | the DOM rule; needs a window |
| Lanes after `d3f9f3f` | acceptable | out of this check |
| Open: node as a test requirement | acceptable | fails, not skips (TESTED) |
| Open: README ten commands; `rand_core` | carried (RULED 2) | — |
| Open: `in_use` knows only the program's status | acceptable | in BACKLOG; `NotRunning` → false while a Claude window may still hold the add-on |
| AFTER-BLIND §5: invitation counts as in use | acceptable | safer direction; but the sentence is wider (m1) |
| §5: PC exclude not offered | acceptable | no false protection claimed |
| §5: screen-1 reworded "Once your work folder is saved" | acceptable | matches `mac_args_now` |
| §5: saved line's wording | acceptable for picked folders | false only for page-typed missing/link folders (c1) |
| §5: node requirement | acceptable | as above |
| §5: `in_use = true` at start; Check again as at start; `NoHome` sentence; UTC stamp by hand | acceptable | rows sa-sh moved nothing; stamp seen as `20261207T000203Z` |

## (N) Names — TESTED
Needles on the command line only (owner's names, account names, user, host, home path, drive, workspace path parts, 70 folder names under `!CODING` at depth ≤ 2), forms plain / any case / URL-encoded / backslash-escaped / JSON `\u` / UTF-16LE, over the 14 added files whole at H, the added lines of modified files, and the messages `M..H`. Hits in lane files: only 11 generic folder words that are also product or code words (12-hex `0615570f9ea1`, `99bb88401742`, `0984e3a5de07`, `0b8e9e995d8d`, `139d544b821b`, `845e91831319`, `7f26104f77a7`, `8c5967fd8486`, `59830ebc3a41`, `cf10d3eb4b80`, `d3ef7de562f9` — the product's own name and words such as the ones for tests, scripts, docs, ui); none of the owner/account/user/host/home/drive/workspace needles hit. Controls: a planted line in a scratch copy of `ui/claude.js` (5 needles fired) and a planted `\u`-escaped needle (fired). PC folder names of the WO records: not known to this seat, not scanned. Card ids: none seen in added lines (read). **No N9.**

## AFTER-BLIND §6 weighings
**(a) The page as an attacker.** CSP `script-src 'self'` and the closed `SCRIPTS` list leave no easy entry. If a script ran: it can save any lexically clean absolute work folder (c09-c13), call Replace without a click (the same guarded path as the click), and race commands. It cannot reach a dialog, a file write other than `settings.json`, or a move while the held daemon reports a live session or a waiting invitation. The owner's clicks reach only picked (existing, real) folders.
**(b) The dialog plugin's acceptance.** One line — `"dialog:default"` (or `dialog:allow-open`) in `default.json` — would make `alert`/`confirm` and `__TAURI__.dialog.open` live on both windows' pages. The lane's test catches that line (MW-1 red). A grant under another name (an app permission set bundling dialog commands) would pass the test, which looks only for "dialog" in the entries.
**(c) The start-up step.** Costs ≤ 0.03 s on a normal start here; synchronous on the main thread before the page. Hostile folders (link, file, FIFO, 000, staging) answer at once and move nothing; a 0777 folder is written into (then the service refuses it). "Never stops the app" holds for every answer and, by READ, for every folder I could make, but no test holds it for a panic (MW-5 → F1).
**(d) The suite's figures.** Mine equal the lane's exactly. `--nocapture` counts cannot hide a red control that stopped firing: each control is an `expect_err`-style assertion inside its test, so a silent control fails the test; the printed lines are a tally, not the guard.
**(e) What only a window can show.** The picker from `off_thread`, the capture order of Next, `window.alert` replaced: none should block landing. The first two follow documented rules and are tested against a model; the third is refused by the ACL.

## Findings against the lane
| Id | Severity | Kind | File:line | One-command repro | Fix in words |
|---|---|---|---|---|---|
| **F1** | **Major (NO GO)** | **N8** | `src-tauri/tests/wz_start.rs:1-6`; `src-tauri/src/setup/addon.rs:103-108` | `cargo test --manifest-path /private/tmp/qwz-00e5f63/m5/apps/desktop/Cargo.toml --locked --offline --test wz_start` (target `Q/tm5`) → 3 passed with `panic!` in `at_start` | Make the promise held: `at_start` runs the step under `std::panic::catch_unwind` (the profiles set no `panic = "abort"`), keeping a fixed screen-4 line (added to `words::ALL`) if it unwinds; and a `wz_start` row that drives that same wrapper with a step that panics and shows it returns. (Narrowing the doc instead would drop "never stops the app", which `lib.rs`'s comment and the orders state.) |
| m1 | Minor | N6-kind, wider | `setup/words.rs:45-46` | harness `C-INUSE [ended + invitation waiting] -> Ok(true)` | Say "A session or a waiting invitation is using the add-on now … End it, then Replace." |
| m2 | Minor | test reach | `tests/wz_dialog_unreachable.rs:1-8` | `Q/m2` → 1 passed; harness G1-G7 | Say the test holds the text forms only and the ACL is the guard; optionally also fail on any capability entry that is not on an allow-list (catches a renamed grant). |
| m3 | Minor | test gap | `src/commands.rs:258-270` | `Q/m4` → 3 passed | Move the `replace` dispatch into a `setup::addon` function taking the status answer, and test both arms (Check again never moves). |
| m4 | Minor | test gap | `src/setup/mod.rs:39` | `Q/m6` → 5 passed | One assertion that `setup::state(..).login_offered == service::login::ENABLED`. |
| m5 | Minor | doc wider | `src/setup/addon.rs:125-128` (and the module doc's "any other answer moves nothing") | harness `C-INUSE [session {}] -> Ok(false)` | Say "an answer that shows no live session and no waiting invitation → `false`", or make wrong-shaped answers `Err`. |
| n1 | Note | words | `setup/words.rs:87-89` | row sh: "1 unfinished add-on folder … are" | Singular verb for 1. |
| n2 | Note | concurrency | `src/commands.rs:209-273` | READ only | Two `cmd_addon(true)` at once may each move (an extra aside, nothing lost); a process-wide lock around `run` would serialize them. |

## Findings against the coordinator
- **c1 (RULED 7, Note + proposal).** A page can save the home, CoAgent's own folder, `~/.claude`, `/usr/bin`, or a missing folder as the work folder (c09-c13). The lane's code is not worse than SERVICES' `check` (it calls it exactly, and the owner's path is the picker). Proposal: `settings::check_workspace` (or `folders::save` before it) refuses the home itself and its parents, CoAgent's folder and anything inside it, the Claude config folder (`CLAUDE_CONFIG_DIR` / `~/.claude`) and anything inside it, the system roots (`/System`, `/usr`, `/bin`, `/sbin`, `/etc`, `/Library`, `/private`, `/Applications`), and anything that is not an existing real folder (LAUNCH's own test, `launch/mod.rs:340-352`).
- **c2 (Note).** The renderer (main's PLUGIN-RENDER) writes the add-on into a CoAgent folder of mode 0777 (row sd); the service then refuses that folder (`daemon.rs:262-273`). Not made worse by the lane beyond running it at start. Proposal: the renderer applies `record::folders_ok`' rule (own uid, not group/other-writable) to CoAgent's folder.
- **c3 (Note).** During a live session `reload` waits for its end (`service/mod.rs:1505-1506`), while LAUNCH reads the new folder at once: the next window opens in the new folder while the daemon still gates the old one. The saved line is true as worded; the gate's behaviour in that window is UNVERIFIED.
- **c4 (Note).** The owned-pattern wording does not name `tests/wz_support/`; it passes by prefix only.
- **c5 (Note).** Section 5's N8 and RULED 3 can both be read onto MW-5 (a test doc's promise). I graded it N8 by N8's own words; if Friday rules it a test-doc Minor under RULED 3, this verdict becomes GO WITH NOTES with F1 as a Minor.

## For the owner, in plain words
- The new setup screens cannot open any system dialog on their own; only the app itself opens the folder chooser when you click.
- At start the app writes CoAgent's add-on into CoAgent's own folder and nowhere else; it never moves an older add-on at start.
- One thing must be fixed before this lands: the test that should prove "the add-on step can never stop the app from starting" does not actually prove it. The code is fine today; the test needs to be made real.
- **Which folders a page could save as the work folder at H:** any full path that is spelled cleanly — including your home folder itself, CoAgent's own folder, your Claude settings folder (`~/.claude`), a system folder such as `/usr/bin`, or a folder that does not exist. Not `/`, not a relative path, not one with `.`/`..`/`//`, a trailing `/` or wildcard characters. You only ever reach this by the folder chooser, which gives real folders you picked; the wider set matters only if a hostile script ran inside the app's page.

## What was NOT checked
- A real window or tray; the real folder picker and any dialog; `window.alert`/`confirm` replaced in a real page; the capture order of Next in the real web view.
- An app bundle; a release build's ACL message by run (READ only); the optional mock-runtime run (cut).
- The PC and every `cfg(windows)` line (PC sentences, `WindowsPath`, `\` in `relative`).
- Screen 5 branch B live (`ENABLED` false).
- A CoAgent folder of another owner (uid); a slow or network disk at start.
- Concurrent command calls (n2); the gate's behaviour after a save during a live session (c3).
- The PC folder names of the WO records in the name scan.
- Any lane landing after M.

## Run seconds and re-runs
(D) < 1 s each; (T) 269 s; harness 29 s (incl. build); MW-1…6 ≈ 25 s each (149 s); (P) node-less 0.01 s; (N) < 1 s. `du -sh Q` = 8.9G. After a restart (`/private/tmp` may be cleared): every TESTED result would need a re-run from `git archive H` (logs are copied into the evidence folder with sha256; the trees and targets are not).

## End checks (15:17:42)
`pgrep -fl '/private/tmp/qwz-00e5f63'`: nothing (exit 1). `pgrep -fl coagentd`: nothing. `pgrep -fl coagent-app`: nothing. LaunchAgents record 1 sha256 `44ff8f74714df2fae8cfc80e1fa2b5b7bea507b62ec2ef744c6e4c4d5e28e590` = record 0; `diff` empty: no `coagent` name appeared or changed. The owner's real CoAgent folder: absent.

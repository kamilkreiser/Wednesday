# WIZARD brief, second reader's findings (early part), 2026-12-07

B:n = brief line n; base = main `71a85fc`; git read verbs only. Every fix is the reader's PROPOSAL.

## Findings, most serious first

**F1. BLOCKS THE EARLY PART. Item 1 cannot be done without the network, and B:90 bans the network.**
Brief: Item 1 (B:71) pins `tauri-plugin-dialog` and runs four `cargo deny` checks. B:90 says "no network".
Code: `apps/desktop/Cargo.lock` at base (525 packages) has 0 hits for `tauri-plugin-dialog`, `rfd`, `tauri-plugin-fs`; controls `tauri` 2.13.0 (:4003), `chrono` (:587) found [RAN grep]. The project's cargo home (`scripts/env.sh:20`, `<project>/tools/cargo`) cache, 1316 entries, has `tauri-2.13.0` and `tauri-plugin-single-instance-2.5.5` but no other `tauri-plugin-*` and no `rfd-*` [RAN ls]. No `<HOME>/.cargo/registry` [RAN]. Fetching the crate, picking its version and running `cargo deny` over all four targets all need crates.io. `--locked` (README:91) fails until the lock gains the new entries.
Proposal: Friday rules one bounded exception: crates.io fetch only, for this one dependency step, logged in STATUS. Otherwise item (1) of the early part waits. Items (2) and (3) do not need the crate, so the seat can start them now.

**F2. WRONG BUT WORKABLE. The one `mod` line must be `pub mod setup;`, and the tests cannot live inside `src/setup/`.**
- A file under `src/setup/` is not compiled until `lib.rs` names it. So the early part does touch `lib.rs` (Section A allows this, B:118).
- A private `mod setup;` whose items nothing calls gives dead-code warnings. The suite runs clippy with `-D warnings` (README:93), so it goes red [inference]. `tests/wz_*.rs` also reach the crate only through public paths, as `coagent_app::…` (crate name: `src-tauri/Cargo.toml:11`). The `pr_*` tests do the same with `plugin`.
- `as_client_has_six_commands.rs:132-149` scans the RAW text of every file under `src-tauri/src/`, comments and `#[cfg(test)]` code included (`s.contains`, no `code_only`). It fails on `std::process`, `Command::new`, `sidecar`, `tauri_plugin_shell`, `remove_dir_all`, `create_dir` and `remove_`. Only `src-tauri/src/plugin/` is exempt (`:133`, `:143`). A unit test in `addon.rs` therefore cannot build a throwaway home.

Proposal: add `pub mod setup;` (with `pub mod addon; pub mod words;` in `setup/mod.rs`) and put every `wz_addon` row in `tests/wz_addon.rs`. `rename` is not banned (true, :134-142). That one line in `lib.rs` makes no pinned test go red: `as_handler_list_is_closed.rs:23-32` reads only `generate_handler!` and `invoke_handler(` [READ].

**F3. WRONG BUT WORKABLE. Section A's overlap claim misses `lib.rs`, and the seat's own rule would make it stop.**
Brief: B:117 says neither lane names cargo, notices, setup or deny, "so the early part touches no file they change". Its own rule (`STOP Q1`) applies only to pair-code.
Code: `git diff --name-only 6358137...8f2ead0` gives 38 names, including `apps/desktop/src-tauri/src/lib.rs` and `apps/desktop/README.md`. `6358137...2358d33` gives 30 names, including `lib.rs` [RAN]. Both lanes insert module lines in the very spot the new line goes. SERVICES inserts `pub mod service;` and `pub mod settings;` between `pub mod plugin;` and `mod tray;`. LAUNCH inserts `pub mod launch;` above `plugin` [RAN diff]. That is a textual merge conflict in part 2. It is trivial to resolve, but a seat that checks all lanes the same way will STOP.
Proposal: Friday tells the seat this `lib.rs` overlap is expected. It is not `STOP Q1`; it goes in the MERGE-IN NOTE.

**F4. WRONG BUT WORKABLE. Table R2 is complete, but several rows cannot be reached on a Mac through the real API.**
Code: `render_into_with(bin_dir, &PluginPaths, env)` (`plugin/mod.rs:284-290`) checks with `Os::HOST` (`:299`, `:60`); `check_on` is private and `render_seam` is `pub(crate)`.
- `WindowsPath`: produced only by `checks::win_path` under `Os::Windows` (`checks.rs:99-101`). It is unreachable on a Mac.
- `NoProgramsFolder`: produced only by `default_bin_dir()` (`mod.rs:196-201`, `current_exe`).
- `NoDataDir`: only `paths_with` (`:181-182`). `NotSibling`: only a hand-built `PluginPaths`.
- `NoHome`: `COAGENT_APP_DATA_DIR` set, `HOME` unset (`client.rs:286-291`, `checks.rs:342-345`). `OutsideHome`: that variable outside home, or hand-built paths.
- `Io`: a permission-denied folder on the walk (`checks.rs:380-384`).

Proposal: put a pure function in `addon.rs` that maps the result to an action plus words. Test it against a hand-built value of every one of the 19 `Refusal` variants and both `Rendered` variants. Then test on disk only the rows a Mac can reach. The disk function takes `PluginPaths` and the programs folder as arguments, not `default_bin_dir()` itself (as R1 says, B:40). Mark `WindowsPath` on disk as UNVERIFIED (PC).

**F5. WRONG BUT WORKABLE. Item 4's trap list is incomplete for `setup/` and `words.rs`.**
Brief B:74 lists `end`, `status`, `gate`, `wait`, `std::process`, `create_dir` and `remove_`. The full set for any file under `src-tauri/src/`:
- (a) `as_client_has_six_commands.rs:46-55`: each of `status`, `invite`, `join`, `end`, `activity`, `audit_seal`, `verify_start`, `verify_confirm`, quoted in any quote style, case kept, may appear exactly once in all of `src/` code (comments excepted).
- (b) `:78-84`: `send`, `inbox_read`, `inbox_ack`, `wait`, `gate`, `shutdown`, quoted in any quote style and ANY letter case, comments included. A button constant `"Wait"` or `"Send"` fails.
- (c) `:88-101`: `"cmd"`, `cmd: String`, `cmd: &str`, `send_json_line`.
- (d) F2's list.
- (e) `as_short_code_is_inert.rs:107-127`: after lower-casing, any of `code-show`, `code-entry`, `short-code`, `".code`, `'.code`, `"input`, `'input`, `"details`, `removeattribute`, `toggleattribute`. A sentence constant starting `"Details` or `"Input` fails, and so does the hyphenated "short-code".
- (f) `as_handler_list_is_closed.rs:23-30, 47-55`: no `generate_handler!`, `invoke_handler(` or `#[tauri::command]`, even in a comment.
- (g) `as_daemon_names_used.rs:29-44`: no `coagent_daemon` path outside its 11 names. Use `plugin::checks::{MAX_SOCKET_PATH, SOCKET_SUFFIX}` (`checks.rs:28-30`).
- (h) `pk_identifier_one_place.rs:53-57`: the conf's identifier value may appear in no other file under `apps/desktop/`.

**F6. WRONG BUT WORKABLE. `THIRD-PARTY-NOTICES.md` is an MPL-2.0-only file.**
Brief: B:71 says "new crates listed in `THIRD-PARTY-NOTICES.md` with PACKAGING's two lines".
Code: the file's title and `:3-8` are "MPL-2.0 components …, as `cargo deny -t <target> list` reports". Its table (`:10-16`) has MPL rows only. PACKAGING's lines (`STATUS_PACKAGING.md:445-450` [READ]) are NSIS (zlib/libpng, bzip2, CPL) and `nsis_tauri_utils` (MIT OR Apache-2.0), both still UNVERIFIED there.
Proposal: add to the table only the new MPL-2.0 crates the four `cargo deny … list` runs show, keeping the in-binary column from `cargo tree -e normal,no-proc-macro` (`:18`). Put PACKAGING's two lines under a new heading, keeping their UNVERIFIED tags, and widen the title by one word.

**F7. WRONG BUT WORKABLE. Item 1 needs lock discipline and one wording fix.**
- The pins at `apps/desktop/Cargo.toml:16-23` are confirmed. `src-tauri/Cargo.toml:22-31` uses `x.workspace = true`, not a second version. So "pinned exactly … and in src-tauri/Cargo.toml" (B:71) should read: `=x.y.z` in the workspace, `tauri-plugin-dialog.workspace = true` in src-tauri.
- Pick a dialog release whose `tauri` requirement accepts `=2.13.0`. Its `tauri-plugin` build helper must not raise `tauri-utils 2.11.0` (lock :4178). The crate also brings `tauri-plugin-fs` [inference, crate unread], which the brief does not name.
- Proposal: no `cargo update` and no `generate-lockfile`. One unlocked resolve, then prove that `git diff` on `Cargo.lock` only ADDS `[[package]]` blocks (no existing version line changes). Add the dependency only; the `.plugin(...)` line is part 2.

**F8. WRONG BUT WORKABLE. The scope check is the whole lane's, not the early part's.**
Brief: B:82. I re-ran it [RAN]: `71a85fc...71a85fc` gives 0, SERVICES control gives 31, LAUNCH gives 24, as the drafter had. It ALLOWS `commands.rs`, `tray.rs`, `views.rs`, `index.html`, `setup.js`, `README.md`, `BACKLOG.md` and the three `as_*` files, all of which Section A forbids in the early part. It refuses `apps/desktop/deny.toml`, which is consistent with "a licence outside deny.toml: STOP Q3".
Proposal for the early part: `git -C '<worktree>' diff --name-only 71a85fcd20933f31bb8830557518423290e6cbf9...HEAD | /usr/bin/grep -v -E '^(apps/desktop/src-tauri/src/setup/|apps/desktop/src-tauri/tests/wz_|apps/desktop/src-tauri/src/lib\.rs$|apps/desktop/src-tauri/Cargo\.toml$|apps/desktop/Cargo\.(toml|lock)$|apps/desktop/THIRD-PARTY-NOTICES\.md$)'`. Also check that the `lib.rs` diff is exactly one added line.

**F9. WORDS. R2 has outcomes without a row.**
- "Taken name: -2 … -8, then refuse" (B:48) has no words and no test row.
- `Exists` can also come back from the write's final check or rename (`write.rs:282-294`, a race), not only "at start".
- Moving `plugin` aside while a CoAgent-opened Claude window or the daemon's `--gate-dir` uses it (`mod.rs:21-23`) leaves a moment with no hooks file. R2 does not say whether Replace is allowed while a session is live [inference].
Proposal: add row wz-a11 (names exhausted, nothing moved, words). Record the live-session question in STATUS as a part 2 question.

**F10. WORDS. The aside name's UTC stamp needs hand-written date code.**
`chrono` (lock :587) and `time` (:4289) are only transitive dependencies, and adding either is outside Item 1's closed list. Proposal: civil-from-days arithmetic over `SystemTime::UNIX_EPOCH`, tested against two fixed instants.

**F11. WORDS. "Called from Rust only, no capability, no page permission" (B:56) is unverified (crate source not on this machine; reasoning only).** A Rust call does not pass Tauri's IPC, so the empty capability (`capabilities/default.json`) holds. `init()` likely registers `plugin:dialog|*` and injects a page script (alert/confirm overrides) [inference]; ACL refuses those calls, and `as_web_view_rules.rs` cannot see an injected script. Part 2 only.

**F12. WORDS, part 2.** pair-code changes `BACKLOG.md`, SERVICES changes `apps/desktop/README.md` [RAN diff]: both are WIZARD part 2 files. Expect conflicts.

## CHECKED AND FOUND SOUND
- Base and heads [RAN `ls-remote origin main services launch pair-code`]: main `71a85fc`, `services` `8f2ead0`, `launch` `2358d33`, `pair-code` `c5aba93`. There is no `wizard` branch yet.
- pair-code [RAN]: merge-base with main is `33b6c12`. `diff --name-only 33b6c12...c5aba93` gives 16 names, all under `crates/`, `docs/`, `scripts/` or root `BACKLOG.md`. None is an early-part file.
- `6358137` is an ancestor of main, 8 commits back. None of those 18 changed names is an early-part file [RAN].
- No `wz_` at base (`git grep -E '\bwz_'`: 0 files) and no `src/setup/` [RAN].
- R2 against the enums: `Rendered` = {Written, AlreadyCurrent} (`mod.rs:75-80`). `Refusal` has 19 variants (`:84-126`). The table names all 19 once and invents none [READ].
- Cited lines [READ]: `mod.rs:75-125` same (Refusal ends :126); `:279-288` moved to 279-290; `write.rs:16-17`, `:10-13`, `mod.rs:8-9`, `Cargo.toml:16-23`, README `:85` same; README `:98-100` is 98-101, `:81-100` is 81-102; `as_short_code_is_inert.rs:138-151` same; `deny.toml` allow list `:4-15`, MPL `:14`, no `[graph]` (`:2`); `STATUS_PACKAGING.md:445-450`, `:466` same.
- Socket arithmetic [READ `client.rs:291`, `checks.rs:30,110-113`]: 41 + 16 = 57; home 31 gives 88 (under 103), home 47 gives 104 (SocketTooLong); B is 22 bytes, `B/it` 25 (README:85 cap 32).
- `rename` is banned by no pinned scan; move-aside on click fits `write.rs:16-17`.

## NOT READ / COULD NOT CHECK
- `tauri-plugin-dialog`, `rfd` and `tauri-plugin-fs` sources, versions and licences: not on this machine (F1, F7, F11).
- Nothing built or run. `cargo deny` was not run.
- Not read: the design and plan files ([DN]/[PLAN]); `CLARIFICATIONS.md`; the gate verdicts; STATUS files other than PACKAGING's; `ui/*`; `tray.rs`; `views.rs`; SERVICES' and LAUNCH's code beyond their `lib.rs` diffs.

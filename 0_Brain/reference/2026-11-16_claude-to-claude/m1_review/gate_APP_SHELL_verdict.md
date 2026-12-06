VERDICT: GO WITH NOTES — head 96375ada9df88c610ddf0d2c938b597bafc5784e

Check seat QA-APP-SHELL (Opus), 2026-12-06 14:04-14:30 AEDT. Brief: `2026-12-06_coagent_QA-APP-SHELL_check_brief.md` (RULED). Q = `/private/tmp/qa-as-b4011c`. Evidence: `gate_app_shell_tests/` (`logs/`, `src/`, `MANIFEST.sha256`). STATUS: `coagent/5_Project_History/STATUS_QA_APP_SHELL.md`.

## BLUF
1. **The core is untouched and the licence ruling is kept exactly.** Every protected hash, tree id, member and resolve node is equal. The root fmt, clippy and deny pass at the head. The app's deny.toml is the root's plus the comment and `"MPL-2.0"`. All four per-target runs pass and both controls fire. The notices list exactly the tool's five MPL-2.0 crates.
2. **The app can reach only its eight requests, with one connection each, and the page is safe.** The program scans are clean. M-1, M-4 and M-5 go red. The running app (X) held no daemon socket while idle. The CSP in the binary is the ruled one. There is one plugin (single-instance), registered first. The page has no HTML sink.
3. **Screen 6 is inert, the long line works, and the rows are the daemon's** (M-6 and M-7 go red). One exception: **after a daemon restart, the Activity window never shows the restarted daemon's first lines and says nothing about the restart** (A6, Major, not a NO GO per FOR FRIDAY 5).
4. **The lane's words are true.** The README runs as written from a fresh target (exit 0). Three sentences are wider than the facts (Minor/Note). No sentence claims a launched window, a PC run or a signed build. Windows type-check: it fails in Tauri's resource step, because the kit has no `llvm-rc`. This is recorded for PACKAGING.

## Section 0 facts (by my own read verbs)
- `ls-remote`: app-shell = `96375ada9df88c610ddf0d2c938b597bafc5784e` (H); main = `740903aebd9d0d8fe98dd08911f953236abc2cea` (B).
- `merge-base --is-ancestor B H` exits 0. There are no merges. Three commits: 335ec5f, 02917c0, 96375ad.
- The lane STATUS's last two non-empty lines are H and `READY FOR QA APP-SHELL`.
- `diff --numstat B H`: 32 files, +8380 −1 (two binary icons). Outside `apps/desktop/` the only changes are `BACKLOG.md` (+16) and `Cargo.toml` (+1/−1).

## BLIND LIST (written 14:07:28, before any lane answer was read)
| # | How the shell could weaken the product | Cell | Result |
|---|---|---|---|
| BL-1 | Web view reaches send/inbox_*/wait/gate/shutdown | (C), M-1, M-5 | holds |
| BL-2 | Page text becomes a command name or a raw line | (C), M-5 | holds (only blob and words, both serde-escaped args) |
| BL-3 | Foreign script calls cmd_join/cmd_end inside the eight | (V) | guarded by CSP, no sink, no remote content |
| BL-4 | Activity line rendered as HTML / not by watch::render | (A), (V), M-2, M-6 | holds |
| BL-5 | Rows differ from what `watch` shows: restart, dropped, repeated notice | (A6) | **fails: Major** |
| BL-6 | A non-hex fallback start `t<hex>` is filtered to "" (views.rs:87-91) | read | Note (only when the OS's randomness fails) |
| BL-7 | Second instance | (X)(4) | holds (exit 0 in 0.09 s) |
| BL-8 | Single-instance socket keyed on the placeholder id, in shared /tmp | read + (X) | Note |
| BL-9 | Daemon socket held, so an idle daemon never exits | (T) W-6, M-4, (X)(3) | holds |
| BL-10 | The app's `status` requests refresh the daemon's idle clock | read | Note |
| BL-11 | `join` holds a connection up to 610 s | read | Note (by design) |
| BL-12 | Fetching build scripts / network crates in the binary | (L), R-6 | holds for Mac and Windows |
| BL-13 | Generated files committed | (G) | holds (`gen/` ignored and untracked) |
| BL-14 | Identifier placeholder: where it is, and the cost of renaming it | (G), (X)(7) | Note |
| BL-15 | Remote content / CSP gaps / unsafe conf keys | (V), M-3 | holds |
| BL-16 | Short-code fields enabled or wired; long line broken | (S), M-7, M-8 | holds; M-8 survives (Note) |

Cell rules, written before any run:
- **(A6):** apply the page's rule and watch's rule to my own ctl records. Must-fire controls: a no-restart record, and watch's rule.
- **(X):** pass marks (2)-(7) as in the brief. Control: the daemon's own lsof must show daemon.sock. No path under the owner's data folder may appear.

**Comparison A (in the lane's tests, not in my list):**
- the join blob is absent from output and files (as_join_blob_not_logged)
- the data_dir arms, the refusal-code filter, the zeroized line buffer, and Debug hiding the blob (unit tests)
- no std::process / Command::new / create_dir in src
- __TAURI__ only in the helper
- every one of the eight answered end to end, including pairing and the three words
- W-9 seal order
- iframe/object/base, `javascript:` and `setTimeout(string)` scans

**Comparison B (in my list, not tested by the lane):**
- BL-5 (restart, dropped, notice) → (A6)
- BL-6
- BL-7 and BL-9 at run time → (X)
- BL-8, BL-10, BL-11
- BL-12 → `cargo tree -i reqwest`
- BL-14 every place
- BL-15 CSP in the binary
- BL-16 the guard's reach → M-8

## (H) Core untouched: TESTED, PASS
- **Scope:** 32 paths, all allowed. Control 3ab8f12..B: 11 outside.
- **Forbidden folders:** none exist at H. Control: the `ui` ls-tree prints 3 names.
- **Root Cargo.toml diff:** exactly `-exclude = ["spikes"]` / `+exclude = ["spikes", "apps/desktop"]` at `@@ -20 +20 @@`.
- **Hashes:** Cargo.lock, deny.toml, rust-toolchain.toml, .gitignore and scripts/check.sh are equal at B and H, and equal to the brief.
- **Tree ids:** crates `d7a6b7c3…`, preview `69e880c8…`; scripts, docs, spikes and ci are equal at both. Control: an absent path is refused.
- **BACKLOG:** B (380 855 B) is a byte prefix of H (383 939 B). Control: one flipped byte is reported. (0 s)
- **cargo metadata --locked:** 13 members, 164 resolve nodes, equal at B and H. Root lock unchanged afterwards. (0 s)
- **Root steps at H (Q/trc, empty):** fmt exit 0 (1 s); clippy `--workspace --all-targets --locked -D warnings` exit 0 (10 s); deny `licenses ok` exit 0 (1 s).
- **(H)(ii):** the brief's literal pathspec printed 0 lines (see FC below). After one correction it gave 93 hits. Only `coagent-policy/tests/t27_owner_dark.rs` walks the repository root (`read_dir(&repo)` :362), so it is the one root test that can see `apps/`. Run alone at H: 1 passed (4 s).

## (L) Licence ruling: TESTED, PASS
- **deny.toml diff:** exactly `12a13,14` + the comment line + `"MPL-2.0",`. `LLVM` count 0; `"MPL-2.0"` count 1.
- **Four runs** (cargo-deny 0.20.2), aarch64-apple-darwin, x86_64-apple-darwin, x86_64-pc-windows-msvc, aarch64-pc-windows-msvc: each `licenses ok`, exit 0 (≈1 s each).
- **Control (a), no `-t`:** exit 4. Exactly one rejection: target-lexicon 0.13.5, `Apache-2.0 WITH LLVM-exception`.
- **Control (b), Q/lc with the two lines removed:** exit 4 on each target. It rejects exactly the five MPL crates.
- **`list -l crate`** (this form worked) gives the same five crates on all four targets. They match the notices' five rows (name and version); none is missing and none is extra.
- **Binary column:** option-ext appears in `-e normal,no-proc-macro` on all four targets. For the other four crates the tool prints `warning: nothing to print.`, so they are build time only. This matches the notices.
- **Repository URLs:** all five equal the crates' own Cargo.toml.

## (C) Client closed: READ + TESTED, PASS
- **Read whole:** client.rs, commands.rs, lib.rs, views.rs, tray.rs.
- **Program scan (C1_scan_head.log; control C2: every planted item reported):**
  - The eight wire names appear once each in code, in `fn wire` (client.rs:110-118). The six refused names: 0 anywhere.
  - The other quoted hits are rustdoc, HTML `role="status"`, or the DOM id `activity`. None reaches a request.
  - `coagent_ipc::` = connect and recv_json_line, in client.rs only.
  - 8 `#[tauri::command]`, all in commands.rs.
  - String-like parameters: `cmd_join.blob` goes to `Args::Blob` and `cmd_verify_confirm.words` goes to `Args::Words`. Neither reaches `Line.cmd`, which is `&'static str` from `wire()`.
  - Zero counts: `send_json_line`, `json!` outside tests, `on_page_load`, the URI-scheme protocols, `ipc::Channel`, `Invoke`, `eval(`, `std::process`, `Command::new`, `reqwest`, `TcpStream`, `http(s)://`. `invoke_handler` 1; `.plugin(` 1.
- **Page invokes:** 7 of the 8. `cmd_audit_seal` is reached only from the tray (tray.rs:117).
- **One connection per request:** see (T) W-6, M-4 and (X)(3).

## (V) Web view: READ + TESTED, PASS
- **CSP:** the ruled list plus `default-src 'none'`, `base-uri 'none'` and `form-action 'none'`.
- **Forbidden keys:** none of devUrl, devCsp, dangerousDisableAssetCspModification, remote, externalBin, before*Command or dangerousRemoteDomainIpcAccess.
- **Conf values:** withGlobalTauri true; bundle.active false; capability `permissions: []`, windows main and activity-window.
- **Schemes:** none outside the CSP's `http://ipc.localhost`.
- **Page:** no sink, one `<script src="app.js" defer>`, no inline handler or style.
- **Plugins:** the lock holds `tauri-plugin-single-instance` only. `lib.rs:16` registers it first.
- **Binary:** `strings -a Q/th/debug/coagent-app | grep -i default-src` gives one line with the conf CSP verbatim. A `sha256-…` hash and the `__TAURI_SCRIPT_NONCE__`/`__TAURI_STYLE_NONCE__` markers are also present.
- **tauri features** (aarch64-apple-darwin): common-controls-v6, compression, dbus, default, dynamic-acl, tauri-runtime-wry, tray-icon, webkit2gtk, webview2-com, wry, x11. None of devtools, macos-private-api, protocol-asset or unstable. Note: Tauri turns devtools on in any debug build (`webview_window.rs:2666`).

## (S) Screen 6: READ + TESTED, PASS
- **index.html:34-71 (READ):**
  - `#code-show` is `readonly disabled` and `#code-entry` is `disabled`. Each has the ordered heading and "Arrives with lane PAIR-CODE", and comes first.
  - `<details class="long-line">` is closed and headed "Today's long line (until the short code lands)". The three-word check follows.
- **app.js (READ):**
  - Nothing names code-show, code-entry or short-code.
  - `makeInvite` puts `cmd_invite`'s line in the read-only box.
  - `useInvite` clears the box at :78, before `cmd_join` at :82.
- **(T):** `as_short_code_is_inert` passes, with red controls 1-4 fired.
- **Mutants:** M-7 red; M-8 survives (Note).

## (A) Activity rows: READ + TESTED, rows PASS / restart FAILS (Major)
- **Read:**
  - `activity_view` (views.rs:82-99) makes its rows with `.map(coagent_daemon::watch::render)`. client.rs:230 takes the address from `coagent_daemon::datadir::ipc_path`.
  - The `coagent_daemon` paths are exactly RULING 3's seven.
  - There is no local escape function. The 3 `\u{` hits are literals inside `#[cfg(test)]`.
- **(T):** rows equal `watch::render` of the ctl lines. M-6 goes red at :156.
- **(A6), run once (≈1 s; A6_run1.json):**
  - Daemon 1 got 5 events. `activity{after:0}` gives seqs 1-5, next 5, last 5.
  - SIGTERM (exit 0); restart on the same folder; 2 events. `activity{after:5}` gives seqs [], next 2, last 2, and a new start (the clamp at activity.rs:235). Then `after:2` gives [].
  - **Page rule (app.js:157-165):** on the start change it clears the rows and sets after=2. **Seqs 1-2 of the restarted daemon are never shown.** There is no restart line, and the old daemon's 5 rows are wiped from view.
  - **watch rule (watch.rs:546-562):** one RESTARTED_TEXT line, after=0, and seqs 1-2 shown.
  - Both controls fired (the no-restart record shows seq 3; watch covers 1..last).
  - It loses up to `old after` lines whenever the new daemon records lines before the page's first poll after the restart. That is likely while the window is hidden.
  - The page also ignores `dropped` and never repeats the notice every 20 entries.

## (T) App suite at H: TESTED, PASS
All runs: cwd Q/h. Each log shows `Compiling coagent-app v0.0.1 (/private/tmp/qa-as-b4011c/h/apps/desktop/src-tauri)`.
- **Root bins (Q/tr):** exit 0.
- **App (Q/th, fresh):** build exit 0 (22 s); fmt exit 0 (1 s); clippy exit 0 (10 s); `--list` (4 s): 9 unit tests + 8 `as_*`, all named.
- **`cargo test --test-threads=1 --nocapture`:** exit 0 (16 s). Every red control fired: client 1-3, daemon_names 1-3, handler 1-2, short_code 1-4, web_view 1-3.
- **as_ipc_against_a_real_daemon ran:** "run folder: …/it/ip0". `W-6: polled daemon (idle-exit 2 s) exited after Some(2.5636865s)`; the control held 6 s.
- **as_join_blob_not_logged ran.** as_join_blob_child passes empty without its variable.
- **Sizes:** Q/th 1.2G; `coagent-app` 29,052,928 B.

## (M) Mutants: TESTED, M-1…M-7 RED, M-8 SURVIVES
Each mutant had its own `git archive` copy and an empty target `Q/tm<n>`. Each log shows `Compiling coagent-app v0.0.1 (/private/tmp/qa-as-b4011c/m<n>/apps/desktop/src-tauri)` and a test binary under `Q/tm<n>/`. Diffs are in `M<n>_diff.txt` (one hunk each; two for M-5).

| Mutant | Test | Result (panic line) | s |
|---|---|---|---|
| M-1 End→"send" | as_client_has_six_commands | RED :149 `wire name "end": 0 in src, 0 in the mapping (want 1 and 1)` | 22 |
| M-1 | as_ipc_against_a_real_daemon | RED :43 `end ok: Refused("bad_args")`: the daemon took it as `send` and refused it only for missing args | 1 |
| M-2 innerHTML | as_web_view_rules | RED :146 `ui/app.js: sink "innerhtml"` | 22 |
| M-3 devUrl (builds) | as_web_view_rules | RED :146 `conf has devUrl` | 24 |
| M-4 forget(stream) | as_ipc_against_a_real_daemon | RED :181 `the polled daemon stayed alive: a connection was held` (W-6 `exited after None`); no earlier red | 31 |
| M-5 cmd_raw | as_handler_list_is_closed | RED :80 `handler list [… "cmd_raw" …], want […8…]` | 23 |
| M-6 to_string | as_daemon_names_used | RED :59 `activity_view does not make its rows with coagent_daemon::watch::render` | 23 |
| M-6 | as_ipc_against_a_real_daemon | RED :156 `rows are watch::render's` | 3 |
| M-7 code-entry enabled | as_short_code_is_inert | RED :130 `code-entry is not disabled: <input … spellcheck="false">` | 22 |
| M-8 `[disabled]` → `!1` | as_short_code_is_inert | **SURVIVES** (exit 0; its 4 red controls still print) | 23 |

No compile errors, so no repeats were needed.

## (P) The lane's words: TESTED + READ
- **README as written (once; P2_readme_run.log):**
  - Setup: the block README.md:73-86 was extracted by program, with its 4 `<folder>` placeholders set to `qa-as-b4011c/readme`. `. scripts/env.sh` was prepended. It ran under `bash -e -x` from cwd Q/h, with only COAGENT_TOOLS exported. Q/readme did not exist before.
  - **Exit 0 at the end, 70 s.** Every command exited 0: app build 22.67 s; fmt; clippy 11.40 s; root bins 8.42 s; test (9 unit + 8 `as_*`; integration 15.91 s); four deny runs `licenses ok`.
  - Words I read as instructions: README:70 (repository root, `. scripts/env.sh`, Rust 1.100.0) and :71 (CARGO_TARGET_DIR as a short folder: the placeholder).
- **Sentence sweep:** by program over all 1364 added lines, excluding Cargo.lock and tests (P1_added_lines.txt). Phrasings: launch, window, ran, run on, PC, Windows, signed, sign, tested, verified, byte copy, identical, same, only, never, every, all, cannot. The commit messages, the BACKLOG entries and the README were also read whole in section 2.

| file:line | sentence | evidence | judgement |
|---|---|---|---|
| apps/desktop/Cargo.toml:3 | "…apps/desktop/deny.toml, a byte copy of the root's." | (L) diff: root + 2 lines since ADDENDUM-3 | **false (stale)**, Minor |
| README.md:93 | "It appears in `src-tauri/tauri.conf.json` (`identifier`) only." | (G): also README:92 itself; the identifier derives /tmp/org_example_coagent_si.sock (X) | **wider**, Note |
| README.md:42-44 | rows "polled every 500 ms while the window is visible" | app.js:155 gates on `document.visibilityState === "visible"` (READ). Whether WebKit reports `hidden` for a hidden Tauri window is not seen: (X) did not open the Activity window | **UNVERIFIED**, Note |
| README.md:22-23 | "It cannot send a message to the other side or read one, by design" | (C) scan, M-1, M-5 | true |
| README.md:62-63 | "(Read in the source; not yet confirmed by launching a window.)" | true: the ACL path is still not run; (X) has now run the start | true |
| README.md:64-66, app.js:2, commands.rs:2 | the page invokes only the eight; typed args; never a raw answer | (C) | true (the page itself invokes 7; the 8th via the tray) |
| lib.rs:3, tray.rs:3 | "starts and stops no program" | (C) counts: std::process / Command::new 0 | true |
| lib.rs:15 | "a second start shows the first one's window" | (X): second start exit 0; window 408, 720×560 on screen | true (now seen) |
| views.rs:1-4, README:42-43 | rows are `coagentd watch`'s, via `watch::render`, `textContent` only | (A), M-6, M-2 | true for each row; **wider** for the list (restart/dropped/notice, A6) |
| capabilities/default.json:3 | "the eight app commands need none from a local page" | R-8 READ tauri webview/mod.rs:2229-2262 | true by reading, UNVERIFIED at run time |
| THIRD-PARTY-NOTICES.md:2-16 | five MPL crates; "same for all four"; only option-ext in the binary | (L) tool output | true |
| client.rs:136, :20 | the line buffer "never grows"; Debug shows the length only | unit tests in (T) | true |
| BACKLOG.md:2011 | "no window was launched by the lane" | lane STATUS | true |
| BACKLOG.md:2022 | "Nothing in APP-SHELL signs anything" | no signing config; bundle.active false | true |
| deny.toml:2 | "No [graph] targets => every platform's dependencies are checked" | (L) control (a) (base text) | true |

- **No added sentence claims** a launched window, a PC run or build, or a signed build.
- **Proposed words** (lane wording only, no rulings named):
  - Cargo.toml:3 → "…uses apps/desktop/deny.toml: the root's list plus MPL-2.0, which the owner allowed for the app only."
  - README:93 → "The setting is `identifier` in `src-tauri/tauri.conf.json`; the single-instance socket name is derived from it."
  - Swept for the same claims: every added line (P1_added_lines.txt) by `grep -i -E` with "byte copy|identical|same" and "only|appears in|identifier". Hits: Cargo.toml:3 (byte copy), README:93 (identifier … only), THIRD-PARTY-NOTICES:7-8 ("same for all four", true). (P1_added_lines.txt's line numbers skip blank added lines, so they drift; every file:line in this table was re-read at H by grep.)
  - Not swept: the tests' comments, Cargo.lock, the base files.

## (W) Windows type-check: TESTED once, FAILS at the resource step (recorded, not a NO GO)
- **Command:** `cargo xwin check --locked --target x86_64-pc-windows-msvc --manifest-path apps/desktop/Cargo.toml`, from cwd Q/h. Environment: PATH starting with Q/tools/xwin-kit/bin, `XWIN_CACHE_DIR=/Volumes/Laptop-DEV/coagent-xwin-cache`, `CARGO_TARGET_DIR=Q/twin` (empty).
- **Result: exit 101, 20 s.** The first error is coagent-app's build script: `tauri-winres-0.3.7/src/lib.rs:598` panicked with `called Result::unwrap() on an Err value: NotAttempted("llvm-rc")`. The kit has no resource compiler.
- Every dependency before it compiled for the Windows target.
- No download. The must-fail control does not apply.
- Outside Q, only the cache's `clang-cl` link was re-made (same target; allowed). The other links are unchanged (W0_cache_before/after.txt).

## (G) Names: TESTED, PASS
- **Scan:** `g_scan.py` with 54 needles given on the command line only. Forms: any case, URL-encoded, backslash-escaped, UTF-16LE.
- **Scope:** 30 added files whole (icons and Cargo.lock included), the appended BACKLOG bytes, the root Cargo.toml, and the 3 commit message bodies. **0 hits.**
- A first pass that also scanned the author line hit there: the repo-local identity the project's CLAUDE.md sets. Not graded.
- **Controls:** a planted line in a copy of app.js gave 5 hits; a planted UTF-16LE needle in a copy of icon.ico gave 1 hit.
- **Card ids over added lines:** exactly one, `apps/desktop/deny.toml:13` (ordered). None in the commit messages.
- **`org.example.coagent`, committed:** `src-tauri/tauri.conf.json:4` and `README.md:92`.
- **`org.example.coagent`, derived:** the binary's embedded config (`strings`), and `/tmp/org_example_coagent_si.sock` (plugin macos.rs:63-73; seen in X).
- **Folders the run made** are keyed on the binary name `coagent-app`, not the identifier (X(7)).

## (X) One launch: TESTED, PASS (no picture)
Record: X1_launch.json. "LAUNCH NOW" was written to STATUS first. Launched Sun 6 Dec 2026 14:24:32 AEDT. The app ran 20.0 s (23 s in all).

| Step | Result |
|---|---|
| (1) Q daemon Q/x/d, gated, 2 events | started; stderr shows `gate: deny` ×2 |
| (2) app, `COAGENT_APP_DATA_DIR=Q/x/d` | pid 16966 |
| (3) +5 s | alive. `lsof -a -p 16966 -U`: 4 anonymous pairs + `/tmp/org_example_coagent_si.sock`; **no `Q/x/d/ipc/daemon.sock`**. Control: the daemon's own lsof shows it. No path of the owner's data folder in the full lsof. Same at +15 s |
| (4) +10 s second start | exited by itself, **code 0, 0.09 s**; the first stayed alive |
| (5) +15 s picture | window list for pid 16966: one on-screen layer-0 window, id 408, 720×560 (= conf `main`, shown by the second start). `screencapture -x -o -l 408` gave rc 1 "could not create image from window" (no screen-recording permission): **no picture** |
| (6) +20 s SIGTERM | ended by signal 15; no kill needed; `pgrep -fl coagent-app` empty. Q daemon exit 0 |
| (7) made outside Q (listed, nothing removed) | `~/Library/WebKit/coagent-app` (612K), `~/Library/Caches/coagent-app` (8K); `/tmp/org_example_coagent_si.sock` left after SIGTERM |

Nothing was clicked or typed. This seat has no screen view and saw no system dialog; the app's log is empty.

## The drafter's readings
- **R-1:** confirmed. Cargo.toml:3 "byte copy" is stale. Minor (it misleads a reader into thinking the app has no exception).
- **R-2:** confirmed by (A6). Major (FOR FRIDAY 5). The page also ignores `dropped` and does not repeat the notice.
- **R-3:** confirmed. The lane looked in CARGO_HOME/bin only; the kit at `tools/xwin-kit/bin/cargo-xwin` exists. With the kit, (W) reaches Tauri's resource step and fails on `llvm-rc`. Note: the lane's record was incomplete, not wrong about its own run.
- **R-4:** the README runs as written (exit 0). The lane's absolute-path form hid nothing.
- **R-5:** confirmed by M-8 (survives). Note.
- **R-6:** reqwest/hyper are pulled by tauri only under `cfg(any(android, apple-not-macos))` (tauri-2.13.0/Cargo.toml:318). `cargo tree -i reqwest` / `-i hyper` print nothing for aarch64-apple-darwin and x86_64-pc-windows-msvc. The app's source names no network type. Not in the Mac or Windows binary. Note: none.
- **R-7:** of 140 shared package names, 23 differ (R7_lock_diff.txt), e.g. curve25519-dalek 5.0.0 → 5.1.0 and sha2 0.11.1 → 0.11.3. The daemon's direct `=` pins are equal. Note.
- **R-8:** READ at tauri-2.13.0/src/webview/mod.rs:2229-2262: the ACL is checked only if it is a plugin command, there is an app manifest, or the origin is not local. The lane's reading holds. Not run.

## Findings against the lane
No NO GO reason was found (N1-N8 all clear).

| Sev | Where | Finding | Reproduction | Fix in words |
|---|---|---|---|---|
| **Major** | apps/desktop/ui/app.js:157-165 | After a daemon restart the page keeps `after`, so the restarted daemon's lines up to its `last` at the first poll are never shown. There is no restart line, and the old rows vanish. `dropped` is ignored and the notice is not repeated every 20 entries (watch.rs:110, :48, :546-562) | `python3 -B gate_app_shell_tests/src/a6.py a6b` (needs Q/tr/debug built from H) | On a new `start` (after one seen) or `last < after`: show watch's restart text and ask again from 0. Show `dropped`; repeat the notice. Needs a ruling to name `watch::RESTARTED_TEXT` (FC-4). Add a test that restarts the daemon |
| Minor | apps/desktop/Cargo.toml:3 | "a byte copy of the root's" is stale | `diff Q/h/deny.toml Q/h/apps/desktop/deny.toml` | Reword as in (P) |
| Note | README.md:93 | "identifier … only" is wider: the socket name derives from it | `strings` / (X) /tmp listing | Reword as in (P) |
| Note | README.md:42-44 | "while the window is visible" is UNVERIFIED for a hidden Tauri window | (X) did not open the Activity window | The owner's click-through at PACKAGING: hide the window and watch for idle polling |
| Note | as_short_code_is_inert.rs:96-121 | M-8 (`[disabled]` + `!1`) survives | `python3 -B src/mk_mutant.py 8` + the test | Assert from the DOM rule instead: no `.disabled =` / `disabled` assignment in app.js except for the two word buttons, by id |
| Note | tray.rs:125-128, app.js:32, :103-113 | `status` requests (tray hover/click, screen 6, the 120 s verify loop) refresh the daemon's idle clock (engine.rs:1224-1227). Hovering the icon postpones an idle exit | read | Accept as designed, or have the daemon exempt `status` like `activity` (a daemon lane) |
| Note | tauri.conf.json:4; plugin macos.rs:63-73 | The single-instance socket lives in shared `/tmp`, keyed on the placeholder. Any program answering on it makes CoAgent exit 0 silently. SIGTERM leaves it behind (X) | (X) /tmp listing | Choose the real identifier before the first signed build |
| Note | debug build | Tauri enables devtools in debug builds | webview_window.rs:2666 | PACKAGING ships release builds only |
| Note | views.rs:87-91 | Two fallback starts `t<hex>` both map to "", so that restart is invisible | read | Pass `t<hex>` through as well |
| Note | (W) | The Windows build needs `llvm-rc` for tauri-winres | (W) command | PACKAGING adds a resource compiler to the kit |

## Findings against the coordinator's rulings
- **RULINGS 1-9 (lane brief):** confirmed as the code applies them. RULING 3's seven are exactly what is used. RULING 5's CSP is in the conf and the binary. RULING 9's long line works.
- **RULING 3 is short by the restart rule:** see FC-4. Confirmed.
- **FOR FRIDAY 1-12 (lane brief):** point 8 (eight requests) is confirmed. Point 7 (no window) is superseded by this check's (X).
- **ADDENDUM-1:** `-t` is global and takes one value per run. Confirmed.
- **ADDENDUM-2:** `/gen/` is ignored. Confirmed (`gen/` is not in H).
- **ADDENDUM-3:** applied exactly; the card id comment is ordered. Confirmed.
- **ADDENDUM-4:** applied (S). Confirmed.
- **FC-1:** confirmed. M-1 and M-5 as rewritten compile and go red.
- **FC-2:** confirmed. M-4 compiles under `forbid(unsafe_code)` and goes red at :181.
- **FC-3:** confirmed, and (W) shows the next blocker (`llvm-rc`).
- **FC-4:** confirmed by (A6).
- **FC-5:** confirmed. N2 and N5 were applied.
- **New (literal):** section 4 (H)(ii)'s pathspec `'crates/*/tests' 'crates/*/src'` printed 0 lines with git 2.54.0 (the `*` does not match the directory shape as written). Corrected once to `':(glob)crates/*/tests/**' ':(glob)crates/*/src/**'`, which gave 93 hits. A corrected literal, not a stop.
- **New:** the brief's (X)(7) expected identifier-named folders. WebKit and Caches are keyed on the binary name `coagent-app`. A rename of the identifier would not move them; a rename of the binary would.

## For the owner, in plain words
1. When I started the app on this laptop for 20 seconds, pointed at a test copy of CoAgent's program, it started. A second copy stepped aside straight away. While it sat idle it held no connection to the program. In the tests it can only ask for its eight kinds of request (status, invite, join, end, activity, file away the log, and the two verify steps), and never "send".
2. The licence change does what you ruled: the app's own check allows MPL-2.0 and nothing more. The four Mac and Windows checks pass. The product's own list is untouched. The notices file names the same five components the tool finds, and only one of them ends up inside the app.
3. Nobody has clicked through the tray, the screens or the Activity window. Nothing has run on the PC: the Windows check stops early for want of a resource tool. One real gap: after CoAgent's program restarts, the Activity window misses its first new lines and does not say a restart happened.

## What was NOT checked
- A click-through of the tray menu and its items, screens 2-7 and the Activity window.
- The page's eight commands under Tauri's ACL with the empty permission list (READ only).
- The CSP refusing anything at run time.
- The `#activity` fragment surviving.
- `visibilityState` for a hidden window.
- A picture of the window (refused: no screen-recording permission).
- Any run or build on the PC beyond (W). (W) did not get past tauri-winres.
- The root `cargo test --workspace` (FOR FRIDAY 3: Friday runs `scripts/check.sh`).
- The lane's own red-first runs (FOR FRIDAY 10).
- Release or bundled builds, signing, the installer.
- Each closed set's limits:
  - mutants: 8 only
  - sentence sweep: added lines and the listed phrasings only
  - names scan: added files, the BACKLOG append, root Cargo.toml and messages only
  - (H)(ii): one root test run
  - (A6): one restart shape (lines recorded before the first poll)

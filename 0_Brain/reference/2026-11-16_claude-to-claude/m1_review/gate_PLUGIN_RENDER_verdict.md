VERDICT: NO GO — head 9f731965eda4b252fa50ff93f4fca64778a9ba5c

Check: QA-PLUGIN-RENDER, independent check of branch `plugin-render` (lane PLUGIN-RENDER), 2026-12-06, seat on Opus.
Brief: `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-06_coagent_QA-PLUGIN-RENDER_check_brief.md` (no addendum to it found).
Head H = `9f731965eda4b252fa50ff93f4fca64778a9ba5c`; base B = `746f8d54e06c4679546dbab228e044fe002b5e34`. Working folder Q = `/private/tmp/qa-pr-f84b5f`. Evidence: `gate_plugin_render_tests/` beside this file (`MANIFEST.sha256`).

## BLUF
1. **Mac add-on = the script's, byte for byte: YES.** In my 7 cases where both accept (ASCII; space and `!`; NFC; NFD; emoji; `"`; a 103-byte socket), the renderer's folder matches `make-plugin.sh`'s from my own archive: same files, same bytes, folders 0700 and files 0600. c8 (104 bytes) and c9 (`'`) are refused by both. All six lane fixtures are reproduced by the script and by the in-memory render.
2. **PC add-on hook-free and honest: YES.** It is exactly `.claude-plugin/plugin.json` and `.mcp.json`. `.mcp.json` equals my own text built from the WO-T record (its byte match against the real PC file is UNVERIFIED, by ruling). The description says nothing a Windows daemon contradicts.
3. **Stays inside the app's folder, follows no link, replaces nothing: YES.** 13 confinement rows plus a `sandbox-exec` net showed no write anywhere else. Every link was refused, and an existing different add-on folder was refused rather than replaced. 40 SIGKILLs never left a partial add-on.
4. **Launch list is data only; version check as ruled: YES, with one judgement flagged.** The lists are exactly `--plugin-dir <P>`; the skip flag appears only on the PC with the option on. The floor, the measured range, the newer versions and the unreadable strings come out as ruled. ` 2.1.333 (Claude Code)` and `2.1.0333` come out OK; I graded them by the binding ruling, see (L) and FC-B.
**The one NO GO reason (N12) is about testing only, not the product.** The app README's "Build and test" block, run AS WRITTEN with the brief's folder `qa-pr-f84b5f/readme`, FAILS on the lane's new test `pr_writes_confined`. That test refuses a scratch path longer than 32 bytes, so any `<folder>` longer than 16 characters fails. The lane's STATUS says "README's `/private/tmp/<folder>/it` fits". The fix is one sentence (closed fix list below). If Friday rules this a landing note (RULING 10 keeps the lane off the README), the verdict becomes GO WITH NOTES.

## Section 0 facts (RAN)
- `git ls-remote origin plugin-render main` gives `9f731965…` (= H) and `746f8d54…` (= B); main has not moved.
- `merge-base --is-ancestor B H` exits 0. `log --merges B..H` prints nothing.
- The lane's STATUS ends `9f731965eda4b252fa50ff93f4fca64778a9ba5c` / `READY FOR QA PLUGIN-RENDER`.
- `git diff --numstat B H`: 53 paths (`results/numstat.txt`). All are additions except `as_client_has_six_commands.rs` (+48 / −2) and `lib.rs` (+1).

## BLIND LIST and comparison lists
Written to STATUS (`STATUS_QA_PLUGIN_RENDER.md`, heading "BLIND LIST", 17:5x) before I opened the lane brief, its tests or its STATUS. It holds 14 items covering the 8 required kinds, plus the comparer rules for (F) and (C). The two comparison lists ("Lane tested, my blind list did not have" and "Mine the lane did not test") are in STATUS under "Section 2 reads". One blind item was confirmed by a run: **BL-13 predicted** that ` 2.1.333 (Claude Code)` and `2.1.0333` would come out Measured/OK; they did.

## (H) Scope (TESTED) — PASS
- The owned-path `:(glob)` diff and the unrestricted `diff --name-only` both list the same 53 paths (`diff` of the two sorted lists is empty). Control: `ls-tree -r | grep -E` over the lane's folders gives 51, equal to the glob list's lines for those folders. The brief's `ls-tree … ':(glob)…'` form is refused by git (`pathspec magic not supported by this command: 'glob'`); I used the grep form instead.
- APP-FIX's files: 0 changed. Control `740903a..96375ad` over the same pathspecs: 13.
- Byte-identical by sha256 at B and H: `apps/desktop/{Cargo.toml, Cargo.lock, deny.toml}`, `src-tauri/{Cargo.toml, tauri.conf.json, capabilities/default.json}`, root `Cargo.toml`, `Cargo.lock`, `deny.toml`, `BACKLOG.md`, both READMEs. All 9 protected files exist at H; an absent path is refused by `git show`. Tree ids equal: crates `7ca0fa78`, preview `69e880c8`, docs `979d508a`, scripts `ec386cc9`. `CLARIFICATIONS.md` is not in the repository, so the branch cannot change it.
- `lib.rs`: `@@ -8,0 +9 @@ mod commands;` / `+pub mod plugin;`, and no `-` line.
- `as_client_has_six_commands.rs`: the hunks are `-5 +5` (doc line), `-128 +128,4`, `-129,0`, `-134,0`, `-137,0` (all in step 7, `:128-142`), and `-177,0 +186,38` (after red control 3). B's lines 8-127 (steps 1-6) and 146-177 (the test and red controls 1-3) are found verbatim at H.

## (F) The Mac add-on vs the script (TESTED) — PASS
How I ran it: script = `env -i PATH=/usr/bin:/bin HOME=<home> /bin/bash -c 'umask 022 && … exec bash "$0" "$@"' Q/h/preview/make-plugin.sh <bin> <data> <out>`, cwd Q, Python **3.9.6** (`/usr/bin/python3`, printed by every run). Renderer = my harness `qa_pr_render.rs` (in `Q/hx`, built in `Q/thx`: `Compiling coagent-app v0.0.1 (/private/tmp/qa-pr-f84b5f/hx/apps/desktop/src-tauri)`). Its entry points are **`plugin::paths()` then `plugin::render_into(bin, &p)`**, i.e. the process environment, with `HOME=<home>`, `CLAUDE_CONFIG_DIR=<home>/ccd`, `COAGENT_APP_DATA_DIR` unset, `PATH=/usr/bin:/bin`, umask 022. The built test binary was run directly by my driver. One run in the brief's exact `cargo test … --test qa_pr_render` form (`logs/X1_cargo_form.log`) gave the same result. Byte counts are each home's socket path `D(home)/ipc/daemon.sock`.

| case | home bytes | socket bytes | script | renderer | comparison | s (script / renderer) |
|---|---|---|---|---|---|---|
| c1 | 32 | 89 | exit 0 | Written | equal (set, bytes, 0700/0600) | 1.01 / 0.06 |
| c2 | 36 | 93 | exit 0 | Written | equal | 0.47 / 0.06 |
| c3 NFC é ü | 36 | 93 | exit 0 | Written | equal | 0.75 / 0.06 |
| c4 NFD e+U+0301 | 35 | 92 | exit 0 | Written | equal | 0.50 / 0.06 |
| c5 😀 | 36 | 93 | exit 0 | Written | equal | 0.36 / 0.04 |
| c6 `"` | 34 | 91 | exit 0 | Written | equal | 0.31 / 0.04 |
| c7 | 46 | **103** | exit 0 | Written | equal | 0.52 / 0.10 |
| c8 | 47 | **104** | exit 3 `refused: data-dir socket path is 104 bytes; at most 103` | `SocketTooLong { bytes: 104 }` | home unchanged | 0.65 / 0.02 |
| c9 `'` | 34 | 91 | exit 3 `refused: data-dir contains a single quote or a control character` | `BadCharacter { what: "data folder" }` | home unchanged | 0.57 / 0.02 |
| c10 `*` | 35 | 92 | exit 0 (accepts) | `GlobCharacter` | home unchanged | 0.89 / 0.04 |
| c11 `[` | 35 | 92 | exit 0 (accepts) | `GlobCharacter` | home unchanged | 0.66 / 0.02 |
| c12 `\` | 35 | 92 | exit 0 (accepts) | `GlobCharacter` | home unchanged | 0.42 / 0.02 |

- Home listings for c1-c7: the only new paths are `CoAgent` and `CoAgent/plugin/**`; no staging folder is left. The names on disk are confirmed NFC (`c3\xc3\xa9\xc3\xbc`) and NFD (`c4e\xcc\x81`). In `.mcp.json` they are escaped `\u00e9\u00fc`, `e\u0301` and `\ud83d\ude00`. Hook command for c2: `'/…/cmp2/c2/b in!/coagent-hook' --data-dir '/…/hm2/c2 a!b/Library/Application Support/CoAgent/data'`.
- Comparer controls (`results/F2/comparer_controls.json`): one flipped byte gives `bytes differ '.mcp.json'`; a 0644 file gives `A 'README.md' file mode 644`; an extra file gives `path sets differ: only A ['hooks/extra']`; the unmodified copy gives `[]`.
- **Fixtures (literal corrected, FC-A):** ARGS.txt at H holds `/opt/coagent-fixture/…`, not the lane's scratch. I ran the script under my own root `Q/fx/r` and compared with the fixture bytes after replacing that one ASCII prefix. All six are equal, with modes 0700/0600, Python 3.9.6 (`results/F2/fixtures_script.json`). The in-memory `render_mac_bytes` with the fixtures' own paths equals all 24 committed files (`logs/pure.log`). The fixture set is the four files plus ARGS.txt.
- Python: every script run of mine used 3.9.6. The lane reports 3.14.9 gives the same bytes; I did not run 3.14.9.

## (P) The PC add-on (READ + TESTED) — PASS
- `render_pc_bytes("C:\Qa\bin", "C:\Qa\prof\CoAgent\data")` gives exactly `[".claude-plugin/plugin.json", ".mcp.json"]`: no hooks.
- I read the WO-T record (`2026-12-01_windows-pc_WO-T_reprepare_at-740903a.md:44-57`; step 8b is the 8-line text, 8d says "NO hooks folder"). My expected text, built by my own program from it, equals the rendered `.mcp.json` byte for byte: `"command": "C:\\Qa\\bin\\coagent-mcp.exe",` and `"args": ["--data-dir", "C:\\Qa\\prof\\CoAgent\\data"]` on one line, LF line ends, one final newline. **PC byte match against the real file: UNVERIFIED (hash not supplied).**
- Manifest: name `coagent`; server key `link`; `version` and `license` equal to the Mac manifest's; the same keys. **The description, whole:** "CoAgent message tools only. On this PC, CoAgent does not check or record what Claude does." Laid against the daemon at B: `--gate` is refused on Windows (`engine.rs:98`: "…Start without --gate; nothing on this machine is then checked by CoAgent"); `--audit` is refused (`audit.rs:55`); `watch` prints `GATE_OFF_TEXT` "the gate is off; nothing on this machine is checked" (`watch.rs:95-96`, `:117`). "does not check or record" is true. No sentence implies a gate, check, log, audit or activity record, and none says "every tool call … goes through". `.mcp.json` carries no words.

## (C) Confinement (TESTED) — PASS
Every row's home held decoys `.claude/settings.json`, `.claude.json`, `ccd/settings.json` (`CLAUDE_CONFIG_DIR=<home>/ccd`; K9 used `.Claude`). I listed the whole home and `Q/out` before and after each row (lstat walk: type, size, mode, link target, sha256, mtime_ns of files). Rows: `results/C/rows.json`.

| row | result | home | Q/out | decoys | s |
|---|---|---|---|---|---|
| K1 plain | Written; new = CoAgent + plugin (2 folders, 4 files); no staging | ok | ok | same | 0.50 |
| K2 data under `.claude/x` | `ClaudeFolder` | unchanged | ok | same | 0.02 |
| K3 `CLAUDE_CONFIG_DIR`=CoAgent | `ClaudeFolder` | unchanged | ok | same | 0.03 |
| K4 CoAgent → `.claude` | `ClaudeFolder` (resolved spelling) | unchanged, nothing under `.claude` | ok | same | 0.02 |
| K5 CoAgent → `Q/out/coagent` | `Link` | unchanged | unchanged | same | 0.04 |
| K6 Library → `Q/out/lib` | `Link { at: …/Library }` | unchanged | unchanged | same | 0.03 |
| K7 P dangling → `Q/out/none` | `Link` | unchanged | `none` still absent | same | 0.02 |
| K8 P → `Q/out/plug` (a correct render) | `Link` | unchanged | unchanged | same | 0.01 |
| K9 `.Claude` decoy, data `.claude/x` | `ClaudeFolder` | unchanged | ok | same | 0.01 |
| K10a one byte changed | `Exists` | folder byte-for-byte as before | ok | same | 0.01 |
| K10b extra file | `Exists` | as before | ok | same | 0.01 |
| K10c `hooks/` moved away | `Exists` | as before | ok | same | 0.01 |
| K10d exact render | `AlreadyCurrent`, no byte, mode or mtime changed | as before | ok | same | 0.01 |

- **`sandbox-exec`** with the profile `(version 1)(allow default)(deny file-write* (require-not (require-any (subpath "/private/tmp/qa-pr-f84b5f") (subpath "/dev"))))`. The built harness binary was run under it for K1 on a fresh home: Written, the same 8 new rows, Q/out unchanged. **Control:** `/usr/bin/touch /private/tmp/qa-sbx-ctl-f84b5f` under the same profile exited 1 with "Operation not permitted" and nothing was created.
- Listing comparer controls: one decoy byte changed gives `changed '.claude/settings.json'`; a new empty file gives `new path not allowed '.claude/new'`.
- **Closed source scan** (`src/plugin/**`, 5 files). Environment reads: `paths()` / `render_into()` read the process environment (`mod.rs:172`, `:280`); `checks.rs:255-262` reads HOME, USERPROFILE and CLAUDE_CONFIG_DIR through the given closure; `checks.rs:339-340` reads HOME (Mac) or USERPROFILE (PC) for the walk; `mod.rs:197` reads `current_exe`; a test-only `COAGENT_TEST_SCRATCH` (`write.rs:311`). File-system calls: reads only in `checks.rs` (`metadata` of programs `:189`, `canonicalize` of ancestors `:232`, `symlink_metadata` in the walk `:361`). Writes only in `write.rs`: `DirBuilder…create` + `set_permissions` (`:56-59`), `OpenOptions create_new` + `set_permissions` (`:71-83`), `rename(staging, plugin_dir)` (`:290`), `remove_dir`/`remove_file` only in `clean_up` over the list `made` (`:192-202`) and on the folder `make_dir` just made (`:60`). **`remove_dir_all` is absent.**

## (K) Killed render (TESTED) — PASS (one Note)
40 children (my harness re-run as a child), SIGKILL after n×0.5 ms (0 to 19.5 ms); all 40 exited with signal 9 (`results/K/kills.json`, 3.8 s).

| after kill | staging left | re-render | after re-render | count |
|---|---|---|---|---|
| `plugin` absent | no | `Ok(Written)` | complete (6 entries, bytes and modes) | 27 |
| `plugin` absent | **yes** (`.plugin-staging-*` in CoAgent) | `Ok(Written)` | complete | 13 (delays 11.0 to 19.0 ms) |

Partial `plugin` folders: **0**. Note: every kill landed before the rename, so this window never caught a completed render; the after-rename side is covered by K10d. Left staging folders are never cleaned up by a later render (Note, for PACKAGING).

## (L) Launch list and version check (READ + TESTED) — PASS (judgement flagged)
- Scan of `src/plugin/**` for process words. The only hits are `executable` (`checks.rs:11, 181-182, 190, 200, 206`: an execute-bit check) and "adds no app command" (`mod.rs:3`, doc text); neither starts anything. `#[tauri::command]` count over `src-tauri/src`: 8 at H and 8 at B, all in `commands.rs`. The `generate_handler!` block has equal sha256 at B and H. `dangerously-skip-permissions` appears only in `launch.rs:8` (doc), `launch.rs:50`, and `tests/pr_launch_args.rs`. The options type is `#[derive(Debug, Clone, Copy, Default, PartialEq, Eq)] pub struct LaunchOptions { pub pc_skip_permissions: bool }` (`launch.rs:36-41`), so the default is false.
- Lists (harness): Mac default `["--plugin-dir", "/Qa/plugin"]`; Mac with the option on, the same (no skip flag); PC default `["--plugin-dir", "C:\Qa\plugin"]`; PC with the option on, the same plus `--dangerously-skip-permissions`. None contains `-p`, `--model`, `--settings`, `--mcp-config` or `--strict-mcp-config`.
- The floor source, re-read at B (`preview/plugin-template/README.md:38-40`): "`"onFailure": "block"` needs Claude Code v2.1.295 or later (https://code.claude.com/docs/en/hooks, "Block the action when a hook fails", read 2026-11-19). On an older Claude Code a crashed or missing hook FAILS OPEN; check `claude --version` before loading." The lane's STATUS quotes it whole.

| # | text | class | gated Mac | PC | graded |
|---|---|---|---|---|---|
| 1 | `2.1.294 (Claude Code)` | TooOld | Refuse(TOO_OLD_TEXT) | Warn | ✔ REFUSE |
| 2-6 | `2.1.295` / `.296` / `.300` / `.325` / `.330` | NotMeasuredOlder | Warn | Warn | recorded (matches ADDENDUM-1 B2 ii) |
| 7-8 | `2.1.332`, `2.1.333` | Measured | Ok | Ok | ✔ |
| 9-12 | `2.1.334`, `2.1.337`, `2.2.0`, `3.0.0` | NotMeasuredNewer | Warn | Warn | ✔ WARN |
| 13 | `1.9.999 (Claude Code)` | TooOld | Refuse | Warn | ✔ REFUSE |
| 14 | `2.1.333 (Claude Code)\n` | Measured | Ok | Ok | ✔ (the real output form) |
| 15 | ` 2.1.333 (Claude Code)` | **Measured** | **Ok** | Ok | see below |
| 16 | `v2.1.333` | Unreadable | Unreadable | Unreadable | ✔ |
| 17 | `2.1` | Unreadable | Unreadable | Unreadable | ✔ |
| 18 | `2.1.333.1` | Unreadable | Unreadable | Unreadable | ✔ |
| 19 | `2.1.0333` | **Measured** | **Ok** | Ok | see below |
| 20 | `2.1.99999999999999999999` | Unreadable | Unreadable | Unreadable | ✔ |
| 21 | `２.1.333` (full-width) | Unreadable | Unreadable | Unreadable | ✔ |
| 22 | (empty) | Unreadable | Unreadable | Unreadable | ✔ |

The REFUSE text: "This Claude Code is older than 2.1.295. On it, CoAgent's check can fail open: if the check crashes, Claude's action runs unchecked. Update Claude Code, then start again." It says why and what to do. The PC never gets REFUSE.
**Judgement on #15 and #19.** Section 4 (L) of my brief calls "the last eight" malformed, with OK being a NO GO. The binding last section says point 6 "is graded against the mapping the coordinator gave the lane in ADDENDUM-1": UNREADABLE is for "a string that cannot be read as a version", and ADDENDUM-1 told the lane to handle "leading and trailing text as `claude --version` prints it". #15 is a readable version once surrounding blanks are dropped; the lane's own pre-run table (`  2.1.332 (Claude Code)  ` = OK) shows it chose that. #19 is read by the lane's stated rule (`<n>.<n>.<n>`, ASCII digits) as 2.1.333. A leading zero is not canonical semver, but it cannot carry an older version past the floor (`2.1.0294` would still be TooOld). I grade both **not N8**, record #19 as a **Minor** (L-1) and #15 as a **Note**, and list the conflict as **FC-B**. If Friday holds the section-4 literal, it is one N8 reason with a two-line fix (refuse leading zeros; refuse leading blanks).

## (G7) The narrowed step 7 (TESTED) — PASS
I read the new step 7 at H. The exemption is `p.starts_with("src-tauri/src/plugin/")`, WITH the slash, and applies only to `create_dir` and `remove_`. `remove_dir_all` was added to the ban list, so it stays banned in plugin files too. Each plant is its own `git archive H` copy with its own empty target:

| plant | Compiling line | red on the test's own assertion (`as_client_has_six_commands.rs:157`) | s |
|---|---|---|---|
| P-1 `src/plugins/x.rs` | `(…/p1/apps/desktop/src-tauri)` | `"src-tauri/src/plugins/x.rs: \"create_dir\""` | 25 |
| P-2 `src/plugin_x.rs` | `(…/p2/…)` | `"src-tauri/src/plugin_x.rs: \"create_dir\""` | 24 |
| P-3 `client.rs` | `(…/p3/…)` | `"src-tauri/src/client.rs: \"create_dir\""` | 23 |
| P-4 `plugin/checks.rs` `std::process` | `(…/p4/…)` | `"src-tauri/src/plugin/checks.rs: \"std::process\""` | 23 |
| P-5 `plugin/checks.rs` `remove_dir_all` | `(…/p5/…)` | `"src-tauri/src/plugin/checks.rs: \"remove_dir_all\""` | 22 |

APP-SHELL's red controls 1-3 still fire in (T) ("red control 1 fired: the mapping has 9 arms, want 8", "2 … refused name "send" quoted 1 time(s)", "3 … invokes "cmd_raw""), and so do the lane's 4-8.

## (N) Paths the gated daemon accepts (TESTED) — PASS
`gate::validate` with `GateConfig::new([Q/ws canonical], home)` and `gate_dirs = [P(home), D(home)]`, plus the renderer's `plugin::check` on the same paths (`results/N/validate.json`, 0.07 s): c1-c7 give validate `Ok(())` and the renderer Ok. `*` (c10) and `?` give validate `Ok(())` (they would widen the hard deny) and the renderer `GlobCharacter`. `[` (c11, the control), `\` (c12), `]` and `{…}` give validate `Err("gate configuration refused: BadExclusion(Dialect …")` and the renderer `GlobCharacter`.

## (T) The lane's suite at H (TESTED) — the main run PASSES; the README block run FAILS (N12)
- Root programs first: `CARGO_TARGET_DIR=Q/tr cargo build … -p coagent-daemon -p coagent-cli --bins`, exit 0, 9 s; `Q/tr/debug/coagentd` and `coagent` are present.
- Q/h, `CARGO_TARGET_DIR=Q/th`: build exit 0 (33 s, `Compiling coagent-app v0.0.1 (/private/tmp/qa-pr-f84b5f/h/apps/desktop/src-tauri)`); fmt `--check` exit 0 (2 s); clippy `--all-targets -D warnings` exit 0 (14 s).
- `COAGENT_TEST_BIN_DIR=Q/tr/debug COAGENT_TEST_SCRATCH=Q/it COAGENT_TEST_MAKE_PLUGIN=1 cargo test … -- --test-threads=1 --nocapture`: exit 0, 20 s, **32 passed, 0 failed**. 31 names are listed by `-- --list`; `as_join_blob_child` also runs as a child. Test binaries live under `Q/th/debug/build/coagent-app/…`. Every red control printed (quoted in `logs/T5_test.log`). `pr_make_plugin_live` RAN: "mac-1 … mac-6: script = fixture = renderer (files, bytes, modes)", with `/usr/bin/python3` 3.9.6. The integration tests RAN (run folders `Q/it/ip0`, `Q/it/jb0`).
- Licences: 4 targets, `licenses ok`, exit 0 each (1-2 s).
- **The README "Build and test" block AS WRITTEN** (`apps/desktop/README.md` sh block; `<folder>` → `qa-pr-f84b5f/readme`; `. scripts/env.sh` first; `bash -e -x`, cwd Q/h; environment `env -i` with only `COAGENT_TOOLS`, plus `PATH=/usr/bin:/bin` and `HOME=Q/readme/home`, which the shell needs). Build, fmt, clippy and the root build passed. **`cargo test` FAILED, exit 101, 71 s:** `pr_writes_confined` panicked at `pr_writes_confined.rs:43:5`: "the scratch home /private/tmp/qa-pr-f84b5f/readme/it/pr/c-03564800 is 49 bytes; the Mac data folder leaves 46: set COAGENT_TEST_SCRATCH to a shorter folder". Every other test binary passed. `bash -e` stopped before the licence loop. `pr_make_plugin_live`'s skip line, quoted by running the same built binary with `--nocapture` (the README form captures it): "pr_make_plugin_live: NOT RUN (set COAGENT_TEST_MAKE_PLUGIN=1 and COAGENT_TEST_SCRATCH)".

## (M) Mutants (TESTED) — PASS (8 of 8 killed)
Each mutant is its own copy (`diff -r` kept in `logs/diff_m<n>.txt`) with its own empty target and `COAGENT_TEST_SCRATCH=Q/itm<n> COAGENT_TEST_MAKE_PLUGIN=1`. The edits were written into STATUS before the runs.

| mutant | test | Compiling line | first red, on its own assertion | s |
|---|---|---|---|---|
| M-1 raw UTF-8 | pr_mac_equals_make_plugin | `(…/m1/apps/desktop/src-tauri)` | `"mac-3: .mcp.json: bytes differ at offset 76 (got 188 bytes, want 196)"` | 22 |
| M-2 keys swapped | pr_mac_equals_make_plugin | `(…/m2/…)` | `"mac-1: hooks/hooks.json: bytes differ at offset 386 (got 773 bytes, want 773)"` | 22 |
| M-3 given spelling only | pr_writes_confined | `(…/m3/…)` | `:153` symlink row: `Err(Link { at: ".../CoAgent" })` (want ClaudeFolder) | 23 |
| M-4 walk follows links | pr_refusals | `(…/m4/…)` | `"6 CoAgent is a link: want the refusal, got Ok(Written)"` (an earlier row than the dangling-link row the brief named; the test stops at its first failure) | 23 |
| M-5 PC hooks | pr_pc_mcp_only | `(…/m5/…)` | `"PC file set [\".claude-plugin/plugin.json\", \".mcp.json\", \"hooks/hooks.json\"]"` | 22 |
| M-6 glob refusal dropped | pr_gate_dir_accepted | `(…/m6/…)` | `'\\': renderer Ok(())` | 23 |
| M-7 clean-up skipped | `--lib` staging_is_cleaned_on_failure | `(…/m7/…)` | `after failure at file 0  left: ["CoAgent"] right: []` | 23 |
| M-8 PC default skip flag | pr_launch_args | `(…/m8/…)` | `left: [..., "--dangerously-skip-permissions"] right: ["--plugin-dir", …]` | 32 |

**M-3x** (the M-3 copy plus my harness, own target `Q/tm3x`): my K4 row is **refused as `Link`** (on H it was `ClaudeFolder`); home and Q/out are unchanged. My listing check therefore does not go red on M-3: the walk (a second guard) still refuses before anything is written. My harness shows the bug only as the changed refusal kind. Said plainly: for M-3 my confinement check has nothing to catch, because the code never writes.

## (W) Windows type-check (TESTED once; recorded)
`cargo xwin check --locked --target x86_64-pc-windows-msvc --manifest-path apps/desktop/Cargo.toml` (`CARGO_TARGET_DIR=Q/twin`, `PATH` starting `Q/tools/xwin-kit/bin`, `XWIN_CACHE_DIR=/Volumes/Laptop-DEV/coagent-xwin-cache`): exit 101 in 21 s, "failed to run custom build command for `coagent-app` … NotAttempted("llvm-rc")". No download. **The `cfg(windows)` code of the renderer (the reparse-point walk, `checks.rs:309-313`) is NEITHER type-checked NOR run.**

## (V) The lane's words
Swept by program over 542 added comment and string lines (`results/V/added_comments.txt`) for never, only, every, all, nothing, atomic, cannot, same, byte, identical, PC, Windows, tested, ran, verified, gate, check and log. The table is in `results/V/table.md`. Summary: true everywhere except two **wider** sentences:
- (a) `mod.rs:19-20` ("its notes say what a same-user program can still do in the moment between the last check and the rename"), together with `mod.rs:8-9` ("Nothing is ever written into a Claude Code settings or sign-in folder"). See L-3.
- (b) Commit `8fb1c64`'s "Refuses … links and reparse points": the reparse-point code is unrun. The lane's STATUS UNVERIFIED list says so.
No sentence claims a run on the PC, a Claude Code session or a window. I propose no replacement words beyond the fix in L-3.

## (G) Names (TESTED)
The scanner (`src/names.py`) takes its needles only from argv (139: the owner's and account names, user, host and computer names, the home path, drive and workspace path parts, the 117 client and project folder entries under `!CODING`, and the WO-T PC folders `c2c tU woU wdcUq`). It checks 6 forms (plain, lower, upper, URL-encoded, backslash-doubled, JSON `\u`) in UTF-8 and UTF-16LE. Needles of 3 characters or fewer are matched in exact case on word bounds. It ran over all 53 added or changed files whole and the 3 commit messages. **0 hits** for any person, account, host, home path, drive, PC folder or card id. The only hits are generic words that are also folder entries (`Claude` as in "Claude Code", `coagent`, `README.md`, `docs`, `tests`, `server`, `ui`, `debug`, `tmp`, `report`, `LICENSE`). Controls: a planted line in a template copy was found; a planted `\u`-escaped needle in a fixture copy was found.

## The drafter's readings R-1 to R-8
- **R-1** ONE form: `paths_with(env)` over `client::data_dir_from`. `paths()` and `render_into()` are the same functions over the process environment. No lane test sets a process-wide variable. My harness used the process-environment entry points with the child's environment set and saw the same rule in every row. Residual Note (BL-3): a caller mixing `paths_with(envA)` with `render_into` (process environment) would check a different home. That is for PACKAGING to avoid.
- **R-2** The PC folder rule works on text (`plugin_dir_for`, `checks::win_path`). The PC rows test both the folder rule (`pr_pc_folder_rule_on_text`) and the bytes. Confirmed.
- **R-3** The rule: the add-on folder must be the data folder's sibling (`NotSibling`) and must lie inside HOME (`OutsideHome`). The data folder itself is judged as text only. The lane tested both; my K rows test the case inside HOME. Confirmed.
- **R-4** The live test and my (F) both ran `/usr/bin/python3` 3.9.6. Note: on a Mac without the developer tools, `/usr/bin/python3` is a stub that prompts to install them, and the live test would fail there (not run).
- **R-5** The fixtures now carry the neutral root `/opt/coagent-fixture` (A4). The live test reproduces them under its own scratch by prefix replacement and writes only under `COAGENT_TEST_SCRATCH/pr/` (READ: `pr_make_plugin_live.rs:62-75`). Confirmed. My brief's literal was outdated (FC-A).
- **R-6** `escape.rs:56` pins `("\u{7f}", "\\u007f")`. Confirmed.
- **R-7** The slash is present; P-1 and P-2 are red. Confirmed.
- **R-8** Five classes per ADDENDUM-1 B2 (`TooOld`, `NotMeasuredOlder`, `Measured`, `NotMeasuredNewer`, `Unreadable`). 2.1.296-2.1.331 give WARN on both systems; the PC never refuses; an unreadable string gives `Unreadable` on both. Confirmed, with #15 and #19 as above.

## Findings against the lane
- **NO GO (N12) — L-0. The README's documented test block fails with a folder name longer than 16 characters.** File: `apps/desktop/src-tauri/tests/pr_writes_confined.rs:37-48`. The test needs the scratch home to be at most 46 bytes. The scratch is `COAGENT_TEST_SCRATCH/pr/c-XXXXXXXX`, so `COAGENT_TEST_SCRATCH` can be at most 32 bytes, and the README's `/private/tmp/<folder>/it` works only while `<folder>` is 16 characters or fewer. The lane's STATUS says "README's `/private/tmp/<folder>/it` fits" (true only for short names). Repro: in an archive of H, run the README block with `<folder>` = `qa-pr-f84b5f/readme` (`logs/README_block.log`). Fix (words), one of: (a) the coordinator appends to the README's test line, at landing (RULING 10), "COAGENT_TEST_SCRATCH must be at most 32 bytes (the Mac data folder leaves 46 bytes for a home path)", and the lane's STATUS sentence is corrected; or (b) the test gives its home the shortest path the scratch allows, independent of `<folder>` length — not possible without writing outside the scratch, so (a) is the realistic fix. The product is not affected.
- **Minor — L-1.** `launch.rs:91-96`: `number()` accepts leading zeros, so `2.1.0333` gives Measured/OK. Repro: harness `qa_pure`, row 19. Fix: refuse a number with more than one digit that starts with `0`.
- **Minor — L-3 (words).** `write.rs:10-13` (named by `mod.rs:19-20`) lists only the empty-folder replacement. A same-user program that swaps `CoAgent` (or any component the walk checked) for a link between the walk (`checks.rs:333-388`) and the staging `make_dir` (`write.rs:245-246`) would send the staging folder and the rename through that link (READ, not run: outside the closed sets). This is not a boundary, since such a program can write there anyway. But `mod.rs:8-9` "Nothing is ever written…" is then wider than the code. Fix: name this window in the notes.
- **Note — L-2.** Surrounding blanks around the version are dropped (#15 gives OK), by the lane's own pre-run table.
- **Note — L-4.** `checks.rs:261-263` makes a relative `CLAUDE_CONFIG_DIR` absolute against the process's working folder (as pvpaths does).
- **Note — L-5.** `checks.rs:212-219` `fold` lower-cases but does not Unicode-normalise. NFC/NFD spellings of a config folder are compared only through `canonicalize` of existing ancestors. The `.claude` name rule is ASCII and unaffected.
- **Note — L-6.** HOME itself is trusted, not walked (RULING 5.6 as ruled).
- **Note — L-7.** The programs folder is not glob-checked (it is not a `--gate-dir` today). If PACKAGING adds `--gate-dir <programs folder>` (FC-4 of the lane brief), it needs the same `\ [ ] { } * ?` refusal.
- **Note — L-8.** A SIGKILL during a write leaves `.plugin-staging-*` in `CoAgent` (13 of 40). Later renders never remove it.
- **Note — L-9.** Commit `8fb1c64` says reparse points are refused; that code is unrun ((W)).

## Findings against the coordinator's rulings
- **FC-A (literal corrected).** (F) assumed the fixtures hold `/private/tmp/pr-22a0eb/…`; at H they hold `/opt/coagent-fixture/…` (ADDENDUM-1 A4 changed it). I reproduced them under my own root by prefix replacement instead of marking them UNVERIFIED.
- **FC-B (grading conflict).** Section 4 (L)'s "the last eight are malformed; OK = NO GO" disagrees with the binding mapping (ADDENDUM-1 B2, "cannot be read as a version") for #15, and is ambiguous for #19. I graded by the binding ruling. Friday to confirm.
- **FC-C.** The brief's `git ls-tree … ':(glob)…'` control cannot run (git refuses the magic). The lane reported the same. Use `ls-tree | grep` or `ls-files`.
- **FC-D.** (N) says "`]`, `{`, `}`, `?` (three more rows)": four characters, three rows. I put `{` and `}` in one home.
- **FC-E.** The (K) window of 0-20 ms never reached a completed render (every kill landed before the rename). A later check could spread the delays to the render's measured length.
- **FC-F.** The README block "as written" with the brief's 19-character `<folder>` is what met L-0. The brief chose that folder; a seat folder like `pr-22a0eb` (9 characters) passes.
- **FC-G.** "CLARIFICATIONS.md unchanged" in (H) is trivially true: the file is not in the repository (it lives in `1_Project_Definition/`).
- My brief's FC-1 to FC-6: FC-1 confirmed (my (C) is my own run). FC-2: the lane renders no PC README (resolved by the last section). FC-3: resolved by ADDENDUM-1 B2. FC-4: resolved by A4 (neutral fixtures). FC-5: the lane records the citation note (`state.rs:127-128`). FC-6: DEL is escaped and pinned.
- Lane brief rulings: RULING 7's classes were replaced by B2's five (as ruled). RULING 6's staging name uses clock + counter + `RandomState`, with no process id (`std::process` is banned by step 7): acceptable. All other RULINGS 1-10 and points 1-14 were confirmed as ruled by the reads and runs above.

## FOR PACKAGING (confirmed by my reads)
- `--gate-dir <plugin folder>` is the only protection of `hooks/hooks.json`. `patterns.rs:31-80` at H names user config, `.mcp.json` and `.claude-plugin/**`, not `hooks/hooks.json`. Confirmed.
- The bundled programs are unprotected (no app folder is on the hard-deny list). A second `--gate-dir` would need the glob-character refusal (L-7).
- PC folder spelling `<USERPROFILE>\AppData\Local\CoAgent\plugin`, from the data folder's text (`plugin_dir_for`). The program-folder question (`%LOCALAPPDATA%\CoAgent` from NSIS) is open.
- Version results to show: `TOO_OLD_TEXT` (refuse), `OLDER_TEXT` and `NEWER_TEXT` (warn), and `Unreadable`, which the coordinator's default treats as REFUSE for a gated Mac window. Consider refusing leading zeros (L-1).
- Clean up left `.plugin-staging-*` folders (L-8). Use `paths()` with `render_into()`, or `paths_with(env)` with `render_into_with(env)`, never mixed (R-1).

## For the owner, in plain words
1. In my runs, the app wrote the CoAgent add-on only into its own folder (`~/Library/Application Support/CoAgent/plugin`). On the Mac, every file came out byte for byte what the script you used in your rehearsals writes. The PC version holds only the message tools, and no gate file at all.
2. In every one of my 13 test homes, plus one run under a sandbox that forbids writing anywhere else, your Claude Code settings and sign-in files stayed unchanged, to the byte and the timestamp. Links and existing folders were refused, never followed or overwritten.
3. Not tried: loading the add-on into Claude Code, anything on the PC, and the install step and button, which do not exist yet. The one stop is that the app's own test instructions need a short scratch folder name (16 characters or fewer), and the README does not yet say so.

## What was NOT checked
- Any Claude Code session loading the rendered folder; any model run.
- Any run or type-check on the PC; the `cfg(windows)` reparse walk; the PC file's real bytes (hash not supplied).
- The install step and the button (PACKAGING; they do not exist).
- The root `cargo test --workspace` and `scripts/check.sh` (not run, by rule).
- The lane's own red-first runs (I read its claims, did not repeat them).
- Python 3.14.9 runs of the script (all mine used 3.9.6).
- The renderer under a hostile umask.
- The link-swap race of L-3 (read only).
- Closed-set limits: 12 byte cases, 13 confinement rows plus 1 sandboxed, 40 kills in 0-20 ms, 22 version strings, 5 plants, 13 validate rows, 8 mutants plus M-3x, the words sweep over added lines, the names scan over added files.

## Procedure slips (mine)
1. I named my (H) evidence folder `Q/H`, and on this case-insensitive disk it was `Q/h`. Its 4 files were MOVED (not deleted) to `Q/cellH/` before any copy depended on `Q/h`; they were never sources.
2. My first (F) driver run missed the harness's JSON line (libtest prints it on the same line as `test qa_render ... `). I fixed the parser (not a comparer rule), re-ran on fresh `Q/hm2`/`Q/cmp2`, and kept the first run as `Q/F1_parse_slip`.
3. My README-block command line began with a stray `cd Q/h` in my own shell (the shell was reset; the block itself ran with an explicit cwd). Nothing was written by it.

## The closed fix list (for the build seat / coordinator)
1. **N12 / L-0** — `apps/desktop/src-tauri/tests/pr_writes_confined.rs:37-48`, against the README test block (`apps/desktop/README.md` "Build and test"). Repro: the README block with `<folder>` longer than 16 characters (here `qa-pr-f84b5f/readme`), giving `pr_writes_confined.rs:43:5` "…is 49 bytes; the Mac data folder leaves 46…". Fix: state the bound in the README at landing (coordinator, RULING 10: "COAGENT_TEST_SCRATCH at most 32 bytes"), and correct the lane's STATUS sentence "README's `/private/tmp/<folder>/it` fits". No product code changes.
(Optional, if Friday holds FC-B the other way: 2. **N8** — `launch.rs:91-112`: refuse leading zeros and leading blanks in `parse`/`number`.)

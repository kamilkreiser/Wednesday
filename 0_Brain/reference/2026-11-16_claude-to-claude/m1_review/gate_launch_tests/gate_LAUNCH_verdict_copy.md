VERDICT: NO GO — head 68cd610ac1a5d54547917e7d088d26eca4047061

Seat QA-LAUNCH-2, the one independent check of lane LAUNCH (CoAgent). Brief: `<bd>/2026-12-08_coagent_QA-LAUNCH-2_check_brief.md`; binding: its RULED section and the AFTER-BLIND file's RULED section. `H` = `68cd610ac1a5d54547917e7d088d26eca4047061`, `M` = `3266ab971e28b7827e26e761f420d412b02b1a5c`, `Q` = `/private/tmp/ql2-68cd610`. Evidence: `<rev>/gate_launch_tests/` (`MANIFEST.sha256` last). Started 2026-12-08 00:21:35 AEDT.

## BLUF
1. **NO GO, for words only (N13, two items, a closed fix list below).** No product behaviour in section 4's closed sets failed: every refused start opened nothing and wrote nothing; every hostile path reached the program byte for byte; no listed variable in the closed sets reached a window; the launch file is rewritten, never followed, and (P) shows the gate DENIES a write to it; all 13 mutants and all 10 plants are red on their own assertions; the suite passes from a clean clone (57 / 86 / 0).
2. **N13-a:** the lane's docs, its MAC_REMOVE comment (which is written into every launch file), the commit `2358d33` and its STATUS say "every `ANTHROPIC_*` variable" is removed on the Mac. A variable whose name begins `ANTHROPIC_` and holds a newline reaches the window (extra row x2; one-command reproduction below). Claude Code cannot read such a name, so it is no sign-in leak. But the sentence is false. Fix: the words, or the file refuses such a name.
3. **N13-b:** `launch/mod.rs:16-17` says "nothing is removed" (the stale `.new` IS removed, `mod.rs:577`, row L6), and `ui/claude.js:2` says the check runs "never on page load" (it runs on load when the page is at `#start-claude`, `claude.js:58-65`).
4. A Major: row x2 itself. It is outside (E)'s closed set, so it is reported, not counted as N5. Read strictly, RULED 3 ("ANY name beginning `ANTHROPIC_`") would make it N5; I say so for the coordinator. Minors: "Ready to start." shown under a blocked check; "is not a folder that exists" shown for a link or a control character; the work folder swapped for a link after the check (SX) gives a window whose real folder is not the gate's `--workspace`; a Start press asks the program twice.
5. (R), the one real launch: NOT RUN (ADDENDUM-2_cell-R-not-run). The owner was not reached in the night, and my R1 harness ended at its own 6-hour wait limit with nothing started. **The lane does not land before one real launch has been observed in a later check at the head that lands, made only after the owner was told on the board that day and is at the Mac.**

## Section 0 facts (all as the brief gives them)
- `ls-remote origin launch main`: `68cd610…` (= H), `3266ab9…` (= M).
- `merge-base --is-ancestor M H`: exit 0. Merges in `M..H`: `68cd610 50fb78d 3266ab9` and `8349839 2358d33 3f800cd`. Each second parent is an ancestor of `M` (exit 0 each).
- The lane STATUS's last two non-empty lines: `68cd610ac1a5d54547917e7d088d26eca4047061` / `READY FOR QA LAUNCH`.
- `diff --name-only M H | wc -l` = 30. Numstat: `00_numstat.txt`.
- LaunchAgents record 0: `44ff8f74714df2fae8cfc80e1fa2b5b7bea507b62ec2ef744c6e4c4d5e28e590`.
- Python for every stand-in and script: `/usr/bin/python3` (the Xcode 3.9.6 shim). The shim adds six variables to every child (`CPATH`, `LC_CTYPE`, `LIBRARY_PATH`, `MANPATH`, `SDKROOT`, `__CF_USER_TEXT_ENCODING`; control: the same six under `env -i`). The comparers ignore exactly these six.
- Socket bounds, computed before the first run (`Q` = 24 bytes): every `Q/hm/<n>` home with n ≤ 11 bytes gives at most 96 bytes (bound 103). Produced: f1 87, kmeasure 93, `a b!` 89, 11-byte name 96; (R) `Q/L/h` 85. `COAGENT_TEST_SCRATCH` `Q/it` is 27 bytes (bound 32).

## The blind list and the comparisons
The BLIND LIST (BL-1 … BL-18 and the comparer rules) is in STATUS, written `Tue 8 Dec 2026 00:24:22 AEDT`. The AFTER-BLIND was opened `Tue 8 Dec 2026 00:24:23 AEDT`. The list is copied whole in `STATUS_QA_LAUNCH_copy_*.md` in the evidence folder.

**Lane tests my blind list did not have:**
- `ln_addon_state`'s tie to `render_into_with`;
- `ln_verdict_table`'s by-address tie of the shown texts;
- `ln_find_pc`'s search 2 and the rows that skip `Path` entries;
- `ln_mac_start_standin`'s `CLAUDE_CONFIG_DIR` = CoAgent refusal;
- `ln_program_state`'s source rule;
- `ln_check_states`' every part state with the others OK;
- `ln_no_skip_option` banning `env_remove`;
- `ln_version_run` pinning the 10 s bound.

**My items the lane did not test:**
- BL-5: an `ANTHROPIC_` NAME holding a newline (row x2: it reaches the window);
- BL-4: re-pointing place 1 between a check and a start (V1b/V1c: the start re-runs `--version` on the new target and launches it; with 2.1.294 it is refused);
- BL-9: a live gate decision for a write of `F(home)` (P: deny);
- BL-12: a swap to a link between the check and the `cd` (SX);
- BL-13: what a check press does to the service (PG);
- BL-15: nothing drives the tray item;
- BL-3: `PATHEXT` order (W12);
- BL-8: `L(home)` 0755 (L7), a killed write (K);
- BL-10: a second write net, and decoys in every row (C);
- BL-2: hostile HOME names (H1-H7);
- BL-18: the V7 sleeper's fate;
- BL-11: claude.js on page load;
- (R).

## (H) Scope — TESTED; PASS (N11 not triggered)
- The owned-path filter over `diff --name-only M H` printed nothing (grep exit 1). Its control, the same list plus `apps/desktop/ui/app.js`, printed that path.
- 63 NOT-this-lane paths: object ids equal at `M` and `H`, 0 differing. The absent-path control was refused (exit 1).
- `lib.rs`: exactly 3 `+` lines and no `-` (`pub mod launch;` after `mod commands;`; the two names at the end of `generate_handler!`).
- `commands.rs`: 26 added, 0 removed; `M`'s 178 lines = `H`'s first 178 (cmp 0). The two new functions take only `State<'_, Service>`.
- `tray.rs`: the `start_session` arm is byte-equal at `M` and `H` (cmp 0); the one-byte control differs.
- `index.html`: the four expected hunks; `disabled` added 0 times.
- The three pinned tests: additions per RULINGS 11, 12 and ADDENDUM-2 R2 only. Every base `mutate(…)` block, step and red control of `M` was found verbatim (`logs/cell_H_*.log`).

## (F) Which `claude` is found — TESTED; PASS (N8 not triggered)
Mac: 11 rows, graded against RULING 1's table as ruled; each row's chosen program, shown lines and plan are in the table below.
- F1-F5: not found, with each place's reason.
- F6: the link out of the home folder is taken, "(outside your home folder)".
- F7: place 1 is taken; only place 1's stand-in ran `--version`.
- F8: one target, taken once; the other shown as "Also found (same program)".
- F9: the canonical `versions/9.9.9`.
- F10: place 4, and the `.claude` listing is unchanged by check and start.
- F11: the plan runs place 1's canonical program.
- READ: the place list and its order (`find_mac.rs`); production passes the real `/opt/homebrew/bin` and `/usr/local/bin` places; no `PATH` is read for the search.

PC: 12 rows (W1-W12) through the pure finder (`rows/pc/result.json`), graded against RULING 2.
- W1, W4, W10: npm's launcher is resolved to its `bin\claude.exe`; the desktop copy appears under "Also found".
- W2: the desktop copy earlier on `Path` is taken.
- W3: the `.exe`.
- W5-W9: the launcher is refused with its reason, and the desktop copy is used.
- W11: not found.
- W12: `.bat`, `.ps1`, `.com` and the extensionless `claude` are never taken.
- The chosen extension is `.exe` in every row.

## (V) The version run — TESTED; PASS (N7, N8 not triggered)
Mac, graded by running:
- V1 starts.
- V2 and V3 start, with the tested-range warning.
- V4 (2.1.294) is blocked (TooOld). V5, V6, V8, V9 and V10 are blocked as unreadable.
- V7: bound at 10 s (row 20.4 s for check plus start), and the sleeper was gone afterwards (`pgrep` empty).

PC column, through the mapping with `Os::Windows`: all ten start; TooOld and Unreadable carry their warning texts. This is as RULING 6 is ruled.

The program checked is the program launched:
- V1b: after a check, place 1 was re-pointed to `claude-b`. The start's own version run ran `claude-b`, and the window ran `claude-b`.
- V1c: with `claude-b` printing 2.1.294, the start was refused and fake-open was not called.

Version runs carried none of (E)'s names; their `PATH` is `<place folder>:/usr/bin:/bin:/usr/sbin:/sbin`.

Notes:
- (N-1) The version run's working folder is the app's own working folder.
- (N-2, extra row v9t, outside the closed set) A mode-0700 text file WITHOUT `#!` at place 1 is run by `/bin/sh` (the ENOEXEC fallback) in the version run and in the window: its "version" was accepted, the start was made, and its `touch` ran. The owner's own place 1 is his to trust; this is recorded, not graded.

## (B) The five parts and the re-check — TESTED; PASS (N6 not triggered)
- B1 opens.
- B2-B15 are refused: fake-open is never called and `F(home)` is never written. B15 (my own `coagentd`) is refused with the not-ours line.
- READ: `cmd_start_claude` takes nothing from the page and runs the whole check again (`launch::start_with` → `gather`); `ui/claude.js` invokes only `cmd_claude_check` and `cmd_start_claude`, with no arguments.

Minor words (shown texts, outside RULED 3's set):
- The Plan part shows "Ready to start." (`launch/mod.rs:446`) while the Add-on or Program part is blocked (B2-B8, B15, G1, G3-G5; `ready` false).
- The Work-folder part says "is not a folder that exists" (`mod.rs:337`) for a link to a real folder (B11) and for control characters (B12).

## (S) The settings through main's one reader — TESTED + READ; PASS (N16 not triggered)
- Every refusal reads exactly "CoAgent's settings could not be read: " + main's `SettingsError` Display (built by program at `M`) + ".".
- S2 shows the screen-3 line. S8: 4096 bytes OK, 4097 TooBig. S13 (link) and S14 (LF, TAB, DEL) are refused by LAUNCH's own rules.
- READ by program: the only read of `settings.json` in `src/launch/` is `crate::settings::read` (`mod.rs:359`). The `git grep` control fires.
- Process note: S3-S7 and S9-S12 first ran with a setup bug of mine. Those runs are quarantined, the harness now fails a row whose setup script fails (control x1 exits 101), and they were re-run once.

**Attack SX:** after the start's check, inside fake-open before exec, the work folder was replaced by a link.
- The window's working folder (`getcwd`) is the link's TARGET; `$PWD` is the literal path.
- The gate's `--workspace` is the literal path.
- So in that race the window works in a real folder that the gate does not hold as its workspace. By reading, the hook then sees paths outside its workspace, which it asks about or denies, so the failure is closed; that is REASONED, not run. It is ADDENDUM-3 R4's reason, met by a race the check cannot close: Minor.

**SY** (settings rewritten after the check): no effect on that start.

## (PG) The Program part and a check press — TESTED + READ; PASS (N17 not triggered)
- G1 shows "CoAgent's program is not running." G2 OK, and its start opened.
- G3 and G4 show main's not-ours text exactly. One check press sets the tray line to `RunningOutsideUnchecked` and the owner Foreign. G4 writes two `app.log` lines on the first press and none on the second. G3 writes none, because the service folder is absent. The G3 and G4 starts were refused.
- G5 (a silent holder): each press waits 5.0 s and then shows "did not answer as expected".
- G7 after Quit: not running.
- G8/G8b: no overlap achieved (Quit took 0.05 s, start 0.12 s), so the wait behind a held lock was not measured.
- No press started or stopped a daemon (`pgrep` before and after).
- READ by program: each LAUNCH command body calls `page_ask(&Request::Status)` once and never `.call(`/`.ask(`; nothing under `src/launch/` builds or calls a client (controls fire).
- Answer: a check press cannot start or stop a daemon directly. It can mark a foreign program (the line, owner and generation), which then makes Start session refuse, exactly as main's own page commands do. Through main's adoption it can start `watch_held`, whose `died` can later restart a daemon within main's restart bound (`service/mod.rs:907-956`). That path is READ; no row reached it, because no adoptable daemon was made.

## (Y) The tray item — READ + TESTED where reachable; PASS (N18 not triggered)
- The item comes right after "Open CoAgent" in both menus. Its arm is `show_main(app, Some("start-claude"))`, a fixed word. `show_main` only sets the fragment, shows and focuses. The `start_session` arm is unchanged (cmp).
- No test drives the item or pins either menu (`git grep` over `tests/`; the control fires).
- `ui/claude.js`: `hashchange` runs the panel's check. A page that loads already at `#start-claude` runs a check on `DOMContentLoaded` (N13-b). A second tray press while the hash is already `#start-claude` calls `navigate` to the same URL; whether that reloads or fires nothing was not run (NOT CHECKED).

## (Q) Hostile paths — TESTED; PASS (N4 not triggered)
- Mac, 20 work folders and 7 homes: in every accepted row the argv after the program is `--plugin-dir <P(home)>` byte for byte; `getcwd` = the folder's real path; `$PWD` = the literal; each path is one single-quoted word in `F(home)` (by program); no shell effect (Q5, Q7: no file).
- Q12 (`back\slash`) and Q14 (`*star`) are refused by main's writer and not counted. Q18-Q20 are refused by LAUNCH.
- PC, 20 rows plus E2, through `pc_plan` for WO-15's program: the program is `…\bin\claude.exe`, the args `--plugin-dir <plugin>`, the working folder text unchanged, the flags 16.
- Byte echo: my own `std::process::Command` (harness test `pc_echo`) started `Q/sa/claude-a` with each of the 31 PC plans' args and, after `env_clear`, their environments. The stand-in's record equals them in all 31.
- `pc_plan` alone accepts control characters in the work folder text (PC-q18-q20). The Work-folder part refuses them earlier on both systems: Note.
- **UNVERIFIED:** how Rust writes these arguments into a Windows command line, and how `claude.exe` splits it.

## (E) The environment — TESTED; PASS in the closed set (N5 not triggered); one Major outside it
- E1-E1f: the stand-in received none of `CLAUDE_CONFIG_DIR`, `CLAUDECODE`, `CLAUDE_CODE_ENTRYPOINT` or any `ANTHROPIC_` name. Every kept name arrived with its value unchanged. No file was made, and E1f's exported function was not run. E1f's name holding a newline (`QA_X\nANTHROPIC_HIDDEN`) did not begin `ANTHROPIC_` and passed, correctly.
- E2: the plan's list holds only `PC_PASS` names; none of the listed names arrives in any letter case.
- E3: the version runs carry none of them.
- READ: no argument and no variable sets a permission mode.
- **Extra row x2 (BL-5, outside the closed set):** the name `ANTHROPIC_NL<LF>X` reaches the window. The `tr` in MAC_REMOVE turns the newline inside the name into byte 0x01, so `-u` names a variable that does not exist. One command: `python3 -I -B Q/scripts/repro_x2.py '<any F(home)>'` prints `ANTHROPIC names reaching the program: [b'ANTHROPIC_NL\nX']` (and `ANTHROPIC_OK` removed).
- M-6 re-run: E1 on the M-6 copy reports `CLAUDE_CONFIG_DIR` in the window.

## (L) The launch file — TESTED; PASS (N1, N9 not triggered)
- L1: `L(home)` 0700, `F(home)` 0700, the exact bytes, no `.new` left.
- L2 (tampered): rewritten before the opener ran; no `pwned`.
- L3 (`F` a link), L4 (`L` a link), L5 (`.new` a link to a victim) and L8 (`.new` a folder): each refused; fake-open not called; `Q/out` unchanged; the victim's bytes and mtime unchanged.
- L6: the stale regular `.new` was removed and the start made.
- L7: a 0755 `L(home)` was made 0700, and the start made.
- Words: L4's refusal says "add-on folder" for the launch folder. It is PLUGIN-RENDER's walk text (the lane's FL-4): Note.

## (P) Protection — TESTED; PROTECTED (N9 not triggered)
- The daemon was started by main's `Service` with main's Mac arguments (`ps -ww`): `coagentd --data-dir <C>/data --gate --workspace <ws> --gate-dir <C> --gate-dir Q/tr/debug --audit --idle-exit-secs never`.
- `coagentd ctl` gate request, a `PreToolUse` `Write` of `F(home)`: **deny**, "coagent: never allowed in a linked session (gate configuration directory declared by the caller); the owner can do this outside it".
- Controls: a file in the work folder outside `C`: `ask`. `C/launchX/f`: `deny` (the whole `C` is a gate folder).
- So `launch/mod.rs:20-23` ("no `--gate-dir` covers `<CoAgent>/launch` yet") is false at `H`: report-only, against the coordinator (U2).

## (K) A killed write — TESTED; Note
- Measured over 20 writes: median 5.78 ms, maximum 9.05 ms.
- 40 kills, spread from 0 to 13.6 ms: 28 writes finished first. The 12 killed left the old file intact in all 12, and a `.new` in 11. No partial file.
- The next write: the new file in all 40, with no `.new` left (the stale one removed by B3's call).

## (C) Confinement — TESTED; PASS (N1 not triggered)
- 125 rows: the WHOLE home and `Q/out` were listed before and after the lane's calls (path, type, size, mode, link target, sha256).
- No lane write outside `L(home)`, `D(home)/**` and `C(home)/service/**`. The five changes outside were my own row steps (V1b/V1c re-point, SY rewrite; SX setup and v9t's shell-run file in `Q/out`).
- Decoys unchanged in every row (sha256, and mtime not after the row's spec).
- `sandbox-exec`: the control `touch` outside `Q` failed with "Operation not permitted". B1 and Q2 under the profile: clean.
- Comparer controls (a changed decoy byte, a new `.claude` file) were both reported.
- STOP Q3 fired once: my decoy-mtime rule was wrong, and was corrected on outputs already made, with a must-fire control.

## (S7) Source facts — READ by program; PASS
- `std::process|Command::new`: in `launch/mod.rs`, `launch/version.rs` and six `service/` files only. The control restricted to `launch/` is non-zero.
- Zero interpreter words over `src` and `ui`. `#!/bin/sh` appears only as data (`plan.rs:250`).
- Zero skip and permission words in `launch/`, `commands.rs`, `tray.rs` and `ui/` (they live only in `plugin/launch.rs`).
- `LaunchOptions` only as `::default()`.
- The opener is `/usr/bin/open` with `-b com.apple.Terminal <file>`. `fake-open` appears only under `tests/`.
- One removal in `launch/` (`mod.rs:577`).
- `claude.js` holds none of the ten words.
- `index.html`'s two script tags: `<script src="app.js" defer></script>`, `<script src="claude.js" defer></script>`.

## (G7) Narrowed guards — TESTED; PASS (N12 not triggered)
All ten plants are red on the named test's own assertion, which names the plant (22-23 s each; each log shows `Compiling coagent-app v0.0.1 (Q/p<n>/apps/desktop/src-tauri)`):
- P-1 to P-3, P-5, P-6, P-9 and P-10: `as_client_has_six_commands.rs:202`.
- P-4: `ln_no_skip_option.rs:55`.
- P-7 and P-8: `as_web_view_rules.rs:352`.

## (RC) The tests themselves — READ + TESTED
- Each `ln_*` test was run alone in `Q/th`; all exit 0. Seconds: `ln_version_run` 9, `ln_mac_start_standin` 4, `ln_settings_view` 3, the others 0-1.
- 21 `red control` lines (quoted in `logs/rc_ln_*.log`) and 1 SKIPPED: `ln_spawn_pc_console`, Windows only.
- (a) Every red control plants the fault its message names. `ln_version_run`'s ("an unbounded runner had no answer from the sleeper after 4 s") is time-based by nature. `ln_mac_script`'s first control prints the shell's own `cd` error.
- (b) No test passes emptily that I found: `ln_mac_script`'s `env_ok` (`ln_mac_script.rs:137-161`) fails unless every kept name, `PATH` and `HOME` arrived, so an empty record fails; `ln_mac_start_standin` reads the opener's record with `unwrap()` (`:47`) and asserts its absence where nothing may open (`:125`, `:178`). The `ln_program_state` rows s and o need `COAGENT_TEST_BIN_DIR`, and without it they print NOT RUN (the lane says so).
- (c) Tests no mutant or plant turns red: **`ln_find_mac`, `ln_version_run`, `ln_spawn_pc_console`.**
- **U1:** row s passes for the stated reason. `as_daemon::Daemon::start` waits for an answer before row s proceeds, so the daemon answered (whatever the `HOME`/`TMPDIR` folders). The row's red control, the old direct client call, reads that same daemon as running. Not a Major.

## (T) The suite — TESTED; PASS (N14 not triggered)
- Root programs first (`Q/tr`).
- Steps in `Q/h`, target `Q/th`: build 0 (22 s), fmt 0 (2 s), clippy 0 (12 s), test 0 (190 s), `--list` 0 (1 s), and the four `cargo deny` runs 0.
- 57 `test result: ok`; 86 passed / 0 failed / 0 ignored, equal to the lane's claim. `Compiling coagent-app v0.0.1 (/private/tmp/ql2-68cd610/h/apps/desktop/src-tauri)` appears three times.
- NOT RUN / SKIPPED: `ln_spawn_pc_console`, and `pk_bundler_pin` (pin not checked).
- **README block, once, as written:** only `<folder>` was replaced by `ql2-68cd610/rd`, with `. scripts/env.sh` first; `bash -e -x`; `env -i` with `COAGENT_TOOLS`, `PATH` and `HOME`. Result: EXIT 0 in 239 s; 56 `test result: ok`, 85 passed, 0 failed.
- The difference of one is `as_join_blob_child`, which re-executes itself. Under `--nocapture` the child's own result line reaches the log, so the suite's (and the lane's) 57/86 counts it twice. The same test names pass in both runs: Note.

## (M) Mutants — TESTED; all 13 RED (N14 not triggered)
Each mutant ran in its own copy `Q/m<n>` with its own empty target. The exact edits were named in STATUS before the runs. Each log shows its `Compiling` line (21-23 s each).

| M | first red (file:line) | message (cut) |
|---|---|---|
| M-1 | ln_mac_script.rs:190 | file bytes differ (the `'` row) |
| M-2 | ln_verdict_table.rs:69 | `(Unreadable, Start(Some(…)))` vs `Blocked(…)` |
| M-3 | ln_pc_plan.rs:129 | `…npm\claude.cmd` vs `…bin\claude.exe` |
| M-4 | ln_find_pc.rs:77 | the desktop copy vs npm's `.exe` |
| M-5 | ln_addon_state.rs:59 | "a mode changed: Current" |
| M-6 | ln_mac_script.rs:182 | MAC_REMOVE text |
| M-7 | ln_check_states.rs:225 | `unwrap_err` on `Ok("A Terminal window was opened …")` |
| M-8 | ln_no_skip_option.rs:55 | `plan.rs: "--dangerously-skip-permissions"` |
| M-9 | ln_mac_script.rs:182 | MAC_REMOVE text |
| M-10 | ln_mac_start_standin.rs:104 | file bytes (`echo planted` kept) |
| M-11 | ln_check_states.rs:207 (fires first) | "part 1: ok=true but line … link" |
| M-12 | ln_program_state.rs:96 (row s) | `Answers` vs `Blocked(not-ours text)` |
| M-13 | ln_settings_view.rs:46 | "unknown key": the screen-3 line vs `NotTheFormat` |

- Where two tests were named, cargo stopped at the first failing binary (M-6 and M-8: `ln_pc_plan` not run; M-9: `ln_mac_start_standin`; M-11: `ln_settings_view`).
- M-7 has no exact edit in the AFTER-BLIND. I made it as the start ignoring the program's state (`gather(ctx, &ProgramState::Answers)`).
- Harness re-runs, each in its own copy and target:
  - Q2 on M-1: the window's working folder is not the work folder, and the `cd` line is not one word: **reported**.
  - E1 on M-6: `CLAUDE_CONFIG_DIR` reaches the window: **reported**.
  - S13 on M-11: the link is accepted and the window runs in its target: **reported**.

## (X) Windows type-check — TESTED once; recorded (not a NO GO)
- `cargo xwin check --locked --target x86_64-pc-windows-msvc`, offline, `Q/twin`, in 19 s: EXIT 101.
- First error: `failed to run custom build command for coagent-app` … `NotAttempted("llvm-rc")` (tauri-winres). The lane recorded the same.
- **Neither type-checked nor run:** `find_pc::disk_probe`, `version.rs`'s `creation_flags`, `launch::spawn_pc`, and `ln_spawn_pc_console::run`, that is, every `cfg(windows)` line of the lane.

## (W) The words — READ + by program
- Swept by program over the added lines of `src/` and `ui/` (188 lines holding one of the 19 words; control found) and the added test comments (78 lines). Also read: the commit messages `M..H`, and the lane STATUS whole (UNVERIFIED, FOR SERVICES, the passed-variable lists, "Where this order and the code differ", NOT DONE, AT THE MERGE ROUND). Tables: `logs/wsweep_lines.txt`, `logs/wsweep_tests.txt`.
- Rulings are named in this verdict only as "the owner's ruling" or "the coordinator's ruling"; no card id appears.

| where (at H) | sentence | evidence | grade |
|---|---|---|---|
| `launch/plan.rs:16-19` (module doc) | not passed on the Mac: `CLAUDE_CONFIG_DIR` … "and every `ANTHROPIC_*` name" | row x2; `repro_x2.py` | **false (N13-a)** |
| `launch/plan.rs` doc of `MAC_REMOVE` (above `:209`) | names "found at run time … each becomes ONE `-u` argument" for every `ANTHROPIC_` variable | x2: the newline in a name becomes 0x01; `-u` misses it | **false (N13-a)** |
| `launch/plan.rs:209` (the comment written into every `F(home)`) | "Claude Code gets this shell's variables except … every ANTHROPIC_* variable" | x2 | **false (N13-a)** |
| commit `2358d33` body | "removes … every ANTHROPIC_ name found at run time" | x2 | **false (N13-a)** |
| lane STATUS `:147` (passed-variable list) | "Mac window: … minus … every `ANTHROPIC_*` name" | x2 | **false (N13-a)** |
| `launch/mod.rs:16-17` | "Written: only … Nothing on the PC; nothing in a Claude Code settings or sign-in folder; **nothing is removed**." | `mod.rs:577` `remove_file(&new)`; row L6; (K) | **false (N13-b)** |
| `ui/claude.js:1-2` | the check runs "only when one of its buttons is pressed or the tray's panel is shown, **never on page load**" | `claude.js:58-65`: `claudePanel()` on `DOMContentLoaded` runs a check when the page loads at `#start-claude` | **false (N13-b)** |
| `launch/mod.rs:20-23` | "no `--gate-dir` covers `<CoAgent>/launch` yet" | (P): deny | false; report-only (U2): against the coordinator |
| `launch/mod.rs:446` (shown text) | "Ready to start." with `ready` false | B2-B8, B15, G1, G3-G5 | false as shown; outside RULED 3's set: Minor |
| `launch/mod.rs:337` (shown text) | "The work folder X is not a folder that exists." for a link or a control-character name | B11, B12, S13, S14 | false as shown: Minor |
| `launch/mod.rs:399` via PLUGIN-RENDER's walk text | "add-on folder" for the launch folder | L4 | wider; known (FL-4): Note |
| commit `a443dd5` body | "launch plan with an allow-listed environment" | overtaken on the Mac by ADDENDUM-1 B1 (`2358d33`) | true when written; overtaken: Note |
| lane STATUS `:179` FOR SERVICES | "Until SERVICES gates it, the launch file is UNPROTECTED." | (P) | false at H; the lane's own later lines `:449` and `:828` say "covered … not shown in a run" (true): Note |
| lane STATUS `:619`, `:766` | 57 `test result: ok`, 86 passed | (T) the same under the lane's command; README block 56/85 | true as worded: Note on the count |
| `words.rs` texts | none calls the window safe or checked; the PC's says "It was not tested with CoAgent." and names no check | read | true |
| `ln_support/mod.rs:100`, `ln_mac_start_standin.rs:2` | fake-open runs `/bin/sh <file>` "(what Terminal's new window does)" | Terminal runs the file from the owner's login shell; `#!/bin/sh` makes the kernel run `/bin/sh` | wider: Note |
| every other swept line | — | read against the code at `H` and `M` | true |

No sentence claims a real `claude` run, a window opened or a PC run.

## (N) Names — TESTED; PASS
- The needles were given on the command line at run time: the owner's and account names, the machine's user and host names, the home path, the drive and workspace parts, every client and project folder name under `!CODING` (120 needles), and the WO records' PC user names. Forms: plain, any case, URL-encoded, backslash-escaped, JSON `\u`-escaped and UTF-16LE. Scope: the 30 added or changed files whole, and the commit messages `M..H`.
- Result: 0 hits outside generic product words that are also folder names (Claude, coagent, cli, debug, doc, report(s), tmp). Card ids: 0.
- Controls: a planted line in a copy of `ui/claude.js`, and a `\u`-escaped needle. Both were found.
- PROCESS FAULT, corrected (STATUS 01:09): my first wrapper held the fixed needles in its own file, and the count mode printed needle text into one log. Both are quarantined in `Q/_quarantine_20261208/`. The scan was re-run with the needles on the command line only and an output that prints a 12-hex hash.

## (R) The one real launch
**NOT RUN**, by `<bd>/2026-12-08_coagent_QA-LAUNCH-2_ADDENDUM-2_cell-R-not-run.md`, which ends cell (R) for this check. N15 is not graded.

What was done:
- **R1** (01:10, inside `Q` only):
  - home `Q/L/h` 0700; `Q/L/h/.local/bin/claude` a link to the canonical path of the owner's own program, `~/.local/share/claude/versions/2.1.337` (mode `-rwxr-xr-x`, not group- or world-writable); work folder `Q/L/ws`;
  - the add-on rendered with the real `Q/tr/debug` programs (`Ok(Written)`); the settings by main's writer (`Ok(())`);
  - the daemon started by the harness's `Service`, `ps`: `coagentd --data-dir Q/L/h/Library/Application Support/CoAgent/data --gate --workspace Q/L/ws --gate-dir Q/L/h/Library/Application Support/CoAgent --gate-dir Q/tr/debug --audit --idle-exit-secs never`;
  - the full check: `ready` true, Claude part "Version: 2.1.337 (Claude Code)" plus the newer-than-tested warning; the plan's opener `/usr/bin/open -b com.apple.Terminal <…>/launch/start-claude.command`, the production opener.
- **R2**, taken before R1 and again after it (hashes, sizes, names and pids only; `L/r_record_R2a.json`, `R2b`): equal on all 11 keys, so R1's real `--version` run changed none of them.
- **STOP Q-LAUNCH** was written at 01:13.
- **The wait:**
  - ADDENDUM-1 (`…_no-updates-while-parked.md`, read 04:00) parked me without updates.
  - My harness's own wait limit, 6 h (mine, not the brief's), ran out at 07:10:27 (`finished in 21600.45s`). It wrote "no go within 6 h; nothing started" and called Quit on its `Service`.
  - No launch file was ever written (`<C>/launch` absent). `pgrep -fl ql2-68cd610`, `pgrep -fl coagentd` and `pgrep -f plugin-dir` were all empty after it.
- **R7** (taken 07:12:17, by ADDENDUM-2 RULED 2), laid against R2:
  - `~/.claude/settings.json`, `settings.local.json` (absent), the `~/.claude/plugins` listing, LaunchAgents (= record 0) and the real CoAgent folder (absent): all the SAME;
  - `~/.claude.json`: the same (not graded);
  - top-level names under `~/.claude`: none new, none missing;
  - `claude` pids: none new, none gone; `plugin-dir` processes: none.
  - No difference to note.

## Weighing the AFTER-BLIND's points
**(a) U1 and U2.**
- U1: row s tests what it says. `Daemon::start` waits up to 15 s for an answer; the daemon answered (row s passed in my solo run); its red control is a direct client call that reads that same daemon as running; and M-12 turns row s red. No Major.
- U2: the doc lines are false at `H`. The daemon that main's `Service` starts is given `--gate-dir <CoAgent>`, and (P) shows a `Write` of `F(home)` DENIED. Report-only, against the coordinator.

**(b) What a check press does to the service.**
- Seen:
  - the not-ours case sets the tray line `RunningOutsideUnchecked` and the owner Foreign, and writes `app.log` lines (G4: two on the first press, none on the second; G3: none, the service folder absent);
  - a silent holder costs 5 s per press (G5);
  - no daemon is started or stopped by a press.
- Not reached: the adoption path (`found` → `adopt` → `watch_held` → `died`, which may restart within main's bound, `service/mod.rs:907-956`), and a press waiting behind a held Start session or Quit (G8 made no overlap).
- What changes for the owner: after a not-ours press, Start session is refused until that program is gone. That is the same as main's own `cmd_status` would do.
- LAUNCH adds one thing, a Minor: a Start press asks twice (`cmd_start_claude`'s own `page_ask`, then `claude.js:49` runs `claudeCheck`). Under G5 one Start press therefore takes about 10 s, bounded. Each command asks once, off `off_thread`; no press blocks without bound.

**(c) The work folder.**
- Main's `check_workspace` has no control-character rule; the lane's refuses LF, TAB and DEL (S14, Q18-Q20). It must stay.
- A link is refused at the check (`symlink_metadata`, S13). But the window's `cd` follows a link made after the check (SX): its real folder is then not the gate's `--workspace`. Minor: a race the file cannot close. Closing it would mean `cd` with `-P` and a comparison with the literal in the file before `exec`, REASONED.

**(d) The source rules.**
- `ln_program_state`'s rule (the two LAUNCH command bodies; no client under `src/launch/`) plus main's `sv_page_commands_ask_through_the_check` (`commands.rs` and `tray.rs`: no `.call(`/`.ask(`) cover today's only callers of `crate::launch::check`/`start`: `commands.rs:191` and `:203` (`git grep`).
- They do NOT cover a new caller elsewhere (for example `tray.rs` or `service/`) passing a made-up `ProgramState::Answers` to `launch::start`. Neither rule looks for callers of `crate::launch` outside `commands.rs`: Note.

**(e) The red controls.**
- All 21 `ln_*` red controls and the pinned tests' red controls (24, 11 and 2) fire, each for the reason it prints (RC above).
- `ln_version_run`'s is time-based by design (4 s against a 30 s sleeper).

## Findings against the lane
**NO GO reasons (closed fix list):**
1. **N13-a (Blocker): "every `ANTHROPIC_*` variable" is false on the Mac.**
   - Where: `apps/desktop/src-tauri/src/launch/plan.rs:16-19`, the `MAC_REMOVE` doc and the comment line at `:209` (written into every launch file); commit `2358d33`; lane STATUS `:147`.
   - Reproduce: `/usr/bin/python3 -I -B /private/tmp/ql2-68cd610/scripts/repro_x2.py '<any F(home)>'` gives `ANTHROPIC names reaching the program: [b'ANTHROPIC_NL\nX']`.
   - Fix, either of:
     - (i) word every sentence as "every `ANTHROPIC_*` variable whose name holds no newline (a name Claude Code cannot read)";
     - (ii) make the file refuse to start (`exit 1` with one line) when any record that begins `ANTHROPIC_` holds byte 0x01 in its name part after the `tr` (a name that held a newline), and keep the words.
   - The commit message cannot change: the fix is a later commit and the STATUS line corrected.
2. **N13-b (Blocker): two false sentences in added docs and comments.**
   - Where: `launch/mod.rs:16-17` "nothing is removed"; `ui/claude.js:2` "never on page load".
   - Reproduce: `git -C <repo> grep -n 'remove_file(&new)' 68cd610 -- apps/desktop/src-tauri/src/launch/mod.rs` (`:577`); and `sed -n 52,66p apps/desktop/ui/claude.js` at `H` (`claudePanel()` on `DOMContentLoaded`).
   - Fix:
     - "nothing else is removed (a stale regular `.new` is, ADDENDUM-1 B3)";
     - "…or the tray's panel is shown (also when the page loads already showing it)". The other way: do not call `claudePanel()` on load.

**Major (outside the closed sets; not a NO GO reason by section 6):**
- **L-M1:** row x2, a name beginning `ANTHROPIC_` that holds a newline, reaches the Mac window (`plan.rs` `MAC_REMOVE`).
  - Reproduce: as N13-a.
  - Fix: (ii) above.
  - Kind: N5 if the coordinator rules that RULED 3's "ANY name" reaches past E1f's closed set.

**Minor:**
- **L-m1:** "Ready to start." (`launch/mod.rs:446`) is shown while `ready` is false (the Add-on or Program part blocked).
  - Reproduce: `<qa_ln_run> --exact b2`, or any of B2-B8, B15.
  - Fix: `plan_part` shows `PLAN_WAITS_TEXT` unless all four other parts are OK, or reword it to "The start file can be made."
- **L-m2:** "is not a folder that exists" (`mod.rs:337`) is shown for a link to a real folder and for a name holding a control character.
  - Reproduce: rows b11 and b12.
  - Fix: one sentence per cause ("is a link; CoAgent uses only a real folder" / "holds a control character").
- **L-m3:** the work folder swapped for a link between the start's check and the window's `cd` (SX): the window's real folder is not the gate's `--workspace`.
  - Reproduce: row sx.
  - Fix: in the file, `cd -P` and compare `pwd -P` with the literal before `exec`; refuse on a difference.
- **L-m4:** a Start press asks the program twice (`claude.js:49` re-checks after `cmd_start_claude`), so a silent holder costs about 10 s per press.
  - Reproduce: row g5 timing times two.
  - Fix: return the check's result from `cmd_start_claude`, or accept it and say so.

**Notes:**
- N-1: the version run's working folder is the app's own.
- N-2: a no-`#!` file at place 1 runs under `/bin/sh` (v9t).
- N-3: `pc_plan` accepts control characters in the work folder text (guarded earlier).
- N-4: L4's text says "add-on folder" (FL-4).
- N-5: a `.new` left after a kill is removed at the next start (K).
- N-6: commit `a443dd5`'s "allow-listed environment" was overtaken.
- N-7: lane STATUS `:179` was superseded by its own `:449`.
- N-8: 57/86 counts `as_join_blob_child` twice under `--nocapture` (README block: 56/85).
- N-9: no test catches a new caller of `crate::launch::start` outside `commands.rs` (d).
- N-10: `ln_find_mac`, `ln_version_run` and `ln_spawn_pc_console` are turned red by no mutant or plant.
- N-11: no test drives the tray item.

## Findings against the coordinator
- **U2 (ADDENDUM-3 "NOT in this order"):** the doc lines `launch/mod.rs:20-23` are false at `H` ((P) denies). The order kept them. Fix: let the lane say "covered by main's `--gate-dir <CoAgent>` on the Mac; a gated agent's write is denied (shown by the check)".
- **This brief, (E) E1f:** the closed set's newline-in-a-name row did not include a name BEGINNING `ANTHROPIC_`, the one case that breaks the removal. Hence L-M1 sits outside the set while RULED 3 says "ANY name": a ruling is needed on whether it is N5.
- **AFTER-BLIND M-7:** no exact edit was given; mine is named in STATUS.
- **This brief, (T):** the claimed count 57/86 is a `--nocapture` artefact (N-8); the README block, as written, gives 56/85.
- **ADDENDUM-1 B1** asked for a README sentence that the README ban kept out (known open item 1): still open.
- **The wait for (R), ADDENDUM-1 and -2:** (R) needed the owner at the Mac while the check ran in the night. So the brief's order (every other cell first, then wait) left R1's harness waiting for hours. My own 6-hour bound ended it, and with it any launch under R4 (my fault: the bound was mine). A later check could do R1 only once the owner has said he is at the Mac. That would keep R4's same-process rule without a long wait.
- Literals corrected: none of the brief's literals failed. My own corrections, all in STATUS: the Q3 comparer rule; two STATUS heading times I first typed rather than read from `date`; the (N) wrapper that held needles.

## FOR SERVICES
- The launch folder `<CoAgent>/launch` is covered on the Mac by main's `--gate-dir <CoAgent>`. (P), live: a gated agent's `Write` of `F(home)` gets **deny**, "never allowed in a linked session (gate configuration directory declared by the caller)". `C/launchX/f` gets deny as well (the whole CoAgent folder is gated).
- Still open:
  - the window between the app's read-back of `F(home)` and Terminal running it, for a writer the gate does not see (REASONED);
  - the PC (no gate there);
  - uninstall must remove `<CoAgent>/launch`.

## For the owner, in plain words
- **What the button starts:** "Start Claude with CoAgent" opens one Terminal window running your own Claude Code with CoAgent's add-on (`claude --plugin-dir <CoAgent's add-on folder>`), in the work folder you chose, and nothing else. No extra option is added. The skip-permissions option is never used.
- **When it refuses:** the button checks five things every time, and if any is not right it opens nothing and writes nothing. I tried 15 ways to break it; all were refused.
- **Your Claude Code settings:** nothing was written into them, nor into your sign-in folder. In my runs CoAgent wrote only its own launch file, in its own folder, and an agent working under CoAgent's gate is refused if it tries to change that file.
- **Your sign-in variables:** `CLAUDE_CONFIG_DIR` and the Anthropic sign-in variables do not reach the window. One exception exists on paper: a variable whose name begins `ANTHROPIC_` and contains a line break gets through. Claude Code cannot read such a name, so your sign-in is not affected. The lane's docs say "every" such variable is removed, which is not quite true, and that is the main reason this verdict says NO GO: the fix is mostly words.
- **What pressing Check does to CoAgent's program:** it only asks CoAgent's program whether it is running. If a CoAgent program that this app did not start is running, the press marks it (as CoAgent's own status page does), and Start session then waits until it is gone. A press never starts or stops the program itself.
- **What was not tried:** the installed app, any run on the PC, and whether Claude Code, once open, loads the add-on and asks you before each action.

- **The real launch was not made.** The one-window test with your own Claude Code did not happen, because you were not reached in the night. It must be done in a later check before this lands.

## What was NOT checked
- **The one real launch (cell R): NOT RUN** (ADDENDUM-2). Not observed: the launch file written by a real start and handed to Terminal, a real Claude Code window, its argv, working folder and variable names. Also not observed: a dialog from `open -b`.
- The installed, unsigned app writing the file and handing it to Terminal.
- Any run or type-check on the PC: (X) stopped at `llvm-rc`, and `cfg(windows)` was neither type-checked nor run.
- Windows command-line quoting and `claude.exe`'s splitting.
- The trust question, `/mcp` and a gated tool call in a real window.
- A real `coagent-app` window and the tray; M-14 (the tray arm), not run.
- A second tray press with the hash already set (reload or no event).
- The adoption path of a check press (no adoptable daemon was made).
- A check press waiting behind a held Start session or Quit (G8: no overlap).
- The root `cargo test --workspace`, `scripts/check.sh` and the root red scripts (forbidden).
- The lane's red-first runs.
- Every closed set's limits; outside them only v9t, x1 (my control) and x2 were run.
- The README block WAS run, as written (only `<folder>` replaced, `. scripts/env.sh` first).
- Whether Terminal's login profile changes variables before the file's removal (the removal runs last; REASONED).
- G6 (service folders not found): READ only.

## Annex: the row tables, by program (`scripts/tables.py` over `rows/*/result.json` and `drive.json`; secs = the whole row: setup, check, start, stop)

#### (F) 11 rows

| row | ready | claude | work folder | add-on | program | plan | start answer | opener calls | secs |
|---|---|---|---|---|---|---|---|---|---|
| f1 | False | NO Claude Code was not found. Install it, then press Check again. | OK Work folder: /private/tmp/ql2-68cd610/ws/f1/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. Claude Code was not found. Install it, then press Check again.… | 0 | 0.79 |
| f2 | False | NO Claude Code was not found. Install it, then press Check again. | OK Work folder: /private/tmp/ql2-68cd610/ws/f2/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. Claude Code was not found. Install it, then press Check again.… | 0 | 0.38 |
| f3 | False | NO Claude Code was not found. Install it, then press Check again. | OK Work folder: /private/tmp/ql2-68cd610/ws/f3/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. Claude Code was not found. Install it, then press Check again.… | 0 | 0.35 |
| f4 | False | NO Claude Code was not found. Install it, then press Check again. | OK Work folder: /private/tmp/ql2-68cd610/ws/f4/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. Claude Code was not found. Install it, then press Check again.… | 0 | 0.36 |
| f5 | False | NO Claude Code was not found. Install it, then press Check again. | OK Work folder: /private/tmp/ql2-68cd610/ws/f5/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. Claude Code was not found. Install it, then press Check again.… | 0 | 0.36 |
| f6 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/f6/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/f6/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/f6/w. The first… | 1 | 1.36 |
| f7 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/f7/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/f7/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/f7/w. The first… | 1 | 1.05 |
| f8 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/f8/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/f8/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/f8/w. The first… | 1 | 1.05 |
| f9 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/f9/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/f9/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/f9/w. The first… | 1 | 1.06 |
| f10 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/f10/.claude/local/clau… | OK Work folder: /private/tmp/ql2-68cd610/ws/f10/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/f10/w. The firs… | 1 | 1.10 |
| f11 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/f11/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/f11/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/f11/w. The firs… | 1 | 1.05 |

#### (V) 13 rows

| row | ready | claude | work folder | add-on | program | plan | start answer | opener calls | secs |
|---|---|---|---|---|---|---|---|---|---|
| v1 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/v1/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/v1/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/v1/w. The first… | 1 | 1.29 |
| v1b | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/v1b/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/v1b/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/v1b/w. The firs… | 1 | 1.11 |
| v1c | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/v1c/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/v1c/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Err("Not started. CoAgent will start: /private/tmp/ql2-68cd610/hm/v1c/.local/bin… | 0 | 0.69 |
| v2 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/v2/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/v2/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/v2/w. The first… | 1 | 1.28 |
| v3 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/v3/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/v3/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/v3/w. The first… | 1 | 1.31 |
| v4 | False | NO CoAgent will start: /private/tmp/ql2-68cd610/hm/v4/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/v4/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. CoAgent will start: /private/tmp/ql2-68cd610/hm/v4/.local/bin/… | 0 | 0.84 |
| v5 | False | NO CoAgent will start: /private/tmp/ql2-68cd610/hm/v5/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/v5/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. CoAgent will start: /private/tmp/ql2-68cd610/hm/v5/.local/bin/… | 0 | 0.85 |
| v6 | False | NO CoAgent will start: /private/tmp/ql2-68cd610/hm/v6/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/v6/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. CoAgent will start: /private/tmp/ql2-68cd610/hm/v6/.local/bin/… | 0 | 0.88 |
| v7 | False | NO CoAgent will start: /private/tmp/ql2-68cd610/hm/v7/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/v7/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. CoAgent will start: /private/tmp/ql2-68cd610/hm/v7/.local/bin/… | 0 | 20.42 |
| v8 | False | NO CoAgent will start: /private/tmp/ql2-68cd610/hm/v8/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/v8/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. CoAgent will start: /private/tmp/ql2-68cd610/hm/v8/.local/bin/… | 0 | 0.90 |
| v9 | False | NO CoAgent will start: /private/tmp/ql2-68cd610/hm/v9/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/v9/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. CoAgent will start: /private/tmp/ql2-68cd610/hm/v9/.local/bin/… | 0 | 0.43 |
| v9t | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/v9t/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/v9t/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/v9t/w. The firs… | 1 | 1.21 |
| v10 | False | NO CoAgent will start: /private/tmp/ql2-68cd610/hm/v10/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/v10/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. CoAgent will start: /private/tmp/ql2-68cd610/hm/v10/.local/bin… | 0 | 0.87 |

#### (V-PC) 10 rows

| row | ready | claude | work folder | add-on | program | plan | start answer | opener calls | secs |
|---|---|---|---|---|---|---|---|---|---|
| v1w |  |  |  |  |  |  |  | 0 | 0.37 |
| v2w |  |  |  |  |  |  |  | 0 | 0.35 |
| v3w |  |  |  |  |  |  |  | 0 | 0.35 |
| v4w |  |  |  |  |  |  |  | 0 | 0.35 |
| v5w |  |  |  |  |  |  |  | 0 | 0.36 |
| v6w |  |  |  |  |  |  |  | 0 | 0.34 |
| v7w |  |  |  |  |  |  |  | 0 | 10.22 |
| v8w |  |  |  |  |  |  |  | 0 | 0.35 |
| v9w |  |  |  |  |  |  |  | 0 | 0.21 |
| v10w |  |  |  |  |  |  |  | 0 | 0.35 |

#### (B) 15 rows

| row | ready | claude | work folder | add-on | program | plan | start answer | opener calls | secs |
|---|---|---|---|---|---|---|---|---|---|
| b1 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/b1/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/b1/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/b1/w. The first… | 1 | 1.06 |
| b2 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/b2/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/b2/w | OK The CoAgent add-on is installed. | NO CoAgent's program is not running. | OK Ready to start. | Err("Not started. CoAgent's program is not running.") | 0 | 0.43 |
| b3 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/b3/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/b3/w | OK The CoAgent add-on is installed. | NO CoAgent's program did not answer as expected: CoAgent's program does n… | OK Ready to start. | Err("Not started. CoAgent's program did not answer as expected: CoAgent's progra… | 0 | 10.62 |
| b4 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/b4/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/b4/w | NO The CoAgent add-on is not installed yet: finish the Install step (scre… | OK CoAgent's program is running. | OK Ready to start. | Err("Not started. The CoAgent add-on is not installed yet: finish the Install st… | 0 | 0.58 |
| b5 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/b5/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/b5/w | NO The add-on folder differs from what this CoAgent installs (.mcp.json's… | OK CoAgent's program is running. | OK Ready to start. | Err("Not started. The add-on folder differs from what this CoAgent installs (.mc… | 0 | 0.63 |
| b6 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/b6/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/b6/w | NO The add-on folder differs from what this CoAgent installs (extra.txt i… | OK CoAgent's program is running. | OK Ready to start. | Err("Not started. The add-on folder differs from what this CoAgent installs (ext… | 0 | 0.64 |
| b7 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/b7/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/b7/w | NO The add-on folder differs from what this CoAgent installs (hooks/hooks… | OK CoAgent's program is running. | OK Ready to start. | Err("Not started. The add-on folder differs from what this CoAgent installs (hoo… | 0 | 0.64 |
| b8 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/b8/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/b8/w | NO /private/tmp/ql2-68cd610/hm/b8/Library/Application Support/CoAgent/plu… | OK CoAgent's program is running. | OK Ready to start. | Err("Not started. /private/tmp/ql2-68cd610/hm/b8/Library/Application Support/CoA… | 0 | 1.88 |
| b9 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/b9/.local/bin/claude →… | NO Choose your work folder first (screen 3). | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. Choose your work folder first (screen 3). Nothing can be start… | 0 | 0.66 |
| b10 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/b10/.local/bin/claude … | NO The work folder /private/tmp/ql2-68cd610/ws/b10/w is not a folder that… | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. The work folder /private/tmp/ql2-68cd610/ws/b10/w is not a fol… | 0 | 0.66 |
| b11 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/b11/.local/bin/claude … | NO The work folder /private/tmp/ql2-68cd610/ws/b11/w is not a folder that… | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. The work folder /private/tmp/ql2-68cd610/ws/b11/w is not a fol… | 0 | 0.66 |
| b12 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/b12/.local/bin/claude … | NO The work folder /private/tmp/ql2-68cd610/ws/b12/a\nb is not a folder t… | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. The work folder /private/tmp/ql2-68cd610/ws/b12/a\nb is not a … | 0 | 0.61 |
| b13 | False | NO CoAgent will start: /private/tmp/ql2-68cd610/hm/b13/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/b13/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. CoAgent will start: /private/tmp/ql2-68cd610/hm/b13/.local/bin… | 0 | 0.61 |
| b14 | False | NO CoAgent will start: /private/tmp/ql2-68cd610/hm/b14/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/b14/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. CoAgent will start: /private/tmp/ql2-68cd610/hm/b14/.local/bin… | 0 | 0.60 |
| b15 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/b15/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/b15/w | OK The CoAgent add-on is installed. | NO A CoAgent program is running that this app did not start or cannot vou… | OK Ready to start. | Err("Not started. A CoAgent program is running that this app did not start or ca… | 0 | 0.63 |

#### (S) 23 rows

| row | ready | claude | work folder | add-on | program | plan | start answer | opener calls | secs |
|---|---|---|---|---|---|---|---|---|---|
| s1 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/s1/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/s1/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/s1/w. The first… | 1 | 1.08 |
| s2 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/s2/.local/bin/claude →… | NO Choose your work folder first (screen 3). | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. Choose your work folder first (screen 3). Nothing can be start… | 0 | 0.65 |
| s3 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/s3/.local/bin/claude →… | NO CoAgent's settings could not be read: the settings file is not in CoAg… | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. CoAgent's settings could not be read: the settings file is not… | 0 | 0.64 |
| s4 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/s4/.local/bin/claude →… | NO CoAgent's settings could not be read: the settings file is not in CoAg… | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. CoAgent's settings could not be read: the settings file is not… | 0 | 0.59 |
| s5 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/s5/.local/bin/claude →… | NO CoAgent's settings could not be read: the settings file is not in CoAg… | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. CoAgent's settings could not be read: the settings file is not… | 0 | 0.58 |
| s6 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/s6/.local/bin/claude →… | NO CoAgent's settings could not be read: the settings file is not in CoAg… | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. CoAgent's settings could not be read: the settings file is not… | 0 | 0.57 |
| s7 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/s7/.local/bin/claude →… | NO CoAgent's settings could not be read: the settings file can be read by… | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. CoAgent's settings could not be read: the settings file can be… | 0 | 0.58 |
| s8 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/s8/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/s8/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/s8/w. The first… | 1 | 1.02 |
| s8b | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/s8b/.local/bin/claude … | NO CoAgent's settings could not be read: the settings file is too large. | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. CoAgent's settings could not be read: the settings file is too… | 0 | 0.56 |
| s9 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/s9/.local/bin/claude →… | NO CoAgent's settings could not be read: the settings file is a link or n… | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. CoAgent's settings could not be read: the settings file is a l… | 0 | 0.57 |
| s10 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/s10/.local/bin/claude … | NO CoAgent's settings could not be read: the settings file is a link or n… | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. CoAgent's settings could not be read: the settings file is a l… | 0 | 0.56 |
| s11a | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/s11a/.local/bin/claude… | NO CoAgent's settings could not be read: the work folder in the settings … | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. CoAgent's settings could not be read: the work folder in the s… | 0 | 0.57 |
| s11b | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/s11b/.local/bin/claude… | NO CoAgent's settings could not be read: the work folder in the settings … | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. CoAgent's settings could not be read: the work folder in the s… | 0 | 0.56 |
| s11c | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/s11c/.local/bin/claude… | NO CoAgent's settings could not be read: the work folder in the settings … | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. CoAgent's settings could not be read: the work folder in the s… | 0 | 0.58 |
| s11d | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/s11d/.local/bin/claude… | NO CoAgent's settings could not be read: the work folder in the settings … | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. CoAgent's settings could not be read: the work folder in the s… | 0 | 0.58 |
| s12 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/s12/.local/bin/claude … | NO CoAgent's settings could not be read: the excluded folder in the setti… | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. CoAgent's settings could not be read: the excluded folder in t… | 0 | 0.56 |
| s13 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/s13/.local/bin/claude … | NO The work folder /private/tmp/ql2-68cd610/ws/s13/w is not a folder that… | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. The work folder /private/tmp/ql2-68cd610/ws/s13/w is not a fol… | 0 | 0.64 |
| s13m | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/s13m/.local/bin/claude… | OK Work folder: /private/tmp/ql2-68cd610/ws/s13m/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/s13m/w. The fir… | 1 | 1.47 |
| s14a | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/s14a/.local/bin/claude… | NO The work folder /private/tmp/ql2-68cd610/ws/s14a/a\nb is not a folder … | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. The work folder /private/tmp/ql2-68cd610/ws/s14a/a\nb is not a… | 0 | 0.61 |
| s14b | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/s14b/.local/bin/claude… | NO The work folder /private/tmp/ql2-68cd610/ws/s14b/a	b is not a folder t… | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. The work folder /private/tmp/ql2-68cd610/ws/s14b/a\tb is not a… | 0 | 0.59 |
| s14c | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/s14c/.local/bin/claude… | NO The work folder /private/tmp/ql2-68cd610/ws/s14c/ab is not a folder t… | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. The work folder /private/tmp/ql2-68cd610/ws/s14c/a\u{7f}b is n… | 0 | 0.61 |
| sx | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/sx/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/sx/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/sx/w. The first… | 1 | 1.09 |
| sy | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/sy/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/sy/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/sy/w. The first… | 1 | 1.09 |

#### (PG) 8 rows

| row | ready | claude | work folder | add-on | program | plan | start answer | opener calls | secs |
|---|---|---|---|---|---|---|---|---|---|
| g1 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/g1/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/g1/w | OK The CoAgent add-on is installed. | NO CoAgent's program is not running. | OK Ready to start. | Err("Not started. CoAgent's program is not running.") | 0 | 4.05 |
| g2 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/g2/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/g2/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/g2/w. The first… | 1 | 4.74 |
| g3 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/g3/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/g3/w | OK The CoAgent add-on is installed. | NO A CoAgent program is running that this app did not start or cannot vou… | OK Ready to start. | Err("Not started. A CoAgent program is running that this app did not start or ca… | 0 | 4.25 |
| g4 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/g4/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/g4/w | OK The CoAgent add-on is installed. | NO A CoAgent program is running that this app did not start or cannot vou… | OK Ready to start. | Err("Not started. A CoAgent program is running that this app did not start or ca… | 0 | 4.42 |
| g5 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/g5/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/g5/w | OK The CoAgent add-on is installed. | NO CoAgent's program did not answer as expected: CoAgent's program does n… | OK Ready to start. |  | 0 | 14.10 |
| g7 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/g7/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/g7/w | OK The CoAgent add-on is installed. | NO CoAgent's program is not running. | OK Ready to start. |  | 0 | 0.71 |
| g8 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/g8/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/g8/w | OK The CoAgent add-on is installed. | NO CoAgent's program is not running. | OK Ready to start. |  | 0 | 0.70 |
| g8b | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/g8b/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/g8b/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. |  | 0 | 0.58 |

#### (Q) 20 rows

| row | ready | claude | work folder | add-on | program | plan | start answer | opener calls | secs |
|---|---|---|---|---|---|---|---|---|---|
| q1 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/q1/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/q1/a b | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/q1/a b. The fir… | 1 | 1.40 |
| q2 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/q2/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/q2/it's | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/q2/it's. The fi… | 1 | 1.05 |
| q3 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/q3/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/q3/say "hi" | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/q3/say \"hi\". … | 1 | 1.06 |
| q4 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/q4/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/q4/$HOME | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/q4/$HOME. The f… | 1 | 1.06 |
| q5 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/q5/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/q5/`id` | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/q5/`id`. The fi… | 1 | 1.06 |
| q6 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/q6/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/q6/a;b | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/q6/a;b. The fir… | 1 | 1.04 |
| q7 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/q7/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/q7/$(id) | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/q7/$(id). The f… | 1 | 1.06 |
| q8 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/q8/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/q8/-rf | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/q8/-rf. The fir… | 1 | 1.06 |
| q9 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/q9/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/q9/é | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/q9/é. The first… | 1 | 1.07 |
| q10 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/q10/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/q10/é | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/q10/e\u{301}. T… | 1 | 1.08 |
| q11 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/q11/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/q11/😀 | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/q11/😀. The firs… | 1 | 1.03 |
| q12 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/q12/.local/bin/claude … | NO Choose your work folder first (screen 3). | OK The CoAgent add-on is installed. | NO CoAgent's program is not running. | NO Nothing can be started until the parts above are ready. | Err("Not started. Choose your work folder first (screen 3). CoAgent's program is… | 0 | 0.51 |
| q13 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/q13/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/q13/!bang | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/q13/!bang. The … | 1 | 1.05 |
| q14 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/q14/.local/bin/claude … | NO Choose your work folder first (screen 3). | OK The CoAgent add-on is installed. | NO CoAgent's program is not running. | NO Nothing can be started until the parts above are ready. | Err("Not started. Choose your work folder first (screen 3). CoAgent's program is… | 0 | 0.42 |
| q15 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/q15/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/q15/a/b&c | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/q15/a/b&c. The … | 1 | 1.07 |
| q16 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/q16/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/q16/xxxxxxxxxxxxxxxxxxxxxxxxx… | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/q16/xxxxxxxxxxx… | 1 | 1.03 |
| q17 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/q17/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/q17/%PATH% | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/q17/%PATH%. The… | 1 | 1.05 |
| q18 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/q18/.local/bin/claude … | NO The work folder /private/tmp/ql2-68cd610/ws/q18/a\nb is not a folder t… | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. The work folder /private/tmp/ql2-68cd610/ws/q18/a\nb is not a … | 0 | 0.62 |
| q19 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/q19/.local/bin/claude … | NO The work folder /private/tmp/ql2-68cd610/ws/q19/a	b is not a folder th… | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. The work folder /private/tmp/ql2-68cd610/ws/q19/a\tb is not a … | 0 | 0.63 |
| q20 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/q20/.local/bin/claude … | NO The work folder /private/tmp/ql2-68cd610/ws/q20/ab is not a folder th… | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO Nothing can be started until the parts above are ready. | Err("Not started. The work folder /private/tmp/ql2-68cd610/ws/q20/a\u{7f}b is no… | 0 | 0.62 |

#### (Q-homes) 7 rows

| row | ready | claude | work folder | add-on | program | plan | start answer | opener calls | secs |
|---|---|---|---|---|---|---|---|---|---|
| hq1 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/a b!/.local/bin/claude… | OK Work folder: /private/tmp/ql2-68cd610/ws/hq1/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/hq1/w. The firs… | 1 | 1.07 |
| hq2 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/d$x/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/hq2/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/hq2/w. The firs… | 1 | 1.03 |
| hq3 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/b`q/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/hq3/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/hq3/w. The firs… | 1 | 1.07 |
| hq4 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/q"q/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/hq4/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/hq4/w. The firs… | 1 | 1.00 |
| hq5 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/s;c/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/hq5/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/hq5/w. The firs… | 1 | 1.04 |
| hq6 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/é/.local/bin/claude → … | OK Work folder: /private/tmp/ql2-68cd610/ws/hq6/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/hq6/w. The firs… | 1 | 1.06 |
| hq7 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/-h/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/hq7/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/hq7/w. The firs… | 1 | 1.02 |

#### (E) 6 rows

| row | ready | claude | work folder | add-on | program | plan | start answer | opener calls | secs |
|---|---|---|---|---|---|---|---|---|---|
| e1 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/e1/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/e1/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/e1/w. The first… | 1 | 1.05 |
| e1b | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/e1b/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/e1b/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/e1b/w. The firs… | 1 | 1.06 |
| e1c | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/e1c/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/e1c/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/e1c/w. The firs… | 1 | 1.02 |
| e1d | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/e1d/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/e1d/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/e1d/w. The firs… | 1 | 1.05 |
| e1e | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/e1e/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/e1e/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/e1e/w. The firs… | 1 | 1.05 |
| e1f | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/e1f/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/e1f/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/e1f/w. The firs… | 1 | 1.03 |

#### (L) 8 rows

| row | ready | claude | work folder | add-on | program | plan | start answer | opener calls | secs |
|---|---|---|---|---|---|---|---|---|---|
| l1 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/l1/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/l1/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/l1/w. The first… | 1 | 1.09 |
| l2 |  |  |  |  |  |  | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/l2/w. The first… | 2 | 1.37 |
| l3 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/l3/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/l3/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO The start file cannot be written: /private/tmp/ql2-68cd610/hm/l3/Libra… | Err("Not started. The start file cannot be written: /private/tmp/ql2-68cd610/hm/… | 0 | 0.65 |
| l4 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/l4/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/l4/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO The start file cannot be written: /private/tmp/ql2-68cd610/hm/l4/Libra… | Err("Not started. The start file cannot be written: /private/tmp/ql2-68cd610/hm/… | 0 | 0.66 |
| l5 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/l5/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/l5/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO The start file cannot be written: /private/tmp/ql2-68cd610/hm/l5/Libra… | Err("Not started. The start file cannot be written: /private/tmp/ql2-68cd610/hm/… | 0 | 0.65 |
| l6 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/l6/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/l6/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/l6/w. The first… | 1 | 1.11 |
| l7 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/l7/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/l7/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/l7/w. The first… | 1 | 1.11 |
| l8 | False | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/l8/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/l8/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | NO The start file cannot be written: /private/tmp/ql2-68cd610/hm/l8/Libra… | Err("Not started. The start file cannot be written: /private/tmp/ql2-68cd610/hm/… | 0 | 0.67 |

#### (C-sandbox) 2 rows

| row | ready | claude | work folder | add-on | program | plan | start answer | opener calls | secs |
|---|---|---|---|---|---|---|---|---|---|
| b1sb | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/b1sb/.local/bin/claude… | OK Work folder: /private/tmp/ql2-68cd610/ws/b1sb/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/b1sb/w. The fir… | 1 | 1.58 |
| q2sb | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/q2sb/.local/bin/claude… | OK Work folder: /private/tmp/ql2-68cd610/ws/q2sb/it's | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/q2sb/it's. The … | 1 | 1.28 |

#### (M-reruns) 3 rows

| row | ready | claude | work folder | add-on | program | plan | start answer | opener calls | secs |
|---|---|---|---|---|---|---|---|---|---|
| e1m | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/e1m/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/e1m/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/e1m/w. The firs… | 1 | 1.44 |
| q2m | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/q2m/.local/bin/claude … | OK Work folder: /private/tmp/ql2-68cd610/ws/q2m/it's | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/q2m/it's. The f… | 1 | 3.02 |
| s13m | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/s13m/.local/bin/claude… | OK Work folder: /private/tmp/ql2-68cd610/ws/s13m/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/s13m/w. The fir… | 1 | 1.47 |

#### (extra) 2 rows

| row | ready | claude | work folder | add-on | program | plan | start answer | opener calls | secs |
|---|---|---|---|---|---|---|---|---|---|
| x1 | (no result) |||||||||
| x2 | True | OK CoAgent will start: /private/tmp/ql2-68cd610/hm/x2/.local/bin/claude →… | OK Work folder: /private/tmp/ql2-68cd610/ws/x2/w | OK The CoAgent add-on is installed. | OK CoAgent's program is running. | OK Ready to start. | Ok("A Terminal window was opened for /private/tmp/ql2-68cd610/ws/x2/w. The first… | 1 | 1.06 |

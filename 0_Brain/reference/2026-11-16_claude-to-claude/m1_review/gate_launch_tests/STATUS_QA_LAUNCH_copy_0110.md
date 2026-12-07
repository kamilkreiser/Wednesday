# STATUS QA-LAUNCH-2 (independent check of lane LAUNCH, head 68cd610)

Started: Tue  8 Dec 2026 00:21:35 AEDT
Verdict file: /Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_LAUNCH_verdict.md (IN PROGRESS); evidence /Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_launch_tests/; Q=/private/tmp/ql2-68cd610 (did not exist at start; created 0700).


## Section 0 facts (all match the brief)
- ls-remote: launch=68cd610ac1a5d54547917e7d088d26eca4047061 (=H), main=3266ab971e28b7827e26e761f420d412b02b1a5c (=M).
- merge-base --is-ancestor M H: exit 0. Merges M..H: `68cd610 50fb78d 3266ab9` and `8349839 2358d33 3f800cd`; both second parents are ancestors of M (exit 0 each).
- Lane STATUS last two non-empty lines: `68cd610ac1a5d54547917e7d088d26eca4047061` / `READY FOR QA LAUNCH`.
- diff --name-only M H | wc -l = 30 (numstat in evidence 00_numstat.txt).
- LaunchAgents record 0: 44ff8f74714df2fae8cfc80e1fa2b5b7bea507b62ec2ef744c6e4c4d5e28e590


## BLIND LIST (written Tue  8 Dec 2026 00:24:22 AEDT; from M files and the product diff only)
Line refs are to `git diff M H` product files at H (re-read at H in the cells).
- BL-1 (1) An argument the owner did not choose: `plan.rs` builds args with `launch_args(os, plugin_dir, &LaunchOptions::default())`; risk is a second construction path or a test-only `LaunchOptions{pc_skip_permissions:true}` reaching production; a plugin dir starting `-` (impossible: absolute). Observation: plan args == `[--plugin-dir, <P(home)>]` in every (B1)/(Q)/(R) row; S7 grep for `pc_skip_permissions|dangerously|permission-mode` in src/launch, commands, tray, ui = 0. Cells (Q),(S7),(R).
- BL-2 (2) Interpreter on a path, Mac: the launch file is read by /bin/sh; `sh_quote` must make every path one single-quoted word incl. `'`; `cd -- '<ws>'`. Hidden interpreter: Terminal runs the .command via the owner's login shell (zsh) which receives the FILE PATH as text -> `F(home)` path itself (home with `$`, backtick, `'`, space) is typed/parsed by zsh? Observation: H1-H7 homes through fake-open (kernel exec) cannot show Terminal's own handling: READ-only/UNVERIFIED unless (R). Cells (Q),(S7).
- BL-3 (2) PC: a `.cmd` never run; shim reader must refuse `node.exe ... cli.js %*` (WO-17), extra lines, `<rel>` with `..`/`%`; PATH entries with `%VAR%`/relative skipped. Console order (PATHEXT: .COM .EXE .BAT .CMD) vs finder order (.exe then .cmd only) -> a `claude.bat`/`.com` earlier is what the owner's console runs but is ignored. Cells (F W1-W12), (S7).
- BL-4 (3) Program checked != launched: check runs `--version` on canonical `p.run`, file execs canonical path; re-pointing place 1 between check and start must make the START's own version run see the new target (start re-runs gather). Residual: canonical target's bytes replaced between version run and Terminal exec (TOCTOU, not closable). Also the version run's PATH (found_at's folder first) differs from the window's login-shell PATH -> a `#!/usr/bin/env node` script may run a different node in the window. Cell (V) re-point rows; READ find_mac.rs probe().
- BL-5 (4) Variables, Mac: MAC_REMOVE relies on `/usr/bin/env -0` (present on this macOS: probed `env -0` prints NUL records), BSD `tr '\n\0' '\001\n'` and `sed`; a NAME holding a newline (`ANTHROPIC_X<LF>Y`) is turned into `ANTHROPIC_X\001Y` so `-u` misses it -> that variable reaches claude IF /bin/sh (bash 3.2 posix) exports such a name. A value with `<LF>ANTHROPIC_FAKE=1` must not yield a removal of a fake name nor run anything. Observation: E1-E1f stand-in env records; `Q/out/e1` absent. Cells (E).
- BL-6 (4) PC: env_clear + PC_PASS, case-insensitive; `Claude_Config_Dir`, `anthropic_api_key`, `ClaudeCode` must not pass; version run env same list. Cell (E2),(E3).
- BL-7 (5) Start the check refuses: `start_with` calls `gather` then `spawn` only if ready; plan only Some when ready. Risk: plan_part computed even when claude part blocked (it is: plan waits). Each of B2-B15 must leave fake-open unrecorded and F(home) unwritten. Note B15 (my coagentd, not the app's): Program part must be blocked via page_ask's not-ours refusal. Cell (B).
- BL-8 (6) Launch file trusted/followed: `write_launch_file` reads with O_NOFOLLOW, writes `.new` create_new+O_NOFOLLOW, renames. Risks: `.new` as a HARD link to an outside file (regular -> removed: only unlinks entry; fine) ; launch dir created 0755 then chmod (brief window); `L(home)` pre-existing 0755 silently chmodded (L7: is that a write outside? it is L(home) itself). Kill between create and rename leaves `.new` (K). Cells (L),(K).
- BL-9 (6) Protection: lane doc (mod.rs ~L20-24 of the file) says no `--gate-dir` covers `<CoAgent>/launch` yet; main's service doc says Mac daemon gets `--gate-dir <CoAgent>` -> the doc is likely STALE and (P) should show a deny. Cell (P), (W).
- BL-10 (7) Writes outside L(home): the check itself runs `claude --version` (owner program) which may write its own files (real claude would write ~/.claude*? stand-ins don't) ; addon check must not render; `page_ask` writes `C(home)/service/app.log` and may adopt -> service files. Decoys under `.claude`, `.claude.json`, `ccd/`. Cell (C) + sandbox-exec.
- BL-11 (8) Page widened: claude.js must invoke only `cmd_claude_check`/`cmd_start_claude` with no args; no `disabled` written (it uses `hidden`); index.html removed a `disabled` button (allowed?) ; script rule of as_web_view_rules must be a closed list (P-7/P-8). claude.js comment says the check runs "never on page load" but `claudePanel()` runs on DOMContentLoaded when hash is `#start-claude` (show_main navigates). Cells (S7),(G7),(W).
- BL-12 (9) Settings: Work-folder part reads only via `crate::settings::read(<data_dir parent>)`; main's reader does NOT refuse LF/TAB/DEL in workspace -> lane's `has_control` must; a link work folder refused by symlink_metadata. Swap race: folder replaced by a link after the start's check and before Terminal's `cd` -> window cwd = link target while the daemon gates the literal path (`cd` follows links). Cells (S) S1-S14 + attack.
- BL-13 (10) Program part: OK only on `Ok(Ok(_))` of `page_ask(&Request::Status)`; `program_state_of` maps `NotRunning` to a lane text ("CoAgent's program is not running.") — rewording vs "shown in its own words"? Outer Err shown verbatim. A check press can: write app.log, set the tray line to RunningOutsideUnchecked, ADOPT an adoptable daemon (owner/generation change), hold the service mutex up to ANSWER_TIMEOUT 5 s (G5 silent socket) blocking Start session/Quit. Cells (PG) G1-G8.
- BL-14 (10) A client outside page_ask: `src/launch/**` must not build `Client` or call `.call(`/`.ask(`; commands.rs bodies call `page_ask` once each. Cell (PG READ by program) with must-fire control.
- BL-15 (11) Tray: arm `start_claude` -> `show_main(app, Some("start-claude"))` only; fixed literal; `start_session` arm byte-equal; menu order (Mac 8 items, PC 6). A tray press shows the panel which RUNS a check (runs `claude --version`) - a program start by the tray, though no window. Cell (Y).
- BL-16 (12) Tests that cannot fail: ln_* tests that use stand-ins could pass when the stand-in never ran (empty record file read as "no forbidden name"); version timing rows could pass by bound; red controls that fire on setup panic. Cell (RC),(M).
- BL-17 (12) Guard narrowing: as_client_has_six_commands step 7 exemption for `src/launch/` — a neighbour `src/launcher/` or `src/launch_x.rs` must still be caught (P-1,P-2); the one removal allowance must not cover a second `remove_file` (P-9). Cell (G7).
- BL-18 (3)/(5) Version table: Mac TooOld/Unreadable blocked; PC Unreadable starts with a line; V6 non-zero exit -> Unreadable; V7 sleep 30 s bounded at 10 s and the sleeper killed+reaped (but a grandchild of a `#!` stand-in may survive); V8 1 MiB -> Unreadable; V10 non-UTF-8 -> Unreadable. Cell (V).

### Comparer rules (cells Q and C), fixed before any run
- (Q) argument bytes: the stand-in records `sys.argv` via `os.fsencode` of each argv element as received from the kernel (argv[1:] after the program), compared byte-for-byte with the input path bytes (`os.fsencode` of the folder created). NO Unicode normalisation (NFC/NFD compared as raw bytes; Q10 recorded with its actual on-disk bytes from `os.listdir` of the parent as bytes), no trailing-separator stripping, no case folding. Working folder: `os.getcwdb()` (physical) AND `$PWD` bytes, each compared to the realpath bytes of the created folder (getcwdb) and the literal path (PWD). Environment: `os.environb` as an ordered list of (name,value) byte pairs; graded by names (exact bytes) for presence/absence, values compared byte-exact for kept names.
- (C) "nothing outside L(home)": trees listed = the WHOLE throwaway home and the whole `Q/out`; each row: relative path, type (f/d/l/other), size, mode (octal 4 digits), link target (readlink bytes, hex), sha256 for regular files; mtime recorded for decoys only. Diff before vs after; allowed changes: paths under `C(home)/launch/**`, `D(home)/**`, `C(home)/service/**`. Anything else (new, gone, changed type/size/mode/target/hash) is reported. Listings by Python `os.lstat` walk without following links.

Blind list complete: Tue  8 Dec 2026 00:24:22 AEDT
AFTER-BLIND opened at: (next line)
AFTER-BLIND opened at: Tue  8 Dec 2026 00:24:23 AEDT


## Section 2 reads (Tue  8 Dec 2026 00:26:02 AEDT)
Read: AFTER-BLIND (whole); lane brief (rulings, items, rules, files, invariants, sec 7, RULED whole; W- section read); ADDENDUM-1 whole; ADDENDUM-2 rulings/overtakes/PART B/C/NOT/STOP (resolution programs' bodies not re-read: their results are checked by (H)); ADDENDUM-3 rulings, PART C, D, NOT, STOP (PART B table read via lane STATUS); ADDENDUM-3 FOR-FRIDAY whole; the three second-reader files by heading + the AFTER-BLIND's summary of them; ADDENDUM-4 rulings/overtakes; lane STATUS 70-835 (lines 1-69 base figures not re-read); commit messages M..H; product diff whole (blind). Test files at H: headers + ln_support.

### Lane tests my blind list did not have
- ln_addon_state's tie of AddonState to render_into_with (Current<=>AlreadyCurrent, Differs<=>Exists).
- ln_verdict_table's by-address tie of the shown texts to version_verdict's own return.
- ln_find_pc search 2 (USERPROFILE places) and Path-entry skipping rows (I had them only as W10/W11 cells).
- ln_mac_start_standin: CLAUDE_CONFIG_DIR equal to the CoAgent folder refused (forbidden()).
- ln_program_state's source rule (page_ask once per command body; no client under src/launch/) with 3 red controls.
- ln_check_states: every part-state x others-OK combination and all-blocked.
- ln_no_skip_option banning env_remove (FL-1: step 7's `remove_` does not catch it).
- ln_version_run pinning the 10 s production bound.

### My blind items the lane did not test
- BL-5: an ANTHROPIC_ NAME holding a newline (tr turns it into byte 1, so `-u` misses it) -> E1f.
- BL-4: re-pointing place 1 between a check and a start (which program the start's version run and the file name); a #! script's version-run PATH vs the window's PATH.
- BL-9: no live gate decision for a Write of F(home) was ever run (lane: 'not shown in a run') -> (P).
- BL-12: the work folder swapped for a link between the start's check and the window's `cd` -> (S) attack.
- BL-13: what a check press does to the service beyond rows s/o: adoption, owner/generation, tray line on G3/G4, lock wait (G8), silent holder (G5) -> (PG).
- BL-15: nothing drives the tray item or pins the menu (known open item 3) -> (Y) READ.
- BL-3: PATHEXT order: a `claude.bat`/`.com` earlier on Path is what the console runs; the finder ignores it -> W12 graded by the ruled table.
- BL-8: L(home) present 0755 silently chmodded to 0700 (L7); a killed write (K); hard links at `.new`.
- BL-10: a second write net (sandbox-exec) and decoy mtimes across EVERY row, not only the start rows.
- BL-2: homes whose own path holds `$`, backtick, `"`, `;`, `-h` (H1-H7): F(home)'s quoting of the add-on path.
- BL-18: the V7 sleeper's fate after the bound (killed and reaped? grandchildren?).
- BL-11: claude.js's comment 'never on page load' vs claudePanel() called on DOMContentLoaded when the hash is #start-claude.
- The one real launch (R).


## 00:34 update
- (T) suite from Q/h, target Q/th: build 0, fmt 0, clippy 0, test 0 (190 s), --list 0, four `cargo deny` 0. 57 `test result:` lines, 86 passed / 0 failed / 0 ignored. `Compiling coagent-app v0.0.1 (/private/tmp/ql2-68cd610/h/apps/desktop/src-tauri)` 3 times in the log. Lay against the lane's claim: pending.
- (H) scope: PASS. 30 names; the owned-path filter prints nothing (grep exit 1); its control prints `apps/desktop/ui/app.js`. 63 NOT-this-lane paths: object ids equal at M and H (0 problems); absent-path control refused (exit 1). lib.rs: exactly 3 `+`, no `-`. commands.rs: 26 added / 0 removed; M's 178 lines = H's first 178 (cmp 0). tray.rs: start_session arm byte-equal (cmp 0; the one-byte control differs). index.html: the 4 expected hunks, `disabled` added 0. The three pinned tests: additions per the rulings only (logs Q/logs/cell_H_*.log).
- Socket figures (Q = 24 bytes): home `Q/hm/<n>` with n <= 11 bytes gives at most 24+4+11+57 = 96 bytes (bound 103). Computed: f1 87, kmeasure 93, `a b!` 89, 11-byte name 96; R home `Q/L/h` 85. COAGENT_TEST_SCRATCH used by suite: `Q/it` = 27 bytes (bound 32).
- Harness: `Q/hx` = `Q/h` + `apps/desktop/src-tauri/tests/qa_ln_run.rs` only (`diff -r`: that file only, plus the repo's own two directory-loop links, reported for both trees). Built in Q/thx. Python for stand-ins: `/usr/bin/python3` (Xcode 3.9.6).
- Service per row: main's `Service::new(Config{..})` as `Run::mac_probe` does: `mac: true`, env HOME=<row home>, PATH=/usr/bin:/bin, TMPDIR=Q/tools/tmp; listen 127.0.0.1:<free port>; address Err; restarts (2, 600 s); adopted_probe 1000 ms, silent_probe 500 ms (short, so their periods can be watched in (PG)).


## 00:48 update (rows in Q/rows/<name>: spec.json, result.json, drive.json)
- (F) 11 rows: as the ruled table (chosen, refused reasons, also-found, outside-home). Only `L(home)` written.
- (V) 10 rows + PC column (rows v<n>w) + re-point: Mac V1-V3 start (V2/V3 with the tested-range warning), V4-V10 blocked; PC column starts in all ten (TooOld and unreadable with warnings). V7: 10 s bound, the sleeper gone. Re-point: the start re-ran `--version` on `claude-b` and launched `claude-b`; with `claude-b294` the start was refused. Version runs: no listed name; PATH `<place folder>:/usr/bin:/bin:/usr/sbin:/sbin`; their working folder is the app's own (Note).
- EXTRA row v9t (outside the closed set): a mode-0700 text file WITHOUT `#!` at place 1 is run by /bin/sh (ENOEXEC fallback): version accepted, start opened, its `touch` ran. Note.
- Harness artifacts, recorded: `/usr/bin/python3` (the Xcode shim) adds CPATH, LC_CTYPE, LIBRARY_PATH, MANPATH, SDKROOT, __CF_USER_TEXT_ENCODING to every stand-in's environment (control: `env -i` shows the same six); the comparer ignores exactly these six.
- (B) 15 rows: B1 opens; B2-B15 refused, opener never called, `F(home)` never written. The Plan part says "Ready to start." while the Add-on or Program part is blocked (B2-B8, B15; `ready` false): words finding. The Work-folder refusal says "is not a folder that exists" for a link (B11) and a control character (B12): words finding.
- (S) 20 rows + SX/SY: every refusal is main's Display text with the prefix "CoAgent's settings could not be read: "; S8 4096 OK, 4097 TooBig; S13 link and S14 LF/TAB/DEL refused by LAUNCH. PROCESS NOTE: S3-S7, S9-S12 first ran with a setup bug of mine (the post script did not run: a placeholder broke a bytes literal; the harness did not check its exit). Those runs are in Q/_quarantine_20261208; the harness now fails a row on a failed post script (control row x1 fails, exit 101); S3-S12 re-run once. SX (swap to a link after the check, inside fake-open before exec): the window's working folder is the link's TARGET, $PWD the literal; gate `--workspace` stays the literal path. SY: settings rewritten after the check: no effect on that start.
- (PG) 8 rows: G3/G4 one check press turns the tray line to RunningOutsideUnchecked and the owner Foreign (G4: two app.log lines; G3: none, the service folder absent); G5 each press waits 5.0 s; G7 after Quit "not running"; G8/G8b no overlap achieved (quit 0.05 s, start 0.12 s): waiting not measured. No press started or stopped a daemon.
- (Q) 20 + 7 homes: all clean by program (argv, cwd = realpath, $PWD = literal, each path one single-quoted word, no shell effect); Q12/Q14 refused by main's writer (not counted); Q18-Q20 refused by LAUNCH.
- (E) E1-E1f clean (no listed name in window or version runs; no file made; the exported function not run). EXTRA row x2 (outside the closed set, BL-5): a name BEGINNING `ANTHROPIC_` and holding a newline reaches the window (the `tr` turns the newline into 0x01, so `-u` names a different variable). Finding; outside the closed set.
- (L) 8 rows: L2 tamper rewritten (no pwned), L3/L4/L5/L8 refused without following, victim unchanged, L6 stale `.new` removed and the start made, L7 0755 made 0700. L4's refusal says "add-on folder" for the launch folder (words).


## 00:46 update (heading corrected at 00:51: it first said 00:53, a time I typed, not read from `date`)
- (P) TESTED: daemon started by main's `Service` with main's Mac arguments (`ps`: `coagentd --data-dir <C>/data --gate --workspace <ws> --gate-dir <C> --gate-dir Q/tr/debug --audit --idle-exit-secs never`). `coagentd ctl` gate request, PreToolUse Write of F(home): `deny`, "coagent: never allowed in a linked session (gate configuration directory declared by the caller); the owner can do this outside it". Controls: a file in the work folder: `ask`; `C/launchX/f`: `deny` (the whole C is a gate dir). So the U2 doc line "no `--gate-dir` covers `<CoAgent>/launch` yet" is false at H (report-only, against the coordinator).
- (K) measured 20 writes: median 5.78 ms, max 9.05 ms. 40 kills, delays 0 to 13.6 ms after the child's start mark: 28 writes finished before the kill; 12 killed: file = old in all 12, `.new` left in 11. No partial file. The next write: file = new in all 40, no `.new` left.
- (C) every row's whole home + Q/out listed before/after (125 rows): no lane write outside L(home), D and service. Five changes outside, all my own row steps (v1b/v1c re-point link; sy settings rewrite); Q/out: sx/sy setup and v9t's shell-run file. Decoys unchanged (sha256; mtime not after the row's spec). sandbox-exec: control `touch` outside Q "Operation not permitted"; b1sb and q2sb pass under the profile, clean.
- Q3 EVENT (section 8, corrected once, no answer needed): my decoy-mtime rule (mtime = birth time) was wrong: my own setup writes the bytes microseconds after creating the file. Corrected on the outputs already made to "mtime not after the row's spec.json"; must-fire control (mtime after spec) fires. The listing's sha256 rule was unaffected.
- Plants next (each its own copy Q/p<n> and empty target Q/tp<n>), tests named BEFORE running: P-1 as_client_has_six_commands; P-2 as_client_has_six_commands; P-3 as_client_has_six_commands; P-4 ln_no_skip_option; P-5 as_client_has_six_commands; P-6 as_client_has_six_commands; P-7 as_web_view_rules; P-8 as_web_view_rules; P-9 as_client_has_six_commands; P-10 as_client_has_six_commands.

STOP Q3: decoy-mtime comparer rule corrected once with a must-fire control (above); no answer needed, continuing

## 00:49 mutants (heading corrected at 00:51: it first said 01:00), named before they run (exact edits; each anchor asserted once at H; script Q/scripts/mutants.py)
    M-1: tests ['ln_mac_script']
       apps/desktop/src-tauri/src/launch/plan.rs: "        if b == b'\\'' {\n" -> "        if false && b == b'\\'' {\n"
    M-2: tests ['ln_verdict_table']
       apps/desktop/src-tauri/src/launch/version.rs: '(Os::Mac, VersionVerdict::Unreadable) => Effect::Blocked(words::UNREADABLE_MAC_TEXT),' -> '(Os::Mac, VersionVerdict::Unreadable) => Effect::Start(Some(words::UNREADABLE_MAC_TEXT)),'
    M-3: tests ['ln_pc_plan']
       apps/desktop/src-tauri/src/launch/find_pc.rs: '            Some(Ok(exe)) => take(f, exe, candidate.to_string()),' -> '            Some(Ok(_exe)) => take(f, candidate.to_string(), candidate.to_string()),'
    M-4: tests ['ln_find_pc']
       apps/desktop/src-tauri/src/launch/find_pc.rs: '    for dir in path_folders(path.unwrap_or("")) {\n        f.searched.push(dir.clone());\n        for name in ["claude.exe", "claude.cmd"] {\n            look(&mut f, &join(&dir, name), probe);\n        }\n    }' -> '    let dirs = path_folders(path.unwrap_or(""));\n    for dir in &dirs {\n        f.searched.push(dir.clone());\n    }\n    for name in ["claude.exe", "claude.cmd"] {\n        for dir in &dirs {\n            look(&mut f, &join(dir, name), probe);\n        }\n    }'
    M-5: tests ['ln_addon_state']
       apps/desktop/src-tauri/src/launch/addon.rs: '    m.permissions().mode() & 0o777 == if folder { 0o700 } else { 0o600 }' -> '    true || m.permissions().mode() & 0o777 == if folder { 0o700 } else { 0o600 }'
    M-6: tests ['ln_mac_script', 'ln_pc_plan']
       apps/desktop/src-tauri/src/launch/plan.rs: 'exec /usr/bin/env -u CLAUDE_CONFIG_DIR -u CLAUDECODE' -> 'exec /usr/bin/env -u CLAUDECODE'
       apps/desktop/src-tauri/src/launch/plan.rs: 'NEVER_PASS: [&str; 3] = ["CLAUDE_CONFIG_DIR", "CLAUDECODE", "CLAUDE_CODE_ENTRYPOINT"]' -> 'NEVER_PASS: [&str; 3] = ["QA_NOT_A_NAME", "CLAUDECODE", "CLAUDE_CODE_ENTRYPOINT"]'
    M-7: tests ['ln_check_states']
       apps/desktop/src-tauri/src/launch/mod.rs: '    let (c, plan) = gather(ctx, program);\n    if !c.ready {' -> '    let (c, plan) = gather(ctx, &ProgramState::Answers);\n    let _ = program;\n    if !c.ready {'
    M-8: tests ['ln_pc_plan', 'ln_no_skip_option']
       apps/desktop/src-tauri/src/launch/plan.rs: '        args: launch_args(Os::Windows, plugin_dir, &LaunchOptions::default()),' -> '        args: {\n            let mut a = launch_args(Os::Windows, plugin_dir, &LaunchOptions::default());\n            a.push("--dangerously-skip-permissions".into());\n            a\n        },'
    M-9: tests ['ln_mac_script', 'ln_mac_start_standin']
       apps/desktop/src-tauri/src/launch/plan.rs: '-u CLAUDE_CODE_ENTRYPOINT \\"$@\\" ";' -> '-u CLAUDE_CODE_ENTRYPOINT ";'
    M-10: tests ['ln_mac_start_standin']
       apps/desktop/src-tauri/src/launch/mod.rs: '    if current.as_ref() != Some(&(bytes.to_vec(), 0o700)) {' -> '    if current.is_none() {'
       apps/desktop/src-tauri/src/launch/mod.rs: '    if back != (bytes.to_vec(), 0o700) {' -> '    if false && back != (bytes.to_vec(), 0o700) {'
    M-11: tests ['ln_settings_view', 'ln_check_states']
       apps/desktop/src-tauri/src/launch/mod.rs: '    let is_folder = std::fs::symlink_metadata(w)' -> '    let is_folder = std::fs::metadata(w)'
    M-12: tests ['ln_program_state']
       apps/desktop/src-tauri/src/launch/mod.rs: '        Err(line) => ProgramState::Blocked(line),' -> '        Err(_line) => ProgramState::Answers,'
    M-13: tests ['ln_settings_view']
       apps/desktop/src-tauri/src/launch/mod.rs: '        Err(why) => {\n            return (\n                Part::blocked(vec![format!(\n                    "CoAgent\'s settings could not be read: {why}."\n                )]),' -> '        Err(_why) => {\n            return (\n                Part::blocked(vec![format!(\n                    "{}", words::NO_WORK_FOLDER_TEXT\n                )]),'
- M-7 note: the AFTER-BLIND gives no exact edit; "the start skips the re-check" is made as the start ignoring the check's answer about CoAgent's program (`gather(ctx, &ProgramState::Answers)`), the one re-check a single edit can drop (gather itself withholds the plan when not ready).
- M-6 and M-10 are two hunks in one file each (the AFTER-BLIND names both halves). M-14 not run (NOT CHECKED).
- (S7) by program (Q/logs/s7.log): process starts in src only in launch/mod.rs, launch/version.rs and service/*; zero interpreter words over src+ui (control fires); `#!/bin/sh` only as data (plan.rs:250); zero skip/permission words in launch, commands.rs, tray.rs, ui (they live only in plugin/launch.rs); LaunchOptions only `::default()` (3 uses); opener `/usr/bin/open`, `-b com.apple.Terminal`; fake-open only under tests/; one removal in launch/ (mod.rs:577); claude.js none of the ten words; index.html two script tags.
- (Y) READ: item after "Open CoAgent" in both menus; arm `show_main(app, Some("start-claude"))`; start_session arm unchanged (cmp). No test drives the item or pins either menu (git grep, tests/). claude.js runs a check on DOMContentLoaded when the page loads with `#start-claude` (its comment says "never on page load").


## 00:51 update (times from `date` from here on)
- (G7) all ten plants RED on the test's own assertion, each message naming the plant (Q/logs/plant_<n>.log; each `Compiling coagent-app v0.0.1 (/private/tmp/ql2-68cd610/p<n>/apps/desktop/src-tauri)`; 22-23 s each): P-1..P-3, P-5, P-6, P-9, P-10 as_client_has_six_commands.rs:202; P-4 ln_no_skip_option.rs:55 ("env_remove"); P-7 as_web_view_rules.rs:352 ("a script other than the closed list"); P-8 ("claude.js ... more than once"). Comment-only plants are caught (the scan does not cut comments).
- PC rows (pure, rows/pc): W1-W12 as RULING 2 (W1/W4/W10 npm launcher -> its bin\claude.exe, desktop copy "Also found"; W2 desktop earlier -> desktop; W3 the .exe; W5-W9 launcher refused with its reason, desktop copy used; W11, W12 not found: .bat/.ps1/.com/extensionless never taken). Chosen extension .exe in every row. PC (Q) rows: program the WO-15 bin\claude.exe, args `--plugin-dir <plugin>`, the work folder text unchanged, flags 16 (CREATE_NEW_CONSOLE). E2: the plan's list holds only PC_PASS names; none of the listed names in any case.
- WO-16 launcher built from the WO-16 record (windows/2026-11-23_WO-16_results.md), 160 bytes as recorded.


## 01:04 update (time from `date`)
- (M) all 13 mutants RED on their named test's own assertion (Q/logs/mutant_<n>.log, each `Compiling coagent-app v0.0.1 (/private/tmp/ql2-68cd610/m<n>/apps/desktop/src-tauri)`, 21-23 s): M-1 ln_mac_script.rs:190 (file bytes); M-2 ln_verdict_table.rs:69 (Unreadable Start vs Blocked); M-3 ln_pc_plan.rs:129 (.cmd vs bin\claude.exe); M-4 ln_find_pc.rs:77 (desktop copy vs npm's); M-5 ln_addon_state.rs:59 ("a mode changed: Current"); M-6 ln_mac_script.rs:182 (MAC_REMOVE text); M-7 ln_check_states.rs:225 (unwrap_err on Ok "A Terminal window was opened"); M-8 ln_no_skip_option.rs:55 ("--dangerously-skip-permissions"); M-9 ln_mac_script.rs:182; M-10 ln_mac_start_standin.rs:104 (file bytes "echo planted"); M-11 ln_check_states.rs:207 fires FIRST ("part 1: ok=true ... link"); M-12 ln_program_state.rs:96 row s (Answers vs Blocked); M-13 ln_settings_view.rs:46 ("unknown key"). Where two tests were named, cargo stopped at the first failing binary: ln_pc_plan (M-6, M-8) and ln_mac_start_standin (M-9) and ln_settings_view (M-11) did not run.
- (M) harness re-runs, own copies Q/m1x, Q/m6x, Q/m11x (= mutant + qa_ln_run.rs only), own targets: Q2 on M-1: the window's cwd is NOT the work folder, the `cd` line not one word -> reported; E1 on M-6: CLAUDE_CONFIG_DIR reaches the window -> reported; S13 on M-11: the link accepted, the window runs in its target -> reported.
- (RC) each ln_* test alone in Q/th: all exit 0; 21 `red control` lines; 1 SKIPPED (ln_spawn_pc_console, Windows only). U1: row s passes for the right reason (Daemon::start waits for an answer; the red control's direct call answers). Tests no mutant or plant turns red: ln_find_mac, ln_version_run, ln_spawn_pc_console.
- (X) `cargo xwin check` once, offline, Q/twin: EXIT 101, first error `failed to run custom build command for coagent-app` / tauri-winres `NotAttempted("llvm-rc")` (the lane recorded the same). The cfg(windows) code was neither type-checked nor run.
- (T) README block once, as written (only <folder> -> ql2-68cd610/rd; `. scripts/env.sh` first; bash -e -x; env -i COAGENT_TOOLS, PATH, HOME): EXIT 0, 239 s; 56 `test result: ok`, 85 passed, 0 failed. The suite's (and the lane's) 57/86 counts the re-executed `as_join_blob_child` twice under --nocapture (the child's own lines reach the log); same test names pass in both.
- (N) byte scan (needles on the command line only): 0 hits for owner/account names, user, host, home, drive and workspace parts, client names and the WO PC user names, in plain, URL, backslash, JSON \u and UTF-16LE forms, over the 30 added/changed files whole and the commit messages M..H. Hits only for generic folder names that are product words (Claude, coagent, cli, debug, doc, report(s), tmp). Controls: a planted line in a copy of claude.js and a \u-escaped needle, both found. Card ids: 0.
- PROCESS NOTE: one command (RC loop) held a needless `cd /` inside a `$( )` subshell (no effect) and started the ln_* binaries from the session's working folder rather than a wrapper under Q; `find -newer` shows nothing written there.

IN PROGRESS: (W) words table and the PC echo rows; then the verdict draft; (R) last

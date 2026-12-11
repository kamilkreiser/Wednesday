# STATUS QA-WIZARD-2 (independent re-check of lane WIZARD after its one fix)
Brief: /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-11_coagent_QA-WIZARD-2_check_brief.md
Started: 2026-12-11 17:31:56 AEDT. Verdict file: /Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_WIZARD_r2_verdict.md (IN PROGRESS); evidence: /Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_wizard_r2_tests/

## Section 0 facts (read 17:35 AEDT, all as the brief says)
- ls-remote: main d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c, wizard 82617aeec08413eade5180d3596ca2eebd44e22b (= M, H2). cat-file -t H2 = commit.
- log -1 %H %P H2 = "H2 H1"; rev-list --count H1..H2 = 1; merge-base --is-ancestor M H2 exit 0; merge-base M H2 = M.
- STATUS_WIZARD.md last two non-empty lines: 82617aeec08413eade5180d3596ca2eebd44e22b / READY FOR QA WIZARD.
- Q=/private/tmp/qwz2-82617ae (25 bytes) did not exist; made. LaunchAgents record 0: la0.txt sha256 1a499ed27da127da1ed3b5be6c163b5910874a967218c9c140fee2a35de6667c.
- df -g: /private/tmp 294 GiB avail (floor 8), /Volumes/Laptop-DEV 17 GiB avail (floor 2). heavy_runs.sh at 17:32 printed 2 -> no build yet (wait logged below). hw.ncpu = 12.
- Self-report: at ~17:34 one read-only command of mine ran "cd <Q/h/apps/desktop/src-tauri> && cat -n src/setup/addon.rs" in my own shell, against section 3/7's cd rule. Read only, inside Q; no write. Not repeated.

## Socket bound (before any run)
Throwaway homes Q/hm/<name>, name <= 11 bytes: "/private/tmp/qwz2-82617ae/hm/" (29) + 11 + "/Library/Application Support/CoAgent/data/ipc/daemon.sock" (57) = 97 bytes <= 103. OK.
COAGENT_TEST_SCRATCH: Q/it = 28 bytes (README bound 32); Q/i5 28; Q/ix<n> 29.

## Process-environment readers at H2 (home rule, BL-4/BL-6)
- addon::run (std::env::var_os -> plugin::paths_with: COAGENT_APP_DATA_DIR, HOME (Mac), USERPROFILE (PC); plugin::render_into_with -> checks::forbidden: HOME, USERPROFILE, CLAUDE_CONFIG_DIR; checks home check: HOME / USERPROFILE); plugin::default_bin_dir (current_exe); plugin::paths; plugin::render_into; plugin/write.rs reads COAGENT_TEST_SCRATCH. Reached by addon::at_start, addon::last() (ONLY when nothing is kept), commands::cmd_addon.
- wz_start at H2: no test calls at_start or run; both tests that call last() call remember first, so last()'s None arm is never reached. No wz_start test reaches the process environment at H2. Home rule for my runs: HOME, USERPROFILE, CLAUDE_CONFIG_DIR under Q/hm/<name>; COAGENT_APP_DATA_DIR unset; COAGENT_TEST_SCRATCH under Q.

## BLIND LIST (written 2026-12-11 17:35:01 AEDT)
Files of git diff H1 H2 (my own command, --numstat):
  2  1  apps/desktop/src-tauri/src/lib.rs
  39 5  apps/desktop/src-tauri/src/setup/addon.rs
  12 4  apps/desktop/src-tauri/src/setup/words.rs
  111 4 apps/desktop/src-tauri/tests/wz_start.rs
(4 files, all inside the allowed list; wz_words.rs and wz_addon.rs not touched.)

- BL-1 (cover 1) What the wrapper catches. start_step = remember(catch_unwind(AssertUnwindSafe(step)).unwrap_or_else(|_| start_failed())) (addon.rs:134-136). Catches only a panic that UNWINDS out of step. Does NOT catch: abort-type ends (stack overflow, alloc failure abort, panic while panicking/unwinding, panic=abort), a panic in remember() or start_failed() (both run OUTSIDE the catch), and a panic raised while DROPPING the caught payload (the |_| closure drops Box<dyn Any> outside the catch: panic_any of a type whose Drop panics escapes). Profiles at H2: no panic key in any Cargo.toml (24 files) and no .cargo/config* exists; packaging scripts refuse pre-set RUSTFLAGS but NOT CARGO_PROFILE_RELEASE_PANIC (env profile override). Observation: (W) profile grep with control; read of start_step. Cells: (W), X-4.
- BL-2 (cover 2) A panic anywhere in/around at_start still passing wz_start. Inside the step: caught (X-1). Before/after the call in at_start's body: the text check must fire (MW-5, X-2). Inside what the wrapper calls: start_failed/remember/plain are called directly by wz_start_step_panic_is_caught, so a panic there reds that test (read). Around the call in lib.rs's .setup (a panic line before or after "setup::addon::at_start();"): check_lib only checks order/count/"?" -> PASSES wz_start; but that is outside the add-on step (read only, lib.rs:49-57; wz_start.rs check_lib). X-3 (no wrapper) must red only via the text check, since no test runs at_start itself. Cells: MW-5, X-1, X-2, X-3.
- BL-3 (cover 3) The text check (wz_start.rs check_at_start). Rule: "pub fn at_start() {" occurs exactly once in addon.rs; body = text after it up to the first "\n}\n", trimmed, must EQUAL "start_step(|| run(Why::AppStart, true));". Passes wrongly: same text but start_step/run meaning changed elsewhere (X-4 is caught by the other test; a shadowing use/alias would pass); a panic in lib.rs around the call. Fails wrongly: any reformat/comment in the body, CRLF. Red controls only add an MW-5 line after/before the call: they notice contains/starts_with/ends_with loosenings, but NOT removal of the "exactly once" head check (a second, cfg'd or doc-quoted at_start). Cells: X-5 (contains), X-5b (starts_with); read for the uniqueness loosening.
- BL-4 (cover 4) Shared kept-answer static under parallel threads. Touchers in wz_start: wz_start_answer_kept_for_screen_4 and wz_start_step_panic_is_caught (both remember then last). Both take KEPT for the whole body (read). No other wz_start test touches LAST. The lock is poison-tolerant. Without it, A's remember/last can interleave with B's remember -> wrong-answer assert. Window is a few instructions: expect rare red. Separate test binaries are separate processes (no cross-binary sharing). Cells: X-6 (200 runs w/o lock), (T2) 1+20 runs, X-6 control 200 runs.
- BL-5 (cover 5) The new sentence ADDON_START_FAILED = "CoAgent could not check its add-on at start. You can check again on this screen." (words.rs, Side::Both, in ALL). wz_words: claim scan over every non-Mac sentence (CLAIMS has "checked","only check","checked by"... but not bare "check") -> letter passes; but its spirit (R6: a PC screen never says "checked"; NoHome got its own sentence because "cannot be checked" fired) is close to "could not check". Not in ON_PAGE (reaches page via the app's answer) -> page rule n/a. No test pins its exact text (only the constant). Truth: shown only when the step panicked; button check_again shown by setup.js:19. Cells: (W) table, (T1) wz_words results.
- BL-6 (cover 6) Second call / Check again. at_start is called once (check_lib counts "at_start(" == 1 in lib.rs). Check again = cmd_addon(replace=false) -> off_thread(std::thread::spawn) -> remember(run(AppStart,true)) with NO catch: a panic there kills that thread, rx gets Err, page shows failed("CoAgent's service step did not finish") and shows Check again (setup.js:70-78); the kept answer stays start_failed; the app does not stop (a spawned thread's panic). last()'s None arm (setup::state) also runs run() unwrapped, but at_start always fills LAST first in .setup. Read only: commands.rs:257-273, setup.js:15-20,70-78, setup/mod.rs:38, addon.rs:151-157.
- BL-7 (cover 7) Non-F1 changes in H1..H2: words.rs module doc rewrite (now says wz_words finds only ON_PAGE ones; adds wz_start to holders); ALL 29->30; wz_start head doc rewrite; new KEPT lock added to the OLD test wz_start_answer_kept_for_screen_4 (a change to an existing test, justified by the new shared toucher). Also: wz_start.rs is #![cfg(unix)] -> the promise's test never runs on the PC (cfg(windows) app start unproved). Cells: (D), (W) read.
- BL-8 Panic hook / unwinding path. catch_unwind still runs the global panic hook first; if any dependency on the start path (tauri, tao, wry, plugins) installs a hook that aborts or exits, the catch never returns. Also .setup runs from tao's event loop callback (ObjC on Mac): the catch is inside, so no unwind crosses FFI. Observation: registry search for set_hook / abort in the crates on the start path. Cell: (W).
Blind list finished: 2026-12-11 17:35:01 AEDT.

AFTER-BLIND opened: 2026-12-11 17:35:07 AEDT
heavy_runs.sh at 17:35:07: 2

## After the blind part (read whole 17:35 AEDT): AFTER-BLIND, fix order ADDENDUM-4, STATUS_WIZARD.md ## ADDENDUM-4 (line 461 to end), H2's message (git log -1 --format='%H%n%B'), <v1> whole.
(T1) block vs the first check's brief (T) block (2026-12-08_coagent_QA-WIZARD_check_brief.md:93-99): after mapping qwz-00e5f63 -> qwz2-82617ae, the only differences are the root target name (tr -> troot, 2 places: build line and COAGENT_TEST_BIN_DIR). Equal but for folder names. No finding.

### Items the lane's tests hold that my blind list did not
- L-a: "a step that answers is kept as it is" (start_step(|| ok) == ok and last() == ok): a positive arm of the wrapper; not on my list (BL-1/2 only looked at panics).
- L-b: before-answer trick (remember(before) first, assert_ne!(last(), before)) so a wrapper that kept NOTHING is seen; my list did not name the "keeps nothing" mutant.
- L-c: the lane ran its in-step mutant (B/mx) and MW-5 itself.
### Items on my blind list the lane did not test
- BL-1: panic while dropping the caught payload (escapes the catch) - untested, untested by anyone; panic in remember/start_failed (now X-8a/X-8b by AFTER-BLIND RULED 7) - lane did not run them.
- BL-2: a panic in lib.rs's .setup around the call passes check_lib - not tested (outside the step).
- BL-3: the head "exactly once" loosening that neither red control would notice - not tested.
- BL-4: the lock was shown green once under default threads; never shown NEEDED (no lock-removed run) - X-6.
- BL-5: no test pins ADDON_START_FAILED's exact text; "could not check" vs R6's "checked" spirit - not tested.
- BL-7: wz_start is #![cfg(unix)]: never runs on the PC - lane did not say so.
- BL-8: panic hooks of dependencies on the start path - lane did not read (nor did the AFTER-BLIND drafter).
- Profiles: lane grepped *.toml only; not the packaging scripts nor CARGO_PROFILE_RELEASE_PANIC.

## (D) Scope — TESTED 17:35:59-17:36:00 (log Q/d/scope.log)
- name-only H1 H2: 4 paths (lib.rs, setup/addon.rs, setup/words.rs, tests/wz_start.rs); grep -v -x -F -f allowed.txt prints nothing (exit 1); control over M..H1: 21 paths printed. diff --stat H1 H2 over ui/, tests/as_*, tray.rs, both Cargo.toml, Cargo.lock, THIRD-PARTY-NOTICES.md: nothing. Each forbidden path exists at H2 (ls-tree 1 each). Cargo.lock blob equal at H1 and H2 (33ff7ae8…) -> no new crate.
- lib.rs with every // line removed: cmp H1 vs H2 exit 0 (64 lines each); control (one code char changed) differs at char 1277 line 42. Hunk: H1 line 52 removed; H2 lines 52-53 added; all three are // comments.
- M...H2 vs M...H1: 27 paths each; comm -3 prints nothing. wz_words.rs / wz_addon.rs not in the diff.
- No N1. (Self-report: in that command I typed "cd /private/tmp; cd ~" in my own shell by slip, a second breach of the cd rule; nothing was run or written there; and one rev-parse lost the brace rule ($H1:a modifier) and was re-run with braces.)

## (M) Mutant edits, recorded BEFORE any run (each tree = git archive H2 + one edit; anchor grep count asserted in Q/h; diffs in Q/d/<n>.diff; diff -r -x gen shows only that hunk, besides two pre-existing symlink-loop notices under crates/coagent-daemon/tests/gate)
Form: cargo test --manifest-path Q/<n>/apps/desktop/Cargo.toml --locked --offline --test wz_start -- --test-threads=1 --nocapture; target Q/t<n>, scratch Q/i<n>, home Q/hm/<n>.
- MW-5: addon.rs 123a124 `    panic!("MW-5: the start step panics");` (last line of at_start's body, line 124). Expect RED: wz_start_at_start_is_the_one_wrapper_call, unwrap at wz_start.rs:218. Other 4 green.
- X-1: addon.rs 123c123,126 `start_step(|| { panic!("X-1"); run(Why::AppStart, true) });` (block). Expect RED on the text check at :218 (body text changed); step_panic test green (it passes its own closure); no test runs at_start, so X-1's panic never fires in the test. At run time the panic would be caught.
- X-2: addon.rs 122a123 `    panic!("X-2");` before the call. Expect RED at :218.
- X-3: addon.rs 123c123 `    remember(run(Why::AppStart, true));` (H1's form). Expect RED at :218 (only the text check sees it).
- X-4: addon.rs 135c135 start_step body -> `    remember(step())`. Expect RED in wz_start_step_panic_is_caught on the step's own panic at wz_start.rs:167 ("wz_start: the step panics (caught by start_step)"), not on an assert of its own. Unused-import warning expected.
- X-5: wz_start.rs 205c205 `if !body.contains(START_CALL) {`. Expect RED in wz_start_at_start_is_the_one_wrapper_call at the expect_err "RED CONTROL 1 (a panic after the call) did not fire".
- X-5b (my choice): wz_start.rs 205c205 `if !body.ends_with(START_CALL) {`. Expect control 1 still fires (body ends with the panic line), RED at "RED CONTROL 2 (a panic before the call) did not fire".
- X-6: wz_start.rs 129d128 and 148d146 (both `let _kept = KEPT.lock()…` lines removed; declaration stays). --no-run, then the binary 200x with no thread flag. Expect mostly or all green (race window tiny).
- X-7 (my choice): words.rs 178c178 the ALL entry `("ADDON_START_FAILED", Side::Mac, …)`: breaks "the new sentence on both machines' side" while the line is still shown on the PC (status line from the app's answer). Command: `--test wz_words --test wz_start` (otherwise the (M) form). Expect SURVIVES both: wz_words_pc_side_claims_nothing silently stops scanning it; wz_words_table checks no side for it.
- X-8a (AFTER-BLIND RULED 7): addon.rs 140a141 `    panic!("X-8a");` first line of start_failed. Expect RED wz_start_step_panic_is_caught at :166 (start_failed() assertion line). Unreachable warning.
- X-8b: addon.rs 145a146 `    panic!("X-8b");` first line of remember. Expect RED step_panic at :158 (remember(before)) and wz_start_answer_kept_for_screen_4 at :137.

## (N) Names — TESTED 17:42 (script Q/scripts/nscan.py; needles only on the command line)
Over the 164 added lines of git diff H1 H2 and H2's message (20 lines) = 184 lines. Needles (34): user name, short host name, home path, the owner's given/family names, his accounts and mail domains, drive, workspace parts, "/Users/", "users.noreply", every folder name under /Volumes/Laptop-DEV/!CODING/ at run time (17); forms: plain any case, URL-encoded, backslash-escaped, JSON-escaped, \u-escaped, UTF-16LE.
- added lines: 0 hits. message: 1 hit, needle hash 0615570f9ea1 = the !CODING folder named "Claude" (6 bytes), on message line 19, the model attribution trailer ("Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"): the model's name, not a person, account or path. Planted control (home path appended in a scratch copy Q/n/planted.txt): fired (6 hits across needles). Card ids: "card" 0 in added lines and message. No N7.
- (cd-rule self-report, third slip: at ~17:38 one read-only grep command began "cd /private/tmp/qwz2-82617ae" in my own shell; nothing written; the shell was reset by the harness.)

## (W) reads done while waiting
- Profiles (git grep -n -i "panic|RUSTFLAGS|CARGO_PROFILE|-C panic" over all 24 Cargo.toml at H2; no .cargo/config* in ls-tree): no line (exit 1); control "profile|[package]": every file >= 1. Build/packaging scripts (package-mac.sh, package-windows.ps1, stage-programs.sh, check-bundle.sh, scripts/windows/build.sh, rustc-wrapper.sh, env.sh, tauri.conf.json): no "panic"; RUSTFLAGS hits only as refusals of pre-set flags and as --remap-path-prefix values (package-mac.sh:66-68,129-134; package-windows.ps1:48,120,156; stage-programs.sh:56,78-82); control "cargo" hits 2-38 per script. NOT refused: CARGO_PROFILE_RELEASE_PANIC / CARGO_PROFILE_DEV_PANIC in the environment (package-mac.sh refuses only RUSTFLAGS, CARGO_ENCODED_RUSTFLAGS, CARGO_BUILD_RUSTFLAGS and COAGENT_RED*).
- Cargo and tests: the 1.100.0 cargo binary holds the string "`panic` setting is ignored for `…` profile" (grep -a); which profiles it names (test, bench) is from knowledge: UNVERIFIED. So no test can show the APP build unwinds; that rests on the profile/flag reading above.
- Panic hooks: grep set_hook|take_hook|update_hook over the sources of the 16 start-path crates at the lock's versions (muda 0.22.2, objc2 0.6.5, objc2-app-kit 0.3.2, rfd 0.18.0, serde_json 1.0.154, tao 0.38.0, tauri 2.13.0, tauri-macros 2.8.0, tauri-plugin-dialog 2.9.0, tauri-plugin-single-instance 2.5.5, tauri-runtime 2.13.0, tauri-runtime-wry 2.13.0, tauri-utils 2.11.0, tokio 1.54.1, tray-icon 0.27.0, wry 0.58.2): hits only in tests/ of objc2 and tokio, none in src. process::exit hits are normal exit paths (event loop end, single-instance second copy), not hooks. Control: the registry-wide search finds set_hook in 20+ crates (anstream, ctrlc, rayon …). So no start-path crate installs an aborting hook (Q/d/hooks.txt).

- words.rs doc check (Q/scripts/onpage.py): of ALL, the page holds the 11 ON_PAGE sentences plus SCREEN_3_TITLE, SCREEN_4_TITLE and the two button labels (checked by check_page separately, without a side); ADDON_START_FAILED on page 0 times (a status line, as the doc says).
- WAIT (heavy_runs=2, not counted toward RULED 8): 17:37:21, 17:42:21 ... (Q/heavy_wait.log)

- wait ended 17:47:21 (heavy=0); waited 17:37-17:47 (10 min, not counted). df 17:47: 294 / 17 GiB.

## (T1) The suite — TESTED 17:47:30-17:51:57 (267 s); Q/suite.log 133100 bytes sha256 2c78e2a814eb90015a04b7d7f8b2620aafa65da581905c0a6799a620ab8bd7c3 (copied to evidence t/)
- RULED 6 record before (17:47:30) and after (17:51:57): `exists 1` both times (the owner's real CoAgent folder absent), so no find/stat record was made (real_before.txt/real_after.txt not created, by the rule). pgrep coagent-app: none both times. pgrep coagentd: before, two coagentd of another seat (under tools/tmp/dl/c11410/…); after, one `coagentd relay-guard` of another seat (tools/tmp/sw/822c69/…). None under Q. pgrep -fl Q after: nothing.
- cargo: …/coagent/tools/cargo/bin/cargo; rustc 1.100.0 (0ef1bc386 2026-11-09); node /opt/homebrew/bin/node v26.8.1. No "scripts/env.sh: no toolchain" line.
- STEP root 0, build 0, fmt 0, clippy 0, test 0, deny aarch64-apple-darwin 0, x86_64-apple-darwin 0, x86_64-pc-windows-msvc 0, aarch64-pc-windows-msvc 0 ("licenses ok" x4, offline).
- `Compiling coagent-app v0.0.1 (/private/tmp/qwz2-82617ae/h/apps/desktop/src-tauri)` x3 (build, clippy, test).
- Counting rules (stated before applying; Q/scripts/count.py), same on both logs: result lines = "test result:"; red controls = /red control [0-9a-z]+ fired/i; strict = /red control [0-9]+ fired/i; any = /control [^ ]+ fired/i; wz_ tests = distinct /^test wz_[a-z0-9_]+/.
| figure | H1 (<ev1>/t/suite.log, my count) | H2 (mine) | lane claim [S] | explained by |
|---|---|---|---|---|
| test result: ok / other | 64 / 0 | 64 / 0 | 64 | no new binary (wz_start existed) |
| passed/failed/ignored | 130/0/0 | 132/0/0 | 132/0 | +2: wz_start.rs:146 and :216 (two new tests) |
| red control [0-9a-z]+ fired | 130 | 133 | 133 | +3: wz_start.rs:186 (1) and :222,:226 (2) |
| strict red control [0-9]+ | 118 | 121 | 121 | same +3 |
| "control … fired" any | 136 | 139 | — | same +3 |
| wz_ tests | 44 | 46 | 46 | wz_start 3->5 |
| panicked at | 0 | 2 | 2 | wz_start.rs:167 and :192, both in wz_start_step_panic_is_caught (passes) |
| warning: | rand_core x1 (+ summary line) | rand_core x1 (+ summary line) | rand_core only | carried (RULED 6 of AFTER-BLIND) |
- wz_start (5): addon_before_the_service ok, answer_kept_for_screen_4 ok, at_start_is_the_one_wrapper_call ok (both controls printed), in_use_from_status ok, step_panic_is_caught ok. wz_words 10 ok. Overall 0 failed.
- panicked-at lines, whole, with the next line:
  `thread 'wz_start_step_panic_is_caught' (1400433) panicked at src-tauri/tests/wz_start.rs:167:36:` / `wz_start: the step panics (caught by start_step)`
  `thread 'wz_start_step_panic_is_caught' (1400433) panicked at src-tauri/tests/wz_start.rs:192:5:` / `wz_start red control: the uncaught form`
- Skip lines (as at H1): ln_spawn_pc_console SKIPPED (Windows only); pk_bundler_pin NOT checked (COAGENT_TAURI_CLI_SRC unset); pr_make_plugin_live NOT RUN. Warnings: `warning: unused workspace dependency \`rand_core\`` x1, `warning: workspace (manifest) generated 1 warning` x1. No N4.
- wz_start binary (Running line): /private/tmp/qwz2-82617ae/th/debug/build/coagent-app/8bd60350dfedbb0a/out/wz_start-8bd60350dfedbb0a

## (T3) panic lines (READ of wz_start.rs at H2)
- :167:36 is the closure handed to addon::start_step inside wz_start_step_panic_is_caught: meant, caught by the wrapper (the test then asserts the fixed answer). :192:5 is uncaught_step(), the red control's step, called inside the test's own std::panic::catch_unwind at :185: meant. The test passes. Neither comes from product code. No N8. The order's "one" line is a finding against the order (AFTER-BLIND RULED 4).
- How a reader tells them apart: both carry fixed messages naming wz_start and the thread name of the panic test; any other "panicked at" line (other thread name, or a src/ path) would be a real one. The head doc of wz_start.rs says two are expected.

## (T2) wz_start, no thread flag — TESTED 17:52:39-17:52:47 (home rule: HOME/USERPROFILE Q/hm/t2, CLAUDE_CONFIG_DIR Q/hm/t2/cfg, COAGENT_APP_DATA_DIR unset)
- cargo test --test wz_start (target Q/th, no `--`): `Finished \`test\` profile [unoptimized] target(s) in 6.39s`, no Compiling line (no rebuild); `Running tests/wz_start.rs (/private/tmp/qwz2-82617ae/th/debug/build/coagent-app/8bd60350dfedbb0a/out/wz_start-8bd60350dfedbb0a)`; `test result: ok. 5 passed; 0 failed` (7 s).
- That binary run directly 20x, no thread flag: 20/20 `test result: ok. 5 passed; 0 failed` (1 s). No N4.

## (M) Results — TESTED 17:53-17:59 (logs Q/<n>.log -> evidence m/)
DEVIATION (mine, corrected once): my first chain (17:52:47-17:52:50) reused the variable `n` inside its slot-check function, so the nine mutants each ran as "1" (no such tree; `cargo: command not found`, exit 127, 0 s; leftovers Q/1.log, Q/t1, Q/i1, Q/hm/1, all empty or that one log, left in place). X-7 and X-6 in that chain were called by literal name and ran properly. chain2.sh (local variables) re-ran the nine; each log below shows its own `Compiling coagent-app v0.0.1 (/private/tmp/qwz2-82617ae/<n>/apps/desktop/src-tauri)` and its home line.
| mutant | result | first failing test: panic line | as predicted | s |
|---|---|---|---|---|
| MW-5 (addon.rs:124) | FAILED 4 passed 1 failed | wz_start_at_start_is_the_one_wrapper_call `panicked at src-tauri/tests/wz_start.rs:218:26:` `called \`Result::unwrap()\` on an \`Err\` value: "at_start's body is \"start_step(|| run(Why::AppStart, true));\\n    panic!(\\\"MW-5: the start step panics\\\");\", not the one wrapper call …"` | yes: RED by the test's own unwrap | 28 |
| X-1 (in-step panic) | 4/1 | same test :218:26, body `start_step(|| {\n panic!("X-1"); …})` | yes (the panic itself would be caught at run time) | 34 |
| X-2 (panic before call) | 4/1 | same test :218:26, body `panic!("X-2");\n start_step(…)` | yes | 26 |
| X-3 (H1's form, no wrapper) | 4/1 | same test :218:26, body `remember(run(Why::AppStart, true));` | yes | 30 |
| X-4 (catch removed) | 4/1 | wz_start_step_panic_is_caught `panicked at src-tauri/tests/wz_start.rs:167:36:` `wz_start: the step panics (caught by start_step)` (the step's own panic escaping, not an assert) | yes | 38 |
| X-5 (contains) | 4/1 | wz_start_at_start_is_the_one_wrapper_call `:222:32:` `RED CONTROL 1 (a panic after the call) did not fire: ()` | yes | 34 |
| X-5b (ends_with) | 4/1 | same test `:226:32:` `RED CONTROL 2 (a panic before the call) did not fire: ()` (control 1 still fired) | yes | 33 |
| X-8a (panic in start_failed) | 4/1 | wz_start_step_panic_is_caught `panicked at src-tauri/src/setup/addon.rs:141:5:` `X-8a` (reached from the start_failed() assertion, wz_start.rs:166) | yes | 32 |
| X-8b (panic in remember) | 3/2 | wz_start_answer_kept_for_screen_4 and wz_start_step_panic_is_caught, both `panicked at src-tauri/src/setup/addon.rs:146:5:` `X-8b` | yes | 23 |
| X-7 (ALL entry Side::Mac) | wz_start ok 5/0; wz_words ok 10/0 | — SURVIVES | yes (predicted survives) | 27 |
- X-6 (lock removed; built 17:53:17, `Compiling coagent-app v0.0.1 (/private/tmp/qwz2-82617ae/x6/…)`, `warning: static \`KEPT\` is never used`, Executable /private/tmp/qwz2-82617ae/tx6/debug/build/coagent-app/54750a66c749120a/out/wz_start-54750a66c749120a): 200 runs, no thread flag, hw.ncpu 12, home rule: 200 green, 0 red (4 s). Control, Q/th's wz_start binary (with the lock), 200 runs: 200 green, 0 red (2 s). No N4.
- Reading X-6: a red needs answer_kept's `remember(v)` and `last()` (adjacent statements, nanoseconds) to straddle one of the panic test's remember/start_step writes on another thread, or the reverse; each test writes before it reads, so no None and never the real step. 0/200 shows the race is rare, not that the lock is unneeded.
- X-5 judgment, by reading: the two controls together catch contains / starts_with / ends_with; a loosening they would NOT notice: deleting the head's "exactly once" check (src.matches(head).count() != 1) — both controls still fire, the real file still passes, and a second (e.g. cfg-gated) `pub fn at_start() {` would no longer be refused. (AFTER-BLIND's "drop lines holding panic!" is a second one.)

## (W) judgements: see the verdict; time used to here ~30 min of work (17:31-18:00, minus the 10 min wait).

## End checks (17:59)
- LaunchAgents record 1 = record 0 (sha256 1a499ed2… both; diff exit 0); no name holding coagent.
- pgrep -fl /private/tmp/qwz2-82617ae: nothing. pgrep coagentd: none of mine (0 lines naming Q).
- du -sh Q = 13G.

## Verdict written 18:02:00: VERDICT: GO WITH NOTES — head 82617aeec08413eade5180d3596ca2eebd44e22b (GO WITH NOTES: no NO GO reason; Minors m1 (sentence text/side unpinned, X-7 survives), m2 (wz_start cfg(unix)); Notes n1-n8). Q holds 13G; every TESTED result needs a re-run from git archive H2 after a restart.
- Self-report, fourth cd slip: the command that wrote the verdict ended with a stray `cd` into the evidence folder in my own shell; nothing ran there after it (the harness reset the shell).

VERDICT WRITTEN: VERDICT: GO WITH NOTES — head 82617aeec08413eade5180d3596ca2eebd44e22b

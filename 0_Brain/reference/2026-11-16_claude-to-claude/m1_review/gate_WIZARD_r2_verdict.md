VERDICT: GO WITH NOTES — head 82617aeec08413eade5180d3596ca2eebd44e22b

Seat QA-WIZARD-2 (Opus 5.5), brief `2026-12-11_coagent_QA-WIZARD-2_check_brief.md` with its AFTER-BLIND file; written 2026-12-11 AEDT. Evidence `gate_wizard_r2_tests/` (`MANIFEST.sha256` written last). STATUS `coagent/5_Project_History/STATUS_QA_WIZARD_2.md`. Judged: the fix `git diff H1 H2` (H1 = `00e5f6302abd7ba697e7ce9a24ba608500061cb7`), and the lane as it will land (`M...H2`, M = `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c`).

## BLUF
1. **F1 is closed.** A panic that unwinds out of the add-on step at app start is now caught. Any panic placed anywhere else in `at_start` turns `wz_start` red on its own check. MW-5 is RED: `wz_start_at_start_is_the_one_wrapper_call`, `unwrap` at `tests/wz_start.rs:218:26`. X-1 to X-4 and X-8a/b are all red too.
2. **No NO GO reason. Verdict: GO WITH NOTES** (two Minors, eight Notes, no Major).
   - Scope: exactly the four allowed files; `lib.rs` changed only in its comment, by bytes; nothing new in `M...H2`.
   - Suite at H2: every STEP exit 0; 132 passed, 0 failed. Each figure differs from H1 only by the diff's two tests.
   - `wz_start` without the thread flag: green 1 + 20 + 200 times.
3. **The limit is named truly.** The promise covers only panics that unwind. No `Cargo.toml` sets `panic`, and there is no `.cargo/config`. The packaging scripts add only path remaps. No crate on the start path installs a panic hook in its source. Not guarded: a `CARGO_PROFILE_RELEASE_PANIC` environment variable (Note).
4. **Screen 4's new sentence** ("CoAgent could not check its add-on at start. You can check again on this screen.") is true as worded and passes every `wz_words` rule. But no test pins its text or its side. My X-7 moved it to `Side::Mac`, and every test stayed green while the PC claim scan silently stopped reading it (Minor m1).
5. **Not seen by anyone:** a real panic in a real app start, the sentence in a real window, the PC (`wz_start` is `#![cfg(unix)]`), and a panic that does not unwind.

## Section 0 facts (17:31:56 AEDT; all as the brief says)
- `ls-remote`: main = M, wizard = H2.
- `cat-file -t H2` = commit. `log -1 %H %P H2` = `H2 H1`. `rev-list --count H1..H2` = 1. `merge-base --is-ancestor M H2` exit 0, and `merge-base M H2` = M.
- The lane's STATUS ends with H2, then `READY FOR QA WIZARD`.
- Q `/private/tmp/qwz2-82617ae` (25 bytes) was absent and was made.
- LaunchAgents record 0: sha256 `1a499ed2…6667c`.
- df: 294 GiB free on `/private/tmp`, 17 GiB on `/Volumes/Laptop-DEV`.
- `heavy_runs` printed 2 (two other seats' `red-controls-daemon.sh` jobs). I waited 17:37-17:47 (not counted), then it printed 0 or 1 before every build.
- Longest socket path: 29 + 11 + 57 = 97 bytes (≤ 103). Scratch `Q/it` = 28 bytes.
- **My deviations:**
  - Three slips of the cd rule: a `cd` in my own shell, read-only, nothing written, at about 17:34, 17:36 and 17:38. One `cd ~` was among them, and nothing was run there.
  - One zsh `$H1:` modifier slip in a `rev-parse`, re-run with braces.
  - My first mutant chain overwrote its loop variable, so the nine mutants each ran as "1", a tree that does not exist: `cargo: command not found`, exit 127. I corrected that once and re-ran all nine. The void log is kept as `m/chain1_void_1.log`, and its leftovers are kept in Q.

## BLIND LIST (written 17:35:01; AFTER-BLIND opened 17:35:07)
These are the files of `git diff H1 H2 --numstat`:

| added | removed | file |
|---|---|---|
| 2 | 1 | `apps/desktop/src-tauri/src/lib.rs` |
| 39 | 5 | `apps/desktop/src-tauri/src/setup/addon.rs` |
| 12 | 4 | `apps/desktop/src-tauri/src/setup/words.rs` |
| 111 | 4 | `apps/desktop/src-tauri/tests/wz_start.rs` |

BL-1 to BL-8 are in STATUS whole:
- **BL-1:** what the wrapper catches. `remember` and `start_failed` run outside the catch, and dropping the caught payload happens outside it too. No profile sets `panic`. `CARGO_PROFILE_*_PANIC` is not refused.
- **BL-2:** a panic anywhere in or around `at_start`. The `lib.rs` `.setup` lines around the call are not held.
- **BL-3:** the text check's exact rule, and the head-uniqueness loosening that neither control sees.
- **BL-4:** the lock covers both tests that touch the kept answer; the race is rare.
- **BL-5:** the sentence passes the scan by its letter ("check", not "checked") and is pinned by no test.
- **BL-6:** Check again runs on a spawned thread with no catch. A panic there fails only that command.
- **BL-7:** the non-F1 hunks, and `#![cfg(unix)]`.
- **BL-8:** panic hooks on the start path.

**What the lane's tests hold that my blind list did not:**
- The positive arm: a step that answers is kept as it is.
- The "before" answer, so a wrapper that keeps nothing is seen.
- The lane ran its own MW-5 and its in-step mutant.

**On my list, not tested by the lane:**
- A panic while dropping the payload.
- Panics in `remember` and `start_failed` (now X-8).
- `lib.rs` lines around the call.
- The head-uniqueness loosening.
- The lock never shown to be needed.
- The sentence's text and side unpinned.
- `cfg(unix)`.
- Dependency hooks.
- The packaging scripts and `CARGO_PROFILE_*_PANIC`.

The (T1) block equals the first check's brief (T) block (`2026-12-08_…_check_brief.md:93-99`) except for folder names (`tr` became `troot`).

## (D) Scope — TESTED 17:35:59-17:36:00 (< 1 s). No N1.

| check | result |
|---|---|
| `diff --name-only H1 H2` | 4 paths, all in the allowed list. `grep -v -x -F -f allowed` prints nothing; the control over `M..H1` prints 21 paths |
| forbidden paths (`ui/`, `tests/as_*`, `tray.rs`, both `Cargo.toml`, `Cargo.lock`, `THIRD-PARTY-NOTICES.md`) | `diff --stat` prints nothing. Each exists at H2. `Cargo.lock` blob equal at H1 and H2, so no new crate |
| `lib.rs` with every `//` line removed | `cmp` H1 vs H2 exit 0 (64 lines). The control (one code character changed) differs at line 42. Hunk: H1:52 removed, H2:52-53 added; all three are `//` comment lines |
| `M...H2` vs `M...H1` | 27 paths each; `comm -3` prints nothing |
| `wz_words.rs` / `wz_addon.rs` | not touched |

## (M) Mutants — TESTED 17:53-17:59
Each mutant was its own `git archive H2` copy with one edit. The anchor was asserted with count 1 in `Q/h`, and `diff -r -x gen` shows only that hunk. Each had its own empty target and scratch, and the home rule applied: `HOME`, `USERPROFILE` and `CLAUDE_CONFIG_DIR` pointed at `Q/hm/<n>`, with `COAGENT_APP_DATA_DIR` unset. The command was `cargo test … --test wz_start -- --test-threads=1 --nocapture`, and each log shows `Compiling coagent-app v0.0.1 (/private/tmp/qwz2-82617ae/<n>/apps/desktop/src-tauri)`.

| mutant | edit | result | first failing test, panic line | N3? | s |
|---|---|---|---|---|---|
| MW-5 | `addon.rs:124` `panic!("MW-5: the start step panics");` (last line of `at_start`) | 4 passed, 1 failed | `wz_start_at_start_is_the_one_wrapper_call` at `tests/wz_start.rs:218:26`: `called Result::unwrap() on an Err value: "at_start's body is …panic!(\"MW-5…\");", not the one wrapper call …` | no: RED by the test's own `unwrap` (RULED 1 met) | 28 |
| X-1 | step made `{ panic!("X-1"); run(..) }` | 4/1 | same, `:218:26` | no. At run time this panic would have been caught by `start_step` | 34 |
| X-2 | `panic!("X-2");` before the call | 4/1 | same, `:218:26` | no | 26 |
| X-3 | body `remember(run(Why::AppStart, true));` (H1's form) | 4/1 | same, `:218:26` | no | 30 |
| X-4 | `start_step` body `remember(step())` | 4/1 | `wz_start_step_panic_is_caught` at `:167:36`: `wz_start: the step panics (caught by start_step)` | no. Red on the deliberate step's panic escaping the wrapper, not on an assert. It names the promise: the message says the panic should have been caught by `start_step` | 38 |
| X-5 | `if !body.contains(START_CALL)` | 4/1 | `:222:32`: `RED CONTROL 1 (a panic after the call) did not fire: ()` | no | 34 |
| X-5b (mine) | `if !body.ends_with(START_CALL)` | 4/1 | `:226:32`: `RED CONTROL 2 (a panic before the call) did not fire: ()` (control 1 still fired) | no | 33 |
| X-8a | `panic!("X-8a");` first line of `start_failed` | 4/1 | `wz_start_step_panic_is_caught` at `src/setup/addon.rs:141:5` `X-8a` (from the `start_failed()` assertion, `tests/wz_start.rs:166`) | no | 32 |
| X-8b | `panic!("X-8b");` first line of `remember` | 3/2 | `wz_start_answer_kept_for_screen_4` and `wz_start_step_panic_is_caught`, both at `addon.rs:146:5` `X-8b` | no | 23 |
| X-7 (mine) | `words.rs:178` `("ADDON_START_FAILED", Side::Mac, …)` | `--test wz_words --test wz_start`: 10/0 and 5/0 | SURVIVES (predicted) | no (see m1) | 27 |
| X-6 | both `KEPT.lock()` lines removed | 200 runs of the binary, no thread flag, `hw.ncpu` 12: 200 green, 0 red (4 s). Control, `Q/th`'s binary with the lock: 200 green (2 s) | — | n/a | build 27 |

- **X-5, by reading:** the two controls together catch `contains`, `starts_with` and `ends_with`, but each alone misses one (X-5b shows control 2 is needed). Two loosenings would pass both controls: deleting the head's "exactly once" check, and dropping lines that hold `panic!` before comparing.
- **X-7 grade:** the lane names `wz_words_pc_side_claims_nothing` as scanning the new entry. No test is named, or exists, that holds its `Side::Both`. Under X-7 that scan silently stops reading a sentence the PC still shows (status lines reach the page from the app's answer, whatever their side). I judge it a test gap (Minor m1), not an N3: the lane named no test for the side.
- **X-6:** 0 reds in 200 runs shows the race is rare, not that the lock is unneeded. Both tests write before they read, and a red needs `remember(v)` / `last()`, which are adjacent statements, to straddle the other test's write. The lock is correct, and it is poison-tolerant.

## (T) The suite — TESTED 17:47:30-17:51:57 (267 s); `t/suite.log` 133100 bytes, sha256 `2c78e2a814eb90015a04b7d7f8b2620aafa65da581905c0a6799a620ab8bd7c3`
- **Toolchain:** cargo `…/coagent/tools/cargo/bin/cargo`; `rustc 1.100.0 (0ef1bc386 2026-11-09)`; node `/opt/homebrew/bin/node` `v26.8.1`.
- **STEPs:** root 0, build 0, fmt 0, clippy 0, test 0. The four `deny` targets each exited 0 with `licenses ok`, offline.
- **Compiling:** `Compiling coagent-app v0.0.1 (/private/tmp/qwz2-82617ae/h/apps/desktop/src-tauri)` appears 3 times.
- **Counting rules (stated before running; `scripts/count.py`):**
  - `test result:` lines.
  - Red controls: `/red control [0-9a-z]+ fired/i`.
  - Strict: `/red control [0-9]+ fired/i`.
  - Any form: `/control [^ ]+ fired/i`.
  - `wz_` tests: distinct `/^test wz_[a-z0-9_]+/`.

| figure | H1 (`<ev1>/t/suite.log`, my count) | H2 (mine) | lane [S] | difference explained by |
|---|---|---|---|---|
| `test result: ok` / other | 64 / 0 | 64 / 0 | 64 | — |
| passed / failed / ignored | 130/0/0 | 132/0/0 | 132/0 | `tests/wz_start.rs:146`, `:216` (two new tests) |
| red control [0-9a-z]+ | 130 | 133 | 133 | `:186` (1), `:222`, `:226` (2) |
| strict | 118 | 121 | 121 | same |
| any form | 136 | 139 | — | same |
| `wz_` tests | 44 | 46 | 46 | `wz_start` 3 → 5 |
| panicked at | 0 | 2 | 2 | `:167`, `:192` |
| `warning:` | `rand_core` ×1 + summary ×1 | the same | `rand_core` only | carried (RULED 6) |

- **All 5 `wz_start` tests are ok:** `addon_before_the_service`, `answer_kept_for_screen_4`, `at_start_is_the_one_wrapper_call` (both controls printed), `in_use_from_status`, `step_panic_is_caught`. All 10 `wz_words` tests are ok.
- **Skips, as at H1:** `ln_spawn_pc_console: SKIPPED`, `pr_make_plugin_live: NOT RUN`, `pk_bundler_pin: the pin was NOT checked`.
- **No processes left:** `pgrep -fl Q` afterwards: nothing.
- **RULED 6:** the owner's real CoAgent folder gave `exists 1` before and after, so no record was taken, by the rule. `coagent-app` was not running either time. The only `coagentd` processes were other seats', under `tools/tmp/…`, none under Q.
- **(T2) 17:52:39-17:52:47** (home rule): `cargo test --test wz_start` gave `Finished … in 6.39s` with no Compiling (no rebuild) and `ok. 5 passed`. The binary from (T1)'s Running line was run directly 20× without a thread flag: 20/20 `ok. 5 passed`. **No N4.**
- **(T3):**
  - `thread 'wz_start_step_panic_is_caught' (1400433) panicked at src-tauri/tests/wz_start.rs:167:36:` / `wz_start: the step panics (caught by start_step)`. This is the closure handed to `start_step`: meant, and caught.
  - `… panicked at src-tauri/tests/wz_start.rs:192:5:` / `wz_start red control: the uncaught form`. This is `uncaught_step`, inside the test's own `catch_unwind` at `:185`: meant.
  - The test passes, and neither line comes from product code. **No N8.** The order's "one" line is a finding against the order (RULED 4).

## (W) The sentences — READ (with (M) as the holding evidence)
| text (H2) | claim | held by | grade |
|---|---|---|---|
| `addon.rs:109-121` (`at_start`'s doc) | "answers nothing, so its answer cannot become `.setup`'s error" | `fn()` type check, `check_lib`'s no-`?` rule | true |
| same | "a panic that unwinds out of the step is caught by `start_step`, so it does not leave this function either (screen 4 then shows `start_failed`)" | `step_panic_is_caught`; X-4 and X-8 red | true (Note n2: a payload whose `Drop` panics escapes) |
| same | "Held by `wz_start`: … holds this body to exactly the one call, since a panic anywhere outside the step would leave this function uncaught" | MW-5, X-1, X-2, X-3 red | true |
| same | "covers panics that unwind. A stack overflow, an abort on a failed allocation or a panic during unwinding ends the process … No profile sets `panic = "abort"`; if one ever does, the promise is gone" | 24 `Cargo.toml` and no `.cargo/config`, by grep with control | true. The list is given as examples; the operative clause ("covers panics that unwind") is exact |
| `addon.rs:29-36` (module doc) | runs once in `.setup` through `start_step`; answer kept and not an error; an unwinding panic caught, `start_failed` kept; "So neither stops the app (held by the test `wz_start`)"; the limits | as above; one call by `check_lib`'s count | true. "held by `wz_start`" holds where it runs, the Mac only (Note n3) |
| `lib.rs:51-53` (comment) | "neither the answer nor a panic that unwinds out of the step stops the app (`at_start`'s doc; test `wz_start`)" | as above | true |
| `wz_start.rs:1-18` (head doc) | the order and one call (old); the panic test runs the wrapper; "its red control shows the same call without the catch unwinds"; the text check means "a panic placed anywhere in `at_start` is either inside the step (caught) or changes the body"; "the real `at_start` reads the process's own environment, so no test runs it"; the limits; "prints two panic messages" | (M) and (T3) | true. The red control calls `remember(uncaught_step())`, `start_step`'s form without the catch, not `start_step` itself: loose but not false (Note n5) |
| `words.rs:1-6` (narrowed clause) | "`wz_words` finds on the page, on its own side, each fixed one the page itself holds (its `ON_PAGE` list); the status lines of screen 4 reach the page from the app's answer" | `check_page`; `setup.js:15-20` | true for the 11 `ON_PAGE` sentences. The page also holds two titles and two button labels, which `check_page` finds by separate loops without a side: Note n6. The older clause "hold every one against the code it describes" is circular for `ADDON_START_FAILED` (RULED 2: Minor at most; folded into m1) |

**The profiles and flags.** `git grep -n -i 'panic|RUSTFLAGS|CARGO_PROFILE|-C panic'` over all 24 `Cargo.toml` printed no line; the control (`profile|[package]`) hit every file. In the packaging scripts, the `RUSTFLAGS` hits are refusals of pre-set flags plus `--remap-path-prefix` values (`package-mac.sh:66-68`, `:129-134`; `package-windows.ps1:48`, `:120`, `:156`; `stage-programs.sh:56`, `:78-82`). The scripts do not refuse `CARGO_PROFILE_RELEASE_PANIC` (Note n1).
- **Whether cargo applies `panic` to test builds:** the cargo 1.100.0 binary holds the string "`panic` setting is ignored for `…` profile". That the profiles it names are test and bench is UNVERIFIED (from knowledge). So no test shows the app build unwinds; that rests on the reading above.
- **Panic hooks:** I grepped `set_hook|take_hook|update_hook` over the sources of 16 crates on the start path at the lock's versions (tauri 2.13.0, tao 0.38.0, wry 0.58.2, tauri-runtime(-wry) 2.13.0, tauri-utils 2.11.0, tauri-macros 2.8.0, tauri-plugin-dialog 2.9.0, tauri-plugin-single-instance 2.5.5, muda 0.22.2, tray-icon 0.27.0, objc2 0.6.5, objc2-app-kit 0.3.2, rfd 0.18.0, tokio 1.54.1, serde_json 1.0.154). Hits appear only under `tests/` of objc2 and tokio. The control found `set_hook` in 20+ other registry crates. Its `process::exit` hits are normal exits.

**The new page sentence, one row per clause:**

| clause | (a) `wz_words` rules | (b) code when the step panics | (c) Mac / PC | (d) pinned |
|---|---|---|---|---|
| "CoAgent could not check its add-on at start." | Passes the claim scan: "check" is not among the 12 substrings, and `wz_words_pc_side_claims_nothing` reads it (`Side::Both`). Not in `ON_PAGE`, by design. But it is close to the "cannot be checked" that `NoHome`'s own sentence was written to avoid (Note n7) | `start_failed()` = `installed: false`, this line, `button: CheckAgain`, `staging_left: 0`, `staging_line: None`; kept by `remember`; `last()` answers it; `setup.js:15-20` shows the line and un-hides Check again | true on both: the step did not finish. It names no cause and no disk state. A panic after the add-on was written (for example while counting staging folders) still reads true ("could not check") | text: by the constant only, which is circular. Side: by nothing (X-7) |
| "You can check again on this screen." | the same | Check again calls `cmd_addon(false)`, which runs `off_thread` (`std::thread::spawn`) → `remember(run(AppStart, true))` with no catch. A repeat panic kills only that thread: the command answers `Err("CoAgent's service step did not finish")`, and `setup.js:76-77` replaces the line with that error and keeps Check again visible. `LAST` keeps the fixed answer until a later `cmd_setup_state` | true on both (same page code) | the same |

**The lane's UNVERIFIED items:**
1. A real panic in a real app start: honestly needs an app start. On the bench, a `wz_start` row could not run the real `at_start`, because it reads the process environment.
2. The sentence in a real window: honest. Part of it was coverable on the bench: the page harness (`wz_support::run_page`) could have been given `s.addon = start_failed()` to show `#addon-line` gets the text and `#addon-again` is visible.
3. Check again after a repeat panic: the lane's words "the page keeping the fixed line" are wrong. The page shows the error text, and the fixed answer stays only in `LAST` (Note n4; item 3 of the lane's built list says it rightly). A bench test of `off_thread` with a panicking closure could hold the "only that command fails" half.

## (N) Names — TESTED (< 1 s). No N7.
- **Scope:** 164 added lines plus the 20-line message.
- **Needles:** 34, on the command line only. They cover the user and host names, home path, the owner's names, his accounts and mail domains, drive, workspace parts, `/Users/`, `users.noreply`, and the 17 `!CODING` folder names.
- **Forms:** plain (any case), URL-encoded, backslash-escaped, JSON-escaped, `\u`-escaped and UTF-16LE.
- **Result:** 0 hits in the added lines. 1 hit in the message (hash `0615570f9ea1`): the `!CODING` folder named "Claude", matching the model attribution trailer on line 19. That is the model's name, not a person or account.
- **Controls:** the planted home-path line fired 6 needle hits. "card" appears 0 times.

## Weighing (AFTER-BLIND section 6)
- **(a) F1 is closed.** MW-5, the first check's own mutant, is red by the test's own `unwrap` (`tests/wz_start.rs:218`). X-1, X-2 and X-3 (a panic in, before, or instead of the wrapper call) are red on the same check. X-4 (the catch removed) is red in the wrapper test. X-8a/b (panics in `start_failed` and `remember`, outside the catch) are red. A panic inside the step, at any depth, runs inside `catch_unwind` and is held by `wz_start_step_panic_is_caught`.
- **(b) The limit.** All four promise texts say the promise covers panics that unwind, and name abort-type ends truly. That the app build unwinds is shown by reading only: no `panic` key, no flags beyond remaps, no hook on the start path. No test can show it. One unguarded route: `CARGO_PROFILE_RELEASE_PANIC=abort` in the packager's environment (n1).
- **(c) The new sentence.** True as worded on both systems, and sufficient: it tells the owner what happened and what to do, with the button beside it. It is pinned in neither text nor side (m1).
- **(d) The two panic lines.** Ruled meant: both come from the passing test, and their messages and thread name are fixed and named in the head doc. A real panic would show another thread name or a `src/` path. A reader can tell them apart, but only by reading. The tally is not the guard: each control is an `expect_err` or `assert`.
- **(e) The lock.** 200/200 green without it and 200/200 green with it. The race is real but rare. The lock is right and costs nothing, and the runs cannot prove it necessary.

## Findings against the lane (none is a NO GO reason)
| # | grade | file:line | reproduction | fix in words |
|---|---|---|---|---|
| m1 | Minor (test gap) | `src/setup/words.rs:63-66`, `:178`; `tests/wz_words.rs:194-226` | `Q/x7` (`Side::Mac`): `cargo test … --test wz_words --test wz_start` → 10/0 and 5/0 | Pin `ADDON_START_FAILED` in `wz_words_table`: its exact text, and `Side::Both`. Optionally assert that every status line `refused` / `start_failed` can return is a non-Mac entry, so the PC scan cannot lose it |
| m2 | Minor (test doc reach) | `tests/wz_start.rs:19` `#![cfg(unix)]`; docs "held by the test `wz_start`" (`addon.rs:33`, `:115`; `lib.rs:53`) | read | Run the two new tests (and `check_at_start`) on Windows too (they touch no Unix API), or say "held on the Mac by …" |
| n1 | Note | `apps/desktop/scripts/package-mac.sh:66-68`, `package-windows.ps1:48` | read | Also refuse `CARGO_PROFILE_*_PANIC` (and `CARGO_PROFILE_RELEASE_PANIC`) in the packagers, as `RUSTFLAGS` is refused |
| n2 | Note | `src/setup/addon.rs:135` | read (`std::panic::panic_any` of a type whose `Drop` panics, inside the step) | Forget the payload (`.unwrap_or_else(\|p\| { std::mem::forget(p); start_failed() })`) or document it among the limits |
| n3 | Note | `src/setup/addon.rs:33` | read | See m2 |
| n4 | Note | lane STATUS, `### UNVERIFIED (adds)` third item | `ui/setup.js:76-77` | Say "the page shows the command's error with Check again; the fixed answer stays kept for the next load" |
| n5 | Note | `tests/wz_start.rs:9-11`, `:184-187` | read | Say "its red control shows `start_step`'s form without the catch unwinds" |
| n6 | Note | `src/setup/words.rs:2-4` | `scripts/onpage.py` | "(its `ON_PAGE` list; the titles and button labels are found by their own checks)" |
| n7 | Note | `src/setup/words.rs:65` | read; `tests/wz_words.rs:143-147` | Consider "CoAgent could not finish its add-on step at start. You can try again on this screen."; the button's label is "Check again" either way |
| n8 | Note | lane STATUS | read | "184 lines" = 164 added + 20 message lines (loose). "So panics unwind in every build of this tree" rests on `*.toml` only; it did not read the scripts or the hooks (true as far as I read) |

Also NEW, outside the diff (Note, read only):
- A panic placed in `lib.rs`'s `.setup` around `at_start` passes `check_lib`. That is outside the step and the promise.
- `check_at_start`'s head-uniqueness rule and its blind loosening, as described under (M).
- `last()`'s None arm (`addon.rs:155`) still runs the step with no catch. It is reachable only if a page command ran before `.setup`, and `.setup` always fills `LAST` first. That was not changed, by the order (item 3).

## Findings against the coordinator
- **The order, item by item:**
  - Items 1-6 were built as ordered.
  - Item 4/Final said "the one `panicked at` line": there are two, the second from the red control the order itself required (RULED 4: against the order).
  - Item 2's [READ] steered the wording to "plain `check` passes". That is true by the scan's letter but close to the R6 spirit (n7).
  - Item 4's red control "the same call with the catch removed" let a control that does not call the wrapper pass as one (n5). X-4 is what really holds the catch.
- **The brief:**
  - No literal needed correcting. The (T1) block matched the first check's form except for folder names.
  - Section 4 X-5 asked for one control-blind loosening, given.
  - RULED 8's time was not reached: about 30 min of work, plus a 10 min wait.
- **The AFTER-BLIND:**
  - Its readings matched mine. Its X-8a expectation "at the `start_failed()` assertion (`:166`)": the panic line reads `addon.rs:141:5`, reached from `:166`. That is consistent, but worth stating as the product line.
  - It did not read the start-path crates' hooks; done here.

## For the owner, in plain words
- **At start:** if the add-on step crashes with an ordinary Rust panic, the app now keeps starting. Screen 4 then says "CoAgent could not check its add-on at start. You can check again on this screen." with a Check again button.
- **If Check again crashes the same way:** only that click fails. The screen shows "CoAgent's service step did not finish" and keeps the button.
- **Not seen by anyone:** a real crash during a real app start, that sentence in a real window, and any of it on the PC.
- **What I would not sign:** that the app survives every kind of crash. A stack overflow, running out of memory, or a crash during a crash still ends it, and the code says so. I also would not sign that the sentence will stay as worded: no test pins it.

## What was NOT checked
- A real app start and window.
- The PC and every `cfg(windows)` line (`wz_start` does not even compile there).
- A panic that does not unwind (stack overflow, allocation failure, double panic, `panic = "abort"`).
- `catch_unwind` on tao's main-thread Ready callback (only on test threads).
- Whether cargo ignores `panic` for test profiles (UNVERIFIED by source).
- Everything `<v1>` held and this re-check did not re-open:
  - its scope table and the merge commit;
  - the dialog plugin's reach (ACL);
  - the hostile-start rows sa-sh;
  - the four commands;
  - the page ids and branches;
  - the words table;
  - its suite;
  - its Minors m1-m5, Notes n1-n2 and c1-c5.
- Any lane landing on main after M.

## Times
| cell | time |
|---|---|
| (D) | < 1 s |
| (T1) | 267 s |
| (T2) | 8 s |
| MW-5, X-1 to X-5b, X-8a/b | 23-38 s each (278 s) |
| X-7 | 27 s |
| X-6 | build 27 s; 200 runs 4 s; control 2 s |
| (N) | < 1 s |

Wait for `heavy_runs`: 17:37-17:47 (not counted).

**End state:**
- LaunchAgents record 1 equals record 0 (sha256 `1a499ed2…`).
- `pgrep -fl /private/tmp/qwz2-82617ae` shows nothing, and no `coagentd` of mine is running.
- Q holds 13G (`du -sh`): the trees `h`, `m5`, `x1`-`x8b`, their targets, and the logs. All logs are copied into the evidence folder.
- After a restart empties `/private/tmp`, every TESTED result above would need a re-run from `git archive H2`: (D), (T1), (T2), (M), X-6 and (N). The trees and targets are not kept elsewhere.

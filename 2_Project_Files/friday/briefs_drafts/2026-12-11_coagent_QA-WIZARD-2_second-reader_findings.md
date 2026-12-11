Second reader's findings on the QA-WIZARD-2 pair (check brief DRAFT and AFTER-BLIND DRAFT), for the coordinator, 2026-12-11.

Read at: origin `main` = `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (my own `git ls-remote origin main`), `H2` = `82617aeec08413eade5180d3596ca2eebd44e22b`, `H1` = `00e5f6302abd7ba697e7ce9a24ba608500061cb7` (`git log -1 --format='%H %P' H2` prints `H2 H1`). All code `path:line` below are at `H2`, under `apps/desktop/src-tauri/` unless another folder is named. "BRIEF" = `2026-12-11_coagent_QA-WIZARD-2_check_brief_DRAFT.md`, "AFTER" = `2026-12-11_coagent_QA-WIZARD-2_AFTER-BLIND_DRAFT.md`; their line numbers are the DRAFT files' own.

## Verdict of this read
The pair can go out once the blocks below are applied. **Safety with the real home: no problem found**; ruling (2) can stand as written. **Leaks: three real ones and one trivial one** in BRIEF (F2). **Equivalent mutants: none in the strict sense.** X-1 is caught at run time, so it is not a hole in the promise (F6). **One thing to change at the mutants: the two calls outside the catch are not a required mutant in either file** (F5). Executability: two literals would hold up or void runs (F3, F4).

## Findings, by weight

**F1. SAFETY: the suite may run with the real home. Ruling (2) stands.** (commission item 3)
- `last()` (`src/setup/addon.rs:151-157`) runs `remember(run(Why::AppStart, true))` only when `LAST` holds `None`. `run` (`:182-190`) reads the process's environment (`std::env::var_os`, `:184`) and the programs' folder (`plugin::default_bin_dir`, `src/plugin/mod.rs:199-204`, the folder of the running binary). Through `paths_with` (`src/plugin/mod.rs:179`) and `client::data_dir_from` (`src/client.rs:285-300`), it reads `COAGENT_APP_DATA_DIR` (`:290`), `HOME` (`:294`) and `USERPROFILE` (`:298`). On the Mac it would write the add-on under `$HOME/Library/Application Support/CoAgent`.
- At `H2`, no test in the suite reaches it. I ran `git grep` at `H2` over `apps/desktop/src-tauri/tests` for `last()`, `at_start(`, `addon::run(`, `run(Why`, `setup::state`, `cmd_addon`, `cmd_setup_state`, `plugin::paths()`, `render_into(`, `default_bin_dir` and `start_step(`. The only calls of `last()` are in `tests/wz_start.rs:138`, `:170`, `:174`, `:181` and `:187`. Each comes after a `remember` in the same test body: `:137` for `:138`, and `:158` first in the panic test. `LAST` is never set back to `None`: the only writer is `remember`, `addon.rs:145-148`. So `None` is never met, at one thread or at many. `at_start` is only named as a `fn()` (`tests/wz_start.rs:73`) and never called. The `cmd_*` hits are text (pinned lists, `as_*`) or the page stand-in's canned answers (`tests/wz_page.rs:48-233`). The control: the same grep found the `last()` calls listed above and the `cmd_setup_state` lines in `as_client_has_six_commands.rs:38`. Unit tests in `src/` (`#[cfg(test)]` at `client.rs:305`, `plugin/write.rs:305` and others) are not touched by the diff.
- The first check ran the same suite at `H1` with the real `HOME`. Its record (`<ev1>/t/real_before.txt`, `real_after.txt`) shows the owner's CoAgent folder ABSENT before and after. The diff `H1..H2` adds only the two `wz_start` tests above. So the before-and-after record is enough. Any write there would show as the folder appearing.
- **Where the home rule is load-bearing:** any mutant that makes `remember` keep nothing, or keep `None`, makes the next `last()` run the REAL step with the process's environment. That writes the add-on into whatever `HOME` names. BRIEF section 3's home rule for every `wz_start` run outside the suite is therefore REQUIRED, not belt-and-braces. Its list (BRIEF:58) does not name X-6's control run. REPLACE 2 adds it.

**F2. LEAKS in BRIEF** (commission item 1). Searched for `start_step`, `start_failed`, `ADDON_START_FAILED`, `check_at_start`, `START_CALL`, `AssertUnwindSafe`, `remember`, `last()`, the seat's figures (`132`, `133`, `64`), `two panic` and `B/`: no hit in BRIEF (case-insensitive, fixed strings). The control: `catch_unwind` hits at :97 and `mw5` at :36 and :72. What leaks:
- **F2a (real) BRIEF:94**, (T3): "whether the panic was meant (a step that panics on purpose, or a required red control) … The fix order expected a certain number of such lines; the lane reports another". This gives away that the counts differ, and the coordinator's ruling (4) on where the extra line comes from. REPLACE 9.
- **F2b (real) BRIEF:58**: "at `H2` one of them runs the REAL step with the PROCESS's environment when nothing is kept". That is the AFTER's reading of `last()` (AFTER:23), and it answers half of BL-6. The safety rule needs no reason: REPLACE 2 keeps the rule and drops the answer.
- **F2c (real) BRIEF:41 and :79**: "inside any helper the wrapper itself calls outside the catch" and "a panic in a helper the wrapper calls outside its catch". This is the drafter's "first target" (AFTER:22, :37), handed to the check before the blind list. REPLACES 1 and 8. The target comes back as a required mutant in AFTER (REPLACE 15).
- **F2d (trivial) BRIEF:99**: "The lane's three UNVERIFIED items" is the seat's count. REPLACE 11.
- Not leaks, and kept: X-4's question "an assertion of its own or on the step's panic" (:76), and "the text check's own red controls" (:77). The check reads the whole diff in the blind part, and both are visible there.

**F3. EXECUTABILITY: the heavy-run rule lets a third heavy job start.** BRIEF:60 says `heavy_runs.sh` "prints 0-2 before each build or test". I ran it at this read: it printed `2` (two build seats are running). Under BRIEF's literal the check would start now. The rule must be "0 or 1; at 2 or more wait". The script counts only the heavy scripts (`check.sh`, `red-controls*`, `test-daemon.sh`, `test-p1p.sh`, `windows/build.sh`; `fleet/heavy_runs.sh` PATTERN line). It does not count a cargo run of the check's own, so "one heavy run of yours at a time" still binds apart. REPLACE 3. One point FOR THE COORDINATOR below: does waiting count toward RULED 8's two hours?

**F4. EXECUTABILITY: the "Compiling coagent-app" rule voids (T2) and X-6's control.** BRIEF:56 counts a run "only if its log shows `Compiling coagent-app v0.0.1 (<that tree>/…)`". (T2)'s `cargo test … --test wz_start` reuses (T1)'s build in `Q/th`, so it prints `Finished` and no `Compiling coagent-app`. X-6's control runs (T1)'s binary directly, so it prints no cargo lines at all. Read literally, both are void. The binary can be run directly: `wz_support::app_dir()` is `env!("CARGO_MANIFEST_DIR")`, fixed at compile time (`tests/wz_support/mod.rs:139-140`), so it reads `Q/h`'s sources from anywhere. REPLACE 4.

**F5. THE MUTANTS: the two calls outside the catch are in no required mutant** (commission item 4).
- `start_step` (`src/setup/addon.rs:134-136`) is `remember(catch_unwind(AssertUnwindSafe(step)).unwrap_or_else(|_| start_failed()))`. `remember` (`:145-148`) and `start_failed` (`:140-142`, then `plain`, `:383`) run outside the catch. A panic in either leaves `at_start` uncaught, and the text check cannot see it, because it reads only `at_start`'s body.
- They are held today only because `wz_start_step_panic_is_caught` calls each one directly: `remember(before)` at `tests/wz_start.rs:158` and `assert_eq!(addon::start_failed(), fixed)` at `:166`.
- In BRIEF, X-7 is the check's free choice, with this target only as an example (which F2c removes as a leak). AFTER:22 and :37 call it "X-7's natural target" but require nothing.
- REPLACE 15 adds X-8 (two copies, X-8a in `start_failed`, X-8b in `remember`) as a required mutant in AFTER. That is after the blind part and before (M) runs (BRIEF:50). Expected red: X-8a at `tests/wz_start.rs:166`; X-8b at `:158` (and `wz_start_answer_kept_for_screen_4` at `:137`).
- Neither copy can reach the real step: a panicking `remember` panics before any `last()`. A mutant that makes `remember` keep nothing would reach it (F1), which is why the home rule applies. This costs two more builds from empty targets. The first check's whole suite took about 4.5 minutes (`<ev1>/t/suite.start` 14:58:46, `suite.end` 15:03:15).

**F6. THE MUTANTS, one by one: none is equivalent; X-1 tests the order, not the promise.**
- **MW-5** (panic after the call; at `H2` the call is `addon.rs:123`, so the line lands at 124): the correct result is that `wz_start_at_start_is_the_one_wrapper_call` goes red at `tests/wz_start.rs:218` (`check_at_start(&src).unwrap()`). A fix with no body check stays green. This is a real test.
- **X-1** (panic as the first statement of the closure): at run time the panic is INSIDE the catch, so the app would still start. The promise holds against X-1. Its red comes only from the text check (the body text changed), so it tests order item 5(b)'s exactness (ADDENDUM-4 item 5 required this exact mutant red), not the promise. It is not equivalent: it changes the text check's answer. But if it survived, that would mean "the text check is loose", not "F1 is open". REPLACE 14 asks the verdict to say so. The correct result: the text check red; `wz_start_step_panic_is_caught` green.
- **X-2** (panic before the call): this is a real break; the text check should go red (`:218`). It compiles, with an `unreachable_code` warning only. No `[lints]` table in `apps/desktop/Cargo.toml` or `src-tauri/Cargo.toml` denies one: my `git grep -i -E 'lints|deny|unreachable|panic'` over both files and `lib.rs` hit only a comment and the deny.toml note. REPLACE 7 tells the check.
- **X-3** (`remember(run(Why::AppStart, true));`, the `H1` body): this is a real break; the text check should go red. `start_step` is `pub`, so it raises no dead-code warning.
- **X-4** (catch removed in `start_step`): this is a real break. `wz_start_step_panic_is_caught` should go red on the step's own panic at `:167`. The lock is taken with `unwrap_or_else(|e| e.into_inner())` (`:129`, `:148`), so the poisoned lock cannot spread a false red to the other test.
- **X-5 `contains`**: red control 1 fails at `:222` with "RED CONTROL 1 (a panic after the call) did not fire". This is a real test. AFTER:26's analysis of `starts_with` and `ends_with` is right at the code (`:198-211`, `:219-227`).
- **X-6** (lock removed): not equivalent but probably unobservable. A red needs `wz_start_answer_kept_for_screen_4`'s `remember(v)` (`:137`) and `last()` (`:138`) to straddle a write by the other test. BRIEF already keeps it out of N3, with a control that must pass. That is right.
- **X-7** (check's choice): fine once F2c's example is removed.

**F7. VERDICT RULES: one contradiction and one hazard in wording** (commission item 5).
- **F7a.** BRIEF:97, (W), "The five doc texts … Each must say that the promise covers only a panic that UNWINDS". `words.rs`'s module doc (`src/setup/words.rs:1-6`) makes no start promise, and ADDENDUM-4 item 6 asked the unwinding limit of the four only. Read literally, the line makes `words.rs` an N6 for not naming unwinding. That contradicts AFTER RULED 2 and the coordinator's ruling (3). REPLACE 10.
- **F7b.** AFTER:54, RULED 1, "MW-5 is red at `H2` on a `wz_start` assertion". MW-5's red is an `unwrap()` of an `Err` (`tests/wz_start.rs:218`), not an `assert!`, and a literal check could argue it out. REPLACE 12.
- **The rest is consistent.** N-kinds: N1 to N4 and N6 to N8, with no N5. That gap is harmless; BRIEF:114 says "N1 to N8". The bar: AFTER RULED 1 matches BRIEF N3. Scope: AFTER RULED 3 matches BRIEF N1. The two `panicked at` lines: AFTER RULED 4 matches BRIEF N8 once REPLACE 13 writes the coordinator's ruling (4) in full.
- **"NOT RE-OPENED" is exact.** `<v1>`'s Minor and Note rows are m1-m5 (lines 190-194), n1 and n2 (195-196), and c1-c5 (199-203). The F1 row is at 189 and the closed fix list at line 5. `<v1>` has 225 lines. Its other `c..` rows (c09-c34, lines 91-103) belong to its held-cells table, which BRIEF:17 also leaves closed.
- **Verdict path and line form.** The path `gate_WIZARD_r2_verdict.md` and the folder `gate_wizard_r2_tests/` fit the folder's existing r2 names (for example `gate_LOCAL_ACTIVITY_r2_verdict.md`, `gate_local_activity_r2_tests`). Line 1 of `<v1>` holds U+2014: `od -c` shows the dash followed by two `**` continuation cells. The form matches the model.

**F8. AFTER readings checked at the code** (commission item 6). Every `path:line` in AFTER section 4 matches at `H2`: `addon.rs:122-124`, `:134-136`, `:140-142`, `:145-148`, `:151-157`; `setup/mod.rs:38`; `commands.rs:61-70`, `:208-214`, `:263-266`; `setup.js:15-20`, `:73-78`; `tests/wz_start.rs:19`, `:31`, `:129`, `:148`, `:158`, `:166`, `:167`, `:184-187`, `:198-211`, `:219-227`; `words.rs:63-66`, `:160`, `:178`; `tests/wz_words.rs:16-38`, `:67-72`, `:194-226`, `:247-259`; `scripts/package-mac.sh:66-68`, `:129-134`; `package-windows.ps1:48`, `:120`, `:156`; `plugin/write.rs:28`. The numstat sum (164) and the old figures (64 `test result: ok`, 0 `panicked at` in `<ev1>/t/suite.log`, my counts) are right. Two things are wrong or loose:
- **F8a.** AFTER:27 says "the other two tests touch no kept answer". `wz_start.rs` has five tests (`#[test]` at `:70`, `:93`, `:127`, `:146`, `:215`), so three others touch none. `:73` is inside `wz_start_addon_before_the_service` (`:71`); `:115` is inside `wz_start_in_use_from_status` (`:94`); and the text-check test (`:216`) reads a file only. REPLACE 16.
- **F8b.** AFTER:17 copies the lane's third UNVERIFIED item, "the page keeps the fixed line", without flagging it, and section 5 misses it. At `ui/setup.js:76` a failed `cmd_addon` replaces `addon-line` with `failed(e)`, the error text, and `:77` un-hides Check again. The fixed answer stays only in `LAST`, and the page shows it again at the next `cmd_setup_state` (`setup/mod.rs:38`). The lane's own item 3 (`STATUS_WIZARD.md:490`) says it rightly; its UNVERIFIED line (`:546`) is loose. It is a Note. REPLACE 17.
- **AFTER:25 [DR].** The point that cargo ignores `panic` for test targets agrees with cargo's documented rule ("tests, benchmarks, build scripts and proc macros ignore the panic setting"). That is from my knowledge, not from a source under `<tools>`. AFTER already marks it NOT ESTABLISHED; that is right.

**F9. Minor and executability points, with blocks where cheap.**
- `mw5.diff` does not apply at `H2`: its `107a108` is `H1`'s place, and the call is now `addon.rs:123`. BRIEF:72 says to place the line by its anchor but not to avoid `patch`, nor to show the check's own diff. REPLACE 6.
- The anchor rule says `grep -c` = 1 "in `Q/h`" (BRIEF:71). The call text `start_step(|| run(Why::AppStart, true));` is also in `tests/wz_start.rs:196` (`START_CALL`), so a grep over the whole tree prints 2. The count is 1 in `addon.rs` alone, by my `grep -c -F` on `git show H2:…addon.rs`. REPLACE 5.
- The suite form: BRIEF:84-90 equals the model's (T) block (model BRIEF:93-99) byte for byte except the folder names `qwz-00e5f63` → `qwz2-82617ae` and `tr` → `troot`. I checked with `diff` after mapping the names, and it printed nothing. That block is what `<ev1>/t/suite.log` shows ran: toolchain lines first, then `STEP root`, `build`, `fmt`, `clippy`, `test` and four `deny` lines, all exit 0, and 64 `test result:` lines. `<ev1>/m/run_mutants.sh` is the mutant form BRIEF:71 cites (line 14), with `HOME`, `USERPROFILE` and `CLAUDE_CONFIG_DIR` inside `Q` and `COAGENT_APP_DATA_DIR` unset (lines 5-6).
- Disk: `df -g` at this read shows 294 GiB free on `/private/tmp` and 17 on `/Volumes/Laptop-DEV`. Even about twelve debug targets from empty (`th`, `troot`, `tm5`, eight `tx` and two X-8 copies) fit far above the 8 GiB floor; NOT ESTABLISHED: a target's size. Path lengths: `Q/it` is 28 bytes, and the longest home socket is 25+4+11+57 = 97, under 103.
- Ruling (1): `{{SEND_TIME}}` is once in each file (BRIEF:124, AFTER:53). REPLACE 18 adds the send-time re-read to the **Fixed** line.
- BRIEF:1 names the AFTER file without `_DRAFT` (`…_QA-WIZARD-2_AFTER-BLIND.md`). The coordinator must send both files under their non-DRAFT names, or the seat's first read fails.
- Rulings (3) and (5) are already in the pair: AFTER RULED 2, and BRIEF RULED 8 word for word. REPLACE 13 writes ruling (4) in full and REPLACE 19 writes ruling (2) into BRIEF's RULED. Ruling (3) gets one exactness tweak (REPLACE 20): the "every one" clause was EXTENDED by the fix (`wz_start` added, `words.rs:2`), so "it predates the fix" is half true.

## FOR THE COORDINATOR TO RULE
1. **X-8 (the two calls outside the catch) as a required mutant.** Options: (a) add X-8a and X-8b in AFTER as REPLACE 15 does, graded N3 and kept if time is cut; (b) leave X-7 free and accept that only the check's choice may cover them. I recommend (a). It is the one place a panic can still leave `at_start` with no body check watching, and it costs about two builds.
2. **Heavy-run waits and the two hours.** When `heavy_runs.sh` prints 2 or more, the check waits. Options: (a) waits do not count toward RULED 8's two hours, and each wait is logged; (b) they count. I recommend (a), since two build seats are running now. REPLACE 3 is written for (a); drop its last clause for (b).
3. **X-1's grade.** Options: (a) keep X-1 surviving as N3 (order item 5 required it red), with the verdict saying the panic is caught at run time; (b) make an X-1 survival a Minor against the text check. I recommend (a), as REPLACE 14 writes it: the order made it a requirement.

## REPLACE BLOCKS
Each OLD was checked by program to occur exactly once in its file. The check ran in sequence, after the earlier blocks for the same file were applied.

### REPLACE 1 [BRIEF] (F2c: the blind item no longer names the drafter's first target)
<<<OLD
inside any helper the wrapper itself calls outside the catch)
OLD>>>
<<<NEW
inside anything the wrapper itself calls)
NEW>>>

### REPLACE 2 [BRIEF] (F2b and F1: keep the home rule, drop the answer about `last()`, and name X-6's control)
<<<OLD
The new tests call the kept-answer functions; at `H2` one of them runs the REAL step with the PROCESS's environment when nothing is kept. So every run of a `wz_start` binary of yours (MW-5, every `Q/x<n>`, every repeat of section 4 (T2))
OLD>>>
<<<NEW
The new tests call functions of the add-on step's module; some functions at `H2` read the PROCESS's environment rather than taking it as an argument, and an edit of yours may make a test reach one. So every run of a `wz_start` binary of yours outside (T1) (MW-5, every `Q/x<n>`, (T2) whole, and X-6's control)
NEW>>>

### REPLACE 3 [BRIEF] (F3: two heavy jobs are running now; 0-2 would let a third start)
<<<OLD
prints 0-2 before each build or test; one heavy run of yours at a time.
OLD>>>
<<<NEW
prints 0 or 1 before each build or test (it counts other seats' heavy scripts, not your cargo runs; it printed 2 at drafting). At 2 or more: wait, run it again every 5 minutes, and write each wait with its times in STATUS; waiting time does not count toward RULED 8. One heavy run of yours at a time.
NEW>>>

### REPLACE 4 [BRIEF] (F4: (T2) and X-6's control reuse (T1)'s build and would be void under the Compiling rule)
<<<OLD
**A run counts only if its log shows `Compiling coagent-app v0.0.1 (<that tree>/apps/desktop/src-tauri)`**; quote it.
OLD>>>
<<<NEW
**A run counts only if its log shows `Compiling coagent-app v0.0.1 (<that tree>/apps/desktop/src-tauri)`**; quote it. Two exceptions, both on (T1)'s build in `Q/th`. (T2)'s `cargo test` prints `Finished` with no `Compiling coagent-app` (a rebuild there is a finding: say what changed). The direct binary runs of (T2) and X-6's control print no cargo lines. Each counts if the binary's path is the one (T1)'s `Running tests/wz_start.rs (…)` line names, quoted.
NEW>>>

### REPLACE 5 [BRIEF] (F9: the call text is in two files of the tree; the count must be over the edited file)
<<<OLD
the anchor asserted by program, `grep -c` = 1 in `Q/h`;
OLD>>>
<<<NEW
the anchor asserted by program, `grep -c -F` = 1 in the one file you edit, as it stands in `Q/h` (never over the whole tree);
NEW>>>

### REPLACE 6 [BRIEF] (F9: mw5.diff's hunk header is H1's line; place by meaning, show own diff)
<<<OLD
(the line numbers have moved: place it by its anchor, and say the line it lands on). Expected at `H2`: RED.
OLD>>>
<<<NEW
(the line numbers have moved: `mw5.diff`'s `107a108` is `H1`'s place, so never apply that file with `patch`; place the line by MEANING, as the last line of `at_start`'s body, say the line it lands on, and show your own `diff -r -x gen Q/h Q/m5`). Expected at `H2`: RED.
NEW>>>

### REPLACE 7 [BRIEF] (F6: an expected compiler warning must not be read as a failed edit)
<<<OLD
`panic!("X-2");` as the first line of `at_start`'s body, before the wrapper call.
OLD>>>
<<<NEW
`panic!("X-2");` as the first line of `at_start`'s body, before the wrapper call. (X-1 and X-2 may print an `unreachable` warning: it is a warning, not a compile error, as no `[lints]` table in `apps/desktop`'s two `Cargo.toml` denies one [READ]; mutants are not run through clippy.)
NEW>>>

### REPLACE 8 [BRIEF] (F2c: X-7's example no longer hands over the first target; it returns as X-8 in the AFTER-BLIND)
<<<OLD
(for example the fixed answer's button, or a panic in a helper the wrapper calls outside its catch)
OLD>>>
<<<NEW
(for example the fixed answer's button)
NEW>>>

### REPLACE 9 [BRIEF] (F2a: (T3) no longer tells the check that the counts differ, nor where the extra line comes from)
<<<OLD
whether the panic was meant (a step that panics on purpose, or a required red control) or is a real panic in product code. The fix order expected a certain number of such lines; the lane reports another: you rule which is right, by reading the test at `H2`
OLD>>>
<<<NEW
whether the panic was meant by the test that printed it or is a real panic in product code. How many such lines the fix order expected, and how many the lane reports, are in the AFTER-BLIND file: you rule, by reading the test at `H2`
NEW>>>

### REPLACE 10 [BRIEF] (F7a: words.rs's module doc makes no start promise; the unwinding limit is asked of the four)
<<<OLD
Each must say that the promise covers only a panic that UNWINDS:
OLD>>>
<<<NEW
Each of the four that makes the promise (all but `words.rs`'s module doc) must say that the promise covers only a panic that UNWINDS:
NEW>>>

### REPLACE 11 [BRIEF] (F2d: the seat's count removed)
<<<OLD
**The lane's three UNVERIFIED items**
OLD>>>
<<<NEW
**The lane's UNVERIFIED items**
NEW>>>

### REPLACE 12 [AFTER] (F7b: MW-5's red is an unwrap in the test, not an assert)
<<<OLD
F1 is closed only if MW-5 is red at `H2` on a `wz_start` assertion
OLD>>>
<<<NEW
F1 is closed only if MW-5 is red at `H2` by a `wz_start` test failing on its own check (an `assert`, `unwrap` or `expect` in the test: the text check's red is the `unwrap` of its answer, `tests/wz_start.rs:218`)
NEW>>>

### REPLACE 13 [AFTER] (the coordinator's ruling (4), in full)
<<<OLD
The order's "one" is a finding against the coordinator if the second line is the required red control's.
OLD>>>
<<<NEW
Ruled in advance: if the second line is the required red control's own (`tests/wz_start.rs:184-187`, its step at `:191-193`), the order's "one" is a finding AGAINST THE COORDINATOR'S ORDER, not against the lane, and it is not an N8.
NEW>>>

### REPLACE 14 [AFTER] (F6: X-1 tests the order's text check, not the promise; the verdict must say so)
<<<OLD
5. **Not grounds now:**
OLD>>>
<<<NEW
4a. **X-1.** At run time X-1's panic is inside the catch, so the app would start: X-1 holds the order's item 5(b) (the text check's exactness), not the promise. A survival is still N3 (the order required it red), and the verdict says in one sentence that the panic itself would have been caught.
5. **Not grounds now:**
NEW>>>

### REPLACE 15 [AFTER] (F5: the two calls outside the catch become a required mutant)
<<<OLD
6. **Carried, as at `H1`:** the root `rand_core` warning (main's); the README's ten-command list.
OLD>>>
<<<NEW
6. **Carried, as at `H1`:** the root `rand_core` warning (main's); the README's ten-command list.
7. **Added mutant X-8** (this adds to your brief's RULED 5 and its N3; run it before X-6). Two copies, each one edit from `H2`, each its own empty target and scratch, the home rule of your section 3, and the form of your (M). **X-8a:** `panic!("X-8a");` as the first line of `start_failed`'s body. **X-8b:** `panic!("X-8b");` as the first line of `remember`'s body. Both run outside the catch (`src/setup/addon.rs:134-136`), where the text check does not look. Expected: red on `wz_start_step_panic_is_caught`, X-8a at the `start_failed()` assertion (`tests/wz_start.rs:166`) and X-8b at `remember(before)` (`:158`); under X-8b, `wz_start_answer_kept_for_screen_4` goes red too (`:137`). The survival of either is N3, at most one each. If time is cut (brief RULED 8), X-6 drops to 50 runs first; X-8 stays.
NEW>>>

### REPLACE 16 [AFTER] (F8a: five tests in wz_start.rs, so three others, not two)
<<<OLD
the other two tests touch no kept answer (`:73` only names `at_start` as `fn()`; `:115` calls `not_asked`, which does not touch `LAST`).
OLD>>>
<<<NEW
the other three tests touch no kept answer (`wz_start_addon_before_the_service`, `:71`, where `:73` only names `at_start` as `fn()`; `wz_start_in_use_from_status`, `:94`, where `:115` calls `not_asked`, which does not touch `LAST`; `wz_start_at_start_is_the_one_wrapper_call`, `:216`, which reads a file only).
NEW>>>

### REPLACE 17 [AFTER] (F8b: the lane's third UNVERIFIED line is loose against setup.js)
<<<OLD
- Item 6 says the lib.rs comment
OLD>>>
<<<NEW
- UNVERIFIED (adds), third item, "Check again failing on its own thread and the page keeping the fixed line" [S]: at `ui/setup.js:76` a failed `cmd_addon` REPLACES screen 4's line with `failed(e)` (the error text) and `:77` un-hides Check again; the fixed answer stays only in `LAST` and comes back at the next `cmd_setup_state` (`src/setup/mod.rs:38`). The lane's item 3 (`<ls>` line 490) says it rightly; the UNVERIFIED line does not. Note.
- Item 6 says the lib.rs comment
NEW>>>

### REPLACE 18 [BRIEF] (ruling (1): SEND_TIME is filled by the coordinator at send, from a fresh ls-remote)
<<<OLD
= `git ls-remote origin wizard` as read at `2026-12-11 17:16:11 AEDT`)
OLD>>>
<<<NEW
= `git ls-remote origin wizard` as read at `2026-12-11 17:16:11 AEDT`, and read again by the coordinator just before sending, at `{{SEND_TIME}}` (the time of RULED below), with the same answer)
NEW>>>

### REPLACE 19 [BRIEF] (ruling (2): the suite keeps the real HOME, with the record; every other wz_start run is in Q)
<<<OLD
(T2)'s repeats and X-6's runs are not "the suite" and are counted apart.
OLD>>>
<<<NEW
(T2)'s repeats and X-6's runs are not "the suite" and are counted apart. The suite keeps the first check's form with the real `HOME`, so that its figures compare with `<ev1>/t/suite.log`, with RULED 6's record before and after it. Every other run of a `wz_start` binary of yours points `HOME` into `Q` (section 3's home rule).
NEW>>>

### REPLACE 20 [AFTER] (ruling (3), made exact: the fix extended the old clause by naming wz_start)
<<<OLD
its older "every one" clause is a Minor at most (it predates the fix).
OLD>>>
<<<NEW
its older "hold every one against the code it describes" clause is a Minor at most (it predates the fix, which only added `wz_start` to its list of tests; for `ADDON_START_FAILED` that hold is the circular comparison of section 4).
NEW>>>

## NOT READ / NOT ESTABLISHED
NOT READ: the WZ-A4 second reader's reply and the two WZ-A4 fix-order text files; `<ls>` (`STATUS_WIZARD.md`) apart from lines 461-463, 490 and 543-550; `<v1>` apart from lines 1-5, 189-203 and its row ids; `<bl2>`; the lane's brief and ADDENDUM-1 to -3; `tests/wz_addon.rs`, `wz_page.rs`, `wz_folders.rs`; `wz_support/` beyond `app_dir`; `render_into_with` and what it reads beyond `paths_with`; the registry sources of Tauri, tao and wry (panic hooks); `B`'s logs; `<ev1>` beyond `m/run_mutants.sh`, `m/mw5.diff`, `t/suite.log` (by counts and STEP lines), `t/suite.start`, `t/suite.end` and `t/real_*.txt`.
NOT ESTABLISHED: whether any build script of the app tracks `HOME` or the `COAGENT_TEST_*` variables, so that (T2)'s `cargo test` with a changed `HOME` would rebuild (REPLACE 4 makes a rebuild a reported finding, not a void); the size of one debug target; the cargo rule that test targets ignore `panic` (from knowledge, as AFTER says); whether X-6 can show a red in 200 runs.

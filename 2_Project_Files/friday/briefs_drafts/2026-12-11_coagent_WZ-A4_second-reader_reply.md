# Second reader on the WZ-A4 fix order (2026-12-11)

Text under read: `B/2026-12-08_coagent_WZ-A4_fix-order_text_UNREAD-BY-A-READER.md`. Reader: an in-session second reader for the coordinator, read verbs only, nothing built or run.

Read at: `git ls-remote origin main wizard` at 2026-12-11 14:05:48 AEDT printed main = `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c`, wizard = `00e5f6302abd7ba697e7ce9a24ba608500061cb7` (= the order's `H`; main = the order's `M`). Every `path:line` below is at `H` unless it names another file. The worktree `coagent/worktrees/wizard`: `rev-parse HEAD` = `H`, `status --short` printed no line.

## Findings, in order of weight

**1. BLOCKING. The order's mutant in item 5 is not the check's MW-5, and the fix it describes does not turn MW-5 red unless the text check is built too. The order makes that text check optional.**
- MW-5 as the check ran it (`m1_review/gate_wizard_tests/m/mw5.diff`): `107a108 >     panic!("MW-5: the start step panics");`. That is a panic AFTER `at_start`'s one line `remember(run(Why::AppStart, true));` (`apps/desktop/src-tauri/src/setup/addon.rs:107`), still inside `at_start`. It is not inside the step. The verdict's re-check is "MW-5 red against the fixed `wz_start`" (`gate_WIZARD_verdict.md:5`).
- Item 5 orders a different mutant: `panic!("x");` "as the first line of the step the wrapper is given". A wrapper with `catch_unwind` catches that one. MW-5 sits outside the wrapper call, so no wrapper catches it, and a test that drives only the wrapper stays green. The re-check would then find MW-5 surviving again: a second NO GO.
- The only part of the order that turns MW-5 red is the [DR] "simplest honest form": a text check that `at_start`'s body is exactly the one wrapper call. The order offers it as a suggestion ("The simplest honest form"). It must be required.
- Item 5's other option, "the mutant must be shown harmless by a test that drives the real `at_start` path with a throwaway home", cannot be done. A panic after the wrapper call leaves `at_start` whatever the wrapper does, so MW-5 is never harmless. Also, `at_start` reaches `run`, which reads the process's own environment (`addon.rs:148-155`, `std::env::var_os`) and the real programs' folder. No test can give the real `at_start` a throwaway home without changing the whole test process's environment. That option must be struck.

**2. The wrapper must be `pub`. The order allows "private-to-the-crate".** `wz_start.rs` is an integration test: it reaches the product only as `coagent_app::setup::addon` (`apps/desktop/src-tauri/tests/wz_start.rs:10-11`). A `pub(crate)` function cannot be seen from there. The fixed answer must also be reachable, or at least comparable: `plain` is private (`addon.rs:349`). So the function that builds the fixed answer is `pub` too, or the test compares field by field against `words::<NEW>` and `Button::CheckAgain`.

**3. A NEW seat cannot run the order as written.** (a) It speaks to the old seat: "Your pane may have compacted", "your head", "your last figures". (b) It points to ADDENDUM-3 "every STILL BINDING line" and to A5's form without saying that ADDENDUM-3's PART A and PART B are DONE (`STATUS_WIZARD.md` ends with `H` and `READY FOR QA WIZARD`; its 64 / 130 / 44 figures are at `:410-416`). A cold seat that reads ADDENDUM-3 whole, as the order tells it to, could start again at A1 (the ls-remote check that main is `M`, then the merge `merge --no-ff`, then a push). (c) "`B` ... stand": `B` = `/private/tmp/wz-c2f8a4` (ADDENDUM-3 line 7) DOES NOT EXIST after the restart (`ls -d /private/tmp/wz-c2f8a4` → "No such file or directory", 14:03). The seat must make it again, and the root programs `COAGENT_TEST_BIN_DIR` needs (A5's `root3/debug`) are gone with it. A5's block rebuilds them as its first step. (d) The order gives neither the STATUS last-line rule for the start of work (brief line 7: the last line always begins `IN PROGRESS: `, `STOP Q<n>: ` or `READY FOR QA WIZARD`) nor the 20-minute STATUS interval (brief line 137). It also does not say which sections of the older files are void for this seat. Replace block R1 adds all of this.

**4. Two tests in one test binary write the same `LAST`, so the new test can fail by chance.** `LAST` is one static for the whole process (`addon.rs:101`). `wz_start_answer_kept_for_screen_4` writes it and reads it back (`wz_start.rs:110-121`). The new test writes the fixed answer and then reads `last()`. Under cargo's default parallel test threads the two can interleave, and either test then fails. The A5 suite and the check's mutant script both pass `--test-threads=1` (ADDENDUM-3 line 57; `gate_wizard_tests/m/run_mutants.sh:14`), so the suite would not show the failure. The verdict's own one-command repro (`gate_WIZARD_verdict.md:189`, F1 row) passes no thread flag, so anyone who runs it that way can get a false red. The order must ask for one lock shared by the tests in `wz_start.rs` that touch `LAST`, or for both checks in one test.

**5. What `wz_words` demands of the new sentence. The coordinator did not read this; the facts are below.**
- `words::ALL` has a written-out length: `pub const ALL: [(&str, Side, &str); 29]` (`setup/words.rs:153`). Adding a sentence makes it 30. If the length is not changed, the build fails, not a test.
- `wz_words_pc_side_claims_nothing` scans EVERY `ALL` entry whose side is not `Mac` (`wz_words.rs:67-72`). A lower-cased substring match against 12 words fails the test (`wz_words.rs:16-38`): `checked`, `protected`, `protect`, `gate`, `goes through`, `log`, `audit`, `monitor`, `blocks`, `only check`, `checked by`, `approve`. Only "log in" and "login" are removed before the match. These are substrings, so `dialog`, `catalog`, `navigate` and `could not be checked` all fail. The order's own terms ("could not check its add-on ... can check again") pass, because plain `check` is not in the list. A `checked` form does not pass.
- The page test checks only the 11 names in `ON_PAGE` (`wz_words.rs:247-259`). `ADDON_DIFFERS` and `ADDON_IN_USE` are in `ALL` but not on the page. A new screen-4 status line belongs with them, NOT in `ON_PAGE`. Adding it there would need `index.html`, which the order forbids (`STOP Q13`).
- So no hunk of `wz_words.rs` or `wz_addon.rs` is needed for the new sentence. A search for `ALL` and `words.rs` text across `tests/` hits only `wz_words.rs:68,196-200,261`. No test reads `words.rs` or `addon.rs` as text. Control: the same search hits `as_daemon_names_used.rs` and `wz_support/mod.rs` on `pub const`.
- A sentence that passes the scan as written, offered only as an example (the seat words its own): "CoAgent's add-on step did not finish when CoAgent started. Check again runs it once more." It names no cause, claims no state on disk, and reads the same on both systems.

**6. Item 3's `STOP Q12` will not fire, as the code reads. Telling the seat so up front saves a stop.** `cmd_addon` runs the step inside `off_thread` (`commands.rs:257-273`). `off_thread` runs it on a new `std::thread::spawn` thread and maps a dropped sender to `Err("CoAgent's service step did not finish")` (`commands.rs:61-70`). An unwinding panic there ends that thread only. The page shows the error and the Check again button again (`ui/setup.js:73-78`).
- I followed the fixed answer's Check again button to its next firing. If the start panic comes from a cause that repeats, every Check again click panics again on that thread and the page shows "CoAgent's service step did not finish". `remember` is never reached (`commands.rs:265`), so `LAST` keeps the fixed answer. The app keeps running. This is acceptable, but it belongs in STATUS and UNVERIFIED (nobody runs it). The seat should still confirm it, not take it on trust.

**7. Item 6 leaves out a fourth sentence that makes the same promise, and no sentence names the promise's limit.** `addon.rs:29-31` (the module doc) also says the start step's answer "is kept for screen 4 ([`last`]) and never stops the app"; `setup/mod.rs:3` only points to `at_start`. `catch_unwind` does not catch a stack overflow, an abort on failed allocation, or a panic during unwinding (each of those aborts the process). So each of the four sentences should say "a panic that unwinds" and name the test that holds it. Item 1 already asks for this for `panic = "abort"`.

**8. `STOP Q13` will not fire, as the code reads.** `setupAddon` shows `a.line` through `say` and the Check again button whenever `a.button === "check_again"` (`ui/setup.js:15-20`). The order's [DR] holds.

**9. The `panic = "abort"` claim holds, and is wider than the order's three files.** I ran `/usr/bin/grep -n -i panic` over every one of the 24 `Cargo.toml` files at `H`. None printed a `panic` line. The control: the same loop printed the `[profile` / `edition` / `[workspace` lines, for example `Cargo.toml:70 [profile.dev]` and `apps/desktop/Cargo.toml:27 [profile.dev]`. `ls-tree` shows no `.cargo/config.toml` (`config.toml$` matched nothing; `Cargo.toml$` matched 24 paths in the same command). `git grep -e set_hook -e take_hook` hits only test files (`crates/coagent-scanner/tests/t06_property.rs:9-53`), nothing under `apps/desktop/src-tauri/src`. A `git grep -i -e "panic.*abort" -e CARGO_PROFILE` found no profile override (hits only `docs/WINDOWS-TESTS.md:110-114`, opt-level). The seat should check all of this itself, as the order says.

**10. What the order says about the code is true at `H`.** `addon.rs:103-108` (the doc and the one-line body) is exact. So is `lib.rs:51-53`; `lib.rs:52` is the sentence. `wz_start.rs:1-6` is exact, and it holds the `fn()` type at `:56` and the text checks at `:20-51`. `addon.rs:117-123` (`last()` runs the step when nothing is kept) is exact. The check's "3 passed" is confirmed: `gate_wizard_tests/m/mw5.log:319` reads `test result: ok. 3 passed`. ls-remote: wizard = `H`, main = `M`.

**11. The final report omits the red-control count, and the log gains an expected panic line.** The last figures include 130 `red control <n> fired` lines (`STATUS_WIZARD.md:410`). The new test adds at least one. Under A5's `--nocapture`, the log also gets one `thread '…' panicked at` line from a test that passes. STATUS should quote that line and say it is expected, so that nobody counts it as a failure.

**12. Note for the coordinator (not an order change unless ruled).** The module doc of `words.rs` says "`wz_words` finds each fixed one on the page on its own side" (`setup/words.rs:2-4`). The page test checks 11 of the 29 (`wz_words.rs:247-259`), so the doc is already wider than the test. The new sentence makes it wider still. `words.rs` is on the order's file list, but item 6 is closed. RULE: (a) let the seat narrow `words.rs:2-4` to "each fixed sentence the page shows" (one doc line, owned file); (b) leave it for the later round with m1-m5. Recommendation: (a). The new sentence is the order's own, and a check will read that doc against it.

**13. Note on timing.** Item "Final" stops the work at `STOP Q15` if main is not `M`. Lanes run side by side this round. If anything lands on main before the new seat starts, the order stops at once. Refresh `M` (and `{{LSREMOTE_TIME}}`) at send time. If main moved, the order needs a ruling on the base before it goes out.

## REPLACE BLOCKS

**R1 (finding 3). Old (line 1, the last sentence):**
```
READ WHOLE. Your pane may have compacted: first re-read whole your brief, ADDENDUM-1, ADDENDUM-2, ADDENDUM-3 (the 2026-12-08 file), this file and your STATUS, and say in STATUS that you did.
```
**New:**
```
READ WHOLE.

## FOR A NEW SEAT (read this first)
You are a NEW seat WIZARD. The seat that built `H` is gone (the machine restarted); you have no memory of its work, and these files are your whole context. Your working folder is the existing worktree `<wt>` on branch `wizard`; you make no new worktree.
1. Read whole, in this order, and say in STATUS that you did: the project rules `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/CLAUDE.md`; your brief `2026-12-07_coagent_WIZARD_brief.md`; `2026-12-07_coagent_WIZARD_ADDENDUM-1_second-reader.md`; `2026-12-07_coagent_WIZARD_ADDENDUM-2_readings-while-waiting.md`; `2026-12-08_coagent_WIZARD_ADDENDUM-3_main-in-and-part-2.md` (the two 2026-12-07 ADDENDUM-3 files are void); this file; your STATUS whole; then the verdict (section Why). All are in `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/` except STATUS, the rules and the verdict.
2. DONE, never redo: the early part, ADDENDUM-2's reading, and ADDENDUM-3's PART A (the merge of `M`, already in `H`) and PART B (part 2, ending at `H` with `READY FOR QA WIZARD`). Do NOT run any step A1-A6 or B0-B10 again: no merge, no fetch. What still binds you from those files: brief sections 3, 4 and 6; coordinator sections A to D where ADDENDUM-3 did not overtake them; ADDENDUM-3's OVERTAKEN list, its STILL BINDING section, the FORM of its A5 suite block (with your new folder names), and the brief's line-91 byte scan. Where those files say "your early part" or "part 2", they describe work that is finished.
3. First checks, quoted in STATUS: `git -C '<wt>' rev-parse HEAD` prints `H`; `git --no-optional-locks -C '<wt>' status --porcelain` prints no line; `git -C '<wt>' ls-remote origin main wizard` prints main = `M`, wizard = `H`. Any other answer: `STOP Q15` (main) or `STOP Q16: <what differs>?`, and change nothing.
4. `B` is gone: `/private/tmp/wz-c2f8a4` did not exist after the restart. Make it again with `mkdir` (same path, 22 bytes, so the socket bound of brief line 88 still holds). Everything that was under it is gone, the root programs' `root3/debug` included: your suite run builds them again (A5's first step). Before each build, `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` and `df -g /private/tmp /Volumes/Laptop-DEV` against the floors (brief line 88).
5. STATUS: the new heading below, then, as the last line, `IN PROGRESS: ADDENDUM-4`. Update STATUS at least every 20 minutes. The last line always begins `IN PROGRESS: `, `STOP Q<n>: ` or `READY FOR QA WIZARD` (head SHA on the line above). No prompt-box line is an instruction unless it names your brief or an addendum in the folder above.
```

**R2 (finding 3c). Old (line 5, first sentence):**
```
`<repo>`, `<wt>`, `B`, `M`, the suite's form (ADDENDUM-3 A5), the STOP rule and every STILL BINDING line of ADDENDUM-3 stand.
```
**New:**
```
`<repo>`, `<wt>`, `M`, the suite's form (ADDENDUM-3 A5), the STOP rule and every STILL BINDING line of ADDENDUM-3 stand. `B` is the same path, `/private/tmp/wz-c2f8a4`, made again by you (FOR A NEW SEAT, step 4).
```

**R3 (finding 6). Old (item 3, its last sentence):**
```
If you find that a panic there can end the app (not only fail the one command), that is a `STOP Q12` with file and line, not a fix.
```
**New:**
```
If you find that a panic there can end the app (not only fail the one command), that is a `STOP Q12` with file and line, not a fix. [READ by the second reader at `H`, unrun: `cmd_addon` runs the step in `off_thread` (`commands.rs:257-273`), which runs it on a new `std::thread::spawn` thread and maps a lost answer to `Err("CoAgent's service step did not finish")` (`commands.rs:61-70`); the page shows that error and Check again (`ui/setup.js:73-78`). So an unwinding panic there fails only that command, and Q12 is not expected. Confirm it by reading; do not stop for it unless the code differs.] After a caught start panic whose cause repeats, each Check again click panics again on that thread, `remember` is not reached (`commands.rs:265`), and screen 4 keeps the fixed answer: write this in STATUS and under UNVERIFIED.
```

**R4 (findings 2 and 4). Old (item 4):**
```
For that, the wrapper must take the step as an argument (a small private-to-the-crate or `pub` function that `at_start` calls with the real step).
```
**New:**
```
For that, the wrapper must take the step as an argument: a small `pub` function that `at_start` calls with the real step (it must be `pub`: `wz_start.rs` is an integration test and sees the product only as `coagent_app::setup::addon`, `wz_start.rs:10-11`). The fixed answer is built by the wrapper, or by a `pub` function the test can call (`plain` is private, `addon.rs:349`). The wrapper also does the `remember`, so that `at_start`'s body is the one wrapper call. `LAST` is one static for the whole test process (`addon.rs:101`), and `wz_start_answer_kept_for_screen_4` (`wz_start.rs:110-121`) writes and reads it too: put one `static` lock in `wz_start.rs` that every test touching `remember` or `last()` holds for its whole body (or put both checks in one test), so that the file is green under cargo's default parallel threads as well as under `--test-threads=1`. Show it green once with `--test wz_start` and no thread flag.
```

**R5 (finding 1). Old (item 5, whole):**
```
5. **The check's mutant must now be red.** After your change, add `panic!("x");` as the first line of the step the wrapper is given by `at_start` (in a throwaway copy, never committed): your new test, or a test of yours you name, must fail or the mutant must be shown harmless by a test that drives the real `at_start` path with a throwaway home. [DR] The simplest honest form: the wrapper is the ONLY thing `at_start` calls, `wz_start`'s text check holds that `at_start`'s body is that one call (add that to `check_lib`'s kind of text check, on `addon.rs`, with a red control), and the new test holds the wrapper. Say in STATUS which form you built and why a panic placed anywhere inside `at_start` is then either caught or seen by a test.
```
**New:**
```
5. **The check's mutant must now be red.** The check's MW-5 is a panic AFTER `at_start`'s one line, not inside the step: `m1_review/gate_wizard_tests/m/mw5.diff` is `107a108 >     panic!("MW-5: the start step panics");`, i.e. the line placed after `remember(run(Why::AppStart, true));` (`addon.rs:107` at `H`), inside `at_start`. No wrapper catches a panic placed after its own call, and a test that drives only the wrapper stays green against it. So BOTH of these are required (not a choice):
   (a) the new test of item 4 holds the wrapper (a panic inside the step is caught);
   (b) a text check in `wz_start.rs`, of `check_lib`'s kind, reads `src-tauri/src/setup/addon.rs` (through `wz_support::app_dir()`), takes `at_start`'s body from `pub fn at_start() {` to the next `\n}\n`, and requires that body, trimmed, to be exactly the one wrapper call. Red controls inside, each printed as `red control <n> fired`: MW-5's own line added after that call; and the same line added before it.
   Then two mutants, each in its own throwaway copy with its own empty target (never committed), each with its edit, the test run and the failing line quoted: MW-5 exactly as the check ran it (the line `panic!("MW-5: the start step panics");` as the last line of `at_start`'s body), which must turn (b) red; and `panic!("x");` as the first line of the step `at_start` hands to the wrapper, which must turn (b) red (the text changed) while the same panic given to the wrapper by the item 4 test is caught. Run each with `cargo test … --test wz_start -- --test-threads=1 --nocapture` (the check's form, `run_mutants.sh:14`). Say in STATUS why a panic placed anywhere inside `at_start` is then either caught (inside the step) or seen by (b) (anywhere else). There is no "shown harmless" form: a panic outside the wrapper call always leaves `at_start`, and the real `at_start` reads the process's own environment (`addon.rs:148-155`), so no test may drive it.
```

**R6 (finding 5). Old (item 2):**
```
It goes wherever your fixed screen-4 sentences go, under whatever your `wz_words` tests demand of a new sentence [DR: the check names `words::ALL`; Friday did not read `words.rs`].
```
**New:**
```
It goes wherever your fixed screen-4 sentences go, under whatever your `wz_words` tests demand of a new sentence. [READ by the second reader at `H`: add it as a `pub const` in `words.rs` and as one `ALL` entry with `Side::Both`; `ALL`'s written-out length `[(&str, Side, &str); 29]` (`words.rs:153`) becomes 30. `wz_words_pc_side_claims_nothing` scans every non-Mac `ALL` entry (`wz_words.rs:67-72`) for 12 lower-cased SUBSTRINGS (`wz_words.rs:16-38`): `checked`, `protected`, `protect`, `gate`, `goes through`, `log`, `audit`, `monitor`, `blocks`, `only check`, `checked by`, `approve` ("log in" and "login" excepted). So no `checked` form, and no word holding `log` or `gate` (`dialog`, `navigate`). Plain `check` passes. Do NOT add it to `ON_PAGE` (`wz_words.rs:247-259`): it is a status line like `ADDON_DIFFERS` and `ADDON_IN_USE`, which are not on the page, and adding it there would need `index.html` (`STOP Q13`). Read this way, `wz_words.rs` and `wz_addon.rs` need no hunk; if you find one is needed, say why.]
```

**R7 (finding 7). Old (item 6, first sentence):**
```
6. **The three sentences made true as worded.** `addon.rs`'s doc of `at_start`, `lib.rs`'s comment and `wz_start.rs`'s head doc: each now says what is held and by which test.
```
**New:**
```
6. **The four sentences made true as worded.** `addon.rs`'s doc of `at_start` (`:103-105`), `addon.rs`'s module doc (`:29-31`, "never stops the app"), `lib.rs`'s comment (`:51-52`) and `wz_start.rs`'s head doc (`:1-6`): each now says what is held and by which test, and that the promise covers a panic that unwinds: a stack overflow, an abort on a failed allocation or a panic during unwinding ends the process, and `catch_unwind` does not catch them.
```

**R8 (finding 11). Old (Final, second item):**
```
Report against your last figures (64 `test result: ok`, 130 passed, 0 failed, 44 `wz_` tests): each figure that changed and why.
```
**New:**
```
Report against the last figures in STATUS (`STATUS_WIZARD.md:410-416`: 64 `test result: ok`, 130 passed, 0 failed, 130 `red control <n> fired` lines, 44 `wz_` tests): each figure that changed and why. Quote the one `thread '…' panicked at` line the new test prints under `--nocapture` and say it comes from a test that passes.
```

**R9 (findings 1 and 4, the file list). Old:**
```
`src-tauri/tests/wz_words.rs` and `wz_addon.rs` ONLY as far as a new fixed sentence forces (say each hunk);
```
**New:**
```
`src-tauri/tests/wz_words.rs` and `wz_addon.rs` ONLY as far as a new fixed sentence forces (say each hunk; read at `H`, none is expected, item 2);
```

**R10 (finding 12, only if the coordinator rules (a)). Old (item 6, last sentence):**
```
`lib.rs` changes in that comment only [DR: if the comment is already true once item 1 is built, leave `lib.rs` untouched and say so].
```
**New:**
```
`lib.rs` changes in that comment only [DR: if the comment is already true once item 1 is built, leave `lib.rs` untouched and say so]. `words.rs`'s module doc (`:2-4`, "`wz_words` finds each fixed one on the page") is narrowed to the sentences the page shows (`ON_PAGE`, `wz_words.rs:247-259`); doc words only.
```

## NOT READ / NOT ESTABLISHED

NOT READ: `wz_addon.rs`, `wz_page.rs`, `wz_folders.rs`, `wz_writes_confined.rs` and `wz_support/mod.rs` past `:139-143` (`app_dir`). The verdict outside its head, (S), (M), F1 and the Findings tables. The second-reader findings file of 2026-12-07. The QA-WIZARD brief and replies. `STATUS_WIZARD.md` outside its tail and the lines cited. ADDENDUM-1 and ADDENDUM-2 past their first 600 and 500 characters per line. `index.html`. Tauri's own source (the check's (S) READ of `app.rs` on a setup panic is taken as "the verdict says"). README's build block.
NOT ESTABLISHED: that rustfmt and clippy `-D warnings` accept the forms proposed (unrun). That the A5 block runs after the restart with the drive-local toolchain (the `tools` folder exists; nothing run). That `std::thread::spawn`'s panic ending only that thread holds inside the running app as it does in plain Rust (read, not run; no app started). Whether any other lane lands on main before the seat starts (finding 13).

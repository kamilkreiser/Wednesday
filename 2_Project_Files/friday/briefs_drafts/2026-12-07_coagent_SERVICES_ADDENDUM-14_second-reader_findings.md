BLOCKERS 0, FIXES 9, NOTES 9

# ADDENDUM-14, second reader (SERVICES fix round 6)

Code read by `git show` into the session scratchpad at both shas; `git cat-file -t` printed `commit` for `4a64674e23c20348d7d5c287f5ea3fc0701e4d5c` and for `b7182a39f572eaa80a2a6360bb192b9b0497ef25`. Nothing built, run, fetched or pushed. `mod.rs` = `apps/desktop/src-tauri/src/service/mod.rs`. "b:" = at `b7182a39`, "h:" = at `4a64674`. Between them `mod.rs` moved by +7 lines up to about :1020, then by about +20.

## Verdict on the questions

1. **Item 2 is correct and complete for its purpose.** After it, `died` cannot start a daemon while its own probe gives `NoAnswer`: the one `match` sends `NoAnswer` to a return before the bound (b:915) and before `start_daemon` (b:932). `NotRunning` and `NoDataDir` still go on to the start, which is right because nothing holds the name. Both routes walked:
   (a) Adopted: `adopt` sets watch None and calls `watch_held(…, true)`. Each probe that is not its own `Up` is a miss (b:978). The third calls `died(gen)` and returns (b:981-984). `died` passes its gate (owner `Ours`, gen unchanged), sets owner None (b:908) and probes. Under item 2, `NoAnswer` gives gen+1, owner `Silent`, the log line, line `NoAnswer` and `probe_silent(gen)`.
   (b) Started: the child's thread calls `died(gen)` only when `asked` is false (b:799-801). The same arm runs. The started daemon's own `watch_held(…, false)` returns at its next tick on the gen check (b:959).
   `Silent` plus `probe_silent` (b:990-1008): up to three probes at `silent_probe`. Any probe that is not `NoAnswer` hands over to `classify(…, false)` (b:505-556), which probes again. `Up` there means adopted if adoptable, else not ours. `NotRunning` removes the record and starts the daemon (Mac only with `Between::Running`, else `WaitsForSession`). `NoAnswer` there means `Silent` again. So the order's description holds in both cases.
   Nothing else breaks:
   - Watchers: the held watchers end on the gen bump, and `probe_silent` is bounded to three probes.
   - No caller writes the line afterwards: `died` runs on a watcher thread under the lock, and a step that held the lock first and bumped the gen disarms it (row m: `stop_ours` bumps the gen before `died(old gen)` gets the lock).
   - Restarts are not counted.
   - There is one gen bump.
   - Quit over `Silent` (h:1522-1556): a `NoAnswer` probe means not ours, so `done` is set and nothing is sent.
   - Uninstall (h:1733): `NoAnswer` means `LeftRunning`.
   - Reload (h:1503): `_ => {}`.
   - Logout (h:1620-1627): it sends only on `Up`.
2. **Item 2 with the seat's `stop_ours` `NoAnswer` arm (h:1039-1049): the end state is coherent.** Over an adopted silent daemon, the arm sets gen+1, line `NoAnswer` and `watch_held(gen, pid, true)`. The caller's arm runs (8h sets `CouldNotStart`). Three misses later, `died(gen)` finds owner `Ours` with the gen unchanged and takes item 2's arm: owner `Silent`, gen+1, line `NoAnswer`. That line is right. Over a started daemon, the arm sets `asked`, so its child never calls `died`, and the renewed `watch_held(…, false)` never counts a miss. It stays `Ours` with line `NoAnswer` (ADDENDUM-13's known cost). Item 2 never reaches it, and the order claims nothing about it. Item 2 does make the seat's own STATUS claims about this path untrue at h (FIX 8).
3. **Item 4 is correct at h:1397.** That line is `Probe::NoAnswer => return Err(Line::NoAnswer.text().into()),` and becomes a block that sets the line first. The only caller is `commands.rs:57` (`off_thread(move || s.session_end())`), which sets no line. The only tests that reach this arm are `pe` and `pep`. No other test's End meets a front with nothing behind it (`git grep session_end` over tests: `sv_adopt_only_protected.rs:99`, `sv_folder_rule.rs:66/106/259/307`, `sv_logout_is_not_quit.rs:74`, `sv_one_stop_request.rs:118/131`). `pe`/`pep`'s assert at h:916 (`assert_eq!(s.line(), Line::Running, "{row}: the line")`) turns red, as ordered. The same test's doc (h:892-895) and `println!` (h:924-928), and the module table's `pe` row (h:55), also say "Running" (FIX 3).
4. **`hs` and `ha` can be built from the existing support.** It has `Run::new` (support :96), `settings` (:124), `mac` (:140, `adopted_probe` 500 ms, `silent_probe` 500 ms, `restarts` (2, 600 s)), `daemon_pid` (mod.rs b:448, which takes the service's lock), `StopFront::swap(r, real)` (:405, which renames the daemon's socket to `aside.sock`; with `real` missing, the front accepts and drops, b:493-495, which gives `NoAnswer`, as `pe`/`pep` already show green at h), `kill`, `alive`, `until(what, t, f)` (:268, which panics on time-out), `scratch` (:16) and `f.close()` (with `real` not `r.sock`, nothing is renamed back).
   - Red at b and at h: `died` is the same code (h:902-947 = b:895-940). After the kill (`hs`) or the third miss (`ha`, about 1.5-2 s), b:931 logs "starting it again" before any spawn, so the `until` is met and the first assert fails at "does NOT hold".
   - Green after the fix by reading, with ONE race. `died` writes the app.log line and only then sets the line, while `s.line()` reads a separate mutex (b:415-416, b:426-427) without the service's lock. A test that sees the log line can read `Running` before `set_line`. `s.daemon_pid()` blocks on the lock `died` holds until it returns, so asserting it BEFORE the line closes the race (FIX 4).
   - Other timing: the 60 s window is the relay's (b:1351), not the daemon's, and each `Run` has a new `Service` with no earlier restarts. Leftovers: a red copy leaves the newly started daemon (and in `ha` also `d`), which the order's SIGTERM-then-`pgrep` covers.
   - Existing tests after item 2 or 4: "the daemon stopped by itself; starting it again" has 0 test hits. Its control, the relay's line, has 2 (`sv_folder_rule.rs:232`, `sv_stranger_never_running.rs:628` at h). The lifecycle restarts (`sv_lifecycle_against_real_daemons.rs:66-88`) KILL with no front, so the name is a stale file (`NotRunning`, `client.rs:238-240`), and they are unchanged. Row m: `stop_ours` bumps the gen first, so it is unchanged. `dd` gives `Up`, so it is unchanged. No existing test goes red except `pe`/`pep` as ordered (see NOTE 4 for the one unverified assumption).
5. **Literals.** Every literal checked exists where the order says at b: `mod.rs:13`; `daemon.rs:390-391`, `:415-424`; `state.rs:99-100`; `mod.rs` :1157, :1160, :329-334, :895-940, :897-903, :908, :910-914, :911-913, :915, :925-929, :930, :931, :932, :756-773, :978, :981-984, :983-984, :799-801, :1220, :545-551, :515-543, :990-1008, :982, :894, :942-947, :11-13; `dd` :298-328; row b :55-63; support :141.
   - One is wrong: the module table "`:9-52`" is :9-48 at b and :9-56 at h (FIX 9).
   - All 7 SUPERSEDES phrases occur exactly once in ADDENDUM-13 by `grep -c -F`. Positive control: `ADDENDUM-13 to the SERVICES` gives 1.
6. **Sentences.** Friday's four edits read coherently with the rest, except:
   - The STILL BINDING line binds ADDENDUM-13's STILL BINDING line "whole". That line says "ONE commit on top of `b7182a39…`", which contradicts this order's "ONE more commit on top of `4a64674…`" (FIX 1).
   - ADDENDUM-13 item 7 (the suite, "`B/it13` (new, empty)") stays binding, but `B/it13` is used. The order does not say whether or how the suite and the earlier copies run again on the new head (FIX 2).
   - FILES as superseded lists the two tests and table rows "only", but item 5 orders two module-level `const`s (FIX 5).
   - The sibling list in "WHAT THIS RESTS ON" is incomplete (FIX 6).
   - The seat's own STATUS claims are untrue at h (FIX 8).
   - The RED FIRST paragraph and "THE CHECK" line are sound.
7. **Owner sentence.** "A few times in the next quarter minute": `Config::for_app` has `silent_probe` 5 s (b:157; also b:375), and `probe_silent` does at most 3 probes, so 15 s. True. "Then at your next action": every action probes once over `Silent` (Start session 8b b:1143, End, page check, reload, Quit, uninstall), so "looks again" is true (NOTE 5 on what it then does). FALSE as worded: "If CoAgent's program stops answering … the line says CoAgent's program does not answer". That holds only for a program the app ADOPTED, through its third missed probe. A program the app STARTED in this run that stops answering is never counted as missing (b:979) and its child has not exited, so `died` never runs and the line stays "running" (FIX 7).

## FIXES

**FIX 1. The commit rule contradicts ADDENDUM-13's STILL BINDING line, which this order binds "whole".** ADDENDUM-13 :62 says "ONE commit on top of `b7182a39f572eaa80a2a6360bb192b9b0497ef25`".

OLD
```
STILL BINDING: ADDENDUM-13's STILL BINDING line whole, and ADDENDUM-1 to 13 where not superseded here;
```
NEW
```
STILL BINDING: ADDENDUM-13's STILL BINDING line whole except its "ONE commit on top of `b7182a39f572eaa80a2a6360bb192b9b0497ef25`" (this line's commit rule replaces it; the check's diff base stays `b7182a39`), and ADDENDUM-1 to 13 where not superseded here;
```

**FIX 2. The suite on the new head is not ordered in a way the seat can carry out.** ADDENDUM-13 item 7 stays binding through STILL BINDING, but its scratch `B/it13` "(new, empty)" was used for `4a64674` (STATUS, item 7). The order says nothing about running the suite or the earlier copies again after the new commit. A careful seat stops or improvises. The re-run set below is the drafter's rule applied to what this order changes (`died`, `session_end`). The three copies it selects are the seat's `m13_m17`, `m13_m18` and `m13_mse`. Friday may narrow it.

OLD
```
test rows `hs`, `ha`. `died` with `Up` or `NotRunning`: same as at `b7182a39`.
```
NEW
```
test rows `hs`, `ha`. `died` with `Up` or `NotRunning`: same as at `b7182a39`.
7. THE SUITE AGAIN, on the new head: ADDENDUM-13 item 7 whole, with `COAGENT_TEST_SCRATCH=B/it14` (new, empty). Earlier copies: re-cut on the new head as `B/m14_<id>`, each with its own new empty target `B/t14_<id>` and scratch `B/it14m`. Re-run those whose mutated lines lie in a function this addendum changes (`died`, `session_end`), and list every earlier copy by name as RE-RUN (with its red line) or NOT RE-RUN (with its function), as in your ADDENDUM-13 table. `B/it13`, `B/it13m` and the `B/t13_*` targets are not reused.
```

**FIX 3. `pe`/`pep`: after item 4, three more sentences in the same test become untrue.** They are the test's doc "and the line is not changed" (h:895), its `println!` printing `Line::Running` (h:924-928), and the module table's `pe` row "line still `Running`" (h:55). All three lie inside FILES as superseded (the test, its table rows).

OLD
```
becomes `assert_eq!(s.line(), Line::NoAnswer, "<row>")`.
```
NEW
```
becomes `assert_eq!(s.line(), Line::NoAnswer, "<row>")` (keep the assert's message as it stands). With it, in the same test, the doc's "and the line is not changed" becomes "and the line becomes `NoAnswer`", the `println!`'s `Line::Running` becomes `Line::NoAnswer`, and in the module table the `pe` row's "line still `Running`" becomes "line `NoAnswer`".
```

**FIX 4. The race between the line and the log in `hs`/`ha`.** Item 2's arm logs and then calls `set_line`. `s.line()` reads `inner.line` without the service's lock (b:415-416), so it can run between the two and read `Running`. `s.daemon_pid()` takes the lock (b:448-449), which `died` holds until it returns. Asserting it first makes the line assert deterministic. `ha` inherits the order through "the same five asserts".

OLD
```
item 2's line exactly once; line `Line::NoAnswer`; `s.daemon_pid() == None`;
```
NEW
```
item 2's line exactly once; `s.daemon_pid() == None` (it waits for the service's lock, which `died` holds until it has set the line, so it comes before the line's assert); line `Line::NoAnswer`;
```

**FIX 5. FILES does not allow item 5's two `const`s.** Item 5 says "Put both literals in `const`s". They sit at module level, shared by two tests, so they are outside "the tests … ; their table rows only". Under ADDENDUM-13's FILES rule ("Any other … line: `STOP Q12`"), the seat would stop.

OLD
```
`sv_silent_holder_adopted` with row `ha`; their table rows only)
```
NEW
```
`sv_silent_holder_adopted` with row `ha`; the two `const`s of item 5; their table rows only)
```

**FIX 6. The list of sibling places that leave the line after a probe with no usable answer is incomplete.** Friday carries this list, and the check grades a sibling that is not on it. Three more places leave the line after a `NoAnswer`:
- `watch_held`'s arm for a started daemon (b:979, `_ => {}`): its periodic probe never counts or sets anything, so a `Running` line stands indefinitely over a started daemon that stops answering. This is the widest of them.
- reload's `_ => {}` (b:1482).
- File away's `_` arm (b:308).

OLD
```
(Start session 8b `mod.rs:1157`, `:1160`; `page_ask` `:329-334`)
```
NEW
```
(Start session 8b `mod.rs:1157`, `:1160`; `page_ask` `:329-334`; a started daemon's periodic probe, `watch_held` `:979`, which never sets a line, so a `Running` line stands over a started daemon that stops answering; reload `:1482`; File away `:308`)
```

**FIX 7. The owner sentence is false for a program the app started.** A started daemon that stops answering is never counted as missing (b:979). Its child has not exited, so `died` is never called, and the line stays "running" (FIX 6). Only an ADOPTED daemon, through its third missed probe (b:978-984), and a death with a silent holder at the name reach item 2's arm. Smallest true wording:

OLD
```
"If CoAgent's program stops answering, or dies while
```
NEW
```
"If a CoAgent program the app found already running stops answering, or CoAgent's program dies while
```

**FIX 8. The seat's own STATUS makes two claims that were untrue at `4a64674` for an adopted daemon.** Item 4(a) says "The gen bump disarms a `died(gen)` already waiting on the lock …, so no daemon is started over the holder after the caller returns". Item 6's `mod.rs:11-13` bullet says "`stop_ours`'s NoAnswer arm bumps the generation, so no `died` starts over the holder". Both are untrue because the arm renews `watch_held(…, true)` and that watcher reaches `died` with the new gen after three misses (DEFECT 1 (a)). Each occurs once in STATUS (`grep -c -F`: 1, 1). Item 3 orders a re-read of code docs only, so these would stand in front of the check.

OLD
```
a false one: `STOP Q12`.
```
NEW
```
a false one: `STOP Q12`. In your own ADDENDUM-13 STATUS, two sentences were untrue at `4a64674` for an ADOPTED daemon (its renewed watcher reaches `died` after three misses: DEFECT 1 (a)). They are item 4(a)'s "so no daemon is started over the holder after the caller returns" and item 6's `mod.rs:11-13` bullet "so no `died` starts over the holder". Mark each in place "[Corrected in fix round 6, ADDENDUM-14: untrue at `4a64674` for an adopted daemon; true after item 2]".
```

**FIX 9. The module table's lines are wrong.** "`:9-52`" is neither sha. At b the table runs :9-48 (row `pg` at :48). At h, ADDENDUM-13's block ends at :56 (row `pep`).

OLD
```
(`:9-52`)
```
NEW
```
(`:9-48` at `b7182a39`; `:9-56` at `4a64674`)
```

Each OLD above was checked with `grep -c -F` on the order file: 1 each. No two OLDs overlap; they fall in "WHAT THIS RESTS ON", items 3, 5 (three bullets), 6, SUPERSEDES/FILES, FOR THE OWNER and STILL BINDING.

## NOTES

1. `Run::new(bin, "hs")`: in a test, `bin` is the `PathBuf` from `bin_or_say`, so the call is `Run::new(&bin, …)` as at h:902. The seat will write it right.
2. The `until` in `hs`/`ha` has no bound in the order. The file's `T` (20 s, h:81) fits: `hs` meets `died` at once, and `ha` after about 1.5-2 s (three 500 ms misses).
3. Item 4 has its own red at `4a64674`: `pe`/`pep`'s new assert, line `Running`. A `m14_1` built on `b7182a39` cannot show it, because the words fail first, as the order says. Friday may want the seat to quote one run of `pe` on `4a64674` plus the new test file. It is not ordered, and I am not proposing it as a FIX.
4. Unverified: that a SIGKILLed `coagentd` leaves no process holding its listening socket, so the name reads `NotRunning` and not `NoAnswer`. If a child of the daemon inherited the listener, the lifecycle restarts (:66-88) would turn red under item 2. Rust std and tokio sockets are close-on-exec by default; the suite run settles it.
5. After `probe_silent`'s three probes nothing watches the name. If the silent holder later goes away, only Start session (8g) and reload (b:1478) start a daemon. A page check reads `NotRunning` and changes nothing (b:330), so "does not answer" can stand over a free name until such an action or the next app start. This is the same as `classify`'s `Silent` today (b:545-551); the owner sentence ("looks again") stays true.
6. CONFLICT 4 of the drafter's notes stands after item 2: 8d's `Held::Nothing` and the restart after a stop in End and reload are races, pre-existing, and not ordered.
7. The seat's STATUS copy of table C3 holds the superseded words "watcher renewed, `died` disarmed;". The order's SUPERSEDES names ADDENDUM-13's text; the seat should carry it into its STATUS table as well, as item 6 does for C1.
8. The STATUS will end with two READY blocks (`4a64674` and the new head) under one heading. The check must read the last.
9. `pe`/`pep` do not reach item 2's arm. Their daemon is started (watch Some), and nothing kills it before Quit. Quit sets `done` (h:1536), so the child's exit at the test's later SIGTERM makes `died` return at its gate (b:898). The two rows stay deterministic.

## What I read
**Whole:** the order (ADDENDUM-14); ADDENDUM-13; the drafter's FOR-FRIDAY notes; the seat's STATUS from "## ADDENDUM-13 (fix round 6)" (:1516) to the end (:1683); `git diff b7182a39 4a64674 -- mod.rs`.
**In part:**
- `mod.rs` at b: 200-460, 500-580, 740-1014.
- `mod.rs` at h: 1-20, 1125-1252, 1318-1460, 1466-1645, 1708-1740, plus a `grep` of its `Owner::`/`fn` lines.
- `daemon.rs` at b: 380-428.
- `state.rs` at b: 90-105.
- `client.rs` at b: 225-262.
- `sv_support/mod.rs` at b: 10-22, 86-290, 340-553.
- `sv_stranger_never_running.rs` at b: 36-56, 290-335; at h: 1-60, 880-931, plus its `fn`/`#[test]`/`const` list.
- `sv_one_stop_request.rs` at h: 40-75, 270-334.
- `sv_lifecycle_against_real_daemons.rs` at b: 55-100.
- `git grep` over the tests at h for the restart and relay lines, the kills and fronts, and `session_end`.

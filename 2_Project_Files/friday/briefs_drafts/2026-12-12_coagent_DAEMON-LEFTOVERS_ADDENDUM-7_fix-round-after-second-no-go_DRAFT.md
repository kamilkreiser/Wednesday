From Friday (the laptop coordinator), sent Sat 2026-12-12 <hh:mm> AEDT. Seat DAEMON-LEFTOVERS only. ADDENDUM-7 to your brief `2026-12-11_coagent_DAEMON-LEFTOVERS_brief.md`: the fix round after the SECOND independent check's NO GO at `58ef160`, then main taken in again, then the app test's case n-3. READ WHOLE. You answer in your STATUS file and only there.

Your STATUS is `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_DAEMON_LEFTOVERS.md`. Write under a new heading `## ADDENDUM-7 (fix round after the second NO GO)`; its first line is the output of `date` at the moment you open this file. While you work the last line is `IN PROGRESS: ADDENDUM-7 <what>`. ADDENDA 1 to 6 stand. Your brief's OWNED and FORBIDDEN lists (section 4), the STOP rule, sections 5 to 8 and both RULED sections bind you, except where this order changes a named line. Where this order is wrong about the code, the code wins and you say so in STATUS. First re-read whole your brief, ADDENDA 1 to 6, this file and your STATUS, and say in STATUS that you did (with `date`).

Tags: [RM] = re-made by the drafter by program at the commit named (read verbs on the repository, archives of `58ef160` and `7034b233` under the drafter's own folder, and a scratch git repository built from those files to try the merge-in's commands); [CP] = copied from the verdict, NOT re-made: re-make it yourself before you rely on it; [DR] = the drafter's reasoning, unrun. Nobody built or ran cargo for this order: every cargo line here is unrun.

`H` = `58ef160ff9a6bd792f2dc1c3f664e3fcd24731c3` (your head, READY, the one checked). `M` = `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` (the main you took in under ADDENDUM-6; `git merge-base H MG` = `M` [RM]). `MG` = `7034b233cfd781eec5802c97550e67fd95d0bacb` (main at Friday's `ls-remote`, 15:51 today; lane SCANNER-WIRE is in it; `M` is its ancestor [RM]). `<wt>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/daemon-leftovers'`. `<dl6>` = `/private/tmp/dl6-3019ce` (your scratch from ADDENDUM-6, STATUS A0). `<r7>` = `/private/tmp/dl6-3019ce/r7`, a NEW folder for this round (step 0). `N1` = your head after the last commit of Items 1 to 5. `X7` = the merge commit of Item 6. `N` = your head after Item 7's commit. `<v2>` = `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_DAEMON_LEFTOVERS_2_verdict.md` (342 lines); `<e2>` = the folder `gate_daemon_leftovers_2_tests` beside it (read only; copy nothing of it into a committed file). Write SHAs in full.

Builds, toolchain, disk and load: as ADDENDUM-6 "Where your builds go" and its heavy-run slot rule, unchanged: every cargo command as `bash -c ". '<tree>/scripts/env.sh' && cargo <args> --manifest-path '<tree>/Cargo.toml' …"` with `CARGO_TARGET_DIR` and `COAGENT_TOOLS=/private/tmp/dl6-3019ce/tools` exported in the same command; the main target stays `/private/tmp/dl6-3019ce/target`; logs under `<r7>/logs/`. One heavy run of yours at a time. **Other seats run on this Mac:** any `pgrep` or `pkill` pattern you use holds the literal `/private/tmp/dl6-3019ce`, so that it matches only processes of yours; never a pattern by program name alone (`coagentd`, `coagent`, `relay`, `cargo`). A process you did not start is never yours to stop.

STOP labels: Q1 to Q16 are used (your brief, ADDENDA and STATUS; no label above Q16 appears in them [RM, `grep -c` 0, control `Q16` 4 in ADDENDUM-6]). This order adds five and nothing else: **Q17** = an item cannot be done as written (a ref unlike the one named at step 0, an anchor count other than the one named, a compile error that survives fixing the Rust with every named assertion kept, a path outside Scope, a disk read below the floor); **Q18** = the new test of Item 1 not as named (red at your head after its one re-run, or not red on its `status` assertion under Y-1 after its one re-run); **Q19** = the merge-in (Item 6) not as named; **Q20** = the app test's file (Item 7) not as quoted; **Q21** = a red on the merged tree (the daemon suite, a red row, the app test) after its one re-run. Each fires once per cause (the cause on the line above the STOP line); the same cause again after an answer: `STOP Q<n> AGAIN`.

## Why
The second check returned `VERDICT: NO GO — head 58ef160ff9a6bd792f2dc1c3f664e3fcd24731c3` (`<v2>`). Read its BLUF, (M), (P) (the part "My input for the `on_tick` call"), (A), (W), (G), "Findings against the lane", "Findings against the coordinator", "Merge readiness" and "Closed fix list" (you may read all of it). The first check's four findings are closed. The ONE NO GO reason (N2): the single try of the relay child's restart on its retry clock (`on_tick`'s `ensure_own_relay(false)`, `engine.rs:3450` at `H` [RM]) is held by no test; the check's mutant Y-1 (that one call made `true`) leaves every `dl_` file green, and on the check's input it holds `status` about 3 s at each due retry (3.069 / 3.089 s, against 0.012 s at `H`) [CP]. The check's input needs no edit of `tests/common`: `Run::daemon` puts its extra arguments after its own `--coagent` (`tests/common/mod.rs:201-207` [RM]) and the daemon keeps the last `--coagent` given (`src/main.rs:174`, an assignment per argument [RM]). Also: one Major against the tests (M-1: the exited-relay test holds the decision, not the moment of the signal), Notes, two Minors in words the coordinator dictated, a merge conflict with the moved main in `BACKLOG.md` and `scripts/red-controls-daemon.sh`, and a landing condition on the app's real-daemon test (case n-3). This order closes them, in this order: Items 1 to 5 (one or more commits), Item 6 (main in, then the merged tree run), Item 7 (n-3), Final.

**Left out on purpose, not yours:** the verdict's "For the owner" decisions (what an ended link should say after an unproven `end`; whether a new pairing is refused while an ended session is kept) stay the owner's; nothing of them is built, and the BACKLOG entries that hold them stand as they are. No red variant and no red row is written this round (Item 5). The F-F series is not re-run this round.

## Step 0 (before any edit)
- `date`. `ls /private/tmp/dl6-3019ce`, quoted: `r7` must not be in it; then make `<r7>`, `<r7>/logs`, `<r7>/mg`. (`r7` in it: `STOP Q17: <r7> exists`.)
- Quote `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/daemon-leftovers' ls-remote origin refs/heads/main refs/heads/daemon-leftovers` (with `date` in the same command), `git -C <wt> rev-parse HEAD`, `git -C <wt> rev-parse --abbrev-ref HEAD`, `git --no-optional-locks -C <wt> status --porcelain`. Lay them, in this order, the first unlike stops you: (1) origin's `daemon-leftovers` or `HEAD` not `H`, or the branch not `daemon-leftovers`: `STOP Q17: <what differs>`; (2) a porcelain line: `STOP Q17: the worktree is not clean (quoted)`; (3) origin's main not `MG`: write it down, `STOP Q19: main is <sha>, not 7034b233; take in which?`.
- Anchor counts at `H`, by a Python helper under `<r7>` (`python3 -B -I`, `str.count` over the committed bytes from `git -C <wt> show H:<path>`, never importing a project file), with one control (an anchor counted in a scratch copy where you doubled it: 2). Each must be **1** [RM, the drafter's helper over an archive of `H`]: A1 to A6 below, and Y-1's old side (Item 1). Any other count: `STOP Q17` with the count.

## Item 1. The single try on the retry clock gets its test (NO GO N2; `<v2>` "Closed fix list" 1)
- Code: in `crates/coagent-daemon/tests/dl_saved_port.rs` (a `dl_` file of yours), one new test appended at the end of the file, after the anchor **A1** = the file's last five lines, `        "a new port: no try later than 3 s after the first failure"` / `    );` / `    assert!(moved, "the relay.moved line");` / `}` and the final newline (count 1, and the file ends with it [RM]). No product change; no other existing line changes but Items 2 and 3's doc lines. The sketch ([DR], not compiled; `fn`, `///` and `#[test]` at column 0 in the file; `Run`, `bin`, `signal` from `tests/common/mod.rs` [RM :46, :76, :126]; `status_of`, `relay_pid`, `wait_new_relay` from `tests/rr_support/mod.rs` [RM :29, :50, :71]; `Instant` is imported already [RM :16]):
  ```
  /// The relay child's restart on its retry clock (`on_tick`; `ensure_own_relay`'s doc: "The relay child's
  /// later restarts (`on_tick`, `on_relay_exited`) keep their single try: on the tick a retry would hold
  /// the engine 3 s at every due retry while the port stays taken"). The host runs a copy of the `coagent`
  /// program from this run's own folder; the copy is renamed aside and the relay is stopped by its pid, so
  /// the restart fails on the saved port and on port 0 and the retry clock tries again (after 1 s, 2 s,
  /// 4 s, …). Pins: every `status` in the 14 s that follow answers within 2 s (a retry loop on the tick
  /// holds the engine about 3 s at each due retry), and the clock tried at least twice meanwhile; then,
  /// the copy put back, the relay runs again. The failed start here is a missing program, not a busy port.
  #[test]
  fn dl7_a_relay_child_restart_on_its_retry_clock_keeps_status_answered() {
      let mut run = Run::new("dlp5");
      let prog = run.root.join("cg");
      std::fs::copy(bin("coagent"), &prog).expect("a copy of the coagent program in the run's folder");
      let aside = run.root.join("cg.aside");
      let prog_arg = prog.to_str().expect("the copy's path in UTF-8").to_string();
      let a = run.daemon("a", &["--coagent", &prog_arg]);
      let b = run.daemon("b", &[]);
      run.pair(a, b);
      let da = run.dir(a);
      let relay = relay_pid(&da).expect("the relay pid");
      std::fs::rename(&prog, &aside).expect("the copy renamed aside");
      signal(relay, "-KILL");
      let t0 = Instant::now();
      let (mut slowest, mut reads, mut tries) = (Duration::ZERO, 0u32, 0u32);
      let mut last: Option<u64> = None;
      while t0.elapsed() < Duration::from_secs(14) {
          let t = Instant::now();
          let s = status_of(&da);
          slowest = slowest.max(t.elapsed());
          reads += 1;
          // The clock's wait doubles at each failed try: a reading above the one before is a new try.
          let left = s["relay_identity"]["retry_in_s"].as_u64();
          if let (Some(p), Some(n)) = (last, left) {
              if n > p {
                  tries += 1;
              }
          }
          last = left;
          std::thread::sleep(Duration::from_millis(50));
      }
      std::fs::rename(&aside, &prog).expect("the copy put back");
      let back = wait_new_relay(&da, relay, Duration::from_secs(45));
      eprintln!(
          "DL-7 dlp5: {reads} status reads with the program aside, slowest {slowest:?}, {tries} tries of the retry clock; relay {back} after the copy was put back"
      );
      run.status(a); // the new relay's pids, for `finish`
      assert!(
          slowest < Duration::from_secs(2),
          "no status held 2 s or more while the retry clock restarts the relay: slowest {slowest:?}"
      );
      assert!(tries >= 2, "the retry clock tried at least twice with the program aside: {tries}");
      run.finish();
  }
  ```
  Where it does not compile as written, fix the Rust, keep every named assertion, its message and their order, and say in STATUS what you changed; format with `cargo fmt -p coagent-daemon`.
- Why this input reaches the call [DR, from the code at `H`]: the relay killed while the session is live → its guard exits → `on_relay_exited` → `ensure_own_relay(false)` (`engine.rs:3502`) fails on the saved port and on port 0 (the program is missing) → `relay_start_failed` arms the clock (`engine.rs:1165-1172`; a failed start keeps the slot's identity, so the clock is not reset and its wait doubles: `relay_child.rs:193`; `RespawnClock`: 1 s, doubling to 60 s, `relay_child.rs:219-273`) → `on_tick` (every 100 ms, `engine.rs:572`) calls `ensure_own_relay(false)` when due (`:3449-3450`). `status` shows the clock as `relay_identity.retry_in_s` (`engine.rs:1664-1670`), so a reading above the one before marks a failed try on the tick. At `H` the tries fall about 1, 3 and 7 s after the first failure (3 in 14 s), the next at about 15 s, after the copy is back (the 45 s wait covers one more doubling). Under Y-1 each of them first retries the saved port for 3 s (`engine.rs:1099-1104`: the error is not `BANNER_MISMATCH`), so a `status` sent then waits for it.
- **The input variant the sketch does not use (the fleet's rule):** the copy put back BEFORE the first retry is due (under 1 s aside). Y-1 PASSES that variant: the first try on the tick finds the program and the saved port free and starts at once, so no retry loop runs. That is why the sketch keeps the copy aside 14 s and asserts `tries >= 2`: an input that degrades into the variant (a slow machine, a changed clock) fails as a fixture, it does not pass silently. A second variant, the copy put back while another listener holds the saved port (the check's third probe case), is not in the sketch: Y-1 fails it too (3.201 / 3.251 s [CP]), but a narrower change, a retry on the tick only for a busy port, would pass this test; Item 4 (b) records that.
- Acceptance, both halves runs you make and report (commands, `date` around each, logs named):
  - (p1) GREEN at `N1`, plain, in `<wt>`: `cargo build --workspace --bins --locked`, then `cargo test -p coagent-daemon --locked --test dl_saved_port` WHOLE (expected [DR]: 5 passed). Quote the `ok` line of each test, the `DL-7 dlp5:` line and the `test result:` line.
  - (p2) RED under Y-1, in a scratch tree, never committed: `mkdir <r7>/y1`, `git -C <wt> archive <N1> | tar -x -C /private/tmp/dl6-3019ce/r7/y1`, every `.rs` of it given a new mtime; then a helper under `<r7>` (`python3 -B -I`) replaces in `<r7>/y1/crates/coagent-daemon/src/engine.rs` the old side `        if self.own_relay_wanted() && self.relay_retry.due(now()) {` / `            self.ensure_own_relay(false).await;` (two lines, 8 and 12 spaces, each ending in a newline; count **1** before [RM at `H`; Items 1 to 5 do not touch it]) by the same two lines with `false` made `true` (count of the new side 0 before, 1 after; the old side 0 after; `self.ensure_own_relay(false).await;` then 1, `self.ensure_own_relay(true).await;` 2) [RM: the drafter's helper over a copy of `H`'s file; its hunk is `<e2>/y1.applied.diff`'s, `@@ -3447,7 +3447,7 @@` at `H`; Item 3 (b) adds one line above it, so at `N1` expect `@@ -3448,7 +3448,7 @@`]; never by line number. `diff -r -u` of `<r7>/y1` against a second clean extract of `N1` shows exactly that one hunk, quoted. Its own EMPTY target `<r7>/ty1`; `cargo build --workspace --bins --locked`, then `cargo test -p coagent-daemon --locked --test dl_saved_port -- --exact dl7_a_relay_child_restart_on_its_retry_clock_keeps_status_answered`, in ONE log `<r7>/logs/y1.log`; the build must show `Compiling coagent-daemon v0.0.1 (/private/tmp/dl6-3019ce/r7/y1/crates/coagent-daemon)` (absent: the run is void; once more from a new empty target; void again: `STOP Q17`). Quote every `panicked at` line with its file:line and message, the `DL-7 dlp5:` line and the `test result:` line. Expected [DR]: it fails at "no status held 2 s or more while the retry clock restarts the relay", `slowest` about 3.0 to 3.3 s.
- Then Item 4 (a)'s BACKLOG entry (it needs your two `slowest` figures).

## Item 2. M-1 in words: the exited-relay test holds the decision, not the moment of the signal (`<v2>` Major M-1; `relay_child.rs:437-439`, `tests/dl_orphan.rs:172` at `H` [RM])
The code at `H` [RM]: the stop arm decides `relay_stopped = killed && relay_pid > 1 && !cfg!(…) && pid_alive(relay_pid)` (`relay_child.rs:433-436`) while the stopped guard still lives, signals with `kill_pid(relay_pid)` (`:437-439`), kills and reaps the guard (`:440-443`), and prints the suffix `; its relay was stopped by pid` when `relay_stopped` is true (`:453`). The test reads the suffix only, so it holds the decision; the check's Y-2 (the `kill_pid` block moved after the guard's death, the decision left in place) stayed green 18 of 18 [CP].
- (a) In `crates/coagent-daemon/tests/dl_orphan.rs`, the doc of `dl1_stuck_guard_with_an_exited_relay_signals_it_before_the_guard_is_killed`: its last two lines (anchor **A2** = `/// ends "; its relay was stopped by pid". Signalled after the guard's death, it would be reaped by then` / `/// and the line would have no suffix.`, count 1 [RM]) become:
  ```
  /// ends "; its relay was stopped by pid". What this test reads is that suffix, which the stop arm prints
  /// when it decided `relay_stopped` (`pid_alive` asked while the stopped guard still lives); decided after
  /// the guard's death, the zombie would be reaped by then and the line would have no suffix. It does not
  /// hold the moment of the signal: `kill_pid` moved after the guard's death, with the decision left where
  /// it is, keeps the suffix and passes, and such a signal would go to a pid the system has already reaped
  /// and may have given to another process.
  ```
  The test's name stays (a rename is a removal: your brief, section 7).
- (b) The BACKLOG entry of Item 4 (b).

## Item 3. The Notes (`<v2>` Notes)
- (a) `dl_saved_port.rs`, the doc of `dl7_a_relay_child_restart_on_a_busy_port_tries_once_and_status_stays_answered`: its last two lines (anchor **A3** = `` /// `status` in the 5 s after that answers within 2 s (a retry loop on this path holds the engine about`` / `` /// 3 s); afterwards a new port and `relay_moved_line`.``, count 1 [RM]) become:
  ```
  /// `status` in the 5 s after that answers within 2 s (a retry loop on this path holds the engine about
  /// 3 s); afterwards a new port and `relay_moved_line`. It does not count the tries on the busy port: a
  /// retry on this path that holds the engine less than about 2 s in all passes it, so "one try" above is
  /// the code's (`on_relay_exited` passes `false` to `ensure_own_relay`), not a figure of this test.
  ```
  The name stays.
- (b) `crates/coagent-daemon/src/engine.rs`, the `Sess` field doc of `relay_identity_changed` (anchor **A4** = the two lines `    /// DAEMON-NOTES (G25, FR-2): the last failed attach found the relay with another certificate` / ``    /// than the pinned one; cleared by a successful attach (`status.session.relay_identity_changed`).``, `:292-293` at `H`, count 1 [RM]) becomes:
  ```
      /// DAEMON-NOTES (G25, FR-2): the last failed attach found the relay with another certificate
      /// than the pinned one; cleared by a successful attach and by a link Down of another cause
      /// (`status.session.relay_identity_changed`).
  ```
  Why it is yours: your brief's OWNED line gives `engine.rs` for Items 3 to 7, 9 and 11 within the functions W-10 names, and W-10 names the `Sess` struct; the flag is Item 9's, and the code that clears it is `engine.rs:3061` (attach) and `:3087` (`s.relay_identity_changed = changed`, a Down of another cause) [RM]. This is a `///` line change only; nothing else in `engine.rs` changes.

## Item 4. The words the coordinator dictated, and BACKLOG (append only)
- (a) `dl_saved_port.rs`, the doc of `dl7_a_saved_port_busy_past_3_s_after_the_first_failure_gives_a_new_port`: its last two lines (anchor **A5** = `/// try of the window finds it busy, so a new port and the line. A window wider than 3.75 s would take` / `/// the saved port back.`, count 1 [RM]) become:
  ```
  /// try of the window finds it busy, so a new port and the line. A wider window takes the saved port back
  /// only if one of its tries binds after the listener is dropped: tries start 250 ms apart plus a failed
  /// start's own time, so a window from 3 s up to about 3.75 s passes this test, and one wider than 3.75 s
  /// by more than that spacing fails it.
  ```
- BACKLOG.md: append, at the end of the file, in this order, in the file's entry form, the date from `date +%F`; each names "the independent check" or "the second independent check" and no seat. Nothing inside the file changes (your brief section 4: append only; the base file a byte prefix of the head's). Where an entry corrects an older one, it says so; the older one stays as it is.
  - (a) The retry-clock entry brought up to date (Item 1):
    `- [x] Resolved (lane DAEMON-LEFTOVERS, <date>, the coordinator's ruling): the entry "No test holds the single try of the relay child's restart on its retry clock (on_tick)"` / `  - Where: crates/coagent-daemon/tests/dl_saved_port.rs (dl7_a_relay_child_restart_on_its_retry_clock_keeps_status_answered)` / `  - Symptom (now held for this input): the host runs a copy of the coagent program from the test's own folder; the copy is renamed aside and the relay stopped by its pid, so the restart fails on the saved port and on port 0 and the retry clock (on_tick) tries again. With the on_tick call alone given the saved-port retry, the test failed at its status assertion (slowest status <your y1 figure> s); at the lane's head the slowest was <your p1 figure> s. The entry's "which no test plants today" and "no input found" are overtaken: the second independent check found this input. Not held: a retry on the tick that only a busy port sets off (this test's failed start is a missing program, not a busy port).` / `  - Discovered: 2026-12-12, the fix round of lane DAEMON-LEFTOVERS; resolved <date> after the second independent check`
  - (b) M-1 (Item 2):
    `- [ ] The exited-relay stop test holds the decision to signal the relay, not the moment of the signal` / `  - Where: crates/coagent-daemon/src/relay_child.rs (the stop arm: the decision relay_stopped, kill_pid, then the guard killed); crates/coagent-daemon/tests/dl_orphan.rs (dl1_stuck_guard_with_an_exited_relay_signals_it_before_the_guard_is_killed)` / `  - Symptom: the test reads the stop line's suffix "; its relay was stopped by pid", which follows the decision relay_stopped (pid_alive asked while the stopped guard still lives). A change that moves kill_pid after the guard's death, the decision left in place, keeps the suffix and passes the test (the second independent check's mutant Y-2: green 18 of 18). Such a signal would go to a pid the system has already reaped and may have given to another process. The test's name says "signals it before"; its doc now says what it holds.` / `  - Why deferred: making the moment of the signal visible to a test needs a change to the product; the coordinator's ruling: words only in this round` / `  - Discovered: <date>, the second independent check of lane DAEMON-LEFTOVERS`
  - (c) The dictated sentence of the entry "Three mutants of lane DAEMON-LEFTOVERS's code that its tests do not hold (judged Minor by the independent check)" (Minor):
    `- [x] Words corrected (lane DAEMON-LEFTOVERS, <date>, the coordinator's ruling): the entry "Three mutants of lane DAEMON-LEFTOVERS's code that its tests do not hold (judged Minor by the independent check)"` / `  - Where: that entry's Symptom` / `  - Symptom: its sentence "None is plantable or measurable as a test today." said more than the search behind it, and is replaced by: "The first independent check found no input that moved an outcome under any of the three: for (1) a reply would have to come before the killed relay's exit, which only load could bring about, and none of the replies it read did; (2) differs from the built code only where the relay's pid has passed to another process (a pid reuse), which neither independent check planted; for (3) none of its 400 and more reads showed "confirming" with connected true. No test of any of the three exists."` / `  - Discovered: <date>, the second independent check of lane DAEMON-LEFTOVERS`
  - (d) The new tests without a red row (Item 5):
    `- [ ] The daemon tests added in the two fix rounds of lane DAEMON-LEFTOVERS have no red-control row` / `  - Where: crates/coagent-daemon/tests/dl_saved_port.rs (the three dl7 tests of the fix rounds), dl_orphan.rs (dl1_stuck_guard_with_an_exited_relay_…), dl_cert_line.rs (dl9_a_second_change_…); scripts/red-controls-daemon.sh` / `  - Symptom: none of these five tests is named by a row of scripts/red-controls-daemon.sh, so a whole run of the red script does not show them failing; each was shown red only under a mutant applied by hand (X-8, X-7, X-1, X-9 by the independent checks; Y-1 by the lane, <date>). A row each is owed.` / `  - Why deferred: the coordinator's ruling: no red row in this round` / `  - Discovered: 2026-12-12, the second independent check of lane DAEMON-LEFTOVERS`

## Item 5. No red row this round
`scripts/red-controls-daemon.sh` and `crates/coagent-daemon/build.rs` do not change in Items 1 to 5 (their blobs at `N1` equal `H`'s). Item 4 (d) is the record.

## Commits of Items 1 to 5, and Scope at N1
New commits on top of `H`, messages naming no person and no seat, your tool's `Co-Authored-By:` trailer allowed: `daemon tests: the relay child's restart on its retry clock keeps status answered; three test docs and one field doc say what they hold` (Items 1 to 3 and 4's test doc), then `BACKLOG: the retry-clock entry resolved; the exited-relay test holds the decision; a dictated sentence corrected; the new tests without a red row` (Item 4's entries; written after (p1) and (p2), which give its figures). Then, by program: `git -C <wt> diff --name-only H N1` prints exactly `BACKLOG.md`, `crates/coagent-daemon/src/engine.rs`, `crates/coagent-daemon/tests/dl_orphan.rs`, `crates/coagent-daemon/tests/dl_saved_port.rs`; in `engine.rs` every changed line (`-` and `+`, `git diff -U0 H N1`) is a `///` line (control: the same helper over `git diff -U0 M H -- crates/coagent-daemon/src` prints a nonzero count of code lines); in `dl_orphan.rs` only A2's lines; in `dl_saved_port.rs` only A3's and A5's lines and the appended test; `H`'s `BACKLOG.md` a byte prefix of `N1`'s. Anything unlike: `STOP Q17` naming it. Push nothing yet.

## Item 6. Main 7034b233 taken in, then the merged tree run (AFTER Items 1 to 5 are committed)
A merge commit, never a rebase, no history rewrite, no force push, not through a local `main`. Facts [RM, by read verbs and a three-way merge of archives]: `M..MG` changes 9 paths (lane SCANNER-WIRE): `BACKLOG.md`, `Cargo.lock`, `crates/coagent-daemon/{Cargo.toml, build.rs, src/gate.rs, tests/sw_scan.rs}`, `docs/DAEMON.md`, `docs/SCANNER.md`, `scripts/red-controls-daemon.sh`; nothing under `apps/`. Both sides changed `BACKLOG.md`, `build.rs`, `docs/DAEMON.md` and the red script; `build.rs` and `DAEMON.md` merge by themselves, `BACKLOG.md` and the red script conflict (one hunk each: appends at the same place) [RM, `git merge-file` on the three archives, and the same `git merge` in a scratch repository holding those four files: the same two conflicts]. This is the FIRST run of your lane beside lane SCANNER-WIRE's code (its gate scanner, `gate.rs`, and its tests).
- B1. `date`; `git -C <wt> cat-file -t 7034b233cfd781eec5802c97550e67fd95d0bacb` must print `commit`; if not, ONE `git -C <wt> fetch origin`, then the same; still not: `STOP Q19`. Then exactly
  `git -C <wt> merge --no-ff -m "Take main 7034b233 in; BACKLOG.md and the red script: main's side first, then this branch's" 7034b233cfd781eec5802c97550e67fd95d0bacb`
  then `git -C <wt> diff --name-only --diff-filter=U`, quoted. Exactly one applies:
  - C1. The list is exactly `BACKLOG.md` and `scripts/red-controls-daemon.sh`: the expected conflict; B2.
  - C2. The list holds any other path (alone or beside those two): `STOP Q19: conflict in <each path>; resolve how?`; resolve nothing yourself, do not abort, do not commit.
  - C3. The list is empty, or holds only one of the two, or the merge refused: quote it whole, `STOP Q19`; do not retry, abort, reset or force.
- B2. Before any rewrite: copy the conflicted `<wt>/BACKLOG.md` to `<r7>/mg/BACKLOG.conflicted` and `<wt>/scripts/red-controls-daemon.sh` to `<r7>/mg/red.conflicted`; `/usr/bin/grep -c -E '^(<<<<<<<|=======$|>>>>>>>)'` over each copy, quoted (nonzero: the control; the drafter's scratch merge gave 3 and 3 [RM]). Then both sides kept, main's first:
  - `BACKLOG.md` = main's file, then the bytes your lane added after `M` (your file at `N1` from byte 462 495 on; `M`'s file is 462 494 bytes and a byte prefix of both `H`'s and `MG`'s [RM]):
    `{ git -C <wt> show 7034b233cfd781eec5802c97550e67fd95d0bacb:BACKLOG.md; git -C <wt> show HEAD:BACKLOG.md | tail -c +462495; } > '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/daemon-leftovers/BACKLOG.md'`
    (during the merge `HEAD` is still `N1`.) Proofs, each quoted: `git -C <wt> show 7034b233cfd781eec5802c97550e67fd95d0bacb:BACKLOG.md > <r7>/mg/BACKLOG.main`; `git -C <wt> show HEAD:BACKLOG.md | tail -c +462495 > <r7>/mg/BACKLOG.lane_added`; `head -c 468523 <wt>/BACKLOG.md | cmp - <r7>/mg/BACKLOG.main` silent (`MG`'s file is 468 523 bytes [RM, `cat-file -s`]); `tail -c +468524 <wt>/BACKLOG.md | cmp - <r7>/mg/BACKLOG.lane_added` silent; `wc -c` of the file = 468 523 + `wc -c` of `BACKLOG.lane_added`; control: `git -C <wt> show HEAD:BACKLOG.md > <r7>/mg/BACKLOG.lane`, then `head -c 468523 <wt>/BACKLOG.md | cmp - <r7>/mg/BACKLOG.lane` prints a difference. (At `H` the lane's added bytes are 20 547 and the result would be 489 070 bytes, 2 597 lines, blob `af9c17c2fbd2440eba30c38bcd65adfa6ce22f54` [RM]; Item 4 adds to it, so your figures are larger; quote them.)
  - The red script: the three stages to files, then a union merge with main's side first:
    `git -C <wt> show :1:scripts/red-controls-daemon.sh > /private/tmp/dl6-3019ce/r7/mg/red.base`; the same with `:2:` to `red.lane` and `:3:` to `red.main`; then
    `git merge-file --union -p /private/tmp/dl6-3019ce/r7/mg/red.main /private/tmp/dl6-3019ce/r7/mg/red.base /private/tmp/dl6-3019ce/r7/mg/red.lane > '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/daemon-leftovers/scripts/red-controls-daemon.sh'`
    Proofs, each quoted: `wc -l -c` 387 lines, 40 019 bytes; `git -C <wt> hash-object scripts/red-controls-daemon.sh` = `311c5513614a0ca388b0e8ab4fbe479eb6d1d585`; rows by program (lines beginning `  "COAGENT_RED`) 237 = `MG`'s 226 + your 11 (`M`'s 217) [all RM, the drafter's scratch merge, the red script being `H`'s at `N1`]; `diff <r7>/mg/red.main <wt>/scripts/red-controls-daemon.sh` shows one added block of 18 lines after main's line 328 (your comment and rows, `H`'s lines 318-335) and nothing else; the file keeps mode 755 (`ls -l`).
  - Marker grep over both files: 0 each. Then `git -C <wt> add BACKLOG.md scripts/red-controls-daemon.sh`, `git -C <wt> diff --name-only --diff-filter=U` prints nothing, and `git -C <wt> commit -m "Take main 7034b233 in; BACKLOG.md and the red script: main's side first, then this branch's"` (the B1 text again, so git's `# Conflicts:` lines are not in the message).
- B3. Proofs at `X7`, quoted: `git -C <wt> log -1 --format='%H %P%n%B'`: parents `N1` then `MG`, the message's first line the B1 text, any other non-empty line only your tool's trailer. `git -C <wt> diff --name-only MG HEAD` prints exactly the 14 paths of `git -C <wt> diff --name-only M H` (`cmp` of the two sorted lists silent); `git -C <wt> diff --name-only N1 HEAD` prints exactly the 9 paths of `git -C <wt> diff --name-only M MG` (`cmp` silent). The paths git merged itself: `git -C <wt> hash-object crates/coagent-daemon/build.rs` = `57245028b76a3e399adb2e57269aa17c2c22730d`, `docs/DAEMON.md` = `d30c9b835966de3a5ee2a41e9038561de058160f` [RM: `git merge-file` of the three archives, and git's own merge in the scratch repository, equal]. `git --no-optional-locks -C <wt> status --porcelain` prints no line. Any figure unlike: both values, `STOP Q19: <figure> is <value>, not <named>`.
- B4. On `X7` (heavy runs, the slot rule before each; each log under `<r7>/logs/`):
  - fmt and clippy, as ADDENDUM-6 Closing (b) with its rules (a report on one of main's 9 paths that is byte-equal to `MG`'s: a Note).
  - The daemon suite: `cargo build --workspace --bins --locked`, then `cargo test -p coagent-daemon --locked --no-fail-fast` WHOLE. Counts by program: result lines, passed, failed, ignored (expected [DR]: 93 result lines, 431 passed, 0 failed, 2 ignored = `H`'s 413 [CP] + Item 1's test + 17 `#[test]` lines main added under `crates/coagent-daemon` [RM, counted in `git diff M MG`]; whether all 17 run is unchecked). `--list` set difference by program against `H`'s list (your saved one, or the same `--list` in `git archive H` with the same target): every added name is Item 1's or in a file of `git -C <wt> diff --name-only M MG`; removed none (a name otherwise: `STOP Q17` naming it).
  - The red-row subset, the second check's (R1) regex with SCANNER-WIRE's nine names added [RM: it selects 26 rows of the merged script, 17 of them `H`'s and 9 `COAGENT_RED_SW`]:
    `RED_ONLY='^(stop_leaves_relay|end_pairing_field_dropped|end_already_field_dropped|restored_field_never_set|backoff_cap_ignored|saved_port_once|identity_line_every_attempt|pairing_done_unproven|pairing_proof_not_latched|relay_orphan|orphan_on_guard_kill|pin_mismatch_dropped|identity_field_never_set|seal_without_place|sw_not_wired|sw_clean_without_scan|sw_over_bound_clean|sw_scans_json_form|sw_text_field_only|sw_panic_as_clean|sw_nonstring_skipped|sw_panic_drops_text|sw_scans_prefix)$'`
    exported with `CARGO_TARGET_DIR=/private/tmp/dl6-3019ce/target` and `COAGENT_TOOLS=/private/tmp/dl6-3019ce/tools` in the same command as `bash '<wt>/scripts/red-controls-daemon.sh'`, all output to `<r7>/logs/red_subset.log`. Count first, by program, the rows the regex selects in the merged script (26). Report EVERY row's line (`RED (as required)` or not) with its first panic line from its own row log under `/private/tmp/dl6-3019ce/tools/tmp/m1-daemon-red/`, judged against the row's own test; the final clean run's binaries, passed, failed, ignored from `final_green.log`; that every binary path in the row logs and `final_green.log` is under `/private/tmp/dl6-3019ce/target/` (a path elsewhere: the run is void, `STOP Q17`); the script's exit code (it decides nothing). This RED_ONLY run is not a WHOLE run of the red script.
- What each B4 result means (one sentence applies to each):
  - S1. Suite all passed and every one of the 26 rows `RED (as required)` on its own test: go on.
  - S2. A test of the suite fails: read the load and run it once more alone (`--exact`); green then: both results in STATUS, go on; red again: `STOP Q21` with its name, both logs, and whether its file is one of `MG`'s 9 paths.
  - S3. The F-F row (`seal_without_place` on `recovery_repro`) not RED: write it with its log line and go on (flaky at both trees, recorded in BACKLOG; no series this round).
  - S4. Any other row not RED, or RED on a line that is not its own test's check: run that row's own two commands alone once (`COAGENT_RED_DN` or `COAGENT_RED_SW` as its row names, the same target); RED then on its own check: both in STATUS, a Note, go on; otherwise `STOP Q21` naming the row and saying whether its variable is SCANNER-WIRE's.
  - S5. The final clean run not green: S2's rule for each failing test.

## Item 7. The app's case n-3 (the landing condition; `<v2>` (A); the owner ruled this change on 12 December)
**Granted for this round only, beyond your OWNED list: `apps/desktop/src-tauri/tests/as_ipc_against_a_real_daemon.rs`, exactly the comment line and the one assertion below, nothing else of the file and nothing else under `apps/`.** After Item 6.
- D1. On `X7`, read by `git -C <wt> show HEAD:apps/desktop/src-tauri/tests/as_ipc_against_a_real_daemon.rs` with line numbers, and state in STATUS the line numbers you find. Expected [RM at `MG` and at `H`, the file's blob `3efa1b0b96327beaf147f7eeaec556669ea9d9c4` at both; `MG` changed nothing under `apps/`]: line 220 is exactly `    // n-3: `end` on a waiting code cancels it and answers `ended: false`.` and line 226 exactly `    assert_eq!(ended, serde_json::json!({"ended": false}));` (4 spaces each), each counted 1 in the file. The file's blob at `X7` is `3efa1b0b…` and both lines are as quoted: D2. Anything else (another blob, another line number, a count other than 1): `STOP Q20: <what differs>`; change nothing.
- D2. Change exactly those two lines, by text (count 1 before, the new text 1 after), to the verdict's bytes ((A), `<e2>/A/landing.diff`):
  - line 220 becomes `    // n-3: `end` on a waiting code cancels it and answers `ended: false`, `pairing_ended: true`.`
  - line 226 becomes the four lines `    assert_eq!(` / `        ended,` / `        serde_json::json!({"ended": false, "pairing_ended": true})` / `    );`
  Proofs: `git -C <wt> hash-object apps/desktop/src-tauri/tests/as_ipc_against_a_real_daemon.rs` = `5db54b6e969bd338ba761426b40bc6164c4684a4`; `git -C <wt> diff` of the file is one hunk `@@ -217,13 +217,16 @@` equal to `<e2>/A/landing.diff`'s from its `@@` line on [RM: the drafter made the change on a copy and compared by program: equal]. `cargo fmt --manifest-path '<wt>/apps/desktop/Cargo.toml' --all --check` reports nothing for this file (a report on another app file: a Note, not yours).
- D3. The test against your daemon (heavy; the slot rule first), in the README's form (`apps/desktop/README.md:96-117` [RM]): `RUSTUP_TOOLCHAIN=1.100.0`, `CARGO_TARGET_DIR=/private/tmp/dl6-3019ce/r7/tapp`, `COAGENT_TEST_BIN_DIR=/private/tmp/dl6-3019ce/target/debug` (the daemon and `coagent` of `X7`, built in B4), `COAGENT_TEST_SCRATCH=/private/tmp/dl6-3019ce/r7/it` (29 bytes; the limit is 32), `cargo test --manifest-path '<wt>/apps/desktop/Cargo.toml' --locked --test as_ipc_against_a_real_daemon -- --test-threads=1`, log `<r7>/logs/app_n3.log`. Report the `test result:` line, every `panicked at` line whole with the line after it, and the line `n-3: end on a waiting code answered …`. The app's build writes `apps/desktop/src-tauri/gen/`, which `.gitignore` there holds (`/gen/` [RM]); your porcelain must still print only the file you changed.
  - T1. Passed, and the n-3 line shows `{"ended":false,"pairing_ended":true}`: go on.
  - T2. Fails: read the load and run it once more; passed then: both in STATUS, go on; failed again: `STOP Q21` with the first panic line and whether it is at the n-3 assertion.
  - T3. It does not build offline or for want of a tool: quote the first error, `STOP Q21`.
- D4. Commit: `app test n-3: end on a waiting code also answers pairing_ended: true (the owner's ruling)`. Then `git -C <wt> diff --name-only X7 N` prints exactly `apps/desktop/src-tauri/tests/as_ipc_against_a_real_daemon.rs`.

## Outcomes, one sentence each
| step | outcome | the sentence that applies |
|---|---|---|
| Step 0 | refs / porcelain / main unlike | Step 0's (1), (2), (3) |
| (p1) | Item 1's test green at `N1` | go on (quote it) |
| (p1) | red at `N1` | read the load, run it once more alone; green: both in STATUS, go on; red again: `STOP Q18` with both logs |
| (p2) | red under Y-1 at "no status held 2 s or more …" | expected: quote it, go on |
| (p2) | red under Y-1 at another line (`tries >= 2`, "the relay pid", "a copy of …", "the copy renamed aside", "the copy put back", "a new relay child") | run it once more under the same build; red at the `status` assertion then: both in STATUS, go on; otherwise `STOP Q18` |
| (p2) | green under Y-1 | `STOP Q18` with the log |
| (p2) | the mutant's build without its `Compiling … r7/y1 …` line | void; once more from a new empty target; void again `STOP Q17` |
| B1 | conflict in exactly the two files | C1: B2 |
| B1 | conflict in any other file | C2: `STOP Q19`, resolve nothing |
| B1 | no conflict, or one of the two only | C3: `STOP Q19` |
| B2/B3 | a figure unlike | `STOP Q19` with both values |
| B4 | S1 to S5 | as written there |
| D1 | the n-3 bytes as quoted | D2 |
| D1 | the n-3 bytes differ | `STOP Q20`, change nothing |
| D3 | n-3 green | T1 |
| D3 | n-3 red | T2 |
| D3 | no build | T3 |

## Final (before READY)
- Your brief's Final (f) byte scan (section 7) over the files this round changed (`git -C <wt> diff --name-only H N`, whole files) and each new commit message, the merge's included, with its two planted controls; a hit on a line byte-identical to a line of the same file at `MG` or `H`, or on your tool's trailer alone: report it as such; a hit on any other line this round wrote: `STOP Q17` with the file and line number, not the hit's text.
- Push `daemon-leftovers` only, new commits on top of `H`: `git -C <wt> push origin daemon-leftovers`; never main, never an amend, a rebase or a force push. Read back with `git -C <wt> ls-remote origin refs/heads/daemon-leftovers refs/heads/main`, quoted. Main moved past `MG` by then: write it down and go on; no second merge this round. A push refused, or the read-back not `N`: quote it, `STOP Q17`; never force.
- Last lines of STATUS, your brief's Final (g): `N`'s full SHA alone on a line, then exactly

READY FOR QA DAEMON-LEFTOVERS

A THIRD independent check follows, on the delta from `H`. Every figure tagged [CP] above is the verdict's and is yours to re-make before you rely on it; every [DR] is unrun.

## FOR THE LANDING (the coordinator's, not the seat's work)
- The app test's n-3 change is in the lane (Item 7), so the landing carries no separate app edit; the landing check reads Item 7's D3 result.
- The landing words, as the second check would sign them (`<v2>` (W), "The landing words"), replacing the lane's (ii) and (iii):
  - (ii) "After a relay outage, the two sides link again in about 5 to 17 seconds on our test (at most about 25), where before it often took 40 seconds to over a minute."
  - (iii) the lane's sentence, ending "…if the old address frees within 3 seconds; meanwhile the daemon answers nothing for up to a little over 3 seconds".
  - (i), (iv), (v) as written. The verdict says (ii)'s times are the first check's, not re-timed.
- The owner's two questions (BACKLOG "A new pairing is accepted while an ended session exists …" and "After end with the other side never proven, pairing.state stays "confirming"") stay open for the owner; this order builds nothing for them.

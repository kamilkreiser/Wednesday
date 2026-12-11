From Friday (the laptop coordinator), sent Sat 2026-12-12 08:39 AEDT. Seat DAEMON-LEFTOVERS only. ADDENDUM-6 to your brief `2026-12-11_coagent_DAEMON-LEFTOVERS_brief.md`: main taken in, then the fix round after the check's NO GO at `cf0e2be`. READ WHOLE. You answer in your STATUS file and only there.

Your STATUS is `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_DAEMON_LEFTOVERS.md`. Write under a new heading `## ADDENDUM-6 (main in, then the fix round after the NO GO)`; its first line is the output of `date` at the moment you open this file (the check found the earlier addenda's file times later than the read times STATUS gave them [V:72-76]: from now on a read time is a `date` output, never an estimate). While you work the last line is `IN PROGRESS: ADDENDUM-6 <what>`. ADDENDA 1 to 5 stand. Your brief's OWNED and FORBIDDEN lists (section 4), the STOP rule, sections 5 to 8 and both RULED sections bind you, except where this order changes a named line. Where this order is wrong about the code, the code wins and you say so in STATUS. Your context may have been compacted since your READY: first re-read whole your brief, ADDENDA 1 to 5, this file and your STATUS, and say in STATUS that you did.

Tags: [V:n] = line n of the verdict (a CLAIM until you see it). [READ path:n] = the drafter printed that line at `H` with `git show` (not re-read by Friday). [CNT] = counted by the drafter with Python `str.count` over the blob at `H` (`git show`), with a positive control. [COMP] = computed by the drafter with a read-only helper whose controls held (named where used). [DR] = the drafter's reasoning, unrun: confirm it. [SR] = written or changed by a second reader, who re-read the code at `H` and `M` with `git show` and recomputed with read verbs the merge figures (`merge-base`, the two counts, the three `BACKLOG.md` sizes, the merged blob `117922ce…` and tree `2e3ca74c…` two ways, the tree and blob ids of Closing (a)) and every anchor count of Items 2 to 7 [SR]. Friday built and ran nothing; nor did the second reader.

`H` = `cf0e2bea9e9359dad177ee15093d2430eed1ba01` (your head, the one checked). `D` = `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (your base). `M` = `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` (main at Friday's `ls-remote`, 08:02 today; lanes WIZARD, LINK-UI, PAIR-HARDEN and RELAY-NOTES are in it; it contains PAIR-HARDEN's head `fc59c31c`, read by Friday and by the drafter with `merge-base --is-ancestor`). `<wt>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/daemon-leftovers'`. `X` = the merge commit Item 1 makes. `N` = your head after the last commit of this round. `<ev>` = `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_daemon_leftovers_tests` (the check's evidence; read only, copy nothing of it into a committed file). Write SHAs in full; in zsh write `"${H}:path"` with braces (a bare `$H:c…` is read as a modifier). `<dl6>` = a NEW folder `/private/tmp/dl6-<6 hex>` (exactly 23 bytes long: test socket paths are built under it, see "Where your builds go"); you make it at step A0 of Item 1 [SR].

The spaces inside the code blocks below are not the file's: each block says the indent of its lines, and `cargo fmt -p coagent-daemon` sets the rest (never `cargo fmt --all` without `--check`: it would rewrite files that are main's) [SR]. Never `cd`: every cargo command runs as `bash -c ". '<tree>/scripts/env.sh' && cargo <args> --manifest-path '<tree>/Cargo.toml' …"` with `COAGENT_TOOLS` and `CARGO_TARGET_DIR` exported in the same command as "Where your builds go" says (`<tree>` is `<wt>` or a scratch tree of (p2)).

**Where this order departs from your brief (each binds over the brief line it names):** (1) section 7 "If `origin/main` moves after your cut, do NOT merge it in": this IS the merge-in addendum that line promises; Item 1 takes `M` in before any fix. (2) Section 8's `git diff --name-only <base>...HEAD` reads `git diff --name-only M HEAD` (two dots) after the merge; the three-dot form from `D` would list main's 59 paths. (3) Section 8's "`apps/**` blob-equal" [SR: the line is in section 8, not 4] reads: the `apps` tree id at the head equals `M`'s, `c7c8b6013595923f470ffb450367357f408ccecb` (main changed `apps/desktop`; `D`'s and `H`'s is `d23bcdee…`) [READ `git rev-parse`]. (4) Section 8's BACKLOG rule reads: `M`'s `BACKLOG.md` is a byte prefix of the head's, and so is `X`'s. (5) Section 3's CLOSED work list gains this order's Items 1 to 8. (6) Section 7's heavy-run gate (`heavy_runs.sh`, "Start at 0, 1 or 2") is replaced by the slot rule under Closing; section 7's "STATUS every 20 minutes … with the heavy-job count you read" carries the last load read instead. (7) Section 7's "Fixtures … scratch, harness copies and planted copies under `coagent/tools/tmp/dl/<6 hex>/`" and section 3's "By hand" folder: this round's build targets, toolchain links, test run folders, red-script logs, scratch trees and helpers go under `<dl6>` on the system disk (the project's drive is short, about 10 GiB free at Friday's read). (8) Section 9's Final (b) to (e) are replaced by Closing; Final (a), (f), (g) stand as Closing says. No differential and no planted loosening runs this round, because this round changes no line any product program executes; you prove that by program under Scope (S2), with a control that fires [SR]. If S2 finds an executed line changed, that is `STOP Q14`, not a reason to run the differential on your own. (9) The red script WHOLE runs at most twice in this round, counted afresh. (10) A disk floor the brief does not have (Closing, slot rule). (11) The four new tests of Items 2 to 5 get NO red variant and no red row: each is proven against the check's own mutant, applied by hand in a scratch tree ((p2)), red under it and green without it; ONE BACKLOG entry says these four tests have no red row (Item 8 (f)) [SR]. Nothing else of the brief changes.

STOP labels: your brief names Q1 to Q9; your STATUS raised Q3, Q10 and Q12 (and ADDENDUM-3 named Q11); no label above Q12 is used in your brief, its five addenda or your STATUS [SR, counted]. This order adds four, and nothing else: **Q13** = the merge-in (Item 1) differs from what it names; **Q14** = an item cannot be done as written (an anchor count other than the one named, a compile error that survives fixing the Rust with every named assertion kept, a path outside Scope, origin's `daemon-leftovers` not at `H` at the first read, a Closing (a) invariant unlike the one named, a disk read below the floor, a run budget spent, a line Item 3 needs that the daemon's log does not show); **Q15** = a new test is not RED under its mutant as (p2) names it, or a red-script row not RED as Closing (d) names it; **Q16** = a test, new or old, red at your plain head after its one re-run, or fmt or clippy reporting a line this round did not write and main did not change. Each label fires once for each cause (write the cause on the line above the STOP line); the same cause met again after an answer: `STOP Q<n> AGAIN`, and wait. A different cause under a label already answered is a new `STOP Q<n>` with its new cause named.

## Why
The independent check returned `VERDICT: NO GO — head cf0e2bea…`: `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_DAEMON_LEFTOVERS_verdict.md`. Read its BLUF, "Findings against the lane", "Merge readiness", the (M)/(PL) edits and result, and the (P) results (you may read all of it). The mutants' exact edits are in `<ev>/M/x1.diff`, `x7.diff`, `x8.diff`, `x9.diff` (the same hunks as [V:335-503]).
The code at `H` does what the rulings say on everything the check sent [V:6-8, V:116]. What blocks is tests that do not exist: four mutants on the lane's own new branches survive every lane test and each moves an outcome on an input of the check's [V:9, V:15]. Two are the NO GO reasons (N2) [V:17-28]: X-8 (the saved-port retry used at a relay child's restart too: the engine held 3.158 s, twice) and X-7 (the retry window 4.5 s instead of 3 s: the saved port kept where `H` takes a new one). Two more meet N2's wording and are graded Major only because the brief caps N2 at two [V:30-41]: X-1 (the relay signalled after the guard is reaped: the stop line loses its suffix for a relay that had already exited) and X-9 (the per-attempt line once per process: one line where two identity changes give two). The coordinator's ruling on the cap [V:78]: it capped the count of NO GO reasons and excused nothing; all four survivors get a test in this round. The rest: one Major for another lane (the F-F row, flaky at both trees [V:44-47]), three Minors [V:50-52], eight Notes [V:55-64].

## Where your builds go (read before Item 1)
- Every cargo command of this round, the red script included, runs with `CARGO_TARGET_DIR=<dl6>/target` (or a (p2) mutant's own target, named there) and `COAGENT_TOOLS=<dl6>/tools`, both exported in the same command. Without them `scripts/env.sh` falls back to `$COAGENT_TOOLS/target/workspace` under `coagent/tools` on the project drive [READ `scripts/env.sh` at `H`], and the red script writes its row logs to the shared `coagent/tools/tmp/m1-daemon-red/` [READ `red-controls-daemon.sh:16-17`].
- Make `<dl6>/tools` with exactly two symbolic links, `<dl6>/tools/cargo` → `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/cargo'` and `<dl6>/tools/rustup` → `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/rustup'` (the check's method [V:202]); quote `ls -la <dl6>/tools`. The tests then make their run folders under `<dl6>/tools/tmp/m1-daemon/` (`tests/common/mod.rs:26-29`, `:133` [READ]) and the red script its logs under `<dl6>/tools/tmp/m1-daemon-red/`, written by you alone.
- Socket paths: the check's 24-byte folder gave at most 71 bytes [V:208]; `<dl6>` is 23 bytes, so yours are at most 70 bytes (23 + `/tools/tmp/m1-daemon/` 21 + 8 hex + `/` + a one-letter daemon name + `/ipc/daemon.sock` 16), under the 104-byte limit [SR, computed]. A test that fails naming a socket path too long: `STOP Q14`.
- Before every heavy run, read `df -g /Volumes/Laptop-DEV /private/tmp` with the load reads and quote both lines. The floor is on `/Volumes/Laptop-DEV` only (the coordinator's floor; your brief has none: departure 10) [SR]: its printed Available **5 or less** (below 6 GiB): do not start; `STOP Q14: disk /Volumes/Laptop-DEV <n> GiB, below 6`. 6 or more: the disk does not stop you, whatever `/private/tmp` shows (a build that then fails for want of space there is R5's or R4's case, with the `df` quoted). The project drive held about 10 GiB free at Friday's read and other seats build there.

## Item 1. Main taken in, before any fix (standing ruling)
The drafter's facts, by read verbs (each recomputed by the second reader [SR]): `git merge-base H M` = `D`; `git rev-list --count D..H` = 6, `D..M` = 32 [READ]. Paths changed on both sides since `D`, by `comm -12` of the two sorted `git diff --name-only` lists: `BACKLOG.md` only (lane 14 paths, main 59; control: `BACKLOG.md` is printed) [READ]. Main changed no path under `crates/coagent-daemon` or `crates/coagent-mcp`, no `scripts/red-controls-daemon.sh`, no `docs/DAEMON.md`, no root `Cargo.toml` or `Cargo.lock` (`grep -c` 0; control `^crates/coagent-crypto/` 7) [READ]. None of the 25 protected paths of section 4 is among main's 59 (`grep -c -x -F -f`: 0; control, `BACKLOG.md` against main's list: 1) [READ]. Main DID change `crates/coagent-crypto/**` (7 paths, its `build.rs` among them), `crates/coagent-proto/src/handshake.rs`, five paths under `crates/coagent-cli` (`src/args.rs` and `src/identity_file.rs` among them: the `coagent` program your daemon starts as its relay and your tests start as an outside relay), three test or tool files under `crates/coagent-relay`, and 40 paths under `apps/desktop` [READ `git diff --name-only D M`]; the daemon depends on `coagent-crypto` and `coagent-proto` [V:98] and runs the `coagent` binary. The check's merged-tree run was with an older main (`82617ae`) [V:190, V:97], so no run yet holds those changes beside your code: Closing (c) and (d) are the first. Main contains PAIR-HARDEN's head, so the verdict's RULED 5 [V:98] applies to this round: after the merge-in you re-run the daemon suite (its 14 `dl_` tests among them), and the F-F series (Closing (f)).
A git command of Item 1 that fails in a way not named in this item (a merge that stops on conflicts is named: MB below): quote its lines whole, `STOP Q13`; do not retry, abort, reset or force.
- A0 [SR]. `ls /private/tmp`, quoted, and say that the name you chose for `<dl6>` is not in it; then make `<dl6>` and `<dl6>/tools` with its two links as "Where your builds go" says, and quote `ls -la <dl6>/tools`.
- A1. Write `date`. Quote `git -C <wt> ls-remote origin main daemon-leftovers`, `git -C <wt> rev-parse HEAD`, `git -C <wt> rev-parse --abbrev-ref HEAD` and `git --no-optional-locks -C <wt> status --porcelain`. Then lay them against these, IN THIS ORDER; the first one unlike stops you and the rest are not tried [SR]: (1) main at origin not `M`: `STOP Q13: main is <sha>, not 1d4f136d; take in which?`; (2) origin's `daemon-leftovers` not `H`, or `HEAD` not `H`, or the branch not `daemon-leftovers`: `STOP Q14: <what differs>`; (3) the porcelain prints a line: `STOP Q13: the worktree is not clean (quoted)`. None unlike: A2.
- A2. `git -C <wt> cat-file -t 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` must print `commit`; if not, ONE `git -C <wt> fetch origin`, then the same `cat-file`; still not `commit`: `STOP Q13`. Then exactly
  `git -C <wt> merge --no-ff -m "Take main 1d4f136d in; BACKLOG.md: main's file first, then this branch's additions" 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac`
  (no rebase, no force, not through a local `main`; the message names no person and no seat). Then `git -C <wt> diff --name-only --diff-filter=U`, quoted. Then exactly one of these applies [SR: the candidate's M0 to M4 mixed steps and ends; split here]:
  - MA. The list is empty and `git -C <wt> rev-parse HEAD` is a new commit whose parents are `H` then `M` (git merged with no conflict): run A3's file proofs on the committed `BACKLOG.md` (no `add`, no new commit), then A4. `hash-object` not `117922ce…`: `STOP Q13: BACKLOG merged by git as <id>; resolve how?`.
  - MB. The list is exactly `BACKLOG.md`: the expected conflict; A3 applies.
  - MC. The list holds any other path (alone or beside `BACKLOG.md`): `STOP Q13: conflict in <each path>; resolve how?`; do not resolve, abort or commit.
  - MD. Anything else (the list empty and no new merge commit; the merge refused): the git rule above, `STOP Q13`.
- A3. Resolve `BACKLOG.md` by program, keeping both sides, main's file first, then the bytes your lane added after its base (`D`'s file is 426 922 bytes; `H`'s 440 760; `M`'s 462 494 [CNT, `len` of each blob]; `D`'s file is a byte prefix of both `H`'s and `M`'s [CNT, `startswith`; control: `D`'s with its first byte flipped is not a prefix of `H`'s]). First, before any rewrite, in this order: `mkdir -p <dl6>/merge`; copy the conflicted `<wt>/BACKLOG.md` to `<dl6>/merge/BACKLOG.conflicted`; run the marker grep below over that copy and quote its count (nonzero: the control). Then the rewrite:
  ```
  { git -C <wt> show 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac:BACKLOG.md; git -C <wt> show cf0e2bea9e9359dad177ee15093d2430eed1ba01:BACKLOG.md | tail -c +426923; } > '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/daemon-leftovers/BACKLOG.md'
  ```
  Each proof quoted (output, or "no output" for a silent `cmp`): `wc -c` prints 476332 (and `wc -l` 2530); `git -C <wt> hash-object BACKLOG.md` (no `-w`) prints `117922cef43b7214bc19e7924f67adb598c7f736` [COMP: `M`'s file plus the lane's 13 838 bytes (84 lines); the same helper computed `M`'s own blob as `21cb1bdd…`, equal to `git rev-parse M:BACKLOG.md`]; `head -c 462494 <file> | cmp - <(git -C <wt> show 1d4f136d…:BACKLOG.md)` silent; `tail -c +462495 <file> | cmp - <(git -C <wt> show cf0e2bea…:BACKLOG.md | tail -c +426923)` silent; `head -c 426922 <file> | cmp - <(git -C <wt> show d3f9f3fc…:BACKLOG.md)` silent; control: `head -c 462494 <file> | cmp - <(git -C <wt> show cf0e2bea…:BACKLOG.md)` prints a difference. Marker grep `/usr/bin/grep -c -E '^(<<<<<<<|=======$|>>>>>>>)' <file>` prints 0 (0 also in `D`'s, `H`'s and `M`'s files [CNT], so no base line can raise it); under MA, give the control on a scratch copy holding one planted `<<<<<<<` line. Then `git -C <wt> add BACKLOG.md` and `git -C <wt> commit -m "Take main 1d4f136d in; BACKLOG.md: main's file first, then this branch's additions"` (the A2 text again, so that git's `# Conflicts:` lines are not in the message) [SR].
- A4. Proofs at the merge commit, quoted: `git -C <wt> log -1 --format='%H %P%n%B'`: parents `H` then `M`; the message's first line exactly the A2 text, and any other non-empty line only the `Co-Authored-By:` trailer your tool adds [SR]; then run the byte scan of Closing (e) over that message NOW, with its two planted controls, and quote it (a hit other than Closing (e)'s trailer case: `STOP Q13`) [SR]. `git -C <wt> rev-parse 'HEAD^{tree}'` prints `2e3ca74cc027c07220fcdd40478cef9966058583` [COMP two ways: `M`'s tree with the lane's 13 other paths from `H` and `BACKLOG.md` as A3; and `H`'s tree with main's 58 other paths from `M`; controls: the helper recomputed `M`'s tree `b1b36a1c…` and `H`'s tree `3377d570…` from their own listings]. `git -C <wt> diff --name-only M HEAD` prints exactly the 14 paths of `git diff --name-only D H` (`cmp` of the two sorted lists silent); `git -C <wt> diff --name-only H HEAD` prints exactly the 59 paths of `git diff --name-only D M` (`cmp` silent). `git --no-optional-locks -C <wt> status --porcelain` prints no line. All as named: A5. Any A3 or A4 figure unlike the one named (size, line count, blob id, a `cmp` that prints, a marker count, a control that does not fire, parents, message, tree id, a path list, a porcelain line): both values in STATUS, `STOP Q13: <figure> is <value>, not <named>`; no push.
- A5. Push nothing yet. STATUS: the merge commit's full SHA.
- A6 [SR]. Record in STATUS, by `git -C <wt> show HEAD:<path>` with line numbers, read only, no STOP and no edit: `apps/desktop/src-tauri/tests/as_ipc_against_a_real_daemon.rs:220-226` (lane LINK-UI's case n-3, now in your tree from main: `end` after `invite_code` must answer exactly `{"ended": false}`) and `crates/coagent-daemon/tests/dl_end_status.rs:69-74` (yours: the same input answers `{"ended": false, "pairing_ended": true}`, the coordinator's ruling R4). The two cannot both pass against one daemon. `apps/**` is FORBIDDEN to you and the app test needs `COAGENT_TEST_BIN_DIR` and `COAGENT_TEST_SCRATCH`, so you do not run it; Item 8 (h) records it and the coordinator rules at the landing. Then `IN PROGRESS: ADDENDUM-6 main in; fixes under way`.
- No build or test between the merge and Item 2.

## Item 2. X-8: a relay child brought up again keeps its single try (verdict N2-1 [V:17-22]; (M) X-8 [V:464-486, V:681]; (P) [V:732-733])
- Fault: `ensure_own_relay(false)` at `engine.rs:3450` (`on_tick`) and `:3502` (`on_relay_exited`) [READ]; both made `true` (the saved-port retry everywhere), every lane test stays green, and on the check's input the next `status` is held 3.158 s twice [V:19]. The rule the test pins: `ensure_own_relay`'s doc, "The relay child's later restarts (`on_tick`, `on_relay_exited`) keep their single try: on the tick a retry would hold the engine 3 s at every due retry while the port stays taken" (`engine.rs:1069-1070` [READ]), and your brief Item 7 ("The two other calls keep today's single try and pass `false`").
- The mutant, to re-apply exactly: in `crates/coagent-daemon/src/engine.rs` the line `            self.ensure_own_relay(false).await;` (12 spaces; count **2** at `H` [CNT], the `on_tick` and `on_relay_exited` calls) becomes `            self.ensure_own_relay(true).await;` at both places (after: `ensure_own_relay(false)` 0, `ensure_own_relay(true)` 3) (`<ev>/M/x8.diff`).
- Code: one new test in `crates/coagent-daemon/tests/dl_saved_port.rs`, appended after the file's last test (anchor `    assert!(moved, "the relay.moved line, as before this lane");\n}\n`, count **1** [CNT]); and the file's import `use std::time::Duration;` (count 1 [CNT]) becomes `use std::time::{Duration, Instant};`. The guard is stopped (SIGSTOP) before its relay is killed, so the test holds the port before the guard (and so the daemon) can see the exit; the check's own input took the port 1 ms after the kill, a race [V:19]. Why this input reaches the mutated call with the port held (the second reader's walk at `H` [SR]): while the guard is stopped the daemon's `child.wait()` on it (`relay_child.rs:407-417`) does not return (a stop is not an exit), so the engine gets no `RelayExited`; the killed relay's sockets are closed at its death, so the test's bind succeeds while the relay is the stopped guard's zombie; after SIGCONT the guard's `relay.wait()` (`:679-695`) reaps it, writes its line and exits; then `on_relay_exited` (`engine.rs:3463-3506`) runs `kill_pid` and `wait_pid_gone` on a pid already gone (one `/bin/kill -0`), then `ensure_own_relay(false)` (`:3502`) with the port still held: at `H` one failed try and one start on port 0 (`:1088-1120`), under X-8 the 250 ms retries until 3 s after the first failure (`:1099-1109`).
  ```
  /// `ps`'s state for `pid` (`Z…` for a zombie); empty when there is no such process.
  fn ps_state(pid: u32) -> String {
      let out = std::process::Command::new("/bin/ps")
          .args(["-o", "stat=", "-p", &pid.to_string()])
          .env_clear()
          .output()
          .expect("/bin/ps runs");
      String::from_utf8_lossy(&out.stdout).trim().to_string()
  }

  /// Item 7's scope (the coordinator's ruling R7; `ensure_own_relay`'s doc: "The relay child's later
  /// restarts (`on_tick`, `on_relay_exited`) keep their single try"). A relay child that exits in a
  /// session while another listener holds its port is started again with one try on that port, then on a
  /// new port, and the engine is not held meanwhile. The relay is killed while its guard is stopped, so
  /// this test holds the port before the daemon can see the exit; then the guard is let go. Pins: every
  /// `status` in the 5 s after that answers within 2 s (a retry loop on this path holds the engine about
  /// 3 s); afterwards a new port and `relay_moved_line`.
  #[test]
  fn dl7_a_relay_child_restart_on_a_busy_port_tries_once_and_status_stays_answered() {
      let mut run = Run::new("dlp3");
      let a = run.daemon("a", &[]);
      let b = run.daemon("b", &[]);
      run.pair(a, b);
      let da = run.dir(a);
      let saved = port_of(&host_url(&da));
      let relay = relay_pid(&da).expect("the relay pid");
      let guard = guard_pid(&da).expect("the guard pid");
      signal(guard, "-STOP");
      signal(relay, "-KILL");
      wait_until("the killed relay is a zombie of the stopped guard", Duration::from_secs(5), || {
          ps_state(relay).starts_with('Z')
      });
      let mut held = None;
      wait_until("the test holds the relay's port", Duration::from_secs(5), || {
          held = TcpListener::bind(("127.0.0.1", saved)).ok();
          held.is_some()
      });
      signal(guard, "-CONT");
      let t0 = Instant::now();
      let (mut slowest, mut reads) = (Duration::ZERO, 0u32);
      while t0.elapsed() < Duration::from_secs(5) {
          let t = Instant::now();
          let _ = status_of(&da);
          slowest = slowest.max(t.elapsed());
          reads += 1;
          std::thread::sleep(Duration::from_millis(50));
      }
      let now = port_of(&host_url(&da));
      let moved = status_of(&da)["relay_moved_line"].is_string();
      eprintln!(
          "DL-7 dlp3: port {saved} held; {reads} status reads after the guard was let go, slowest {slowest:?}; port {now}, relay_moved_line {moved}"
      );
      drop(held);
      run.status(a); // the new relay's pids, for `finish`
      assert!(
          slowest < Duration::from_secs(2),
          "no status held 2 s or more while the relay child restarts: slowest {slowest:?}"
      );
      assert_ne!(now, saved, "a new port: the single try on the busy port failed");
      assert!(moved, "the relay.moved line");
      run.finish();
  }
  ```
  (In the file, `fn`, `///` and `#[test]` stand at column 0, as the file's other items.) (The sketch is [DR], not compiled. `signal`, `wait_until`, `Run` come from `tests/common/mod.rs` [READ :56, :76, :126]; `status_of`, `host_url`, `relay_pid`, `guard_pid` from `tests/rr_support/mod.rs` [READ :29, :42, :50, :57]; `TcpListener` and `port_of` are the file's own [READ :15, :21]. Where it does not compile as written, fix the Rust, keep every named assertion, its message and their order, and say what you changed in STATUS. Format with `cargo fmt -p coagent-daemon`.)
- Expected [DR]: at your head, `slowest` about 0.05 to 0.5 s (the check's input: 0.039 / 0.034 s [V:733]; your daemon runs one failed try and one port-0 start inside the engine), a new port, the line. Under X-8: fails at "no status held 2 s or more …" with `slowest` about 3.1 to 3.3 s (the loop retries for 3 s while the test holds the port for 5 s: `engine.rs:1099-1104` [READ]). The 2 s bound and not the verdict's 1 s: each `status` here is a `coagentd ctl` process start [READ `tests/common/mod.rs:580`], slower under load. Under X-8 a `status` sent during the hold waits for its end, so `slowest` is the hold less at most one poll gap; the hold starts after SIGCONT, inside the 5 s loop [SR].
- Not covered, by design of the input: the `on_tick` call alone (a mutant that changes only `:3450` survives this test: the tick path needs a failed port-0 start). Item 8 (g) records it in BACKLOG.

## Item 3. X-7: the window is timed from the first failed try (verdict N2-2 [V:24-28]; (M) X-7 [V:449-462, V:680]; (P) [V:725-731])
- Fault: `const SAVED_PORT_RETRY_FOR: Duration = Duration::from_secs(3);` (`engine.rs:1092` [READ]) at 4 500 ms survives `dl_saved_port`, whose holds (1 s, 5 s) are timed from before the daemon's spawn [READ `dl_saved_port.rs:41-45`] [V:25, V:265]. The rule the test pins: "no new try starting later than 3 s after that first failure" (`engine.rs:1067-1069` [READ]; the loop `:1099-1104`: a try starts only while `failed_at.elapsed()` is at most 3 s).
- The mutant, to re-apply exactly: that line (16 spaces; count **1** [CNT]) becomes `                const SAVED_PORT_RETRY_FOR: Duration = Duration::from_millis(4500);` (`<ev>/M/x7.diff`).
- How the test sees the first failure without a change to the product: a failed start on a busy port ends with the relay's exit, which its guard reports on stderr as `relay-guard: the relay exited by itself (code …); exiting` (`relay_child.rs:679-693` [READ]); the daemon copies every guard stderr line into its own log with the prefix `relay| ` (`relay_child.rs:350-355` [READ]). The second reader's walk of that path [SR]: `coagent relay` binds before it prints anything, and on a bind error prints `coagent relay: <error>` and returns 1 (`crates/coagent-cli/src/relay_cmd.rs:179-187` at `M`; `Relay::start` binds first, `crates/coagent-relay/src/server.rs:185`), so the relay exits by itself while its guard lives; the guard writes its line and then exits; the daemon's banner read (`relay_child.rs:357-362`) ends only at the guard's exit (the guard holds the stdout pipe), so the line is in the pipe before `spawn` returns its error and before `failed_at` (`engine.rs:1099`) is set; the copying task is started before the banner read (`:350`), so the line reaches the log a few milliseconds before or after `failed_at` [DR]. So the first such line after the restart marks the first failure. Confirm by reading your own run's log that the line is there; a log of the restart that does not hold it: `STOP Q14: the first failed try shows no line in the daemon's log`.
- Code: in `crates/coagent-daemon/tests/dl_saved_port.rs`, a new helper and test, appended after Item 2's test.
  ```
  /// The guard's line for a relay that exited (here: a failed start on the busy saved port), as the
  /// daemon copies it into its own log (`relay_child.rs`: guard stderr lines are copied with `relay| `).
  const GUARD_SAW_EXIT: &str = "relay| relay-guard: the relay exited by itself";

  /// As `restart_with_port_held`, but the listener is dropped `after_ms` after the daemon's FIRST failed
  /// try on the saved port (the first new `GUARD_SAW_EXIT` line of its log), not after its spawn.
  fn restart_with_port_held_after_first_failure(tag: &str, after_ms: u64) -> (u16, u16, bool) {
      let mut run = Run::new(tag);
      let a = run.daemon("a", &["--keep-relay-identity"]);
      let b = run.daemon("b", &[]);
      run.pair(a, b);
      let da = run.dir(a);
      let saved = port_of(&host_url(&da));
      let old = relay_pids_of(&da);
      run.crash(a);
      wait_gone(&old, "the old relay and guard gone");
      let l = TcpListener::bind(("127.0.0.1", saved)).expect("the test holds the saved port");
      let log = run.daemons[a].stderr.clone();
      let seen = move || std::fs::read_to_string(&log).unwrap_or_default().matches(GUARD_SAW_EXIT).count();
      let before = seen();
      let holder = std::thread::spawn(move || {
          let t0 = Instant::now();
          while seen() <= before {
              assert!(t0.elapsed() < Duration::from_secs(15), "the daemon's first failed try on the saved port");
              std::thread::sleep(Duration::from_millis(10));
          }
          std::thread::sleep(Duration::from_millis(after_ms));
          drop(l);
      });
      run.start(a); // returns once the daemon answers (the restore, with its tries, is done)
      holder.join().expect("the holder saw the first failed try");
      let s = run.status(a);
      let now = port_of(&host_url(&da));
      let moved = s["relay_moved_line"].is_string();
      eprintln!(
          "DL-7 {tag}: held until {after_ms} ms after the first failed try: saved port {saved}, port after restart {now}, relay_moved_line {moved}"
      );
      if !moved {
          run.wait_connected(a, b);
      }
      run.finish();
      (saved, now, moved)
  }

  /// Item 7's window (the coordinator's ruling R7; `ensure_own_relay`: "no new try starting later than 3 s
  /// after that first failure"). The saved port is busy until 3.75 s after the first failed try: every
  /// try of the window finds it busy, so a new port and the line. A window wider than 3.75 s would take
  /// the saved port back.
  #[test]
  fn dl7_a_saved_port_busy_past_3_s_after_the_first_failure_gives_a_new_port() {
      let (saved, now, moved) = restart_with_port_held_after_first_failure("dlp4", 3750);
      assert_ne!(now, saved, "a new port: no try later than 3 s after the first failure");
      assert!(moved, "the relay.moved line");
  }
  ```
  (Same notes as Item 2's sketch: [DR], not compiled; `relay_pids_of` from `tests/common/mod.rs:749`, `wait_gone` from `rr_support/mod.rs:84` [READ]; the closure `seen` is moved into the thread after `before` is read; if the borrow checker refuses it, build the counter as a small `fn` taking the path, keeping every named assertion.)
- Expected [DR]: at your head, the last try starts at most 3 s after the first failure (by the code), and the listener is dropped about 3.75 s after it: a new port and the line. Under X-7: tries go on until 4.5 s, one starts after the drop and takes the port back: fails at "a new port: no try later than 3 s after the first failure" (`left == right`). Margins [SR, replacing a pointer to notes you do not have]: at your head the test fails only if the last try's bind comes more than about 0.75 s after that try starts; under X-7 it stays green only if the daemon's tries are spaced more than about 0.75 s apart (each is a 250 ms sleep plus one failed start). (The daemon's stderr file is opened in append mode at every start, `tests/common/mod.rs:194-200`, so `before` counts the lines of the first life and only the restart's lines are new [SR].)

## Item 4. X-1: the relay is signalled before the guard is killed (verdict, over the cap [V:31-36]; (M) X-1 [V:335-360, V:674]; (P) [V:717, V:722])
- Fault: the stop arm signals the relay BEFORE it kills the guard (`relay_child.rs:433-446` [READ]); moving `if killed { start_kill; wait }` above `let relay_stopped = …` survives `dl_orphan`, because a running relay is still alive (reparented) after the guard's death [V:567]. Only a relay that had already exited tells the two orders apart: while the stopped guard lives it is that guard's zombie, `/bin/kill -0` answers for it (TESTED on this machine [V:719]), so `H` signals it and its stop line ends "; its relay was stopped by pid"; reaped first, it is gone and the line has no suffix [V:33]. The rule the test pins: the stop arm's comment "signalled BEFORE the guard is killed: while the guard lives the relay is still its child (running, or a zombie it has not reaped), so the pid cannot have passed to another process" (`relay_child.rs:424-429` [READ]), your brief Item 1's order and the ruling after the second read ("the relay is stopped BEFORE the guard", brief `:355`).
- The mutant, to re-apply exactly: in `crates/coagent-daemon/src/relay_child.rs`, the four lines `                    if killed {` / `                        let _ = child.start_kill();` / `                        let _ = child.wait().await;` / `                    }` that follow `kill_pid(relay_pid).await;` and its `}` are moved to stand immediately before `                    let relay_stopped = killed` (`<ev>/M/x1.diff`; anchor: the seven lines from `                    if relay_stopped {` through the `if killed` block's `}`, count **1** at `H` [CNT]).
- Code: one new test in `crates/coagent-daemon/tests/dl_orphan.rs`, inserted immediately BEFORE the line `/// The opposite case: the guard is NOT stopped; it stops its relay itself through its end of input,` (count **1** [CNT]), with a `ps_state` helper as Item 2's (the test files share no module you may edit; `tests/common/**` is FORBIDDEN).
  ```
  /// `ps`'s state for `pid` (`Z…` for a zombie); empty when there is no such process.
  fn ps_state(pid: u32) -> String {
      let out = Command::new("/bin/ps")
          .args(["-o", "stat=", "-p", &pid.to_string()])
          .env_clear()
          .output()
          .expect("/bin/ps runs");
      String::from_utf8_lossy(&out.stdout).trim().to_string()
  }

  /// Item 1's order (the coordinator's ruling R2, and its ruling after the second read: "the relay is
  /// stopped BEFORE the guard"; `relay_child.rs`'s stop arm decides `relay_stopped` and signals the relay
  /// while the guard still lives, then kills the guard). A relay that exited while its guard was stopped
  /// is that guard's zombie: `/bin/kill -0` still answers for it, so it is signalled and the stop line
  /// ends "; its relay was stopped by pid". Signalled after the guard's death, it would be reaped by then
  /// and the line would have no suffix.
  #[test]
  fn dl1_stuck_guard_with_an_exited_relay_signals_it_before_the_guard_is_killed() {
      let mut run = Run::new("dlo5");
      let a = run.daemon("a", &[]);
      let b = run.daemon("b", &[]);
      run.pair(a, b);
      let st = run.status(a);
      let relay = st["relay"]["relay_pid"].as_u64().expect("relay pid") as u32;
      let guard = st["relay"]["guard_pid"].as_u64().expect("guard pid") as u32;
      signal(guard, "-STOP");
      signal(relay, "-KILL");
      wait_until("the killed relay is a zombie of the stopped guard", Duration::from_secs(5), || {
          ps_state(relay).starts_with('Z')
      });
      assert!(alive(relay), "/bin/kill -0 answers for the zombie");
      let r = run.ctl(a, "end", json!({}));
      assert_eq!(r["result"]["ended"], true, "{r}");
      let log = stderr_of(&run, a);
      let line = log
          .lines()
          .find(|l| l.contains("relay guard stopped"))
          .expect("the stop line")
          .to_string();
      eprintln!("DL-1 exited relay: {line}");
      assert!(line.contains(KILLED), "the guard had to be killed: {line}");
      assert!(
          line.ends_with("; its relay was stopped by pid"),
          "the exited relay was signalled before the guard was killed: {line}"
      );
      wait_until("the relay gone", Duration::from_secs(2), || !alive(relay));
      run.finish();
  }
  ```
  (Same compile and format notes as Item 2. `KILLED`, `stderr_of`, `Command`, `json!` are the file's own [READ `dl_orphan.rs:14`, `:18`, `:20`, `:56`].)
- Expected [DR]: at your head, the suffix (the check: 3 of 3 zombie cases, twice [V:717]). Under X-1: fails at "the exited relay was signalled before the guard was killed" (the check: no suffix 3 of 3, twice [V:722]). Under X-1 the result rests on the system reaping the orphaned zombie before `/bin/kill -0` asks; that is why (p2) runs this one three times.
- This test pins the suffix in the very case the verdict's Note says the words are loose for ("about a relay that had already exited" [V:55]); the words stay this round (Item 8 records the Note).

## Item 5. X-9: a second change after other failures is logged again (verdict, over the cap [V:37-41]; (M) X-9 [V:488-503, V:682]; (P) [V:736-742])
- Fault: the per-attempt line is held back by `let repeated_change = changed && !newly_changed && …` (`engine.rs:3096-3097` [READ]); a process-wide "seen once" in its place survives `dl_cert_line` and `dn_cert`, which hold one change each [V:38]. The rule the test pins: the `Down` arm, `engine.rs:3085-3100` [READ]: `newly_changed = changed && !s.relay_identity_changed`, then `s.relay_identity_changed = changed` (so a Down of another cause clears the flag), and the per-attempt line follows the same `newly_changed` as design 06's text ("logged once per change, as design 06's text is", `:3092-3094`). Two changes with refused attempts between them: two lines and two texts (the check: `H` 2 / 2, X-9 1 / 2 [V:741]).
- The mutant, to re-apply exactly: the two lines `                let repeated_change =` / `                    changed && !newly_changed && !cfg!(coagent_red = "identity_line_every_attempt");` (count **1** [CNT]) become the two lines of `<ev>/M/x9.diff` (a `static SEEN_CHANGE: std::sync::atomic::AtomicBool` and `let repeated_change = changed && SEEN_CHANGE.swap(true, …) && !cfg!(…);`).
- Code: one new test in `crates/coagent-daemon/tests/dl_cert_line.rs`, appended after the file's last test (anchor `    assert_eq!(status_of(&db)["session"]["relay_identity_changed"], true);\n    run.finish();\n}\n`, count **1** [CNT]).
  ```
  /// Item 9 across two changes (the coordinator's ruling R9; `engine.rs` `on_link`'s `Down` arm: the
  /// per-attempt line is held back only while `relay_identity_changed` is already set, and a Down of
  /// another cause clears that flag, as it does for design 06's text). The host changes its certificate,
  /// is then down while the guest's attempts are refused, and changes it again: two lines and two texts.
  #[test]
  fn dl9_a_second_change_after_refused_attempts_is_logged_again() {
      let mut run = Run::new("dlc2");
      let a = run.daemon("a", &["--keep-relay-identity"]);
      let b = run.daemon("b", &[]);
      run.pair(a, b);
      let (da, db) = (run.dir(a), run.dir(b));
      let pin0 = host_pin(&da);
      run.daemons[a].extra_args.clear();
      // Change 1.
      let old = relay_pids_of(&da);
      run.crash(a);
      wait_gone(&old, "the host's relay and guard gone (1)");
      run.start(a);
      let pin1 = host_pin(&da);
      assert_ne!(pin1, pin0, "change 1: a new certificate");
      wait_until("change 1 named", Duration::from_secs(120), || {
          status_of(&db)["session"]["relay_identity_changed"] == true
      });
      let r1 = reconnects(&db);
      wait_until("two more failed attempts after change 1", Duration::from_secs(120), || {
          reconnects(&db) >= r1 + 2
      });
      // The host down: the guest's attempts are refused (another cause).
      let old = relay_pids_of(&da);
      run.crash(a);
      wait_gone(&old, "the host's relay and guard gone (2)");
      let r2 = reconnects(&db);
      wait_until("two refused attempts, the flag cleared", Duration::from_secs(120), || {
          reconnects(&db) >= r2 + 2 && status_of(&db)["session"]["relay_identity_changed"] == false
      });
      // Change 2.
      run.start(a);
      assert_ne!(host_pin(&da), pin1, "change 2: another new certificate");
      wait_until("change 2 named", Duration::from_secs(120), || {
          status_of(&db)["session"]["relay_identity_changed"] == true
      });
      let r3 = reconnects(&db);
      wait_until("two more failed attempts after change 2", Duration::from_secs(120), || {
          reconnects(&db) >= r3 + 2
      });
      let log = std::fs::read_to_string(&run.daemons[b].stderr).unwrap();
      let lines = log.matches(DOWN_CHANGED).count();
      let texts = log.matches(TEXT).count();
      eprintln!("DL-9 two changes: per-attempt lines {lines}, design-06 texts {texts}");
      assert_eq!(texts, 2, "design 06's text once per change: two changes");
      assert_eq!(lines, 2, "the per-attempt line once per change, as the text: two changes");
      run.finish();
  }
  ```
  (Same compile and format notes. `TEXT`, `DOWN_CHANGED` are the file's own [READ `dl_cert_line.rs:17-19`]; `host_pin`, `status_of`, `reconnects`, `wait_gone` from `rr_support` [READ].)
- Expected [DR]: at your head 2 and 2 (and at `D` 6 lines [V:741]: this test is red at the base). Under X-9: `texts` 2 passes, then fails at "the per-attempt line once per change, as the text: two changes" with `left: 1`, `right: 2`.

## Item 6. The SIGTERM stop gets its red row (verdict Note [V:60]; (R2) [V:656, V:668])
`dl1_stuck_guard_at_sigterm_its_relay_is_stopped_by_pid` exists and is RED by hand under `stop_leaves_relay` at `dl_orphan.rs:131` [V:656], but no row names it. In `scripts/red-controls-daemon.sh`, insert one row immediately AFTER the DL-11c row and before the closing `)` (anchor: the line `  "COAGENT_RED_DN|pairing_proof_not_latched|coagent-daemon|dl_confirming|dl11b_dl11c_an_honest_link_reads_done_and_stays_done_through_an_outage|DL-11c"` followed by `\n)\n`, count **1** [CNT]):
`  "COAGENT_RED_DN|stop_leaves_relay|coagent-daemon|dl_orphan|dl1_stuck_guard_at_sigterm_its_relay_is_stopped_by_pid|DL-1"`
No other line of the script changes; `build.rs` does not change (the name is in `DN_RED` already [V:299]). Rows by program after it: 228 (`H`'s 227 [V:299] + 1).

## Item 7. One comment and the words (verdict Notes [V:58], [V:63]; Items 2 to 5 as built)
- (a) `crates/coagent-daemon/src/engine.rs`, the `Down` arm's pre-existing comment (`:3083-3084` [READ]; anchor the two lines `                // pinned one. Design 06's text is logged once per change (the flag clears only on a` / `                // successful attach); the reconnect rule itself is unchanged.`, count **1** [CNT]) becomes:
  `                // pinned one. Design 06's text is logged once per change (the flag clears on a successful` / `                // attach and at a Down of another cause); the reconnect rule itself is unchanged.`
  Nothing else in `engine.rs` changes. (The `Sess` field's doc at `:292-293` says "the last failed attach found the relay with another certificate …; cleared by a successful attach": its first clause already holds a Down of another cause; no edit.)
- (b) `docs/DAEMON.md`, section "Daemon leftovers (lane DAEMON-LEFTOVERS)" only (`:571-612` at `H` [READ]), three additions, each a new sentence at the end of the bullet named, re-wrapped to the section's width (no line longer than 109 characters, by Python `len` of the decoded line: the section's longest at `H`, `:595`; 112 is its widest in bytes, the arrows being 3 bytes each [SR, counted]), the bullets' two-space indent kept:
  - after `time it is signalled; not measured (no test can plant a pid reuse).` (count 1 [CNT]): "`dl1` also holds a relay that had already exited while its guard was stopped (a zombie of that guard): its pid is still signalled before the guard is killed, and the stop line ends "; its relay was stopped by pid"."
  - after `The relay child's later restarts (on its retry clock, after its exit) keep their single try.` (count 1 [CNT]): "While the tries run the daemon answers no request (the restore comes before it answers). `dl7`: the port held until 3.75 s after the first failed try → a new port and the line; a relay child that exits in a session while another listener holds its port → one try, a new port and the line, and each `status` meanwhile answered within 2 s."
  - after `` `dl9`: after two more counted attempts, one such line and one design-06 text.`` (count 1 [CNT]): "A Down of another cause in between (the host down, the guest's attempts refused) ends a change: a second change after it logs the line and design 06's text once more (`dl9`: two changes, two lines and two texts)."
  Your brief's words rule (section 7) applies; quote old and new in STATUS.

## Item 8. BACKLOG (append only, after the bytes of `X`)
Append these entries at the end of `BACKLOG.md`, in this order, in the file's entry form (as your appends at `H`), with the date from `date +%F`. Each names "the independent check" and no seat.
- (a) The F-F row, the check's counts (Major [V:44-47]; the coordinator's finding 4 [V:77]). Your entry at `H` ("The red control row F-F … can miss its break under load") says "the head was green 5 times on record against 0 at the base". Append, do not edit it:
  `- [ ] The red control row F-F (seal_without_place) misses its break at the base too (the independent check's counts)` / `  - Where: as the entry "The red control row F-F (seal_without_place) can miss its break under load"` / `  - Symptom: the independent check ran the row's own two commands 20 times at lane DAEMON-LEFTOVERS's checked head and 20 times at its base (d3f9f3f), interleaved, each from its own target: green (the break missed) 3 of 20 at the head and 1 of 20 at the base, and 1 of 5 more runs at the head from a second target; every failure at the same assertion. One-sided Fisher exact test of a higher green rate at the head: p = 0.30, so the head's rate is not shown higher. The earlier entry's "0 at the base" is replaced by these counts: the row is flaky at both trees and predates that lane.` / `  - Why deferred: recovery_repro.rs and recovery.rs belong to the next daemon lane that holds recovery.rs; the check's fix: make the V12/R4 recovery test deterministic, or count it under an explicit repeat rule` / `  - Discovered: <date>, the independent check of lane DAEMON-LEFTOVERS`
- (b) The three Minor mutants ([V:50-52]):
  `- [ ] Three mutants of lane DAEMON-LEFTOVERS's code that its tests do not hold (judged Minor by the independent check)` / `  - Where: crates/coagent-daemon/src/relay_child.rs (the stop arm), crates/coagent-daemon/src/engine.rs (the end of drive)` / `  - Symptom: (1) no wait for the relay's exit after the guard's death: a killed relay was gone before every reply the check read, so only a reply under load could come before the exit; (2) the relay signalled at every stop, not only after a killed guard: the same as the built code except when a pid is reused; (3) the "confirming" latch set on connected instead of on the proven channel: no read in 400 and more showed "confirming" with connected true, so no outcome moved. None is plantable or measurable as a test today.` / `  - Why deferred: no test can show (2) (a pid reuse) or (3) (no input found); (1) is timing only` / `  - Discovered: <date>, the independent check of lane DAEMON-LEFTOVERS`
- (c) Three wording items ([V:55], [V:56], [V:59]); (3) worded to the app's source as the second reader read it at `M` (your tree's `apps` is `M`'s) [SR]:
  `- [ ] Three sentences of the daemon's code say more or less than it does` / `  - Where: crates/coagent-daemon/src/relay_child.rs (the stop line's suffix; the doc of kill_pid); crates/coagent-daemon/src/engine.rs (cmd_end's comment on the no-session answer)` / `  - Symptom: (1) for a relay that had already exited (a zombie of its stopped guard) the stop line ends "its relay was stopped by pid", which is true of the signal sent, not of a running relay; (2) kill_pid's doc says it is used only when the guard has died; it is now also used while a stuck guard lives; (3) the comment says the installed app compares the no-session answer {"ended": false}; the app's own code reads only ended == true (apps/desktop/src-tauri/src/service/session.rs:125); the whole answer is compared by the app's real-daemon test (apps/desktop/src-tauri/tests/as_ipc_against_a_real_daemon.rs, the fresh daemon's end), which is a test of the app, not the installed app.` / `  - Why deferred: words only; (2) is outside the functions lane DAEMON-LEFTOVERS may edit; a later words round` / `  - Discovered: <date>, the independent check of lane DAEMON-LEFTOVERS`
- (d) The combined `end` state, the owner's (the coordinator's ruling on the check's finding 7 [V:80-83]: nothing built):
  `- [ ] A new pairing is accepted while an ended session exists, and end then answers both new fields (the owner's)` / `  - Where: crates/coagent-daemon/src/engine.rs (invite, invite_code, cmd_end)` / `  - Symptom: with an ended session kept, a new invite or invite_code is accepted (the pairing reads waiting and a line or code comes back), before lane DAEMON-LEFTOVERS and after it; end then answers {"already_ended": true, "ended": true, "pairing_ended": true}. Whether a new pairing should be refused while an ended session exists is the owner's to rule; nothing was built.` / `  - Why deferred: the owner's ruling` / `  - Discovered: <date>, the independent check of lane DAEMON-LEFTOVERS`
- (e) The word after an unproven `end`, the owner's (the coordinator's ruling on the check's finding 10 [V:91]; your entry at `H` already says "the owner's to rule" inside the built entry, so this gives it an open entry of its own):
  `- [ ] After end with the other side never proven, pairing.state stays "confirming" (the owner's)` / `  - Where: crates/coagent-daemon/src/engine.rs (the status pairing map)` / `  - Symptom: in both roles, an end before the other side proved itself on the session channel leaves pairing.state "confirming" for the rest of the daemon's life; whether it should read "failed" is the owner's to rule; nothing was built. The installed app reads only "waiting" from this field.` / `  - Why deferred: the owner's ruling` / `  - Discovered: 2026-12-11, lane DAEMON-LEFTOVERS; confirmed in both roles <date> by the independent check`
- (f) [SR] The four new tests have no red row (this addendum's departure 11):
  `- [ ] Four daemon tests are held by mutants applied by hand, not by red-control rows` / `  - Where: crates/coagent-daemon/tests/dl_saved_port.rs (the two dl7 tests added in the fix round), dl_orphan.rs (dl1_stuck_guard_with_an_exited_relay_…), dl_cert_line.rs (dl9_a_second_change_…); scripts/red-controls-daemon.sh` / `  - Symptom: each was shown RED under the independent check's own mutant (X-8, X-7, X-1, X-9), applied by hand in a scratch tree, and green without it; no red variant and no row in the red script names them, so a WHOLE run of the red script does not show their reds.` / `  - Why deferred: the coordinator's ruling: a variant would edit the lines the mutants are applied to by text, and add product code` / `  - Discovered: <date>, the fix round of lane DAEMON-LEFTOVERS`
- (g) [SR] The `on_tick` call of the saved-port retry is not held by a test:
  `- [ ] No test holds the single try of the relay child's restart on its retry clock (on_tick)` / `  - Where: crates/coagent-daemon/src/engine.rs (on_tick, the ensure_own_relay(false) call)` / `  - Symptom: the new dl7 test of a relay child that exits in a session holds the on_relay_exited call only; a mutant that gives the on_tick call alone the 3 s retry survives it. Reaching that call needs a failed start on port 0, which no test plants today.` / `  - Why deferred: no input found to plant a failed start on port 0` / `  - Discovered: <date>, the fix round of lane DAEMON-LEFTOVERS`
- (h) [SR] The app's case n-3 against the `end` field (Item 1 A6; for the coordinator):
  `- [ ] The app's real-daemon test expects end on a waiting code invitation to answer exactly {"ended": false}; the daemon now adds "pairing_ended": true` / `  - Where: apps/desktop/src-tauri/tests/as_ipc_against_a_real_daemon.rs (case n-3, :220-226); crates/coagent-daemon/src/engine.rs (cmd_end); crates/coagent-daemon/tests/dl_end_status.rs (:69-74)` / `  - Symptom: lane LINK-UI's case n-3 compares the whole answer of end after invite_code with {"ended": false}; since lane DAEMON-LEFTOVERS the daemon answers {"ended": false, "pairing_ended": true} to that input, as the coordinator's ruling R4 orders and dl3 asserts. Read from both files after main was taken in; the app test (it needs COAGENT_TEST_BIN_DIR and COAGENT_TEST_SCRATCH) was not run.` / `  - Why deferred: apps/** is outside lane DAEMON-LEFTOVERS; the coordinator's ruling` / `  - Discovered: <date>, at the merge of main into lane DAEMON-LEFTOVERS`
Not this round, and no BACKLOG entry, each said here so none is lost: the commit message of `5f1b881` still names the withdrawn Item 8 [V:61] (history: new commits only, no rewrite); the :2196 figures not re-measured by the check [V:64] (your files SHOWN them [V:274, V:277]; no re-measure is ordered); the figures the check marked LOOSE or UNSHOWN in your STATUS that its own runs confirm [V:175-177] (nothing to build); the outside SIGKILL of `cargo` in the check's own run [V:67] (not the lane's) [SR].

## Proof of Items 2 to 5 (each command and its output in STATUS, each log named)
Each run first `cargo build --workspace --bins --locked`, then the test, both in ONE log file under `<dl6>/logs/`, named in STATUS.
- (p1) GREEN at your head `N`, plain, in `<wt>` with `<dl6>/target`: `--test dl_saved_port`, `--test dl_orphan`, `--test dl_cert_line` each WHOLE. Quote the `ok` line of each of the four new tests and each `test result:` line (expected [DR]: dl_saved_port 4 passed, dl_orphan 5, dl_cert_line 2). The log holds no line `RED CONTROL BUILD`.
- (p2) RED under each mutant. For each of x8, x7, x1, x9: a scratch tree `<dl6>/mut/<x>` made by `git -C <wt> archive N | tar -x -C <dl6>/mut/<x>`, every `.rs` given a new mtime; the mutant applied by text from `<ev>/M/<x>.diff`, hunk by hunk [SR: x1's hunk moves lines, so "the `-` lines replaced by the `+` lines" is not one edit]: for each hunk, its OLD side (the hunk's lines that begin with a space or `-`, that first character dropped, each ending in a newline) is replaced by its NEW side (the lines that begin with a space or `+`, the same way), by a helper under `<dl6>` (`python3 -B -I`) that counts the old side before (it must be **1**: x1 one hunk of 16 lines, x7 one of 7, x8 two of 7 each, x9 one of 8 [SR, counted at `H`; this round changes none of their lines]) and the new side after (**1**); never by line number; `diff -r -u` of that tree against a second clean copy shows exactly the mutant's hunk(s), quoted; its own EMPTY target `<dl6>/mut/t<x>`; then `cargo build --workspace --bins --locked` and the new test alone, `-- --exact <name>`, in ONE log: x8 → `dl7_a_relay_child_restart_on_a_busy_port_tries_once_and_status_stays_answered`; x7 → `dl7_a_saved_port_busy_past_3_s_after_the_first_failure_gives_a_new_port`; x1 → `dl1_stuck_guard_with_an_exited_relay_signals_it_before_the_guard_is_killed` THREE times (one build, three test runs); x9 → `dl9_a_second_change_after_refused_attempts_is_logged_again`. Quote every `panicked at` line with its file:line and message, and the `test result:` line. One heavy run of yours at a time; the slot rule before each build.
- (p3) Anchor counts, by Python `str.count` over the files as committed (a helper under `<dl6>`, `python3 -B -I`, never importing a project file), each with a positive control (one anchor counted in a scratch copy where you doubled it: 2): every anchor of Items 2 to 7 before you edit (each the count named), and after the last commit the four mutants' `-` text at `N`: x8's line 2, x7's line 1, x1's seven-line block 1, x9's two lines 1 (the counts at `H` [CNT]), and each hunk's old side as (p2) counts it 1, so the re-check can re-apply them by text [SR]. Do NOT count a multi-line anchor with `grep`.
What each result means (read R6 first; one sentence applies to each result; nothing else decides it):
- R0. A new test passes in (p1): the expected green; quote its `ok` line and go on.
- R1. In (p2), the new test fails under its mutant at the assertion its Item names (for x1: in each of the three runs): the expected red; quote it and go on.
- R2. In (p2), the new test fails under its mutant only at one of its own fixture lines (a `wait_until` that timed out, or an assertion or `expect` whose message begins "the test holds", "the killed relay is a zombie", "/bin/kill -0 answers", "change 1:", "change 2:", "the daemon's first failed try", "the holder saw the first failed try", "the relay pid", "the guard pid", "relay pid", "guard pid", "the stop line" [SR: the holder thread's panic surfaces in the main thread at `join`'s `expect`]): read the load, run that test once more under the same build; R1 then: both results in STATUS, go on; anything else: `STOP Q15` with both logs.
- R3. In (p2), the new test passes under its mutant (for x1: in any of the three runs), or fails at a line R1 and R2 do not name: `STOP Q15` with the log(s).
- R4. In (p1), a test, new or old, fails: read the load and run it once more alone (`--exact`); green then: both results in STATUS, go on; red again: `STOP Q16` with its name and both logs.
- R5. A test or helper that cannot be built as sketched even after fixing the Rust with every named assertion kept, a (p2) mutant tree that does not build [SR], or an anchor or hunk count other than the one named (before or after): `STOP Q14` with the compiler's first error or the count.
- R6. Run in this order: (p1), then (p2) x8, x7, x1, x9. A (p2) log whose build shows no `Compiling coagent-daemon v0.0.1 (<dl6>/mut/<x>/crates/coagent-daemon)` line: the run is void; say so and run it once more from a new empty target; void again: `STOP Q14`.

## Scope
After your last commit, by program: `git -C <wt> diff --name-only X HEAD` is exactly `BACKLOG.md`, `crates/coagent-daemon/src/engine.rs`, `crates/coagent-daemon/tests/dl_cert_line.rs`, `crates/coagent-daemon/tests/dl_orphan.rs`, `crates/coagent-daemon/tests/dl_saved_port.rs`, `docs/DAEMON.md`, `scripts/red-controls-daemon.sh`; `git -C <wt> diff --name-only M HEAD` is exactly your 14 paths of `D..H`. Either list differing from the one named (a path more or a path missing): `STOP Q14` naming the path. In `engine.rs` only Item 7 (a)'s two comment lines change (every changed line, `-` and `+`, is a `//` comment line, by program); in `dl_saved_port.rs` only the import line and the appended items; in `dl_orphan.rs` and `dl_cert_line.rs` only the inserted items (no existing line changed or removed, by program); in the red script only Item 6's row; in `DAEMON.md` only Item 7 (b)'s three sentences; `X`'s `BACKLOG.md` a byte prefix of the head's. Any of these unlike the one named: `STOP Q14` naming it.
**S2 [SR], the proof that stands in for the differential (departure 8):** a helper under `<dl6>` (`python3 -B -I`) reads `git -C <wt> diff -U0 X HEAD -- crates` and, for every file whose path matches `^crates/[^/]+/(src/|build\.rs$)`, every `+` or `-` line (not the `+++` / `---` headers): its text after leading spaces must begin with `//`. It prints each line that does not, and the count. Expected: 0, and the two lines of Item 7 (a) as the only `+` lines. Control, run first: the same helper over `git -C <wt> diff -U0 D H -- crates` must print a nonzero count (the lane's code lines). Count above 0 at `N`: `STOP Q14: an executed product line changed in this round` with the lines; the control at 0: `STOP Q14`. Commits: new commits only on top of `X`; their messages name no person and no seat: Items 2 to 7 in one commit, `daemon tests: the saved-port retry's window from the first failure and its single try at a relay child's restart, the stop order with an exited relay, a second identity change; a red row for the SIGTERM stop; one comment, the words`; Item 8 in a second, `BACKLOG: the F-F row's counts at both trees; three mutants judged Minor; three wording items; two items for the owner; four tests without a red row; the untested retry-clock call; the app's n-3 case against the end field` [SR]. Your tool's `Co-Authored-By:` trailer may stand under each message.

## Closing (before READY)
Your brief's Final (a), (f) and (g) stand, with these changes; (b) to (e) are replaced by (b) to (g) here.
- (a) Section 8's invariants each with a control, at `N`: Scope above; the 25 protected sha256 lines EQUAL; `build.rs` blob equal to `H`'s (`3d7da4f3…`); `link.rs` and `tests/dn_g28.rs` blob equal to `D`'s; `docs/M0-OUTCOMES.md` blob equal to `H`'s (`6c06659a…`; main left it at `D`'s); the `apps` tree id `c7c8b6013595923f470ffb450367357f408ccecb` (as `M`, departure 3); `crates/coagent-crypto` and `crates/coagent-proto` tree ids as `M`'s (`c7d539fd…`, `2169b4a3…`) [READ]; `M`'s `BACKLOG.md` a byte prefix of the head's. Each as named: go on. Any unlike the one named: both values in STATUS, `STOP Q14`.
- (b) `cargo fmt --all --check`; `cargo clippy -p coagent-daemon --all-targets --locked -- -D warnings`; `cargo test -p coagent-daemon --locked -- --list` at `N`, set difference by program against `H`'s list (411 names [V:617]; your saved list, named; if it is gone, the same `--list` in a `git archive` of `H` under `<dl6>` with the same target): added exactly the four new names, removed none. What each result means (read the set first [SR]): a name added or removed other than the four: `STOP Q14` naming it, and nothing more of (b) is read. The set as named and fmt and clippy clean: go on. fmt or clippy reports a line of one of your 7 paths that this round wrote: fix the layout or the Rust (every named assertion kept), say what changed, run (b) again. fmt or clippy reports a file that is one of main's 59 paths and `git -C <wt> diff --quiet M HEAD -- <file>` exits 0 (main's file, unchanged by the merge): quote it as a Note and go on. Any other fmt or clippy report: `STOP Q16` with it.
- (c) `cargo build --workspace --bins --locked` then `cargo test -p coagent-daemon --locked --no-fail-fast` WHOLE at `N` (heavy): counts by program (expected [DR]: 92 result lines, 413 passed, 0 failed, 2 ignored: `H`'s 409 + 4 [V:614]). A failing test: R4's rule (one alone re-run; red again: `STOP Q16`), and the STOP also says, by names only from `git diff --name-only D M`, whether that test's file or a crate it depends on changed in main (the daemon depends on `coagent-crypto` and `coagent-proto`, both changed there). This is the first run of the daemon suite with main's crypto and proto changes beside your code.
- (d) `bash '<wt>/scripts/red-controls-daemon.sh'` WHOLE (heavy, about 100 minutes [STATUS:219]), with `CARGO_TARGET_DIR=<dl6>/target` and `COAGENT_TOOLS=<dl6>/tools` exported in the same command (the script moves to its own checkout itself [READ `red-controls-daemon.sh:14`]): rows by program 228; the final clean run's binary count, passed and ignored (expected [DR]: 94 binaries, 418 passed, 2 ignored: `H`'s 414 + 4 [V:648]). Then read the row logs of DL-1 (all three) and `final_green.log` from `<dl6>/tools/tmp/m1-daemon-red/` and say that every binary path in them is under `<dl6>/target/` (a path elsewhere: the run is void, `STOP Q14`). Quote the script's exit code; it does not decide anything (a STILL GREEN F-F row alone makes it 1). What the rows mean: count first (D3); with 228 rows exactly one of D0, D1, D2 applies; D4 is read after that, on its own [SR]:
  - D0. Every row `RED (as required)`: go on.
  - D1. The F-F row (`seal_without_place`, `recovery_repro`, `ff_a_stalled_link_queue_loses_no_frame_the_daemon_sealed`) is `STILL GREEN` and every other row is RED: the F-F rule below decides.
  - D2. Any row other than F-F not RED, or the F-F row `BUILD OR HARNESS ERROR`: `STOP Q15` naming it, and saying whether its variable is read by a build script main changed (`COAGENT_RED` → `crates/coagent-crypto/build.rs`, changed in `D..M`; the three `no_key_confirm` rows).
  - D3. A row count other than 228: `STOP Q14` with both counts.
  - D4. The final clean run not green: R4's rule for each failing test, with (c)'s main line in any STOP.
  **The F-F rule** (the row predates your lane and is flaky at both trees [V:44, V:623-629]; you do not own it): run the row's own two commands alone THREE times (the slot rule before the first; with `COAGENT_RED_DAEMON=seal_without_place`, `CARGO_TARGET_DIR=<dl6>/target`, `COAGENT_TOOLS=<dl6>/tools`; logs under `<dl6>/ff/`; `cargo build --workspace --bins --locked`, then `cargo test --locked -p coagent-daemon --test recovery_repro -- --exact ff_a_stalled_link_queue_loses_no_frame_the_daemon_sealed`). An alone run counts RED only if the test fails with the message `V12/R4: an honest pair with a stalled socket lost a frame it had sealed`; any other end counts not RED. 1, 2 or 3 of the 3 RED: the row is counted RED on its alone runs; write the WHOLE run's `STILL GREEN` and the three results with times and loads; go on. 0 of 3 RED: `STOP Q15: F-F not RED in the WHOLE run nor in 3 alone runs`. (At the check's head rate, 3 greens of 20, three greens in a row come about 1 time in 300 [DR].)
  The second WHOLE run of this round is allowed only after a byte under `crates/` or in `scripts/red-controls-daemon.sh` changed after the first run started, or when an answer to a STOP orders it. A third whole run in this round: `STOP Q14` (the round's run budget is spent; the coordinator decides).
- (e) The byte scan of section 7 over the 7 paths of Scope (whole files), the merge commit's message and each new commit message, with the two planted controls. A hit on a line byte-identical to a line of the same file at `M` or `H`: report it as such (brief section 7). A hit on the `Co-Authored-By:` trailer your tool adds, and nowhere else in that message: report it as such, as the check listed it [V:312] [SR]. A hit on any other line this round wrote: `STOP Q14` with the file and line number, not the hit's text. Every statement tagged READ, RAN, REASONED or UNVERIFIED; one UNVERIFIED list; NOT DONE; STOPs.
- (f) The F-F series after the merge-in (the verdict's RULED 5 [V:98], ruled to apply to this round). 10 runs at `N` and 10 at `D`, in the check's interleaved order H D D H, D H H D, H D D H, D H H D, H D, D H (`N` in the H places) [V:237], each the row's own two commands as the F-F rule above, with `COAGENT_RED_DAEMON=seal_without_place`; `N` in `<wt>` with `<dl6>/target`; `D` in a scratch tree `git -C <wt> archive d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c | tar -x -C <dl6>/ffD` with its own empty target `<dl6>/ffD-target`; logs under `<dl6>/ff/`; the slot rule before the first run at each tree. Per run: tree, start time, load, RED (the V12/R4 message, as the F-F rule counts it) or not RED. The rule, fixed before the runs: compute the one-sided Fisher exact p for "the not-RED rate at `N` is higher than at `D`" (hypergeometric sum, your own Python helper under `<dl6>`). One sentence applies: p at most 0.05 AND `N`'s not-RED count strictly greater than `D`'s: `STOP Q15: F-F misses its break more often at the new head (table)`; any other result: write the table and p and go on (it then stands beside the check's 3 of 20 and 1 of 20 [V:625-626]). (With 10 a side, the STOP needs about 4 or more not-RED at `N` against 0 at `D` [V:237].) A run of the 20 whose build shows no `RED CONTROL BUILD: coagent_red="seal_without_place"` line, or whose log has no `test result:` line (the test never ran) [SR], is void and run again in its place; a second void in the same place: `STOP Q14`.
- (g) In STATUS (not in a committed file), rewrite your section "At the landing, the coordinator tells the owner" with the sentences as the check would sign them (the coordinator's ruling on the check's finding 8 [V:84-89]), each with your rows: (i) as before; (ii) "After a relay outage, the two sides link again in about 5 to 17 seconds on our test (at most about 25), where before it took 40 seconds to over a minute."; (iii) your sentence, plus "if the old address frees within 3 seconds; meanwhile the daemon answers nothing for up to about 3 seconds"; (iv) as before, and under it, for the coordinator only, Item 1 A6's two reads [SR]; (v) your sentence, plus "after an `end` before the other side proved itself, it keeps saying 'confirming'".
**The heavy-run slot rule (it REPLACES section 7's `heavy_runs.sh` gate; "one heavy run of yours at a time" stands).** Heavy = a build from an empty target ((p1)'s first, each (p2) tree's), the daemon suite (c), the red script WHOLE (d), the first F-F alone run, the first run at each tree of the F-F series (f). Before each: first `df -g` as "Where your builds go" says (a disk below the floor stops you whatever the load); then two `uptime` reads 20 seconds apart. Both 1-minute loads below 8.00: start, and write the start and end times (from `date` in the same command). Either read at 8.00 or above: wait 5 minutes, write the wait in STATUS, and take the two reads again (the same rule, as many times as it takes; each wait in STATUS, and your 20-minute STATUS line carries the last load read).

## Final
Push `daemon-leftovers` only, new commits on top of `H` (the merge commit, then the fixes), with `git -C <wt> push origin daemon-leftovers`: never main, never an amend, a rebase or a force push. Read it back with `git -C <wt> ls-remote origin daemon-leftovers main`, quoted. If main has moved past `M` by then: write it down and go on; no second merge in this round. A push refused, or a read-back whose `daemon-leftovers` is not `N`: quote it, `STOP Q14`; never force. Last lines of STATUS, as your brief's Final (g): `N`'s full SHA alone on a line, then exactly

READY FOR QA DAEMON-LEFTOVERS

## FOR THE CHECK BRIEF (Friday's, not the seat's)
The re-check re-applies (M) X-8, X-7, X-1 and X-9 by the verdict's exact edits (`<ev>/M/x8.diff`, `x7.diff`, `x1.diff`, `x9.diff`) to `N`, each in its own copy and empty target, hunk by hunk, each hunk's old side replaced by its new side (each old side counted 1 at `N`, as (p3) holds the seat to) [SR], not by line number, and runs the six `dl_` files whole: each mutant must now go red at its new test (X-8 `dl7_a_relay_child_restart_…`, X-7 `dl7_a_saved_port_busy_past_3_s_…`, X-1 `dl1_stuck_guard_with_an_exited_relay_…`, X-9 `dl9_a_second_change_…`); X-1 three times. Expected cross-effects of the existing variants on the new tests [DR] (for the (R2) "each variant fails only its own test" reading): `stop_leaves_relay` also fails `dl1_stuck_guard_with_an_exited_relay_…` (no suffix), and `identity_line_every_attempt` also fails `dl9_a_second_change_…` (more than two lines); `saved_port_once` leaves both new `dl7` tests green. Then (S) on `N` (main's `D..M` crypto, proto and `coagent-cli` changes, which include PAIR-HARDEN's and RELAY-NOTES', beside the lane: RULED 5 [V:98]; the seat's Closing (c) is the first such run, the check's (S) the second), the F-F series at both trees as RULED 5 asks (the seat runs its own 10 a side in Closing (f); the check's own series is still the check's), Scope, the merge commit (parents, `BACKLOG.md` = `M` + the lane's bytes, tree `2e3ca74c…`) and the byte scan. No product line the daemon executes changed in this round (Item 7 (a) is a comment), so the differential is not re-run unless the check finds otherwise; the seat's Scope S2 is the program proof, which the check re-runs with its control [SR]. Merge readiness has a new case the verdict could not see [SR]: lane LINK-UI's app test n-3 (`apps/desktop/src-tauri/tests/as_ipc_against_a_real_daemon.rs:220-226`, on main since after the check's main `82617ae`) expects `{"ended": false}` where this lane's daemon answers `{"ended": false, "pairing_ended": true}` (Item 1 A6, Item 8 (h)); the check reads both and says whether the app test, run against `N`'s binaries, fails there.

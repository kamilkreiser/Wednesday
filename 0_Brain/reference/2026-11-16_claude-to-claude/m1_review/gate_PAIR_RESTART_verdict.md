GO WITH NOTES
head 981b3dd53dd746a171121f883dc5cc9bf86df389

# Gate PAIR-RESTART: independent check (seat QA-PAIR-RESTART, Opus), 2026-12-07

## BLUF
1. The PC keeps its dead-code record across a stop, a SIGKILL and a double start. I ran each by hand and in the lane's tests at 981b3dd. A failed write at the mark aborts the pairing, and the peer gets no frame after it (mutant k3 turns P:1391 red on its own assertion). A bad file refuses the start on both machines and names `dead-codes.json`; a good file beside it starts.
2. Scope is clean: five files, BACKLOG append-only, no merge. Red-first was re-proved at r0 (7 of 7 new or changed tests red). Eight of my ten mutants are red at the rule's own assertion.
3. Two mutants SURVIVE with every test green: k1, the engine's use of the loaded time left (D5), and k2, the engine's "never extended" at each write (D3). The code at the head is right on both points (shown by hand), but no test guards them. Both mutants only lengthen a refusal, which is the safe side, so I rate them Minor, not A-3.
4. At 981b3dd everything is green: the whole daemon suite (84 test binaries, 379 passed, 0 failed, 2 ignored, the two pre-existing gr3 rulings), fmt --check and clippy -D warnings. No NO GO criterion (A-1 to A-8) is met: GO WITH NOTES.

## Facts
- ls-remote: pair-restart = 981b3dd; main = fcfe303fbcd055cc61cbd1c64064beaeb5c362b3 (MOVED: a merge of another branch into c2f59eb at 16:17:19, before this lane's first commit; merge-base(head, main) = c2f59eb = BASE). is-ancestor exit 0; no merges BASE..head.
- Commits: a6a9f0d (17:27:24), 992b574 (17:29:54), 7d5bd12 (17:37:52), 981b3dd (17:43:57). numstat: BACKLOG 1/0; engine.rs 60/10; store.rs 339/2; pc_code.rs 399/12; DAEMON.md 38/9.
- Lane STATUS ends `981b3dd…` / `READY FOR QA PAIR-RESTART`.

## BLIND LIST
Written in `coagent/5_Project_History/STATUS_QA_PAIR_RESTART.md` (section "BLIND LIST PAIR-RESTART"). Blind part started 18:54:30, done Mon 7 Dec 2026 18:58:31 AEDT; AFTER-BLIND first opened Mon  7 Dec 2026 18:58:36 AEDT (the blind part took 4 minutes by the clock, under the brief`s 20-40; every entry has a file:line). Comparison: the lane and I agree on every D-site, every red-at-r0 line, the guards that need mutants (row 3, row 15, the row-8 no-frame assertion) and the 14 Q-A sites. I also found what the lane does not cover: d1/d2 (no engine-level test of time left or "never extended"), and row 9 in memory (the code runs again in the same life). Disagreements with lane RAN claims: none.

## S. Scope
`git diff --name-only BASE...head` = BACKLOG.md, crates/coagent-daemon/src/engine.rs, crates/coagent-daemon/src/store.rs, crates/coagent-daemon/tests/pc_code.rs, docs/DAEMON.md; the grep prints nothing (rc 1); the control prints `crates/coagent-daemon/src/datadir.rs`. The BACKLOG diff adds 1 line and removes 0.

## T. Tests
- Q/c (log Q/full_c.log, 18:59:56 to 19:30:34; `Compiling coagent-daemon v0.0.1 (/private/tmp/qa-pr-459bf5/c/crates/coagent-daemon)`): `EXIT=0 build --workspace --bins`, `EXIT=0 test --no-fail-fast -p coagent-daemon`, `EXIT=0 fmt --all --check`, `EXIT=0 clippy --workspace --all-targets -- -D warnings`. There are 84 `test result: ok` lines: 379 passed, 0 failed, 2 ignored. The only warning is the known `unused workspace dependency rand_core` (×3).
- New or changed tests, each `... ok` at head: store::tests::dead_codes_decode_and_clamp, dead_codes_decode_refuses_row_7, dead_codes_rows_round_up_and_need_a_clock, dead_codes_the_clear_keeps_every_other_entry; pc_dead_code_refused_after_a_restart, pc_dead_code_refused_after_a_crash, pc_dead_code_write_fails_at_the_mark, pc_dead_code_file_read_at_start, pc_dead_code_file_refuses_the_start, pc_dead_code_linked_code_as_before, pc_dead_code_refused_after_a_failed_guess.
- Red-first at r0 (BASE engine.rs + store.rs, head pc_code.rs): `test result: FAILED. 11 passed; 7 failed`:
  - pc_dead_code_refused_after_a_restart / _after_a_crash: panicked at pc_code.rs:172:5 (refused() helper) with `{"ok":true,"result":{"paired":true,…}}`. This is the post-restart join (P:1328).
  - pc_dead_code_file_read_at_start: pc_code.rs:174:5, `left: "code refused by the relay (used, expired or unknown)" right: "this code is dead: …"` (row 2, P:1455).
  - pc_dead_code_refused_after_a_failed_guess and pc_dead_code_linked_code_as_before: pc_code.rs:55:54 `dead-codes.json exists: Os { code: 2, kind: NotFound … }`.
  - pc_dead_code_write_fails_at_the_mark: pc_code.rs:1387:5 `left: "handshake failed (wrong or substituted keys, or a wrong invite)" right: "the record of this code's try could not be saved"`.
  - pc_dead_code_file_refuses_the_start: pc_code.rs:1516:9 `case 1: refused: coagentd: started: …` (the start was not refused).
  - The store.rs unit tests cannot exist at r0; they are proved by mutants k5, k6, k9 and k10.
- Mutants of Q/c (one edit each; diff in each log Q/k<n>.log). Each was run with `--test pc_code --lib`, and in every red log the other tests of the binary stayed green:
  - k3 D3 failure path, E:2616 `fail_pairing_with(None,` → `fail_pairing_with(Some(abort_frame()),`: RED pc_dead_code_write_fails_at_the_mark at pc_code.rs:1391:5, `no frame from the PC after its pake message: ["joined", "got PakeMsg", "answered Noise", "got Abort", "own handshake failed (PeerAborted)"]` (17 passed, 1 failed). P:1387 passed before it.
  - k7 D3 memory first, E:2612 adds `self.dead_codes.pop();` on a failed write: RED pc_dead_code_write_fails_at_the_mark at P:174 (P:1400) `left: "pairing failed" right: "this code is dead: …"`.
  - k4 D4 the clear, E:2811 → `self.dead_codes.clear();`: RED pc_dead_code_refused_after_a_failed_guess at P:174 after the restart (P:1127), `code refused by the relay` vs DEAD.
  - k8 D4 the clear's write removed (E:2815-2817): RED pc_dead_code_linked_code_as_before at P:174 (P:1235), DEAD vs `code refused by the relay`.
  - k5 D6 row 3, S:527-528, the filter dropped and the time left forced to at least 60 s: RED pc_dead_code_file_read_at_start at P:174 (P:1473), DEAD vs CODE_REFUSED; also store.rs:1084.
  - k10 D5 clamp, S:529 `.min(life_secs)` removed: RED store.rs:1095:9 `left: Ok([(5, 601), (6, 18446744071909551615)]) right: Ok([(5, 600), (6, 600)])`; pc15 also fails at start (common/mod.rs:64 "daemon IPC ready" timed out, an Instant overflow).
  - k6 D7, S:663-665 write_atomic → `std::fs::write`: RED store.rs:1202:9 `left: 420 right: 384`; 16 pc_code tests red at common/mod.rs:548 "dead-codes.json mode".
  - k9 D2 duplicate check off, S:504: RED store.rs:1145:13 (`{"v":1,"dead":[{"np":5,…},{"np":5,…}]}` Ok vs Err(Invalid)), and P:1516 case 15 started.
  - k1 D5 engine, E:466 `t0 + Duration::from_secs(left)` → `t0 + PAIRING_TIMEOUT`: SURVIVES (lib 46 ok, pc_code 18 ok).
  - k2 D3 "never extended", E:2514 `(*np, *until - t)` → `(*np, PAIRING_TIMEOUT)`: SURVIVES (lib 46 ok, pc_code 18 ok).
- Success beside each refusal: a refused start sits beside good-file starts (exactly 65536 bytes; 1024 entries in P:1585-1590; missing; on the Mac after its bad file moved). A refused code sits beside other codes running (row 3 P:1473; code2 links P:1118; by hand, Z linked). An aborted pairing sits beside a later pairing that links (P:1431 after the restart; by hand, Z).

## A. Adversarial (hand runs, head binaries from Q/t_c, data dirs under Q/a, loopback only)
- Failed guess (wrong word, words 1 and 2 swapped): `pairing failed`; status error "handshake failed …"; file `{"v":1,"dead":[{"np":1779,"until":1796631122}]}`, -rw-------, 47 bytes. Same life: DEAD.
- SIGTERM restart (pid 1181→3408): DEAD. SIGKILL restart (pid 3408→3447): DEAD. A second start while running: exit 1 `coagentd: cannot bind the IPC socket (AddrInUse)`, file unchanged. (My first try raced my own harness, which did not wait for the pid to go; I redid it properly. Not a product fault.)
- Row 8 by hand: with a folder at the name, `pairing failed`; status `{'error': "the record of this code's try could not be saved", 'state': 'failed'}`; log `pairing aborted: dead-codes.json could not be written (dead-codes.json: i/o error: IsADirectory)`; the Mac shows `the other side left the mailbox`; the same code in the same life is DEAD. I moved the folder aside, then a later code's mark: the file holds `[{"np":1779,"until":1796631122},{"np":1068,…},{"np":8126,…}]`, so the failed code went on record (R-2), and 1779's end was not extended. After a restart both are DEAD. The stale `.dead-codes.json.<r>.tmp` (78 B, 0600) is ignored.
- Bad file at start (exit 1 each, file left byte-for-byte):
  - empty: `coagentd: dead-codes.json is unreadable; refusing to start`
  - 65537 bytes: `… cannot be read (i/o error: file too large); refusing to start`
  - 0644: `… cannot be read (mode 0644, must be exactly 0600); …`
  - symlink: `… cannot be read (not a regular file); …`
  - v:2: `… is not valid; …`
  - cut JSON: `… is unreadable; …`
  - Exactly 65536 bytes and a missing file both start.
  - The Mac refuses `garbage` in the same way, then starts once it is moved.
- Row 14 (§3 premise): after the link, `end` on both sides gives `{"v":1,"dead":[]}`. Before and after the restart, `code refused by the relay (used, expired or unknown)`, each from `coagentd: mailbox join failed: candidate 1: tcp connect`. After the restart, status shows session `ended: true` and pairing null (no SESSION_ACTIVE). So the refusal comes from nothing listening (the Mac's relay stopped with its session), not from a relay refusing a used code.
- k1/k2 by hand: k1 with an entry 3 s from its end: after 5 s still DEAD (head: runs). k2: an entry with 30 s left is re-armed to now+600 at the next mark (head: kept at 1796630709).
- Leak scan of the PC's data dir and logs for the three words, the URL port and the code: no hit. The file holds nameplates and ends only.

## W. Words
- DAEMON.md §2 row (:67-71): true. The fail-closed bullet (:80-88): true by run. "another owner" and "I/O error" are REASONED; I could not run them (no root).
- DAEMON.md "Pair by code" (:296-299, :305-310): kept across a restart and a crash: true. Wall clock on disk, rows 3/4/5: true (row 5 READ). "held to 600 s from that start" is per start (R-3): true as worded.
- DAEMON.md row 8 (:316-324): "the PC sends nothing more" is true (k3 and the hand run). The R-2 sentence fixed at 981b3dd is true (hand run above). Ruling 3: closed.
- DAEMON.md "at most two guesses" (:324-326, wording kept from BASE): by the sentence's own definition ("a guess … is made each time … a peer's pake message arrives"), a row-8 abort followed by a restart with the fault gone lets one more pake arrive. The lane's parenthetical says the abort "tells the peer nothing about its guess" (no Confirm is made, E:2615 before E:2627), so the protection claimed holds. Note.
- DAEMON.md :327-332, "or at the Mac's relay, which refuses it": BASE text, not the lane's. My run shows the refusal is "tcp connect" (nothing listens). Ruling 2: no rating against the lane; Note against the coordinator (L-4).
- DAEMON.md :333-337, nameplate only, and the record is lost on delete, uninstall or another --data-dir: true.
- IPC/status: WHY "the record of this code's try could not be saved" is true. Stderr refusals: true (quoted above). Log lines naming the file: the mark's (seen) and the clear's (E:2816, READ, not run).
- BACKLOG.md:2137: true. "closed by commit `a6a9f0d`" names the code commit; the words followed in 992b574/7d5bd12/981b3dd. Note.
- engine.rs:2812-2814 comment "the entry stays in the file, so the code is refused longer, never shorter": memory is cleared at E:2811, so in that life the code runs again; the comment is true of the file only. A code comment, not owner-visible. Note.
- pc_code.rs:1483 "[Q-A: built as refuse-start]": reads as provisional. The coordinator kept it (lane STOP Q1 answer). Not graded.
- Old-words grep at head: exactly BACKLOG.md:2070, :2073, :2117, :2137, apps/desktop/src-tauri/tests/as_activity_follows_watch.rs:657, crates/coagent-audit/tests/gate_return_r2.rs:315. This is the expected list.
- Q-A sites at head (14): engine.rs:464; store.rs:7, :47, :468, :482, :519, :521, :633; pc_code.rs:1406, :1483; DAEMON.md:70, :81, :88; BACKLOG.md:2137. Each is marked and listed in the lane STATUS. Each behaves as refuse-the-start in my runs. None calls the behaviour awaited (BACKLOG/DAEMON.md were fixed at 7d5bd12).

## Findings against the lane
- **Minor M-1 (test gap, D5 at the engine)**: crates/coagent-daemon/src/engine.rs:466. Reproduction: mutant k1 (`.map(|(np, left)| (np, t0 + Duration::from_secs(left)))` → `.map(|(np, _left)| (np, t0 + PAIRING_TIMEOUT))`) leaves every test green (lib 46, pc_code 18). By hand, k1 keeps a code DEAD 5 s after its loaded end, where the head lets it run. The product at head is right. Fix: in `pc_dead_code_file_read_at_start`, write one entry ending 2-3 s after the start, wait past its end, and assert the code runs (CODE_REFUSED).
- **Minor M-2 (test gap, D3 "never extended")**: engine.rs:2514. Reproduction: mutant k2 (`(*np, *until - t)` → `(*np, PAIRING_TIMEOUT)`) leaves every test green. By hand, k2 re-arms a loaded entry with 30 s left to now+600 at the next mark, where the head keeps it. Fix: load an entry with about 30 s left, make a mark for another code, and assert the first entry's `until` is unchanged; and in `pc_dead_code_refused_after_a_failed_guess`, assert the new row's `until` is within [mark+599, mark+601].
- Both mutants only lengthen a refusal (the safe side), and both rules work correctly at head. So I rate them Minor, not A-3. The order asked for an engine-level test of neither.
- Note N-1: the engine.rs:2812-2814 comment is true of the file only; in memory the code runs again in that life (row 9).
- Note N-2: the DAEMON.md "at most two guesses" sentence vs its own definition of a guess, in the row-8-then-restart world (see W). The protection claim holds.
- Note N-3: BACKLOG.md:2137 names only a6a9f0d as the closing commit.
- Note N-4: the lane STATUS times before ADDENDUM-2 are estimates (the lane says so itself; ruling 4).
- Closed at head: AFTER-BLIND §1 site 4 (now marked P:1406 and listed; 14 sites); the STATUS claim on the row-8 file-naming line (P:1415 asserts it now); DAEMON.md R-2 sentence (true by my run).
- Not a NO GO: A-1 (no row contradicts its Outcome in my runs), A-2 (7/7 red at r0, and row 3 and the row-8 frame assertion turned red by named mutants k5 and k3), A-3 (every guard's mutant is red; k1/k2 above), A-4 (all green), A-5 (scope clean), A-6 (leak scan clean), A-7 (k3 and the hand run: only `got PakeMsg`, then Burn), A-8 (every lane RAN claim I re-ran agrees).
- Is a fix round needed? Not for GO. M-1 and M-2 are two test additions that fit one short round, if Friday wants them before landing.

## Against the coordinator
- L-1 (row 8's red-first order did not put the frame assertion first) and L-4 (row 14's assertion cannot tell "relay refused" from "nothing listens"; my run shows the latter): both are Notes.
- L-2 / ADDENDUM-2 (B): the unit-test write folder. Not graded.
- L-5 / R-8: the lane's STATUS times before ADDENDUM-2 are not clock reads (ruling 4: Note). After it, they are from `date`.
- L-6: Q-A marks in committed files. Not graded (ADDENDUM-2 A).
- The order's D3/D5 rows asked for no engine-level test of "never extended" or "time left" (the store.rs pure functions only). That is how k1/k2 survive.

## For the owner
The PC now remembers a pairing code that failed, even after CoAgent is stopped, crashes or restarts, so that code cannot be tried again there for its 10 minutes. If the record file `dead-codes.json` in CoAgent's data folder is damaged, CoAgent will not start and says which file; moving that one file away lets it start again. Two timing details work correctly but are not yet locked in by a test; adding those tests is a small follow-up.

## NOT CHECKED
- Windows / the PC: every row on NTFS, Windows read errors, a torn file after a Windows power loss (out of scope).
- Row 9: a failed write at the clear. Not run, because no run makes only the clear's write fail. READ: E:2815-2817 logs only; memory was cleared at E:2811.
- Rows 11 and 16: a kill between arrival and write, or after the write and before `handle`. No timing hook; REASONED as the lane.
- Row 6 for a foreign owner or an I/O error: no root.
- The clock-0 guard at the mark (E:2516-2517, d3): no way to fake the wall clock. READ only.
- Row 5 (the clock moves while running): READ only.

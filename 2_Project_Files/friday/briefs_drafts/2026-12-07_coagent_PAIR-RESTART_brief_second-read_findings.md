1 BLOCKER, 7 FIXES
PAIR-RESTART brief, second read, 2026-12-07. Main c2f59eb8d130cb592ea3a9e8f101737b1141abdb (git ls-remote origin main). Code read by `git show c2f59eb:<path>`; nothing built or run. Every OLD below printed 1 from `/usr/bin/grep -c -F` on the brief.

## BLOCKERS
X1 Row 8's impostor assertion fails on correct code. The impostor is the Inviter. When the PC's own PakeMsg reaches it, it answers with a Noise frame (pairing.rs:245-248) and logs "answered Noise" (pc_code.rs:396-399). That event comes after "got PakeMsg" whatever the PC does. Read literally, the rule turns the right code red, and the seat stops or weakens the test. What a failed write actually stops is the PC's next frame. At BASE, the PC's `handle` of the PakeMsg sends nothing (Joiner, pairing.rs:250-253), then the impostor's Noise fails and the PC sends an abort frame (engine.rs:2596-2607) [READ]. At the head, `fail_pairing_with(None, …)` sends nothing [REASONED].
OLD: `assert "pairing failed", status error WHY, no impostor event after its own pake, the code refused DEAD;`
NEW: `assert "pairing failed", status error WHY, the impostor got no frame from the PC after the PC's pake (after a 300 ms wait as :1158, no event `got <kind>` other than `got PakeMsg`; its own `answered Noise`, pc_code.rs:396-399, is expected; at BASE it gets the PC's abort frame, engine.rs:2596-2607, so this is red there), the code refused DEAD;`

## FIXES
F1 "Outside the repo you write ONLY" leaves out writes the brief itself orders: the worktree at `<coagent>/worktrees/pair-restart`, the build folders B, and the run folders every daemon test makes under `<coagent>/tools/tmp/m1-daemon` (common/mod.rs:133; tools_dir climbs from the worktree to `<coagent>/tools`, which exists).
OLD: `- Outside the repo you write ONLY `<coagent>/5_Project_History/STATUS_PAIR_RESTART.md` and one append`
NEW: `- Outside the repo you write ONLY your worktree `<coagent>/worktrees/pair-restart`, the build folders B, the test harness's own run folders (`<coagent>/tools/tmp/m1-daemon`, common/mod.rs:133), `<coagent>/5_Project_History/STATUS_PAIR_RESTART.md` and one append`

F2 The exception grep can stop correct work. `restart[^.]{0,80}(forget|one more)` also matches "forgotten". The seat's new words are likely to say something like "kept across restarts; forgotten if the owner deletes the file" (the Words bullet at line 55), or put "no longer forgets" in a comment. Either hits [REASONED].
OLD: `your new BACKLOG entry, and the two outside hits; any other hit `STOP Q<n>`.`
NEW: `your new BACKLOG entry, and the two outside hits; any other hit `STOP Q<n>`. Your own new words (DAEMON.md, code comments, the renamed test) must not hit: within one sentence that names a restart, write "kept" or "lost", never "forget"/"forgotten"/"one more" (the pattern spans 80 characters without a full stop).`

F3 Red first cannot hold for every test, and nothing says what to do then. Row 3 (an expired entry runs) passes at BASE, because BASE ignores the file. The store.rs unit tests do not compile at BASE. Row 14's "the file holds no entry" passes at BASE if the file's absence counts as "no entry" [REASONED].
OLD: `## Tests (red first: write them, run them on BASE's code, quote the failures in STATUS, then code)`
NEW: `## Tests (red first: write them, run them on BASE's code, quote the failures in STATUS, then code. A test that cannot be red on BASE (row 3: BASE ignores the file, so an expired entry runs there too) is named in STATUS as a guard, with the mutant that turns it red; that is not a STOP. The store.rs unit tests are red on BASE as a compile error: quote it.)`
OLD: `and the file holds no entry.`
NEW: `and `dead-codes.json` exists with `"dead":[]` (written at the mark, rewritten at the clear; absent at BASE, so red there).`

F4 Two rows have neither a test nor [REASONED]. Row 1 has none. Row 6 lists a foreign owner and an I/O error, and a test without root can produce neither (check_file_meta, datadir.rs:102-114, can be reached for owner only as root).
OLD: `Rows 5, 11, 13, 16 [REASONED] in STATUS.`
NEW: `Rows 5, 11, 13, 16 [REASONED] in STATUS. Row 1: every existing daemon test (none writes the file before a start). Row 6's tests: a symlink, a folder, mode 0644, over the cap; a foreign owner and an I/O error [REASONED] (no root here).`

F5 D8 does not list every site that rests on Q-A. The Words bullet on the downgrade sentence is marked [Q-A], but that sentence is missing from D8's list. After a switch to quarantine, that sentence would be left behind.
OLD: `DAEMON.md :74-75 and the §2 row;`
NEW: `DAEMON.md :74-75, the §2 row and the downgrade sentence (Words);`

F6 Row 6 says "over cap", but no cap is named. `load_json` uses MAX_STATE_FILE = 16 MiB (limits.rs:77; store.rs:479). gate.json has its own 1 MiB (gate.rs:62). With no cap given, the seat picks one, and the over-cap test then writes 16 MiB. FRIDAY: confirm the number.
OLD: `<= 1024 entries, `np` in 1..=`
NEW: `<= 1024 entries, read with a cap of its own, 64 KiB (1024 entries fit; gate.json has its own too, gate.rs:62), `np` in 1..=`

F7 CLARIFICATIONS.md exists (ls -d). Its last entry is `## C-42 — 2026-12-07 10:18 (live board, view friday), card `general-c2c-pair-code-trust-read-broken-1207`` at :362 (grep -n -i). Every entry has the same shape: a heading, a Context line marked as the coordinator's words, then the ruling verbatim as a quote. The brief's "(Kam, live board, …)" does not match that shape.
OLD: `Write the C-number in STATUS.`
NEW: `At drafting the last entry was `## C-42` (CLARIFICATIONS.md:362), so expect C-43; shape it as C-42: heading `## C-43 — 2026-12-07 16:42:11 (live board, view friday), card `<id>``, a Context line marked "the coordinator's, NOT the owner's words", then the ruling verbatim as a `>` quote. Write the C-number in STATUS.`

## CHECKED AND FOUND RIGHT
- B1 closed: row 9 is [REASONED] with a store.rs unit test (brief line 46). B3 closed: I ran the grep at c2f59eb and it printed exactly the 12 hits the brief lists, line for line. The 2 hits outside this lane are as quoted.
- B2's claim that the linked code is still refused with CODE_REFUSED after the restart: likely yes, not established. `join_code` checks session_active (engine.rs:1949), then the dead list (:1982-1987), then the network (:1988-1998). `end` marks the record ended and stops a's relay child (:2459, :2470-2472). b's restart reads the ended record (:515, :534). I did not trace `restore` of an ended record through to `session_active` = false (:905+).
- F13 can be done as worded: `scan_dir(&db, &joined, &mut hits)` type-checks against :742 once `let mut hits = vec![]` is declared, and `joined` is built as at :776-783.
- The helpers exist: Run.start/stop/crash/pid (common/mod.rs:194-254); `start_expecting_exit` (recovery_repro.rs:994-1025) uses only pub Run fields (home, tmp, extra_stderr, root) plus `bin` and `signal`. `nothing_stored` lists no exact file set (pc_code.rs:129-144). DataDir::read requires mode exactly 0600 (datadir.rs:109).
- Red on BASE: the renamed stop and crash tests, rows 2, 4, 6, 7, 8 (WHY), 12, row 14 with F3, row 15 (BASE answers CODE_REFUSED or "pairing failed", not DEAD).
- Engine.store is a concrete `FileStore` (engine.rs:296), so D1's inherent methods can be reached. MAX_CODE_NAMEPLATE is in invite.rs:208. unix_now is at util.rs:20.
- Paths: STATUS folder present, STATUS absent; worktree path and branch free (for-each-ref: only pair-code); heavy_runs.sh, env.sh, test-daemon.sh, check.sh, rust-toolchain.toml (1.100.0) present. The scope regex matches the closed list.

## NOT CHECKED
Nothing built or run. The Windows rows. Whether `restore` of an ended session leaves `session_active` false (B2). The abort frame's kind name. The borrow shape of an async write inside `on_mb_data`. heavy_runs.sh's contents. The live-board times.

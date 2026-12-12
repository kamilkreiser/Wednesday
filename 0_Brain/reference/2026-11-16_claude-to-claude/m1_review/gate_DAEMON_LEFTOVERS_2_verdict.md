VERDICT: NO GO — head 58ef160ff9a6bd792f2dc1c3f664e3fcd24731c3
`main` was 1d4f136d… (`M`) at my section 0 read (12:00:52) and 7034b233cfd781eec5802c97550e67fd95d0bacb at my second read (15:45:22): every suite below ran on `H`, which holds `M`; nothing was built on the merge with 7034b233, because that merge conflicts in a file the brief says not to resolve (cell (G)).

## BLUF
1. **All four findings of the first check (its two NO GO reasons and the two over the cap) are closed:** each of its mutants now goes red on the named line of a new test. **This NO GO is one new reason of the same kind:** the single try of the relay's restart on the retry clock (`engine.rs:3450`) is held by no test, and I found an input where breaking it makes the daemon answer nothing for about 3 seconds at each retry. The code at `H` is right on that input; what is missing is a test.
2. The daemon suite (413 passed, 0 failed, 2 ignored), the 17 red rows (17 of 17 red) and the F-F row (red 10 of 10 at `H` and 10 of 10 at the base) are as they should be, now with `main` 1d4f136d's crates beside the lane.
3. The app's real-daemon test is red against this daemon at `:226` and green against the base's. The landing must change that assertion and its comment (exact bytes in (A)); with the change, in a scratch copy, the test passes to its end.
4. Scope and the merge-in are exact. But `main` moved during the check: merging it now conflicts in `BACKLOG.md` and in `scripts/red-controls-daemon.sh`, so a second merge-in is needed, and no run yet has the lane beside lane SCANNER-WIRE's code.
5. Also new: one Major against the tests (the moment of the signal to the relay is held by its wording only), no outcome moved by it.

## Section 0 and the toolchain proof
- `ls-remote` 12:00:52: `daemon-leftovers` = `H`, `main` = `M`. `H`, `H1`, `D`, `M` are commits; `H1`<`H` 0, `M`<`H` 0, control `H`<`M` 1. `X` = 78e12ef57da6061af95b11f9e4f0ac4b457415ab, parents `H1`, `M`, the oldest of three first-parent commits. The lane's STATUS ends with `H` and its READY line. Prefix `qdl2`: 0 before, 1 after.
- **TP, half 1:** `1.100.0-aarch64-apple-darwin (overridden by environment variable RUSTUP_TOOLCHAIN)`. **Half 2:** cargo from `Q/tools`, `rustc 1.100.0 (0ef1bc386 2026-11-09)`, fmt and clippy both `0ef1bc386`, none of the four words; control: `stable` holds neither `cargo-fmt` nor `clippy-driver`, the pinned toolchain both. PASSED.
- Longest socket path 79 bytes (limit 103). The red script calls no `git`.

## The blind part
Blind list complete 2026-12-12 12:04:11; AFTER-BLIND first opened 2026-12-12 12:04:11 (the same second by `date`; the list stands before it in STATUS).

### The list as written in STATUS
Socket path: the longest any test, probe or app test of mine can make is 79 bytes (Q/tools/tmp/m1-daemon/<8 hex>/<8-character name>/ipc/daemon.sock); probes Q/v/… 54, app test Q/it/… 53. Limit 103.
The red script at H holds the word `git` 0 times (control: `cargo`, 4 lines).

Files of `git diff X H --name-only` (numstat), each against `<lb>` section 4 "Owned (H1)" (`<lb>:200`):
- BACKLOG.md 40/0: OWNED ("BACKLOG.md, docs/M0-OUTCOMES.md (append only)")
- crates/coagent-daemon/src/engine.rs 2/2: OWNED ("engine.rs (Items 3 to 7, 9 and 11, only the functions W-10 names)"; the hunk is in on_link's LinkEvent::Down arm)
- crates/coagent-daemon/tests/dl_cert_line.rs 66/0, dl_orphan.rs 51/0, dl_saved_port.rs 139/1: OWNED ("new crates/coagent-daemon/tests/dl_*.rs")
- docs/DAEMON.md 11/3: OWNED ("docs/DAEMON.md (Item 10 and R13 only)"; inside the lane's own section)
- scripts/red-controls-daemon.sh 1/0: OWNED ("rows APPENDED under a DAEMON-LEFTOVERS comment")
No path OUTSIDE.

**BL-1. The exited-relay test (item 1; `tests/dl_orphan.rs:172`).** Property named: the relay is signalled before the guard is killed. Branch: `relay_child.rs:433-446`. What it really observes is the stop line's suffix (`:198-201`), that is the DECISION `relay_stopped` (`:433-436`, `pid_alive` answering for the zombie), not the signal (`:437-439`). Passes while broken: the decision kept in place and only the signal moved after the guard's death (the relay pid is then free, or an orphan's); or the suffix printed without any signal. May pass under the first order mutant by timing: after the guard's death the system has to reap the zombie before `/bin/kill -0` asks, so a slow reap leaves the suffix. Can fail at H while right: only if the zombie is not seen in 5 s (`:182`) or `end` takes over 60 s; low risk. Shows it: mutant Y-2. Cell (M).
**BL-2. The second-change test (item 1; `tests/dl_cert_line.rs:65`).** Property: a Down of another cause ends a change; two changes, two lines, two texts. Branch: `engine.rs:3085-3100`. Passes while broken: a latch that is cleared by anything that also happens in the host's outage; not a process-life latch (that gives 1 line, red at `:119`). A flag that is never cleared by another cause goes red only as a timeout of the fixture wait at `:94` (panic in `tests/common/mod.rs:64`). Fails at H while right: the second restart finding the saved port taken for over 3 s by another process (then the guest never sees change 2: timeout at `:105`), or a guest attempt that meets the orphaned relay in the milliseconds after the crash once the flag was cleared (an extra line). Cell (M) X-9, cell (P) item9.
**BL-3. The relay-child-restart test (items 1 and 3; `tests/dl_saved_port.rs:92`).** Property: one try on the busy port, the engine not held. Branch: the argument `false` at `engine.rs:3502` (on_relay_exited) and `at_restore` at `:1095`. It reaches ONLY on_relay_exited; `on_tick`'s call (`engine.rs:3450`) runs only after a start failed on the saved port AND on port 0, which no test plants: a mutant of on_tick alone survives, one of on_relay_exited alone must be red at `:134`. "Once" is not counted: any retry loop shorter than about 2 s passes. Fails at H while right: a status round trip of 2 s under load (`:134`); another process taking the freed port before the test's bind (`:109`). I think on_tick's path IS plantable from outside: a `coagent` program that cannot start for a while (its file moved aside). Cell (M) Y-1 and Y-3, with a probe of mine.
**BL-4. The window test (item 1; `tests/dl_saved_port.rs:203`).** Property: no new try later than 3 s after the first failure. Branch: `engine.rs:1092, :1099-1104`. Passes while broken: any window from 3 s up to about 3.75 s (the hold), so the sentence "no new try later than 3 s" is held to a tolerance of 0.75 s; read only. Fails at H while right: the last try starts at up to 3.0 s and its relay binds more than 0.75 s later on a loaded machine (the saved port taken back, red at `:205`); the guard's line coming late only lengthens the hold. Cell (M) X-7, cell (P) item7.
**BL-5. Words (item 4).** (a) `docs/DAEMON.md` "its pid is still signalled before the guard is killed": true of the code (`relay_child.rs:437-441`), but `dl1` holds only the decision (BL-1). (b) "While the tries run the daemon answers no request": `restore` is awaited before the engine loop; my (P) item7 times it. (c) "one try, a new port and the line, and each `status` meanwhile answered within 2 s": rests on `engine.rs:3502` and one 5 s reading window; "one try" is code, not measured. (d) "A Down of another cause in between ends a change": `engine.rs:3087`; true. (e) the engine comment "the flag clears on a successful attach and at a Down of another cause": `:3061`, `:3087`; true. The older field doc at `:293` still says only "cleared by a successful attach" (older line). (f) BACKLOG "Reaching that call needs a failed start on port 0 … no input found": wider if my probe plants one. (g) BACKLOG "None is plantable or measurable as a test today", the F-F figures, "each was shown RED under the independent check's own mutant": laid against my runs and the first verdict. (h) the test doc of dlp4 "A window wider than 3.75 s would take the saved port back": true only if a try falls between the release and the window's end. Cell (W).
**BL-6. The merge commit (item 5).** `git diff --name-only H1 X`: 59 paths; under crates/: coagent-cli (src args.rs, identity_file.rs: the `coagent` program the daemon's guard and the dl tests start), coagent-crypto (build.rs, channel_map.rs, lib.rs, pairing.rs, pake.rs) and coagent-proto (handshake.rs), both dependencies in the daemon's Cargo.toml, and coagent-relay (red-controls and tests only, no src). What could break: pairing and `invite_code` (pake's new small-order refusal), the relay's identity file rules (dl_reconnect passes `--identity-file`). To show X holds main and the lane and nothing else: the two name lists, blob equality per side, BACKLOG.md as M's bytes then the lane's appended bytes, and the tree id rebuilt by my own program from M's entries plus the lane's, with the control that the program gives H1's and M's own ids. Cell (X); behaviour in (T1), (R), (A).
**BL-7. The app's real-daemon test (item 6): my cell (A) plan.** `apps/desktop/src-tauri/tests/as_ipc_against_a_real_daemon.rs` reads `end` three times: (i) `:62-65`, the WHOLE answer against {"ended": false}, on a fresh daemon with no session and no pairing: `cmd_end` gives `engine.rs:2540` unchanged: green. (ii) `:139`, the FIELD `ended == true`, on a live session: `engine.rs:2558`: green. (iii) `:224-226`, the WHOLE answer against {"ended": false}, after `invite_code`: `cmd_end` sets `pairing_ended` (`engine.rs:2532`, added at `:2541-2543`): the answer is {"ended": false, "pairing_ended": true}: I expect RED at `:226` at H and green at D. What follows `:226` (`:227-322`: the waiting code cancelled, the gated daemon's rows, the idle exit) is then not reached. Its support module reads no `end`. By `git grep 'Request::End'` (control: client.rs and session.rs hit) no other app test sends `end` to a daemon through the client; `sv_seal_mark_per_session.rs:157` sends a raw `end` and I read what it compares. Run: the README's form, `COAGENT_TEST_BIN_DIR` = Q/th/debug then Q/td/debug, `COAGENT_TEST_SCRATCH` = Q/it (28 bytes, limit 32), `-- --test-threads=1`; before it a Python probe of the raw bytes of the three inputs at both daemons.
**BL-8. The red machinery (item 7).** Rows at H whose test file the round changed: the three `stop_leaves_relay` rows (dl_orphan, the SIGTERM one new), `saved_port_once` (dl_saved_port), `identity_line_every_attempt` (dl_cert_line). Effect on the round's new tests in the same file: `stop_leaves_relay`: the exited-relay test red at `dl_orphan.rs:198` (no suffix); `saved_port_once`: both new dl7 tests green (one never retries, the other wants a new port); `identity_line_every_attempt`: the second-change test red at `dl_cert_line.rs:119` (lines over 2, texts still 2). So a row's red is judged by its named test only. F-F (`seal_without_place` on `recovery_repro`): neither `recovery_repro.rs` nor `recovery.rs` is in the round or in main's change; what could move is timing (256 `ctl send` process starts against a 12 s stall), through main's crates only as link order or speed. I expect a flaky row at both trees. Cells (R), (F).

Blind list item (8), my own mutants (at most 3; anchors counted 1 each by Python over `git show` at H):
- Y-1 `engine.rs` on_tick only: anchor "if self.own_relay_wanted() && self.relay_retry.due(now()) {\n            self.ensure_own_relay(false).await;", the argument made `true`. Expected: survives every lane test; my probe (the `coagent` program moved aside, the relay killed by its pid) should hold `status` about 3 s at each due retry where H does not.
- Y-2 `relay_child.rs`: the block "if relay_stopped { kill_pid(relay_pid).await; }" moved, unchanged, to just after the "if killed { … }" block; the decision stays. Expected: survives (`dl_orphan.rs:198` sees the suffix); if red, at `dl_orphan.rs:198`.
- Y-3 `engine.rs` on_relay_exited only: anchor "self.end_relay_life(SlotEvent::ExitedInSession);\n            self.ensure_own_relay(false).await;", the argument made `true`. Expected red: `dl_saved_port.rs:134` (slowest status).
BLIND LIST complete: 2026-12-12 12:04:11 AEDT

AFTER-BLIND file first opened: 2026-12-12 12:04:11 AEDT


### Comparison lists: section 2 readings done (12:05:51); after a context compaction I re-read the brief, my STATUS, the AFTER-BLIND, `<a6>` and `<ls>` ADDENDUM-6 whole
**In the AFTER-BLIND, not in my blind list:** (1) the guard reaped before the test's bind as a way the relay-child test could pass under X-8 (its point 1); (2) X-7's log line reaching the log some ms before or after the failure clock starts (point 2; my BL-4 only said a late line lengthens the hold); (3) the second-change test needs two refused attempts inside 120 s waits (point 4); (4) the lane's two F-F not-REDs back to back at the two highest loads (point 7); (5) who changes the app's n-3 case and when (ruling vi); (6) the four new tests have no red row (departure 11) as a finding against the order; (7) the list of fixture lines that are not kills; (8) the landing words.
**In my blind list, not in the AFTER-BLIND:** (1) the exited-relay test holds the DECISION (the suffix), not the signal: mutant Y-2; (2) the two `false` calls split: Y-3 for on_relay_exited alone; (3) on_tick's input may be plantable from outside (the `coagent` program moved aside): a probe, against `<a6>`'s "no input found"; (4) the window test tolerates 3 to 3.75 s; (5) "one try" is not counted by any test: a loop under about 2 s passes; (6) after the app test's red at :226 its later rows are not reached; (7) other app tests that send `end`.
Y-1 of my list IS the AFTER-BLIND's mandatory Y-T.

## (D) Scope: no finding (TESTED 12:06:30-12:06:50; `dx.py`, `dx.out`)
`X..H` is the 7 Scope paths. S2 prints 0 executed lines (control `D..H1`: 135); the only product change is the two comment lines of Item 7 (a). Hunks are as (D) allows, file by file. `M..H` = `D..H1` = 14 paths; the 7 the round did not touch are blob-equal at `H1` and `H`. 25 protected sha256 equal. The named tree ids are equal. No `unsafe`, `pub` or dependency added. Every control fired.

## (X) The merge commit: no finding (TESTED, same run)
Both path lists equal (14 and 59); every lane path but `BACKLOG.md` blob-equal to `H1`, every `main` path but `BACKLOG.md` to `M`; `BACKLOG.md` = `M`'s 462494 B, then the lane's 13838 B; 0 marker lines (planted: 1). My own program builds the tree 2e3ca74cc027c07220fcdd40478cef9966058583 = `X^{tree}`; the same program gives `H1`'s and `M`'s trees exactly. First line of the message: "Take main 1d4f136d in; BACKLOG.md: main's file first, then this branch's additions"; the only other line is the tool's trailer.

## (T1) Static checks and the daemon suite: no finding (TESTED 12:17:28-12:51:54, 2066 s; `suite.log`)
- STEP fmt 0, clippy 0, bins 0, daemon 0, list 0. 92 result lines, all ok: **413 passed, 0 failed, 2 ignored** (every `test result:` line summed by program); no `panicked at`. `dl_`: cert_line 2/2, confirming 2/2, end_status 4/4, orphan 5/5, reconnect 1/1, saved_port 4/4; dn_cert 1/1. `blind_build_h.log` holds the `Compiling coagent-daemon … Q/h` lines. One warning text (the manifest's unused `rand_core`, older than the round).
- `--list`: 415 against 411 at `H1`; added exactly the four new tests, removed none (control fired).
- The suite's clippy step was VOID by the brief's literal (no `Checking` line from an empty cache); made again 15:44:51-15:45:01 in its own target: `Checking coagent-daemon v0.0.1 (/private/tmp/qdl2-58ef160/h/crates/coagent-daemon)`, exit 0 (`T/clippy2.log`).

## (M) Mutants (TESTED; each in its own copy and empty target; the diffs are in `*.applied.diff`)
| mutant | edit | expected | result | grade |
|---|---|---|---|---|
| X-8 | both `ensure_own_relay(false)` calls true | dl_saved_port.rs:134 | RED there, slowest `status` 3.147 s | killed, RULED 2 (a) |
| X-7 | window 4.5 s | dl_saved_port.rs:205 | RED there | killed (a) |
| X-1, 3 runs | the guard killed and reaped first | dl_orphan.rs:198 | RED there, 3 of 3 | killed (a) |
| X-9 | once per process | dl_cert_line.rs:119 | RED there, left 1, right 2 | killed (a) |
| **Y-1** (= Y-T, mandatory) | only `on_tick`'s call true (`engine.rs:3450`) | survives | **SURVIVES, 18 of 18 green**; my input moves the outcome ((P)) | **NO GO (N2), RULED 2 (e)** |
| Y-2 | `if relay_stopped { kill_pid(relay_pid).await; }` moved after the `if killed` block; the decision left in place | survives | SURVIVES, 18 of 18; no outcome moved at `item1` | Major, RULED 2 (f) |
| Y-3 | only `on_relay_exited`'s call true (`engine.rs:3502`) | dl_saved_port.rs:134 | RED there, 3.144 s | killed (a) |

In each red run exactly one test failed. Y-1 and Y-3 together show which half of X-8 the new test holds: `on_relay_exited`, not `on_tick`.

## (R) Red rows
**(R1), TESTED 14:18:47-15:01:50 (2583 s; `R1/red.log`): no finding.** 17 rows at `H`, 16 at `H1`; the difference is the new SIGTERM row. **17 of 17 RED (as required)**, each on its own test's property line:

| row | first panic line |
|---|---|
| relay_orphan; orphan_on_guard_kill; pin_mismatch_dropped; identity_field_never_set; backoff_cap_ignored | tests/common/mod.rs:64 (the property's own timed wait in each) |
| seal_without_place V12 / F-F | recovery_model.rs:1519 / recovery_repro.rs:869 |
| stop_leaves_relay: End, Shutdown, SIGTERM (new) | dl_orphan.rs:131 |
| end_pairing_field_dropped; end_already_field_dropped; restored_field_never_set | dl_end_status.rs:74; :100; :139 |
| saved_port_once; identity_line_every_attempt | dl_saved_port.rs:63; dl_cert_line.rs:55 |
| pairing_done_unproven; pairing_proof_not_latched | dl_confirming.rs:66; :169 |

Final clean run: 94 binaries, 418 passed, 0 failed, 2 ignored; script exit 0. Every binary path under `Q/tc/`; `Cargo.lock` unchanged. The other 211 rows were not run.

**(R2), TESTED 15:02:10-15:04:49 (`R2/`): no N4.** `stop_leaves_relay`: the three stuck-guard tests red at :131. `saved_port_once`: the 1 s hold test red at :63, both new dl7 tests green. `identity_line_every_attempt`: red at :55 (left 3, right 1). Two cross-effects, both foreseen, Notes: the exited-relay test red at dl_orphan.rs:198, the two-changes test red at dl_cert_line.rs:119 (left 6, right 2).

## (F) The F-F row: no finding, RULED 6 (a) (TESTED 15:05:10-15:29:29)
**Not RED: `H` 0 of 10, `D` 0 of 10; one-sided p = 1.0000** (helper controls 0.3025 and 0.0433). Every RED at recovery_repro.rs:869:5 with the V12/R4 message; no VOID. Beside it, not pooled: the first check 3 of 20 and 1 of 20; the lane 2 of 10 and 0 of 10. I started no run above load 7.93, so this says nothing about heavier load, where the lane's two misses fell.

| n | tree | start | load | result | seconds |
|---|---|---|---|---|---|
| 1 | H | 15:05:10 | 3.87 | RED | finished in 20.44s |
| 2 | D | 15:06:16 | 7.93 | RED | finished in 20.30s |
| 3 | D | 15:06:49 | 6.84 | RED | finished in 19.61s |
| 4 | H | 15:07:10 | 6.49 | RED | finished in 19.59s |
| 5 | D | 15:07:30 | 6.34 | RED | finished in 19.67s |
| 6 | H | 15:07:50 | 6.20 | RED | finished in 19.52s |
| 7 | H | 15:08:11 | 5.87 | RED | finished in 19.61s |
| 8 | D | 15:08:31 | 5.73 | RED | finished in 20.70s |
| 9 | H | 15:08:52 | 5.24 | RED | finished in 19.74s |
| 10 | D | 15:09:13 | 4.73 | RED | finished in 19.64s |
| 11 | D | 15:09:33 | 4.46 | RED | finished in 19.69s |
| 12 | H | 15:10:02 | 7.00 | RED | finished in 19.64s |
| 13 | D | 15:15:56 | 4.47 | RED | finished in 19.97s |
| 14 | H | 15:16:18 | 5.05 | RED | finished in 20.94s |
| 15 | H | 15:16:40 | 5.51 | RED | finished in 20.53s |
| 16 | D | 15:22:21 | 6.28 | RED | finished in 19.91s |
| 17 | H | 15:22:42 | 6.02 | RED | finished in 21.64s |
| 18 | D | 15:28:26 | 6.23 | RED | finished in 21.23s |
| 19 | D | 15:28:48 | 5.61 | RED | finished in 19.81s |
| 20 | H | 15:29:09 | 5.82 | RED | finished in 19.87s |

## (P) The first check's inputs, and mine (TESTED; `P/`)
Only the four path lines of `p.py` and `lib.py` were changed (`P/paths.diff`). S2 is 0, so the lane's executed code is the one judged at `H1`.

| input | `H1` (first verdict) | `H` | under its mutant, now (then) |
|---|---|---|---|
| x8, slowest `status` | 0.039 / 0.034 s | 0.036 s; new port, line | X-8 3.509 s (3.158) |
| item7, port held 2.5 s / 3.5 s | same port; new port and line; IPC 2.65 / 3.2 s | the same; 2.65 / 3.17 s; a SIGTERM during the hold leaves nothing | X-7: the 3.5 s hold keeps the saved port (the same) |
| item1, stuck guard, 3 stops, relay running and zombie | suffix in all, about 5.1 s | the same; relay gone at the reply, the sibling relay alive, 5.07-5.13 s | X-1: no suffix in the 3 zombie cases (the same); Y-2: as `H` |
| item9, two changes | 2 lines / 2 texts | 2 / 2 | X-9 1 / 2 (the same) |

**My input for the `on_tick` call (`P/tick.py`, 15:33:47-15:37:08).** The daemon's `--coagent` is a copy of the program in the test's own folder. The copy is renamed aside and the relay killed by its pid, so the next start fails on the saved port and on port 0 ("cannot restart the relay: relay exited before printing its address"), and the retry clock drives `on_tick`.

| case | `H`, slowest `status`, runs 1 / 2 | Y-1, slowest, runs 1 / 2 (answers held about 3 s) |
|---|---|---|
| program aside 14 s, port free | 0.012 / 0.012 s | 3.069 / 3.089 s (3 and 3) |
| program aside 4 s | 0.009 / 0.024 s | 3.050 / 3.090 s (1 and 1) |
| program back, my listener on the port | 0.109 / 0.105 s | 3.201 / 3.251 s (1 and 1) |

The port results are the same at both; only the hold differs. A user meets this input when the program file is briefly missing (an update replacing it, for example); that example is my reasoning, not a run.

## (A) The app's real-daemon test: LANDING CONDITION, RULED 9 (a) (TESTED 15:42:29-15:47:18; `A/`)
| `end` read in `as_ipc_against_a_real_daemon.rs` | compares | `cmd_end` at `H` | raw answer at `H` | at `D` |
|---|---|---|---|---|
| :62-65, fresh daemon | the whole answer | engine.rs:2540 | `{"ended":false}` | the same |
| :139, live session | the field `ended` | engine.rs:2558 | `{"ended":true}` | the same |
| :224-226, after `invite_code` | the whole answer | engine.rs:2532, :2541-2543 | `{"ended":false,"pairing_ended":true}` | `{"ended":false}` |

- The app workspace built offline. `H`'s daemon: FAILED at `:226:5`, left `{"ended": false, "pairing_ended": true}`, right `{"ended": false}` (60 s); all rows before it passed. `D`'s daemon: ok (27 s).
- **The change the landing needs** (an `apps/**` file, outside this lane; made by the seat that lands it, the coordinator's ruling (vi)):
  - `:220`, old then new:
    ```
        // n-3: `end` on a waiting code cancels it and answers `ended: false`.
        // n-3: `end` on a waiting code cancels it and answers `ended: false`, `pairing_ended: true`.
    ```
  - `:226`, old then new (as `cargo fmt` lays it out):
    ```
        assert_eq!(ended, serde_json::json!({"ended": false}));

        assert_eq!(
            ended,
            serde_json::json!({"ended": false, "pairing_ended": true})
        );
    ```
  - The exact diff is `A/landing.diff`. With it, in a scratch copy, fmt is clean and the test passes to its end against `H`'s daemon (15:46:25-15:47:18, `A/app_landing.log`).
- No other `end` read needs it. `sv_seal_mark_per_session.rs:157-159` compares only `ok`; the app's own code (`session.rs:125`) reads only `ended == true`.

## (W) The words: no N5; two Minors, both the coordinator's words
Read against the code and the runs above. Absolute words in the added lines: "every failure at the same assertion" (the first check's figures), "every status", "every try", "reads only waiting", "holds … only", "None is plantable": judged in their rows.

| # | sentence, verbatim | evidence | judgement |
|---|---|---|---|
| engine.rs:3083-3084 | Design 06's text is logged once per change (the flag clears on a successful attach and at a Down of another cause); the reconnect rule itself is unchanged. | engine.rs:3061 and :3087; item9 at H 2 lines / 2 texts | true |
| DAEMON.md 1 | `dl1` also holds a relay that had already exited while its guard was stopped (a zombie of that guard): its pid is still signalled before the guard is killed, and the stop line ends "; its relay was stopped by pid". | relay_child.rs:433-446; item1 zombie rows. `dl1` sees the suffix (the decision), not the moment of the signal: Y-2 survives | true of the code; Note: `dl1` does not hold the order of the signal |
| DAEMON.md 2a | While the tries run the daemon answers no request (the restore comes before it answers). | item7: IPC ready after 2.65 s and 3.17 s | true |
| DAEMON.md 2b | `dl7`: the port held until 3.75 s after the first failed try → a new port and the line; a relay child that exits in a session while another listener holds its port → one try, a new port and the line, and each `status` meanwhile answered within 2 s. | (T1); x8 at H 0.036 s. "one try" is the code (engine.rs:3502, :1095); the test counts no tries, so any retry shorter than about 2 s passes it | true; Note on "one try" |
| DAEMON.md 3 | A Down of another cause in between (the host down, the guest's attempts refused) ends a change: a second change after it logs the line and design 06's text once more (`dl9`: two changes, two lines and two texts). | engine.rs:3085-3100; item9 | true |
| BACKLOG (a) | - [ ] The red control row F-F (seal_without_place) misses its break at the base too (the independent check's counts) / Where: as the entry "The red control row F-F (seal_without_place) can miss its break under load" / Symptom: the independent check ran the row's own two commands 20 times at lane DAEMON-LEFTOVERS's checked head and 20 times at its base (d3f9f3f), interleaved, each from its own target: green (the break missed) 3 of 20 at the head and 1 of 20 at the base, and 1 of 5 more runs at the head from a second target; every failure at the same assertion. One-sided Fisher exact test of a higher green rate at the head: p = 0.30, so the head's rate is not shown higher. The earlier entry's "0 at the base" is replaced by these counts: the row is flaky at both trees and predates that lane. / Why deferred: recovery_repro.rs and recovery.rs belong to the next daemon lane that holds recovery.rs; the check's fix: make the V12/R4 recovery test deterministic, or count it under an explicit repeat rule / Discovered: 2026-12-12, the independent check of lane DAEMON-LEFTOVERS | figures (3 of 20, 1 of 20, 1 of 5, p = 0.30) are the first verdict's; my series 0 of 10 and 0 of 10 does not contradict "flaky at both trees" | true |
| BACKLOG (b) | - [ ] Three mutants of lane DAEMON-LEFTOVERS's code that its tests do not hold (judged Minor by the independent check) / Where: crates/coagent-daemon/src/relay_child.rs (the stop arm), crates/coagent-daemon/src/engine.rs (the end of drive) / Symptom: (1) no wait for the relay's exit after the guard's death: a killed relay was gone before every reply the check read, so only a reply under load could come before the exit; (2) the relay signalled at every stop, not only after a killed guard: the same as the built code except when a pid is reused; (3) the "confirming" latch set on connected instead of on the proven channel: no read in 400 and more showed "confirming" with connected true, so no outcome moved. None is plantable or measurable as a test today. / Why deferred: no test can show (2) (a pid reuse) or (3) (no input found); (1) is timing only / Discovered: 2026-12-12, the independent check of lane DAEMON-LEFTOVERS | rests on the first verdict's X-2, X-3, X-10 (not re-run here). "None is plantable or measurable as a test today" is wider than any test of it: what is shown is that the first check found none | wider: Minor, the coordinator's words |
| BACKLOG (c) | - [ ] Three sentences of the daemon's code say more or less than it does / Where: crates/coagent-daemon/src/relay_child.rs (the stop line's suffix; the doc of kill_pid); crates/coagent-daemon/src/engine.rs (cmd_end's comment on the no-session answer) / Symptom: (1) for a relay that had already exited (a zombie of its stopped guard) the stop line ends "its relay was stopped by pid", which is true of the signal sent, not of a running relay; (2) kill_pid's doc says it is used only when the guard has died; it is now also used while a stuck guard lives; (3) the comment says the installed app compares the no-session answer {"ended": false}; the app's own code reads only ended == true (apps/desktop/src-tauri/src/service/session.rs:125); the whole answer is compared by the app's real-daemon test (apps/desktop/src-tauri/tests/as_ipc_against_a_real_daemon.rs, the fresh daemon's end), which is a test of the app, not the installed app. / Why deferred: words only; (2) is outside the functions lane DAEMON-LEFTOVERS may edit; a later words round / Discovered: 2026-12-12, the independent check of lane DAEMON-LEFTOVERS | (1) my item1 zombie rows; (2) relay_child.rs:488-489 against :437-439; (3) session.rs:125 reads ended == true only, and the app test compares the whole answer at :62-65 | true |
| BACKLOG (d) | - [ ] A new pairing is accepted while an ended session exists, and end then answers both new fields (the owner's) / Where: crates/coagent-daemon/src/engine.rs (invite, invite_code, cmd_end) / Symptom: with an ended session kept, a new invite or invite_code is accepted (the pairing reads waiting and a line or code comes back), before lane DAEMON-LEFTOVERS and after it; end then answers {"already_ended": true, "ended": true, "pairing_ended": true}. Whether a new pairing should be refused while an ended session exists is the owner's to rule; nothing was built. / Why deferred: the owner's ruling / Discovered: 2026-12-12, the independent check of lane DAEMON-LEFTOVERS | the first verdict's probe (its finding 7); not re-run | true on that record |
| BACKLOG (e) | - [ ] After end with the other side never proven, pairing.state stays "confirming" (the owner's) / Where: crates/coagent-daemon/src/engine.rs (the status pairing map) / Symptom: in both roles, an end before the other side proved itself on the session channel leaves pairing.state "confirming" for the rest of the daemon's life; whether it should read "failed" is the owner's to rule; nothing was built. The installed app reads only "waiting" from this field. / Why deferred: the owner's ruling / Discovered: 2026-12-11, lane DAEMON-LEFTOVERS; confirmed in both roles 2026-12-12 by the independent check | the first verdict's (P) in both roles; "reads only waiting": views.rs:58 at H | true |
| BACKLOG (f) | - [ ] Four daemon tests are held by mutants applied by hand, not by red-control rows / Where: crates/coagent-daemon/tests/dl_saved_port.rs (the two dl7 tests added in the fix round), dl_orphan.rs (dl1_stuck_guard_with_an_exited_relay_…), dl_cert_line.rs (dl9_a_second_change_…); scripts/red-controls-daemon.sh / Symptom: each was shown RED under the independent check's own mutant (X-8, X-7, X-1, X-9), applied by hand in a scratch tree, and green without it; no red variant and no row in the red script names them, so a WHOLE run of the red script does not show their reds. / Why deferred: the coordinator's ruling: a variant would edit the lines the mutants are applied to by text, and add product code / Discovered: 2026-12-12, the fix round of lane DAEMON-LEFTOVERS | my (M): each red on the named line under its mutant; no row names them (row count by program) | true |
| BACKLOG (g) | - [ ] No test holds the single try of the relay child's restart on its retry clock (on_tick) / Where: crates/coagent-daemon/src/engine.rs (on_tick, the ensure_own_relay(false) call) / Symptom: the new dl7 test of a relay child that exits in a session holds the on_relay_exited call only; a mutant that gives the on_tick call alone the 3 s retry survives it. Reaching that call needs a failed start on port 0, which no test plants today. / Why deferred: no input found to plant a failed start on port 0 / Discovered: 2026-12-12, the fix round of lane DAEMON-LEFTOVERS | "a mutant that gives the on_tick call alone the 3 s retry survives it": my Y-1. "which no test plants today": true. "no input found to plant a failed start on port 0": true of the round's search, overtaken by my probe, which is such an input | true when written; must be replaced (Note) |
| BACKLOG (h) | - [ ] The app's real-daemon test expects end on a waiting code invitation to answer exactly {"ended": false}; the daemon now adds "pairing_ended": true / Where: apps/desktop/src-tauri/tests/as_ipc_against_a_real_daemon.rs (case n-3, :220-226); crates/coagent-daemon/src/engine.rs (cmd_end); crates/coagent-daemon/tests/dl_end_status.rs (:69-74) / Symptom: lane LINK-UI's case n-3 compares the whole answer of end after invite_code with {"ended": false}; since lane DAEMON-LEFTOVERS the daemon answers {"ended": false, "pairing_ended": true} to that input, as the coordinator's ruling R4 orders and dl3 asserts. Read from both files after main was taken in; the app test (it needs COAGENT_TEST_BIN_DIR and COAGENT_TEST_SCRATCH) was not run. / Why deferred: apps/** is outside lane DAEMON-LEFTOVERS; the coordinator's ruling / Discovered: 2026-12-12, at the merge of main into lane DAEMON-LEFTOVERS | my (A): the test was run now and is red at :226 | true; its last clause ("was not run") is overtaken |
| dl_saved_port.rs, ps_state | `ps`'s state for `pid` (`Z…` for a zombie); empty when there is no such process. | read against the code at H | true |
| dl_saved_port.rs, dl7_a_relay_child_restart_on_a_busy_port_tries_once_and_status_stays_answered | Item 7's scope (the coordinator's ruling R7; `ensure_own_relay`'s doc: "The relay child's later restarts (`on_tick`, `on_relay_exited`) keep their single try"). A relay child that exits in a session while another listener holds its port is started again with one try on that port, then on a new port, and the engine is not held meanwhile. The relay is killed while its guard is stopped, so this test holds the port before the daemon can see the exit; then the guard is let go. Pins: every `status` in the 5 s after that answers within 2 s (a retry loop on this path holds the engine about 3 s); afterwards a new port and `relay_moved_line`. | Y-3 and X-8 red at :134; H green | true of on_relay_exited; the quoted rule also names on_tick, which this test does not reach (the NO GO reason) |
| dl_saved_port.rs, const GUARD_SAW_EXIT | The guard's line for a relay that exited (here: a failed start on the busy saved port), as the daemon copies it into its own log (`relay_child.rs`: guard stderr lines are copied with `relay\| `). | read against the code at H | true |
| dl_saved_port.rs, restart_with_port_held_after_first_failure | As `restart_with_port_held`, but the listener is dropped `after_ms` after the daemon's FIRST failed try on the saved port (the first new `GUARD_SAW_EXIT` line of its log), not after its spawn. | read against the code at H | true |
| dl_saved_port.rs, dl7_a_saved_port_busy_past_3_s_after_the_first_failure_gives_a_new_port | Item 7's window (the coordinator's ruling R7; `ensure_own_relay`: "no new try starting later than 3 s after that first failure"). The saved port is busy until 3.75 s after the first failed try: every try of the window finds it busy, so a new port and the line. A window wider than 3.75 s would take the saved port back. | X-7 red at :205. "A window wider than 3.75 s would take the saved port back" needs a try to start between the release and the window's end | the last sentence is wider (a window of 3.8 s may not): Minor, the coordinator's words |
| dl_orphan.rs, ps_state | `ps`'s state for `pid` (`Z…` for a zombie); empty when there is no such process. | read against the code at H | true |
| dl_orphan.rs, dl1_stuck_guard_with_an_exited_relay_signals_it_before_the_guard_is_killed | Item 1's order (the coordinator's ruling R2, and its ruling after the second read: "the relay is stopped BEFORE the guard"; `relay_child.rs`'s stop arm decides `relay_stopped` and signals the relay while the guard still lives, then kills the guard). A relay that exited while its guard was stopped is that guard's zombie: `/bin/kill -0` still answers for it, so it is signalled and the stop line ends "; its relay was stopped by pid". Signalled after the guard's death, it would be reaped by then and the line would have no suffix. | X-1 red 3 of 3 at :198; Y-2 green | holds the decision, not the signal: Major M-1 |
| dl_cert_line.rs, dl9_a_second_change_after_refused_attempts_is_logged_again | Item 9 across two changes (the coordinator's ruling R9; `engine.rs` `on_link`'s `Down` arm: the per-attempt line is held back only while `relay_identity_changed` is already set, and a Down of another cause clears that flag, as it does for design 06's text). The host changes its certificate, is then down while the guest's attempts are refused, and changes it again: two lines and two texts. | X-9 red at :119 | true |

**The landing words (the lane's "Closing (g)"), against my runs:**
| # | judgement | what I would sign now |
|---|---|---|
| (i) | true: item1, six stopped-guard cases; the limit stands | as written, with its limit |
| (ii) | partly: `dl6` passes at `H`, but I did not re-measure the times; the lane's own older runs at the base also show 8.2 and 12.5 s, so "before it took 40 seconds to over a minute" is wider than the record | "After a relay outage, the two sides link again in about 5 to 17 seconds on our test (at most about 25), where before it often took 40 seconds to over a minute." |
| (iii) | true, the figure slightly low: 3.17 s measured here, 3.26 s in the first check | "…if the old address frees within 3 seconds; meanwhile the daemon answers nothing for up to a little over 3 seconds" |
| (iv) | true of the installed app's own code; not of the app's test until (A)'s change is made | as written |
| (v) | true: `dl11a`, `dl11b`, `dl11c` green and their red rows red; "keeps saying confirming after `end`" rests on the first check | as written |

## (G) Merge readiness: CONFLICT, a Major for the coordinator's merge-in (TESTED 15:45:22-15:46:30; `G/`)
- `MG` = 7034b233cfd781eec5802c97550e67fd95d0bacb: `M` is its ancestor, `H` is not. `M..MG` is 9 paths (lane SCANNER-WIRE): `BACKLOG.md`, `Cargo.lock`, `crates/coagent-daemon/{Cargo.toml, build.rs, src/gate.rs, tests/sw_scan.rs}`, `docs/DAEMON.md`, `docs/SCANNER.md`, `scripts/red-controls-daemon.sh`. Nothing under `apps/`.
- Scratch repository, no remote; its three tree ids equal the repository's. Expected beforehand: `BACKLOG.md` conflicts; `build.rs` and the red script may.
- **Result:** conflicts in `BACKLOG.md` and in `scripts/red-controls-daemon.sh` (one hunk: the lane's comment and 11 rows against SCANNER-WIRE's comment and 9 rows, both appended before the closing `)`). `build.rs` and `DAEMON.md` merge by themselves. Both hunks are in `G/` as hex.
- The brief allows a resolution only when `BACKLOG.md` is the one conflict, so I resolved and built nothing. By reading, both sides of the script are kept (228 + 9 = 237 rows); that is unrun.

## (N) Names: no finding (TESTED 12:10; `names.out`)
310 added lines (lines beginning `+` after a hunk header of `git diff -U0`) and the three first-parent messages; 69 needles in four spellings, and the id shapes. Three hits in added lines, all the ordinary English word for a doc comment (also a generic folder name): not a name. Only the tool's trailer in the messages. Both planted controls fired.

## Every run
"Wrapper exit" is my wrapper's; the steps' own exits are in the cells above.

| run | kind | start | end | s | wrapper exit | load reads | |
|---|---|---|---|---|---|---|---|
| blind_build_h | heavy | 12:02:00 | 12:02:21 | 21 | 0 | 5.78 / 5.00 |  |
| suite_h | heavy | 12:17:28 | 12:51:54 | 2066 | 0 | 6.44 / 6.10 |  |
| h1_norun | heavy | 12:52:18 | 12:52:37 | 19 | 0 | 7.90 / 7.12 |  |
| h1_list | light | 12:52:38 | 12:52:43 | 5 | 0 | 9.14 / - |  |
| x8_bins | heavy | 12:58:03 | 12:58:14 | 11 | 0 | 5.03 / 4.86 |  |
| x8_test | heavy | 12:58:34 | 13:01:49 | 195 | 0 | 6.17 / 5.58 |  |
| x7_bins | heavy | 13:02:09 | 13:02:19 | 10 | 0 | 6.50 / 5.95 |  |
| x7_test | heavy | 13:02:39 | 13:06:09 | 210 | 0 | 7.38 / 6.21 |  |
| x1_bins | heavy | 13:06:30 | 13:06:41 | 11 | 0 | 7.90 / 6.86 |  |
| x1_test | heavy | 13:12:01 | 13:15:31 | 210 | 0 | 6.87 / 6.14 |  |
| P_h_x8 | light | 13:15:35 | 13:15:42 | 7 | 0 | 6.12 / - | VOID (my overlap) |
| x1_test2 | light | 13:15:31 | 13:15:42 | 11 | 0 | 6.12 / - | VOID (my overlap) |
| x1_test3 | light | 13:15:43 | 13:15:57 | 14 | 0 | 6.18 / - | VOID (my overlap) |
| P_h_item7 | light | 13:15:43 | 13:15:56 | 13 | 0 | 6.18 / - | VOID (my overlap) |
| clippy_again | heavy | 13:15:55 | 13:16:13 | 18 | 0 | 6.12 / 5.54 | VOID (my overlap) |
| x1_test2 | light | 13:17:45 | 13:21:11 | 206 | 0 | 4.12 / - |  |
| x1_test3 | light | 13:21:11 | 13:24:35 | 204 | 0 | 5.43 / - |  |
| x9_bins | heavy | 13:29:55 | 13:30:16 | 21 | 0 | 7.83 / 7.24 |  |
| x9_test | heavy | 13:40:36 | 13:44:39 | 243 | 0 | 7.60 / 6.84 |  |
| y1_bins | heavy | 13:44:59 | 13:45:26 | 27 | 0 | 7.32 / 6.78 |  |
| y1_test | heavy | 13:55:46 | 13:59:05 | 199 | 0 | 6.25 / 6.36 |  |
| y2_bins | heavy | 13:59:25 | 13:59:45 | 20 | 0 | 5.83 / 6.31 |  |
| y2_test | heavy | 14:05:05 | 14:08:21 | 196 | 0 | 7.30 / 7.68 |  |
| y3_bins | heavy | 14:13:41 | 14:14:30 | 49 | 0 | 5.10 / 4.79 |  |
| y3_test | heavy | 14:14:51 | 14:18:26 | 215 | 0 | 5.96 / 5.82 |  |
| R1_red_subset | heavy | 14:18:47 | 15:01:50 | 2583 | 0 | 5.45 / 5.40 |  |
| R2_stop_leaves_relay | heavy | 15:02:10 | 15:02:45 | 35 | 0 | 5.00 / 4.45 |  |
| R2_saved_port_once | heavy | 15:03:05 | 15:03:22 | 17 | 0 | 5.02 / 4.64 |  |
| R2_identity_line_every_attempt | heavy | 15:03:42 | 15:04:49 | 67 | 0 | 4.42 / 4.23 |  |
| P_h_x8 | light | 15:29:30 | 15:29:36 | 6 | 0 | 5.64 / - |  |
| P_h_item7 | light | 15:29:36 | 15:29:49 | 13 | 0 | 6.23 / - |  |
| P_h_item1 | light | 15:29:50 | 15:30:28 | 38 | 0 | 5.81 / - |  |
| P_h_item9 | light | 15:30:28 | 15:31:30 | 62 | 0 | 6.14 / - |  |
| P_x8_x8 | light | 15:31:37 | 15:31:47 | 11 | 0 | 10.92 / - |  |
| P_x7_item7 | light | 15:31:47 | 15:32:06 | 19 | 0 | 13.48 / - |  |
| P_x1_item1 | light | 15:32:06 | 15:32:48 | 42 | 0 | 13.44 / - |  |
| P_x9_item9 | light | 15:32:49 | 15:33:47 | 58 | 0 | 13.27 / - |  |
| P_tick_h1 | light | 15:33:47 | 15:34:34 | 47 | 0 | 10.79 / - |  |
| P_tick_y11 | light | 15:34:34 | 15:35:30 | 56 | 0 | 6.29 / - |  |
| P_tick_h2 | light | 15:35:30 | 15:36:18 | 48 | 0 | 4.88 / - |  |
| P_tick_y12 | light | 15:36:18 | 15:37:08 | 50 | 0 | 3.66 / - |  |
| td_bins | heavy | 15:42:29 | 15:42:40 | 11 | 0 | 4.36 / 4.09 |  |
| A_raw_h | light | 15:42:40 | 15:42:41 | 1 | 0 | 5.78 / - |  |
| A_raw_d | light | 15:42:41 | 15:42:43 | 2 | 0 | 5.78 / - |  |
| A_app_h | heavy | 15:43:03 | 15:44:03 | 60 | 0 | 5.64 / 5.10 |  |
| A_app_d | light | 15:44:03 | 15:44:30 | 27 | 0 | 9.36 / - |  |
| clippy_again | heavy | 15:44:51 | 15:45:01 | 10 | 0 | 7.08 / 6.10 |  |
| P_y2_item1 | light | 15:45:25 | 15:46:05 | 40 | 0 | 5.89 / - |  |
| A_landing | heavy | 15:46:25 | 15:47:18 | 53 | 0 | 5.58 / 5.57 |  |

**VOID and my own faults.** (1) 13:15:31-13:17:10: my three queues overlapped, because the `pgrep` each waited on failed; seven runs (x1_test2, x1_test3, P_h_x8, P_h_item7, P_h_item1, clippy_again, R1_red_subset) are VOID (P_h_item1 and R1_red_subset were stopped before they wrote a row in the table above) and were made again alone from a fresh start. My clean-up then stopped only processes of my own. (2) The suite's clippy step (see (T1)). (3) After a context compaction I wrote some STATUS entries before re-reading the brief and its companions; I re-read them afterwards and nothing had to change. (4) The app build wrote its generated `gen` folder into `Q/h/apps`, after every daemon run there. **STOPs: none.**

## The first check's findings
| finding | `<a6>` asked | my runs | state |
|---|---|---|---|
| N2-1, X-8 | a test of the relay child's restart | red at :134 (3.147 s); `H` 0.036 s, mutant 3.509 s | CLOSED for the mutant as applied; its `on_tick` half alone is this check's NO GO reason |
| N2-2, X-7 | a test timed from the first failed try | red at :205; a 3.5 s hold gives a new port at `H`, the old one under the mutant | CLOSED |
| X-1 (over the cap) | a test with an exited relay | red at :198, 3 of 3 | CLOSED (see Major M-1) |
| X-9 (over the cap) | a test of two changes | red at :119; 2 / 2 at `H`, 1 / 2 under the mutant | CLOSED |
| F-F flaky (Major) | a BACKLOG entry and a series | 0 of 10 and 0 of 10 not red | OUT OF THE ROUND, carried |
| Minors X-2, X-3, X-10 | a BACKLOG entry | entry read | OUT OF THE ROUND, carried |
| Note: the SIGTERM stop without a row | one row | RED at :131 | CLOSED |
| Note: the `Down` arm comment | new words | true | CLOSED |
| Notes: the suffix's words, `kill_pid`'s doc, "the installed app compares it" | a BACKLOG entry | entry true | recorded, carried |
| Note: "confirming" after `end`; the first check's combined `end` state | BACKLOG, the owner's | entries read | recorded, open for the owner |
| Note: IPC silent about 3 s at a restore | a sentence | true, 2.65 / 3.17 s | CLOSED |
| Notes: `5f1b881`'s message; the :2196 figures | left out | not looked at | OUT OF THE ROUND |

## The AFTER-BLIND's points
- **(a) The four findings.** Closed, as the table above shows.
- **(b) The tick path.** Y-1 survives, and my input moves it, twice in each case: the coordinator's ruling (ii) makes that a NO GO (N2).
- **(c) `main` beside the lane.** With 1d4f136d's crypto, proto, cli and relay changes, the suite, the red subset and the F-F series show no change. With 7034b233 nothing was run.
- **(d) The merge-in.** `X` holds `main` and the lane and nothing else.
- **(e) The app's n-3.** Red at `H`, green at `D`; the change above, by the seat that lands the lane.
- **(f) The words.** No claim of protection beyond the code; two Minors.
- **(g) Merge readiness.** Below.

Its suspected weak points: 1 rejected (X-8 and Y-3 red; the port was held each time); 2 rejected (green at `H` in every counted run, red under X-7); 3 rejected (3 of 3 red); 4 rejected (no timeout); 5 confirmed, and worse than supposed (plantable); 6 confirmed as the coordinator's words, true but for "one try" being uncounted; 7 neither (no miss in my series); 8 confirmed.

## Findings against the lane
- **NO GO reason 1, N2. The single try on the retry clock is unguarded: `crates/coagent-daemon/src/engine.rs:3450`.** The lane's own rule (`engine.rs:1069-1070`) says the later restarts keep one try so that the engine is not held at every due retry. Making that one call `true` leaves all six `dl_` files green, and then each due retry holds `status` about 3 s where `H`'s slowest answer is 0.109 s. The lane declared the gap openly, as the order told it to.
  - Reproduce: `HOME=/private/tmp/qdl2-58ef160/home TMPDIR=/private/tmp/qdl2-58ef160/tmpd /usr/bin/python3 -B /private/tmp/qdl2-58ef160/probe/tick.py /private/tmp/qdl2-58ef160/ty1/debug again` (compare with `th/debug`).
  - Fix: see the closed fix list.
- **Major M-1. The moment of the signal is not held: `crates/coagent-daemon/src/relay_child.rs:437-439`** (tests/dl_orphan.rs:172). The new test reads the stop line's suffix, which is the decision. Y-2 moves the signal itself after the guard's death and stays green. No outcome of mine moved; what is at stake is a reused pid. Reproduce: apply `y2.applied.diff` and run the six `dl_` files. Fix in words: either say in the test's doc and BACKLOG that only the decision is held, or make the order visible to a test.
- **Notes.** `dl7_…_tries_once_…` does not count tries: any retry shorter than about 2 s passes. The window test allows about 3 to 3.75 s. The two (R2) cross-effects. The older field doc at `engine.rs:292-293` still says only "cleared by a successful attach".

## Findings against the coordinator
1. **`<a6>` Item 2 and Item 8 (g)** saw the `on_tick` gap and ordered a BACKLOG line with "no input found" where a test could be written. My input needs no edit of `tests/common`: `Run::daemon` adds its extra arguments after its own `--coagent`, and `main.rs:174` keeps the last one given.
2. **`<a6>` departure 11:** the four new tests have no red row, so a whole run of the red script cannot show them failing.
3. **n-3:** `<a6>` left it to the landing. The lane lands with a red app test unless the landing order carries (A)'s change.
4. **Dictated words (two Minors):** "A window wider than 3.75 s would take the saved port back" (dl_saved_port.rs, the window test's doc) is true only if a try starts in the gap; "None is plantable or measurable as a test today" (BACKLOG (b)) is wider than the search behind it. Landing sentences (ii) and (iii) need the small changes above.
5. **This brief's clippy rule** cannot be met from an empty cache: for a package with a `build.rs`, cargo prints `Compiling`, and the `Checking` line only on a later command. I ran `--lib` first, then `--all-targets`.
6. **This brief's hex literal** `od -A x -t x1z` fails on this machine ("unrecognised format character"); corrected once to `od -A x -t x1`.
7. **This brief's (G) step 5** leaves the merged tree untested for any conflict outside `BACKLOG.md`, although two daemon lanes appending red rows at the same place always conflict there.
8. The F-F rule fixed in the brief instead of the blind list: no objection; it left me no choice to make after seeing results.

## Merge readiness (resting on `main` 7034b233cfd781eec5802c97550e67fd95d0bacb)
Not ready. Needed, in order: the fix below; a second merge-in of `main`, keeping both sides of `BACKLOG.md` and of the red script; the daemon suite and the red rows on that tree; and the **landing condition**: the app test's `:220` and `:226` changed as (A) says, in the same landing.

## Closed fix list
1. **N2, `crates/coagent-daemon/src/engine.rs:3450`.** One new `dl_` test, no product change. Start the host with `--coagent` pointing at a copy of the program in the run's own folder; pair; rename the copy aside; kill the relay by its pid; read `status` for about 14 s and assert that none is held 2 s or more; put the copy back and assert that the relay runs again. It must be green at the head and red on the `status` assertion under Y-1 (`y1.applied.diff`: only `on_tick`'s call made `true`). Then bring the BACKLOG entry "No test holds the single try … (on_tick)" up to date by an appended line.

Nothing else blocks. M-1 and the two Minors can go in the same round or in BACKLOG, as the coordinator rules.

## For the owner, in plain words
**What changes once this lands**
- If CoAgent has to force-stop the helper that guards its own relay, it now stops that relay too, instead of leaving it running.
- After a relay outage the two sides should find each other again within seconds, not up to a minute or more. The exact times come from the earlier check; I did not time them again.
- If CoAgent restarts right after a crash, it keeps its old address when that frees within 3 seconds, so the other side needs no new line. During that wait it answers nothing, for a little over 3 seconds at most in our tests.
- When a link forms, CoAgent now says "confirming" until the other side has proven itself, then "done". The app does not show this word yet.

**Why it is not going in today.** I found no fault in how it behaves. One promise, that CoAgent stays responsive while it keeps retrying its relay, has no automatic test, so a later change could break it without anyone noticing. One more test closes that.

**Still not protected.** The relay the app itself starts can still outlive an app that was force-quit. After you end a link before the other side proved itself, it keeps saying "confirming"; whether that should read "failed" is yours to decide, and so is whether a new pairing should be refused while an ended one is still kept.

**What nobody has seen.** This on Windows, across a real network, or in the app's own window.

## What was NOT checked
- The app's own session relay; Windows; the desktop app run as an app; a relay across a real network; a pid reuse.
- The lane beside `main` 7034b233 (conflict; nothing built), and anything landing after 15:45:25.
- What `<a6>` left out of the round: `5f1b881`'s message, the :2196 figures, the first check's LOOSE and UNSHOWN figures. X-2, X-3 and X-10 were not re-run.
- The relink times of landing sentence (ii), and "confirming" after `end`: the first check's figures, not mine.
- The other 211 red rows; F-F above load 7.93; the differential (S2 is 0).
- No cell or step was cut under RULED 1.

## What `Q` holds
`/private/tmp/qdl2-58ef160`, 9.5 GB (`du -sh`): trees, targets, probes, logs, the scratch merge, voided outputs in `Q/void`. Its `tools/tmp/` holds key files the daemons made; nothing but logs I had read was copied from there. A restart empties `/private/tmp`: the logs, diffs, probes and tables are in the evidence folder, so no result needs a re-run to be read, but the trees, the mutants' binaries and the full row logs would have to be made again to repeat one.

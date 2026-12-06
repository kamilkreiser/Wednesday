VERDICT: GO WITH NOTES — head 33b6c12a6f381f27a660978216197a40717cb49d

**Seat:** QA-DAEMON-SERVICE (Opus), 2026-12-06. Brief: `2026-12-06_coagent_QA-DAEMON-SERVICE_check_brief.md` (RULED). Q = `/private/tmp/qa-ds-44f38e`. Every table in full: `coagent/5_Project_History/STATUS_QA_DAEMON_SERVICE.md`. Evidence: `gate_daemon_service_tests/` beside this file (1.1 MB: X records and comparisons, I/T records, D comparisons, M/R/W logs, sources).

## BLUF
- **`shutdown` stops the daemon exactly as SIGTERM does, and keeps the session and the log.** I ran ten closed scenarios, each under SIGTERM, under `shutdown`, and a second time under SIGTERM as a calibration. Outside the two allowed items, the runs differed only in kinds the SIGTERM-vs-SIGTERM calibration also shows (a key-exchange race and millisecond timings). The session was kept and the peer was never told it ended. The audit log was opened on restart, never created or sealed. Relay and guard were dead 2 s after the stop. The unread message survived once, with no duplicate. The hook blocked while the daemon was stopped, and the taint survived the restart. A failing disk did not refuse the stop. 50 of 50 replies arrived.
- **`never` leaves every number's meaning as it was.** Twenty values plus "absent", base against head: 0 differences outside `never` and the reworded refusal. `never` was alive at 10 s with no client, then stopped on SIGTERM with exit 0.
- **Nothing else changed.** Scope is inside the owned list; 17 protected hashes and 5 tree ids are equal; BACKLOG is a byte prefix; tests went 350 → 357 with none gone. The lane's differential, re-run with my seed, gave 0 outside the allowed class. The Windows type-check passes, and its control fails. M-1, M-2, M-3, M-4 and M-6 are each red on their own assertion. The red run's three rows went red, and the final clean run is green: 360 passed, 0 failed.
- **The lane's words are true, with two Minor over-wide phrasings and some Notes.** No sentence claims a PC run, and no sentence says the stop seals or ends anything.

## Section 0 facts (all agreed; no STOP Q1)
- `ls-remote`: daemon-service `33b6c12a6f381f27a660978216197a40717cb49d`, main `740903aebd9d0d8fe98dd08911f953236abc2cea` (not moved). `merge-base --is-ancestor` exit 0; no merge commit between.
- The lane STATUS ends with the head SHA, then `READY FOR QA DAEMON-SERVICE`.
- numstat: BACKLOG 10/0, build.rs 4/0, engine.rs 22/1, ipc.rs 17/2, main.rs 25/11, tests/ds_service.rs 400/0, DAEMON.md 11/3, red script 5/0.

## BLIND LIST and the two comparison lists
- The blind list (BL-1 to BL-15, all seven required areas) and my X cell rules were written to STATUS at 12:5x, before any lane answer was read.
- **Lane items I did not have:**
  - near-name refusals (`shutdown_now`, ` shutdown`, `stop`, args `"now"`/`1`);
  - ctl's exit 3 on a refusal;
  - `-1` and `1.5` refused;
  - no data folder made for a refused value;
  - the 20-round socket check;
  - the base-vs-head differential.
- **My items the lane did not test (each now TESTED in (X)/(I)):**
  - relay and guard death after a `shutdown` of the convener;
  - gate and hook while stopped, and the taint after restart;
  - the unread inbox across a restart;
  - the lock file, and the second start compared with SIGTERM's;
  - files on disk under a failing save, compared with SIGTERM's;
  - two `shutdown` requests at once;
  - `never` beyond 4 s;
  - the within-head shutdown-vs-SIGTERM comparison as a whole.

## (H) Scope — TESTED
- `diff --name-only` gives 8 paths, all owned. Control: 3ab8f12..740903a gives 11 paths outside the list.
- engine.rs hunks: the `run` doc line and two hunks inside `on_ipc` only.
- 17 protected sha256 at head: 0 differ. Control: a missing path is refused, not hashed.
- 5 tree ids equal.
- BACKLOG: 380 855 bytes at base, a byte prefix of 382 587 at head. Control: one flipped byte is reported.
- No added `unsafe`; no Cargo.toml or Cargo.lock in the diff.
- `--list`: base 350 (40 s), head 357 (38 s). Gone: 0. Added: the 7 `ds_service::ds_*`.

## (X) shutdown against SIGTERM — TESTED (release Q/trh, my harness Q/xh.py, comparer Q/xcmp.py)
**The one mask:** integers of 4+ digits, hex runs of 8+, digit-bearing base64 runs of 16+, date-times, and the run path are masked; the harness's own `t`, `exit_ms` and `method` fields are dropped.
**Allowed:** (a) the `shutdown` reply, which must equal `{"v":1,"id":1,"ok":true,"result":{"stopping":true}}` with ctl exit 0; (b) the stop line. Calibration: a second SIGTERM twin of every scenario (my addition, stated in STATUS before the final runs).

| scen. | secs t/sd/t2 | diffs t-vs-sd | diffs t-vs-t2 | kinds not in calibration | key observations, equal in both twins |
|---|---|---|---|---|---|
| X1 idle | 4/4/4 | 0 | 0 | none | exit 0; socket and lock gone; restart OK |
| X2 invite pending | 4/4/4 | 1 | 0 | none (an ms line) | pairing failed "daemon stopping" as on SIGTERM; relay and guard dead |
| X3 stop convener | 5/6/5 | 15 | 3 | none | relay and guard dead at 2 s; peer `ended:false` before, after the stop and after restart; reconnected after the relay.moved line |
| X4 stop joiner | 6/5/6 | 0 | 0 | none | peer kept the session; the joiner reconnected by itself |
| X5 audit | 6/5/6 | 1 | 1 | none | "created" once; restart "audit log opened (Current; segment 0; …)"; status.audit equal before and after (own_seq 1, seals 0, archive_files 0); then `audit_seal` sealed, archive_files 1 |
| X6 unread | 5/5/5 | 3 | 4 | none | unread 1 → read 1 (possibly_repeated false) → ack removed 1 → read empty |
| X7 gate + tainted | 7/5/6 | 3 | 7 | none | hook `ask` before; while stopped exit 2 with exactly "coagent gate: daemon unreachable or refused - call blocked"; restart "1 tainted session(s) on record"; same decisions |
| X8 waiter | 6/7/7 | 11 | 6 | none | `wait` answered `internal` "daemon stopping", ctl exit 3 |
| X10 failing save | 16/16/16 | 12 | 11 | none | `send` before the stop → `state_not_saved` (the save failed); `shutdown` → `{"stopping":true}`, exit 0; files equal to SIGTERM's; the message came again after restart |
| X9 two at once | 7 | — | — | — | one exit, code 0; reply 1 ok; reply 2 none (ctl exit 1, "no response") |

- The differences that occur, every one classified by program (Q/xclass.py): "relay guard stopped N ms" and "reaped in N ms"; `kk1_seen`; "confirmed by the responder's/peer's first frame"; epoch 1 or 2 after reconnect; `not_connected_since`; `reconnects`; and the joiner's "relay's identity changed" lines while it waits for the moved line.
- None is new against the calibration in any scenario. **No difference is attributable to the stop.**
- X9 probe: in 6 runs the second client got "no response" 5 times and `internal` "daemon stopping" once. A `status` racing a SIGTERM gets "no response" 4 times out of 4. This is the base stop's behaviour.
- N3 requests: `Shutdown`, `shutdown `, `SHUTDOWN`, `stop` → unknown_command; args `{"x":1}`, `[]`, `true` → bad_args; an extra top-level field → malformed; v 2 → unsupported_version. The daemon stayed alive after each. args null and `{}` stop it with exit 0.

## (I) idle values — TESTED (119 s)
- Twenty values plus absent (table in STATUS and `i/table.txt`): ALLOWED 12, i.e. A2 `never` plus A3 ×11 (`18446744073709551616`, ` 5`, `5 `, `-0`, `1e3`, `0x10`, `Never`, `NEVER`, `never `, `nevers`, the empty string). DIFFERENCES 0.
- Idle exits per value: `0` 0.74 s (base) / 0.08 s (head); `1` 1.08/1.08; `2` 2.07/2.07; `+5` and `05` 5.07/5.07.
- `300`, `600`, `18446744073709551615` and absent: alive at 10 s on both, SIGTERM exit 0.

## (T) reply race — TESTED (50 runs, 4 s)
- 50/50: stdout exactly `{"id":1,"ok":true,"result":{"stopping":true},"v":1}`, ctl exit 0, daemon exit 0.
- The daemon exited 50.3 / 52.2 / 53.6 ms (min/median/max) after ctl exited, which matches shutdown()'s 50 ms pause.

## (D) the lane's differential — TESTED (seed 700217382)
- Harness copies: sha256 equal to the drafter's (dsdiff.py `7752d5b0…0eb`, dscmp.py `4a6e26c6…3cc`), cmp-silent beside each side.
- base vs basecal: 0. base vs head: 0 outside the allowed class; A1 26, A2 4, A3 12. Controls R1–R4 and A1 FIRED. Equal to the lane.
- PL-1: 27 (R1 17, R2 6, R3 4). Equal to the lane.
- **Procedure fault, one repeat:** the first PL-2 and PL-3 builds were not rebuilt. `git archive` mtimes plus a reused target made cargo's fingerprint call them fresh, so both ran PL-1's binaries and do not count. The repeat touched each copy's sources and showed `Compiling coagent-daemon` from that copy.
  - PL-2: 1 (R1 `sd_savefail a:sd` → state_not_saved). Equal to the lane.
  - PL-3: 68 (R1 57, R2 3, R3 7, R4 1); the lane had 124. Shown by program: the seed orders the plain cells. The lane's seed put `end` 1st/2nd in `plain_gate`/`plain_audit`; mine put it 29th/27th. The count belongs to the seed, not the plant.

## (R) red controls — TESTED (1796 s, heavy count 0 before)
- 3 rows selected by program.
- DS-1 `shutdown_no_quit` / `ds_shutdown_stops_an_idle_daemon`: RED (as required), "daemon s0 did not exit within 5s after shutdown".
- DS-2 `shutdown_ends_session` / `ds_shutdown_keeps_the_session`: RED (as required), "the peer saw the session end".
- DS-3 `idle_never_is_one_second` / `ds_idle_never_stays`: RED (as required), "stopped within 4 s".
- "final clean run: green (84 test binaries; ignored under rulings: 2)". By program over its `test result:` lines: 360 passed, 0 failed, 2 ignored. final_green.log: sha256 `a9cb3f828a0c14dafbbaa932f2928bb19cfcb9c8b25b8c872afbb0d6ef6e6cb8`, 45 262 bytes.

## (M) mutants — TESTED (Q/tp, one after another)
- **First pass void:** the brief's literal `cargo test … --test ds_service` does not build the workspace programs, so every test panicked at the precondition `tests/common/mod.rs:48` "coagent not built". **Repeat:** `cargo build --workspace --bins --locked`, then the same test (the pair each red row runs).
- M-1 RED, `ds_shutdown_stops_an_idle_daemon` :96 "did not exit within 5s after shutdown".
- M-2 RED, `ds_shutdown_keeps_the_session` :207 "the peer saw the session end".
- M-3 RED, `ds_shutdown_files_nothing` :251 "a file was filed away by the stop", and aw_peer.rs:181 "seal_command is called 3 times outside audit.rs".
- M-4 RED, `ds_idle_never_stays` :368.
- M-5 SURVIVES (expected; PL-2 sees the same edit).
- M-6 RED, :156 "shutdown refused: … internal … daemon stopping".
- The guards DS-1, DS-2 and DS-3 each wrap exactly the line M-1, M-2 and M-4 edit.

## (W) Windows type-check — TESTED
- `cargo xwin check --locked --target x86_64-pc-windows-msvc -p coagent-daemon --lib --bins --test win_rules --test win_datadir --test win_guest` from Q/h, target Q/twin starting empty: **exit 0**, 7.0 s, 114 crates for the Windows target.
- Control (`let _: u32 = "x";` in `fn idle_exit`): exit 101, E0308.
- fmt `--check` exit 0. clippy `-D warnings` exit 0 (only the known rand_core manifest warning, also at base).
- Only outside write: the cache's clang-cl link (allowed).

## (E) the words — READ + by program
The table is in STATUS and `e_table.md`: 33 rows, every added sentence plus the base G7 sentence.
- **False as written: none.**
- **Wider:**
  - docs/DAEMON.md:182, the §3 row's "the state is saved" (also tests/ds_service.rs:6). Under a failing disk the save fails (X10); the same row later names that case. **Minor.**
  - The commit message's "stop it cleanly on both systems". The PC is type-checked only; the same message says "not yet run on Windows" lower down. **Minor.**
  - "same uid only" (:182) and "Any same-user program" (BACKLOG.md:2009) are the Unix rule; on Windows only the daemon's own logon session is admitted. **Note.**
  - The base §2 "every IPC reply is preceded by a forced write" is made less true. **Note** (coordinator's ruling: next words lane).
- Proposed for the next words lane: §3 "the state is saved" → "a final save is attempted (on a failing disk it fails, as on SIGTERM, and the stop still happens)". Swept with `grep -i -E 'state (is )?saved|the state saved'` over docs/DAEMON.md, the BACKLOG tail, the daemon src and ds_service.rs: only :182 and ds_service.rs:6. The rest of the repository was not swept.

## (G) names — TESTED
- Words were given on the command line only: owner names, account, user, host, home, drive/workspace parts, FRIDAY, and the 72 folder names under the !CODING folder; five spellings each.
- 60 graded hits, all generic folder-name words inside ordinary text: `coagent` 31, `ui` (in "quit") 12, `tests` 6, `cli` (in "client") 3, `tmp` 3, `docs` 2, `doc` 2, and `Claude` 1 (the co-author trailer). **0 personal-word hits.** Card ids: 0.
- Controls: the planted line and the planted UTF-16LE binary were both found.

## The drafter's readings
W-1 confirmed (both stops log "link closed: daemon stopping"). W-2 confirmed (X10 files equal). W-3 confirmed (Note). W-4 confirmed (Note). W-5 confirmed. W-6: the lane STATUS times are still wrong at the head; the files date the differential 09:40–09:45, not "~10:20-10:45". Its numstat (+18/-3, +24/-11) is not the commit's (17/2, 25/11). Note. W-7 confirmed (coagent-mcp sends only inbox_read, wait, send, inbox_ack).

## Findings against the lane
- **Minor 1.** `docs/DAEMON.md:182` and `crates/coagent-daemon/tests/ds_service.rs:6`: "the state is saved" is wider than the code.
  - Reproduction: X10 (`python3 -B Q/xh.py Q/trh/release <root> x10 sd`): `send` → `state_not_saved` before the stop.
  - Fix in words: "a final save is attempted; on a failing disk it fails, as on SIGTERM, and the stop still happens".
  - Not a NO GO: the same row names the failing-save case; not N8.
- **Minor 2.** Commit 33b6c12 message, line 3: "stop it cleanly on both systems" claims a capability for the PC that only a type-check supports.
  - Reproduction: `git log -1 --format=%B 33b6c12`.
  - Fix: "on the Mac (the PC: type-checked, not yet run)" in the next words.
  - Not N8: no run is claimed, and the same message says not yet run.
- **Note 1.** docs/DAEMON.md:182 and BACKLOG.md:2009, "same uid only" / "Any same-user program": on Windows only the daemon's logon session (windows.rs:14-19).
- **Note 2.** The base docs/DAEMON.md §2 G7 sentence is made less true by the `shutdown` reply (no write first, never refused).
- **Note 3.** X9: a second `shutdown` racing the first gets no reply line (ctl exit 1). This is the base stop's behaviour: a `status` racing SIGTERM gets the same.
- **Note 4.** The lane's PL-3 count (124) is seed-dependent (68 with seed 700217382).
- **Note 5.** The lane STATUS times disagree with its files, and its Item 2 numstat with its commit (W-6). The Item 0 (6) `df` at "~09:25" follows the first source edit at 09:19:39: either the time or the order is wrong.
- **Note 6.** M-5 survives every test (expected; PL-2 and X10 judge it).
- No NO GO reason (N1–N10): 0.

## Findings against the coordinator's rulings
- Lane brief RULINGS 1–7: confirmed by the runs above. RULING 3's race: 50/50. RULING 5: `0` keeps today's meaning, an exit at the first idle tick (head 0.08 s).
- FOR FRIDAY points 1–11 of this brief, as ruled: confirmed. Point 7 (a lost reply is a NO GO): no loss in 50.
- **CF-1 (this brief, §4 (M)).** The mutant literal `cargo test --locked -p coagent-daemon --test ds_service` cannot show a mutant red on its own assertion: the tests need `cargo build --workspace --bins` first (`tests/common/mod.rs:48`). I added the build (the red rows' own pair). Friday may rule otherwise.
- **CF-2 (§3).** "ONE target reused" for plants and mutants plus `git archive` copies makes cargo skip the rebuild (the edit's mtime is older than the previous copy's outputs). A `touch` of the copy's sources is needed. The brief's "a run counts only if its log shows Compiling coagent-daemon from THAT copy's path" caught it.
- **CF-3 (§4 (X)).** A restarted convener without `--keep-relay-identity` gets a new relay certificate, so the joiner does not reconnect until it is given the `relay.moved` line. The harness hands it over; the scenario text did not say so.
- FC-1–FC-5 of this brief: confirmed as written (FC-1: SIGTERM's stop already sends a close).

## For the owner, in plain words
1. The app can now stop CoAgent's background program with a single request, and on this Mac that stop behaved exactly like today's clean stop in ten situations. Your session stayed open, your audit log was not filed away, and an unread message was still there afterwards (runs X1–X10, 50 of 50 replies received).
2. Setting the idle time to "never" kept an idle background program running for the whole 10 seconds I watched. Every number setting behaved as before (20 settings compared).
3. Nothing was run on the PC: there the new stop is only checked for compile errors, and still needs a real run there.

## What was NOT checked
- Any run on the PC (Windows: type-check only).
- The whole red script (213 rows); only the three DS rows plus the final clean run.
- A real Claude Code session (the hook was fed recorded-shape events; no model run).
- `cargo test -p coagent-hook`; the lane's red-first runs at the base (its "each red at the base" claim is not re-made).
- Remote relays.
- `never` beyond 10 s.
- The limits of each closed set: X1–X10, the 20 idle values, the 9 N3 shapes, 6 mutants, 1 seed.

## Housekeeping
- Q holds 4.1 GB: trees, targets (trb, trh, tb, th, tp, trp, tred, twin), run folders and sources.
- A restart empties `/private/tmp`. Every figure here is quoted, and copies of the records and logs are in `gate_daemon_service_tests/`. A re-check would rebuild and re-run X, I, T, D, M, R and W from those sources and the pushed commit.
- No process of mine is left (`pgrep -fl qa-ds-44f38e` empty).
- Slips (STATUS): a symlink of my own made and removed inside Q; a stray `rm -rf /dev/null` that failed for lack of rights; one `cd`. None touched anything of the project.

From Friday (the coordinator on Kam's laptop), 2026-12-07. READ WHOLE FIRST. You run on Opus. You have no mailbox: you report in `STATUS_PAIR_RESTART.md` in `coagent/5_Project_History/`, updated at least every 20 minutes. After any compaction, re-read this brief and your STATUS whole.

For a NEW seat, PAIR-RESTART, no memory. CoAgent, personal. `<repo>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files`; `<coagent>` = its parent. Single-quote every path; never `cd`. Cites are the drafter's reads at main `c2f59eb` [READ] unless [REASONED]; re-read each at your BASE before you rely on its number.

# The PC remembers a failed pairing code across a restart of its daemon.

## Why
`join_code` (the PC, the joining side: `code_try` is set only there, `engine.rs:2019`) refuses a code whose pairing ran and failed, for 600 s (`:1978-1987`). The record `Engine.dead_codes: Vec<(u32, Instant)>` (`:303-308`) holds the nameplate only, in memory. It is set in `on_mb_data` when a peer's `PakeMsg` arrives, BEFORE `p.pairing.handle` (`:2569-2577`), and cleared only on a link (`on_welcome`, `:2764-2769`). Life `PAIRING_TIMEOUT` (`:74`), monotonic `now()` (`:356-358`); at most 1024, full = all refused (`:100-102`). A restart forgets it: `tests/pc_code.rs:1166-1206`.

## Base, branch, STATUS, stop
- BASE = `git -C '<repo>' ls-remote origin main` at your start, written in STATUS (expected `c2f59eb8d130cb592ea3a9e8f101737b1141abdb`). `git -C '<repo>' worktree add --no-track -b pair-restart '<coagent>/worktrees/pair-restart' BASE` (both free at drafting). Main moves: no merge; Friday orders it.
- `STOP Q<n>`: STATUS's LAST line is `STOP Q<n>: <question>?` and stays last (notes go above it) until Friday's answer arrives as a line at your prompt; meanwhile carry on with what does not depend on it. Last lines of STATUS when done: head sha, then `READY FOR QA PAIR-RESTART`.

## The design (rules)
- D1 `dead-codes.json` in the data folder via the daemon's `DataDir` (`DataDir::open`/`open_windows`, `engine.rs:409-416`, held by `FileStore`, `store.rs:469`): `DataDir::read` (`datadir.rs:203`, Windows `:907`), `write_atomic` (`:356`, `:964`). A `DEAD_CODES_FILE` const and two inherent `FileStore` methods beside `load_relay_identity` (`store.rs:492`), not on the `Store` trait. `datadir.rs` unchanged.
- D2 `{"v":1,"dead":[{"np":<u32>,"until":<unix s>}]}`, `deny_unknown_fields` (as `GateFile`, `gate.rs:213-218`), <= 1024 entries, `np` in 1..=`invite::MAX_CODE_NAMEPLATE`, none twice. NEVER stored: the code, a word, anything from the words, the URL, the pin; only what memory holds today.
- D3 Write at the mark: push in memory first (refused in this life whatever follows), then write the whole live list (passed Instant ends left out), each `until` = `util::unix_now()` + that entry's remaining seconds rounded up (new one + 600; never extended); `unix_now()` = 0 (util.rs:20-25) counts as a failed write, and only then `handle` the frame. A failed write calls `fail_pairing_with(None, WHY)` (`:2492`) before `handle`: no pairing frame follows (the Confirm is made only in `handle`, coagent-crypto pairing.rs:295-307); the mailbox is burned (:2500); `join_code` gets "pairing failed" (:2505). WHY = "the record of this code's try could not be saved" (status `pairing.error`). The log names `dead-codes.json`. [Q-B RULED: abort] This is the OPPOSITE of `Gate::taint` (gate.rs:491-525, write first). Memory first is safe here only because a failed write ends the pairing before `handle`, so no retry can skip the write.
- D4 Write at the clear (link): rewrite without that `np`. A failed write is logged only; the link stands.
- D5 Load once at start, right after `load_session` (`engine.rs:454`). Memory keeps `Instant` ends: a loaded entry gets now + min(until - now_unix, 600 s).
- D6 Expired entries are dropped at load and leave the file at its next write. The file itself is never deleted.
- D7 Unix: 0600 from creation in the 0700 folder (`datadir.rs:19-20`, `:317-335`). Windows: no mode set (`:937-938`); only the profile rule (`:481`). Nothing more established.
- D8 [AWAITS Q-A, an open question to the owner: whether a damaged or unreadable file refuses the start; built as refuse-start] Resting on it: D5's error path with gate.rs's three shapes (:280, :285, :291): "dead-codes.json cannot be read (<e>); refusing to start", "dead-codes.json is unreadable; refusing to start", "dead-codes.json is not valid; refusing to start"; rows 6, 7 and row 8's restart; the row 6/7 tests; DAEMON.md :74-75 and the §2 row; store.rs:6-7; BACKLOG's closing entry. Each code line carries the comment `Q-A`; list every site file:line in STATUS.

## Case table (the load runs at EVERY start on both machines: rows 1, 6, 7 and 13 hold for the Mac's daemon too, so a bad file refuses the Mac's start as well; the marks and refusals are the PC's, the joining side; "code" = a later `join_code` with that nameplate)
| # | World | Outcome | Why safe |
|---|---|---|---|
| 1 | file absent | start; codes run | today's folders |
| 2 | live entry (0 < until-now <= 600) | refused for the rest | the fix |
| 3 | until <= now (expired, or clock moved forward while down) | dropped; runs | limit: who sets the clock (stated) |
| 4 | until > now+600 (clock back, or edited) | refused 600 s from start | a code lives <= 600 s from that answer |
| 5 | clock moves while running | no effect | monotonic in memory |
| 6 | read error (symlink, folder, unix owner/mode, over cap, I/O) | start refused, file named | as `gate.json` (`gate.rs:276-295`) |
| 7 | corrupt (not JSON, `v`!=1, unknown field, >1024, `np` out of range or twice), or `v` from a newer build | start refused | same |
| 8 | write fails at the mark (disk full, read-only) | aborted before `handle`; refused this life; after a restart with the fault gone, runs (folder still there: row 6) | nothing more sent [REASONED] |
| 9 | write fails at the clear | linked; entry stays | refused longer, never shorter |
| 10 | SIGKILL after the write | refused after restart | the fix |
| 11 | killed between arrival and write | no record; nothing more sent | [REASONED] |
| 12 | 1024 live entries | all refused | as `:100-102` |
| 13 | stale `.dead-codes.json.<r>.tmp` | ignored | as every state file |
| 14 | linked, then restart | as before | cleared |
| 15 | two codes live, one links | the clear keeps the other; after a restart the other is still refused | the clear removes that `np` only |
| 16 | killed after the write, before `handle` | refused after the restart, though no guess ran | the safe side [REASONED] |

## Tests (red first: write them, run them on BASE's code, quote the failures in STATUS, then code)
- In `tests/pc_code.rs` (`#![cfg(unix)]`; daemons by `common::Run`, `run.stop` = SIGTERM, `run.crash` = SIGKILL, `run.start`, `tests/common/mod.rs:194-254`). Rename `pc_dead_code_known_residual_restart_forgets` to `pc_dead_code_refused_after_a_restart` and invert it: after `stop`/`start` the same code is refused DEAD and the impostor sees no new connection (as `:1155-1159`), and `run.pid(b)` after `start` differs from before `stop` (common/mod.rs:226-228). The same with `crash` (row 10).
- Rows 2-4, 6, 7, 12: stop, write the file (0600) or the fault, start; a refused start by a copy of the private helper `start_expecting_exit` (`tests/recovery_repro.rs:994-1025`). Row 8: a folder at the file's name while running (as `p1p_taint_persists.rs:146`); assert "pairing failed", status error WHY, no impostor event after its own pake, the code refused DEAD; then stop, remove the folder, start: the code runs; row 9 [REASONED] in STATUS (the mark's write precedes the link in the same pairing, engine.rs:2572-2575, :2765-2767), plus a store.rs unit test that the clear keeps every other entry; row 14: in `pc_dead_code_linked_code_as_before`, after the two `end`s, `run.stop(b); run.start(b);` then the same `refused(&j, "invite_refused", CODE_REFUSED)`, and the file holds no entry. Row 15: in `pc_dead_code_refused_after_a_failed_guess`, after the second code links (`:1011-1014`), `end` on both, `run.stop(b); run.start(b);`, then the first code is refused DEAD (mutant: the clear writes an empty list). Rows 5, 11, 13, 16 [REASONED] in STATUS.
- In `pc_dead_code_refused_after_a_failed_guess`, with the code's joined forms built as in `pc_code_never_on_disk_or_in_a_log` (`:776-783`), `scan_dir(&db, &joined, &mut hits)` (`:742`) finds nothing while `dead-codes.json` holds the entry.
- Unit tests in `store.rs`: decode and clamp (rows 2-4, 7, empty), a pure function.
- PC only, not run here: every row on NTFS (rename NOT CLAIMED atomic, `datadir.rs:955-957`), Windows read errors; a torn file after a Windows power loss is row 7. Name them in STATUS.

## Words to make true (old words, BASE)
- `docs/DAEMON.md:283-285` "**except that a restart of CoAgent on the joining machine (the PC) while the code is still live forgets that the code failed** (the record is kept in memory only; `pc_dead_code_known_residual_restart_forgets`)": kept across restarts, with rows 3, 4, 8.
- `:290-291` "(the daemon's monotonic clock)": add the wall clock on disk. `:297-299` "except that each restart of CoAgent on that machine while the code is still live allows one more:": drop it, add row 8.
- `docs/DAEMON.md:307-310` "daemon keeps a dead code's nameplate only (no word, nothing derived from the words)": in memory AND in `dead-codes.json`, still the nameplate only.
- `docs/DAEMON.md`: name the limit: the record is forgotten if the owner deletes the file, an uninstall removes the data folder, or another `--data-dir` is used.
- `docs/DAEMON.md`: one sentence that a downgrade (a file whose `v` is from a newer build, row 7) refuses the start until the file is moved [Q-A].
- §2 layout (`:56-72`), the fail-closed bullet (`:74`), `store.rs:1-14`: add the file.
- `engine.rs:306-307` "Memory only: a daemon restart forgets it (`STOP Q10`)"; `:1979-1980` "except that a restart … forgets it (memory only, ADDENDUM-5)".
- `BACKLOG.md` APPEND ONLY, no existing line changed: one entry at the end shaped like the `Correction (…)` entries (:2069, :2136), closing "A dead code is remembered in memory only" and "A dead-code record that survives a restart" by sha (the kept form refuses the start, not the quarantine :2116 named), and answering "The dead-code record's life is counted on the monotonic clock": wall clock on disk, a future end clamped to 600 s. Then `git -C '<wt>' grep -n -i -E 'restart[^.]{0,80}(forget|one more)|forgets (it|that the code)|known_residual|restart_forgets|STOP Q10|memory only[^.]{0,40}(dead|code)' -- .`: at BASE BACKLOG.md:2070,2073,2117, DAEMON.md:284,285, engine.rs:307,1980, pc_code.rs:1167,1171,1200, and two hits outside this lane (`apps/desktop/src-tauri/tests/as_activity_follows_watch.rs:657`, `crates/coagent-audit/tests/gate_return_r2.rs:315`); at your head only those three BACKLOG lines (append only), your new BACKLOG entry, and the two outside hits; any other hit `STOP Q<n>`.

## Scope and runs
- Files (CLOSED): `crates/coagent-daemon/src/{engine,store}.rs`, `crates/coagent-daemon/tests/pc_code.rs`, `docs/DAEMON.md`, `BACKLOG.md`. Anything else: `STOP Q<n>`. No name, path, card id or code word in a committed file or message (the CLARIFICATIONS.md line, outside the repo, excepted).
- Outside the repo you write ONLY `<coagent>/5_Project_History/STATUS_PAIR_RESTART.md` and one append to `<coagent>/1_Project_Definition/CLARIFICATIONS.md`: as the next C-number, the owner's words verbatim: `Decision general-c2c-pair-code-restart-forgets-dead-code-1207: a — Land now, close it right after` (Kam, live board, 2026-12-07, 16:42, view friday). Write the C-number in STATUS. If that file is not where this says, say so; do not make a new one.
- Scope check, prints nothing: `git -C '<wt>' diff --name-only BASE...HEAD | /usr/bin/grep -v -E '^(crates/coagent-daemon/(src/(engine|store)|tests/pc_code)\.rs|docs/DAEMON\.md|BACKLOG\.md)$'`. Control: fed `crates/coagent-daemon/src/datadir.rs`, it prints it.
- Before each run: `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` prints 0-2; `df -g` >= 8 on `/private/tmp`, >= 2 on `/Volumes/Laptop-DEV`; B = `/private/tmp/prr-<6 hex>`, an empty target per run.
- UNRUN literals: `bash -c 'export CARGO_TARGET_DIR=B/td RUSTUP_TOOLCHAIN=1.100.0; . "<wt>/scripts/env.sh"; cargo build --locked --workspace --bins --manifest-path "<wt>/Cargo.toml" && cargo test --locked --no-fail-fast -p coagent-daemon --manifest-path "<wt>/Cargo.toml"'` (build first, as `scripts/test-daemon.sh:10`); in the same bash -c: `cargo fmt --all --check --manifest-path "<wt>/Cargo.toml"` and `cargo clippy --workspace --all-targets --locked --manifest-path "<wt>/Cargo.toml" -- -D warnings` (check.sh:11-12). Whole daemon suite green twice. A test that lists a data folder's files exactly and turns red: `STOP Q<n>`.
- No `cfg(windows)` branch in your code. No Windows type-check (`build.sh` writes shared folders).

## NOT in this lane
No landing, no merge of main on your own, nothing on the PC, no installer or app build; no change to the pairing protocol, crypto, relay, IPC replies (apart from WHY, D3) or `CODE_DEAD_TEXT`. Push only `pair-restart`.

## RULED BY KAM (verbatim)
- 2026-12-07 (live board 16:40:49, store 16:42:11), option a, "Land now, close it right after": "Pairing lands after its short check with the exception written down. A small lane then adds the file that survives a restart, with its own check, before your first test."
- 2026-12-07 10:18 (PAIR-CODE ADDENDUM-4, line 7): "a — Fix the guess, amend the promise, re-check". Option a's text: "The PC refuses a code after one failed try. The documents say one guess per machine per code. One short check of that point, then pairing lands. The three lesser findings go to the backlog, named."
- 2026-12-06 12:03:00 (PAIR-CODE brief, line 13): "Decision general-c2c-installer-first-test-pairing-1206: a — Wait for the short code".

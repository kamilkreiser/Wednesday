From Friday (the coordinator on Kam's laptop), 2026-12-07. DRAFT. READ WHOLE FIRST. You run on Opus. You have no mailbox: you report in `STATUS_PAIR_RESTART.md` in `coagent/5_Project_History/`, updated at least every 20 minutes. After any compaction, re-read this brief and your STATUS whole.

For a NEW seat, PAIR-RESTART, no memory. CoAgent, personal. `<repo>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files`; `<coagent>` = its parent. Single-quote every path; never `cd`. Cites are the drafter's reads at main `c2f59eb` [READ] unless [REASONED]; re-read each at your BASE before you rely on its number.

# The PC remembers a failed pairing code across a restart of its daemon.

## Why
`join_code` (the PC, the joining side: `code_try` is set only there, `engine.rs:2019`) refuses a code whose pairing ran and failed, for 600 s (`:1978-1987`). The record `Engine.dead_codes: Vec<(u32, Instant)>` (`:303-308`) holds the nameplate only, in memory. It is set in `on_mb_data` when a peer's `PakeMsg` arrives, BEFORE `p.pairing.handle` (`:2569-2577`), and cleared only on a link (`on_welcome`, `:2764-2769`). Life `PAIRING_TIMEOUT` (`:74`), monotonic `now()` (`:356-358`); at most 1024, full = all refused (`:100-102`). A restart forgets it: `tests/pc_code.rs:1166-1206`.

## Base, branch, STATUS, stop
- BASE = `git -C '<repo>' ls-remote origin main` at your start, written in STATUS (expected `c2f59eb8d130cb592ea3a9e8f101737b1141abdb`). `git -C '<repo>' worktree add --no-track -b pair-restart '<coagent>/worktrees/pair-restart' BASE` (both free at drafting). Main moves: no merge; Friday orders it.
- `STOP Q<n>`: the question in STATUS, then carry on with what does not depend on it. Last lines of STATUS when done: head sha, then `READY FOR QA PAIR-RESTART`.

## The design (rules)
- D1 `dead-codes.json` in the data folder via the daemon's `DataDir` (`DataDir::open`/`open_windows`, `engine.rs:409-416`, held by `FileStore`, `store.rs:469`): `DataDir::read` (`datadir.rs:203`, Windows `:907`), `write_atomic` (`:356`, `:964`). A `DEAD_CODES_FILE` const and two inherent `FileStore` methods beside `load_relay_identity` (`store.rs:492`), not on the `Store` trait. `datadir.rs` unchanged.
- D2 `{"v":1,"dead":[{"np":<u32>,"until":<unix s>}]}`, `deny_unknown_fields` (as `GateFile`, `gate.rs:213-218`), <= 1024 entries, `np` in 1..=`invite::MAX_CODE_NAMEPLATE`, none twice. NEVER stored: the code, a word, anything from the words, the URL, the pin; only what memory holds today.
- D3 Write at the mark: push in memory first (refused in this life whatever follows), then write the whole live list, `until` = `util::unix_now()` + 600, and only then `handle` the frame. A failed write aborts the pairing through `fail_pairing_with` (`:2492`) before `handle`, so nothing more is sent for that guess; the reply is the existing failure text; the log names the file. Order and shape follow `Gate::taint` (`gate.rs:491-525`).
- D4 Write at the clear (link): rewrite without that `np`. A failed write is logged only; the link stands.
- D5 Load once at start, right after `load_session` (`engine.rs:454`). Memory keeps `Instant` ends: a loaded entry gets now + min(until - now_unix, 600 s).
- D6 Expired entries are dropped at load and leave the file at its next write. The file itself is never deleted.
- D7 Unix: 0600 from creation in the 0700 folder (`datadir.rs:19-20`, `:317-335`). Windows: no mode set (`:937-938`); only the profile rule (`:481`). Nothing more established.

## Case table (on the PC; "code" = a later `join_code` with that nameplate)
| # | World | Outcome | Why safe |
|---|---|---|---|
| 1 | file absent | start; codes run | today's folders |
| 2 | live entry (0 < until-now <= 600) | refused for the rest | the fix |
| 3 | until <= now (expired, or clock moved forward while down) | dropped; runs | limit: who sets the clock (stated) |
| 4 | until > now+600 (clock back, or edited) | refused 600 s from start | a code lives <= 600 s from that answer |
| 5 | clock moves while running | no effect | monotonic in memory |
| 6 | read error (symlink, folder, unix owner/mode, over cap, I/O) | start refused, file named | as `gate.json` (`gate.rs:276-295`) |
| 7 | corrupt (not JSON, `v`!=1, unknown field, >1024, `np` out of range or twice) | start refused | same |
| 8 | write fails at the mark (disk full, read-only) | aborted before `handle`; refused this life; runs after a restart | nothing more sent [REASONED] |
| 9 | write fails at the clear | linked; entry stays | refused longer, never shorter |
| 10 | SIGKILL after the write | refused after restart | the fix |
| 11 | killed between arrival and write | no record; nothing more sent | [REASONED] |
| 12 | 1024 live entries | all refused | as `:100-102` |
| 13 | stale `.dead-codes.json.<r>.tmp` | ignored | as every state file |
| 14 | linked, then restart | as before | cleared |

## Tests (red first: write them, run them on BASE's code, quote the failures in STATUS, then code)
- In `tests/pc_code.rs` (`#![cfg(unix)]`; daemons by `common::Run`, `run.stop` = SIGTERM, `run.crash` = SIGKILL, `run.start`, `tests/common/mod.rs:194-254`). Rename `pc_dead_code_known_residual_restart_forgets` to `pc_dead_code_refused_after_a_restart` and invert it: after `stop`/`start` the same code is refused DEAD and the impostor sees no new connection (as `:1155-1159`). The same with `crash` (row 10).
- Rows 2-4, 6, 7, 12: stop, write the file (0600) or the fault, start; a refused start by a copy of the private helper `start_expecting_exit` (`tests/recovery_repro.rs:994-1025`). Row 8: a folder made at the file's name while running (as `p1p_taint_persists.rs:146`); row 9 the same before the link; row 14 by `pc_dead_code_linked_code_as_before`. Rows 5, 11, 13 [REASONED] in STATUS.
- Unit tests in `store.rs`: decode and clamp (rows 2-4, 7, empty), a pure function.
- PC only, not run here: every row on NTFS (rename NOT CLAIMED atomic, `datadir.rs:955-957`), Windows read errors. Name them in STATUS.

## Words to make true (old words, BASE)
- `docs/DAEMON.md:283-285` "**except that a restart of CoAgent on the joining machine (the PC) while the code is still live forgets that the code failed** (the record is kept in memory only; `pc_dead_code_known_residual_restart_forgets`)": kept across restarts, with rows 3, 4, 8.
- `:290-291` "(the daemon's monotonic clock)": add the wall clock on disk. `:297-299` "except that each restart of CoAgent on that machine while the code is still live allows one more:": drop it, add row 8.
- §2 layout (`:56-72`), the fail-closed bullet (`:74`), `store.rs:1-14`: add the file.
- `engine.rs:306-307` "Memory only: a daemon restart forgets it (`STOP Q10`)"; `:1979-1980` "except that a restart … forgets it (memory only, ADDENDUM-5)".
- `BACKLOG.md:2070-2074`, `:2115-2120`: close with the commit; `:2129-2134`: name the kept clock. Then `git grep -n -i -E 'forgets|memory only|restart' -- docs crates/coagent-daemon`: an exception left is `STOP Q<n>`.

## Scope and runs
- Files (CLOSED): `crates/coagent-daemon/src/{engine,store}.rs`, `crates/coagent-daemon/tests/pc_code.rs`, `docs/DAEMON.md`, `BACKLOG.md`. Anything else: `STOP Q<n>`. No name, path, card id or code word in a committed file or message.
- Scope check, prints nothing: `git -C '<wt>' diff --name-only BASE...HEAD | /usr/bin/grep -v -E '^(crates/coagent-daemon/(src/(engine|store)|tests/pc_code)\.rs|docs/DAEMON\.md|BACKLOG\.md)$'`. Control: fed `crates/coagent-daemon/src/datadir.rs`, it prints it.
- Before each run: `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` prints 0-2; `df -g` >= 8 on `/private/tmp`, >= 2 on `/Volumes/Laptop-DEV`; B = `/private/tmp/prr-<6 hex>`, an empty target per run.
- UNRUN literals: `bash -c 'export CARGO_TARGET_DIR=B/td RUSTUP_TOOLCHAIN=1.100.0; . "<wt>/scripts/env.sh"; cargo build --locked --workspace --bins --manifest-path "<wt>/Cargo.toml" && cargo test --locked --no-fail-fast -p coagent-daemon --manifest-path "<wt>/Cargo.toml"'` (build first, as `scripts/test-daemon.sh:10`); fmt `--check` and clippy `--all-targets --locked -- -D warnings` (`scripts/check.sh:11-12`). Whole daemon suite green twice. A test that lists a data folder's files exactly and turns red: `STOP Q<n>`.
- No `cfg(windows)` branch in your code. No Windows type-check (`build.sh` writes shared folders).

## NOT in this lane
No landing, no merge of main on your own, nothing on the PC, no installer or app build; no change to the pairing protocol, crypto, relay, IPC replies or `CODE_DEAD_TEXT`. Push only `pair-restart`.

## RULED BY KAM (verbatim)
- 2026-12-07 (live board 16:40:49, store 16:42:11), option a, "Land now, close it right after": "Pairing lands after its short check with the exception written down. A small lane then adds the file that survives a restart, with its own check, before your first test."
- 2026-12-07 10:18 (PAIR-CODE ADDENDUM-4, line 7): "a — Fix the guess, amend the promise, re-check". Option a's text: "The PC refuses a code after one failed try. The documents say one guess per machine per code. One short check of that point, then pairing lands. The three lesser findings go to the backlog, named."
- 2026-12-06 12:03:00 (PAIR-CODE brief, line 13): "Decision general-c2c-installer-first-test-pairing-1206: a — Wait for the short code".

---

## FOR FRIDAY, NOT FOR THE SEAT

### QUESTIONS FOR FRIDAY (each with the drafter's default)
- Q-A Rows 6-7: the default refuses the start, as `gate.json`. The other way: quarantine the file (`DataDir::quarantine`) and refuse every code for 600 s. That needs the blanket written back, or a second restart reopens the hole. Default: refuse start (simpler, no hole). The cost is a PC daemon that will not start until the file is moved.
- Q-B Row 8: a failed write aborts the pairing (default), as `Gate::taint`. The other way: continue memory-only and log.
- Q-C Clamp (row 4) to 600 s from start (default), or keep a future `until` as written (refuses longer, unbounded on a forged file).
- Q-D A cfg red-control row needs `build.rs` + `scripts/red-controls-daemon.sh` in scope. Default: none; the inverted test is red on BASE.
- Q-E Append Kam's 16:42 ruling to `1_Project_Definition/CLARIFICATIONS.md` (outside the repo; PAIR-CODE ADDENDUM-8 item 8 did that)? Default: Friday does it, not the seat.

### Not established
That a joiner's guess result leaves only through `handle`'s replies (rows 8, 11; `pairing.rs` not read). `DataDir::read`'s Windows cap error. Whether any test lists data-folder files exactly (`common::check_modes`, `:538`, not read). `util::unix_now()` returns 0 before 1970 (`util.rs:20-25`): a write then gives `until` = 600 and the entry is dropped at the next load. The seat's Q10 "differential's file comparison" is a STATUS procedure, not a repo test (git grep found none). heavy_runs.sh, env.sh, the crypto ordering: not read.

### Departures from the pattern
The PAIR-CODE brief has no section named RULED BY KAM: the quotes come from its line 13 and ADDENDUM-4 line 7. No PC appendix and no Windows test file: the code is platform-neutral, and the PC rows are named for a later WO. The Windows type-check is dropped: the PC-UNINSTALL-GUARD second reader found `build.sh` overwrites `windows-out` (fault 1). No red-control row (Q-D). `datadir.rs` stays untouched to keep clear of PC-UNINSTALL-GUARD. `gate.json` is also absent from `datadir.rs`'s layout doc: precedent.

### The check must attack
The order mark, write, handle (mutant: write after `handle`; mutant: memory mark after the write). Clamp missing (row 4 forged far-future). `np` duplicates and range. Every row 6-7 fault refuses the start, not a silent empty list (mutant: `unwrap_or_default`). The clear's failure does not break the link. No word in the file (scan with a planted control). Every promise sentence: `git grep` at the head. The renamed test really restarts (pid differs). The scope regex.

### Overlap with live lanes (`git diff --name-only <merge-base> <head>`, against the closed list)
SERVICES `21374a5` (mb `6358137`): `BACKLOG.md`. LAUNCH `2358d33` (mb `6358137`): none. WIZARD `d1fa16e` (mb `71a85fc`): none. PC-UNINSTALL-GUARD local `fcfe303` (mb `c2f59eb`) and origin `f576d97` (mb `f7a9381`): `datadir.rs` and `main.rs`, both outside this list, so no overlap. Local and origin heads differ there: Friday checks. BACKLOG: this lane edits lines 2070-2134; SERVICES' hunks were not read.

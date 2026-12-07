PAIR-RESTART second reader, 2026-12-07, main c2f59eb. Nothing run. 3 BLOCKERS, 14 FIXES.

## FIXES
B1 BLOCKER, row 9 cannot be tested as written. Every code pairing marks at the peer's PakeMsg (engine.rs:2572-2575) BEFORE the link clears (:2765-2767), so a folder placed before the link fails the MARK. Old: `row 9 the same before the link;` New: `row 9 [REASONED] in STATUS (the mark's write precedes the link in the same pairing, engine.rs:2572-2575, :2765-2767), plus a store.rs unit test that the clear keeps every other entry;`
B2 BLOCKER, row 14: `pc_dead_code_linked_code_as_before` (pc_code.rs:1092-1112) never restarts. Old: `row 14 by `pc_dead_code_linked_code_as_before`.` New: `row 14: in `pc_dead_code_linked_code_as_before`, after the two `end`s, `run.stop(b); run.start(b);` then the same `refused(&j, "invite_refused", CODE_REFUSED)`, and the file holds no entry.`
B3 BLOCKER, the exception grep prints 395 lines at BASE. Old: `Then `git grep -n -i -E 'forgets|memory only|restart' -- docs crates/coagent-daemon`: an exception left is `STOP Q<n>`.` New: `Then `git -C '<wt>' grep -n -i -E 'restart[^.]{0,80}(forget|one more)|forgets (it|that the code)|known_residual|restart_forgets|STOP Q10|memory only[^.]{0,40}(dead|code)' -- .`: at BASE BACKLOG.md:2070,2073,2115,2117, DAEMON.md:284,285, engine.rs:307,1980, pc_code.rs:1166,1167,1171,1200; at your head only those BACKLOG lines; any other hit `STOP Q<n>`.`
F1 D3's precedent is backwards: Gate::taint writes FIRST, memory after (gate.rs:491-494, 516-524); its red control `taint_marked_before_persist` (:505-510) IS memory-first. Old: `Order and shape follow `Gate::taint` (`gate.rs:491-525`).` New: `This is the OPPOSITE of `Gate::taint` (gate.rs:491-525, write first). Memory first is safe here only because a failed write ends the pairing before `handle`, so no retry can skip the write.`
F2 Older entries' ends, the 1970 clock. Old: `then write the whole live list, `until` = `util::unix_now()` + 600,` New: `then write the whole live list (passed Instant ends left out), each `until` = `util::unix_now()` + that entry's remaining seconds rounded up (new one + 600; never extended); `unix_now()` = 0 (util.rs:20-25) counts as a failed write,`
F3 (Q-B abort: brief matches in substance; words inexact) fail_pairing_with burns the mailbox (:2500), sends an abort frame if given (:2493); its `why` is status `pairing.error` (pc_code.rs:1287), a new IPC text. Old: `A failed write aborts the pairing through `fail_pairing_with` (`:2492`) before `handle`, so nothing more is sent for that guess; the reply is the existing failure text; the log names the file.` New: `A failed write calls `fail_pairing_with(None, WHY)` (`:2492`) before `handle`: no pairing frame follows (the Confirm is made only in `handle`, coagent-crypto pairing.rs:295-307); the mailbox is burned (:2500); `join_code` gets "pairing failed" (:2505). WHY = "the record of this code's try could not be saved" (status `pairing.error`). The log names `dead-codes.json`. [Q-B RULED: abort]`
F4 (Q-A) Insert after D7: `- D8 [AWAITS Q-A; built as refuse-start] Resting on it: D5's error path with gate.rs's three shapes (:280, :285, :291): "dead-codes.json cannot be read (<e>); refusing to start", "dead-codes.json is unreadable; refusing to start", "dead-codes.json is not valid; refusing to start"; rows 6, 7 and row 8's restart; the row 6/7 tests; DAEMON.md :74-75 and the §2 row; store.rs:6-7; BACKLOG's closing entry. Each code line carries the comment `Q-A`; list every site file:line in STATUS.`
F5 Row 8: a folder left at the name refuses the restart (datadir.rs:212). Row 8 Outcome old `aborted before `handle`; refused this life; runs after a restart` → `aborted before `handle`; refused this life; after a restart with the fault gone, runs (folder still there: row 6)`. Tests old `Row 8: a folder made at the file's name while running (as `p1p_taint_persists.rs:146`);` → `Row 8: a folder at the file's name while running (as `p1p_taint_persists.rs:146`); assert "pairing failed", status error WHY, no impostor event after its own pake, the code refused DEAD; then stop, remove the folder, start: the code runs;`
F6 (Q-E) FOR FRIDAY old `- Q-E Append Kam's 16:42 ruling ... Default: Friday does it, not the seat.` → `- Q-E RULED: the seat (Scope).` Add to Scope: `- Outside the repo you write ONLY `<coagent>/5_Project_History/STATUS_PAIR_RESTART.md` and one append to `<coagent>/1_Project_Definition/CLARIFICATIONS.md`: as the next C-number, the owner's words verbatim: `Decision general-c2c-pair-code-restart-forgets-dead-code-1207: a — Land now, close it right after` (Kam, live board, 2026-12-07, 16:42, view friday). Write the C-number in STATUS. If that file is not where this says, say so; do not make a new one.` (ADDENDUM-8 item 8's form; card ruled_ts 16:42:11; Friday confirms "view friday".) Line 55 old `No name, path, card id or code word in a committed file or message.` → `… message (the CLARIFICATIONS.md line, outside the repo, excepted).`
F7 BACKLOG edited in place, not append-only; SERVICES also appends there. Old: `- `BACKLOG.md:2070-2074`, `:2115-2120`: close with the commit; `:2129-2134`: name the kept clock.` New: `- `BACKLOG.md` APPEND ONLY, no existing line changed: one entry at the end shaped like the `Correction (…)` entries (:2069, :2136), closing "A dead code is remembered in memory only" and "A dead-code record that survives a restart" by sha (the kept form refuses the start, not the quarantine :2116 named), and answering "The dead-code record's life is counted on the monotonic clock": wall clock on disk, a future end clamped to 600 s.`
F8 Missing promise sentence. Add: `- `:307-310` "daemon keeps a dead code's nameplate only (no word, nothing derived from the words)": in memory AND in `dead-codes.json`, still the nameplate only.`
F9 Old: `the impostor sees no new connection (as `:1155-1159`).` New: `… (as `:1155-1159`), and `run.pid(b)` after `start` differs from before `stop` (common/mod.rs:226-228).`
F10 STOP buried by later notes. Old: `- `STOP Q<n>`: the question in STATUS, then carry on with what does not depend on it.` New: `- `STOP Q<n>`: STATUS's LAST line is `STOP Q<n>: <question>?` and stays last (notes go above it) until Friday's answer arrives as a line at your prompt; meanwhile carry on with what does not depend on it.`
F11 Old: `fmt `--check` and clippy `--all-targets --locked -- -D warnings` (`scripts/check.sh:11-12`).` New: `in the same bash -c: `cargo fmt --all --check --manifest-path "<wt>/Cargo.toml"` and `cargo clippy --workspace --all-targets --locked --manifest-path "<wt>/Cargo.toml" -- -D warnings` (check.sh:11-12).`
F12 FOR FRIDAY: `RULED: Q-B abort; Q-C clamp (D5, row 4: matches); Q-D none (matches). Q-A: card; sites in D8.`
F13 No-word test: pc_code_never_on_disk_or_in_a_log (:770-867) scans only a LINKED pair. Add: `In pc_dead_code_refused_after_a_failed_guess, scan_dir(db, joined) is empty while dead-codes.json holds the entry.`
F14 NOT-in-lane "IPC replies": add `apart from WHY (D3)`.

## MISSING ROWS
- M1 Two codes live, one links: the clear keeps the other; after a restart it is still refused (mutant: clear writes an empty list).
- M2 Crash after the write, before `handle`: refused after restart though no guess ran. Safe.
- M3 The Mac loads the file too (D5 runs at every start): a bad file refuses the Mac's start. Table says "on the PC" only.
- M4 Owner deletes the file, uninstall removes the data folder, or another --data-dir: forgotten. A limit to name in DAEMON.md.
- M5 `v`:2 from a newer build: start refused (row 7), so a downgrade stops the daemon. [Q-A]
- M6 Windows power loss: rename not claimed atomic (datadir.rs:955-957); a torn file is row 7 (session.json shares the risk).
- M7 Clock before 1970: see F2.

## F: THE CARD'S PREMISES (corrupt dead-codes.json on the PC)
Refuse start (default):
- Prints `coagentd: dead-codes.json is unreadable; refusing to start`, exit 1. Prefix and exit code measured (main.rs:268-272), shape measured (gate.rs:280); exact text not yet written (F4).
- At main nothing on the PC starts coagentd (git grep apps/: no launch), so only the console that ran it shows it. Measured.
- With SERVICES (unlanded 21374a5): app line "CoAgent's program: could not start: see its log" (service/state.rs:78); stderr in `<CoAgent>\service\coagentd.log` (service/daemon.rs:89-90, :290-322); the app log quotes its last lines (service/mod.rs:763-769). Measured on that branch. Retries: not established.
- To recover: delete or move `%USERPROFILE%\AppData\Local\CoAgent\data\dead-codes.json` (client.rs:270 + D1), start again. That forgets codes still live (≤10 min); make a new code on the Mac after. [REASONED]
- Bad on the PC = reparse point, folder, >16 MiB, I/O error (datadir.rs:907-918) or bad JSON; as session.json today (DAEMON.md:74-75). Measured.
Quarantine + refuse all codes 10 min:
- Daemon starts; file moved to `data\quarantine\dead-codes.json.<unix s>.<random>`, never deleted (datadir.rs:13, :390-413, Windows :975). Measured.
- Every join_code for 10 min answers CODE_DEAD_TEXT (engine.rs:98-99), false for a new code; a new code does not help; a true text changes a reply this brief forbids. [REASONED]
- Surviving a second restart needs the block written back: D2 v1 has no field, so D2 and more rows change. [REASONED]
- Owner touches nothing on disk. BACKLOG.md:2116 named this form. At main the app never sends join_code (git grep apps/desktop: no hit): the text reaches the owner only by CLI. Measured.

## CHECKED AND FOUND RIGHT
- All brief cites and old-words quotes at c2f59eb. Run::start spawns a new child (common/mod.rs:212); recovery_repro's helper copies (Run fields pub). check_modes/nothing_stored list no exact file set.
- Pake out at start (pairing.rs:205-212), Confirm only in handle (:295-307): no crash point errs unsafe.
- Closed list suffices; scope regex prints nothing for the 5 names, prints datadir.rs and engine.rs.orig.
- redirect-check (fcfe303) never calls run(). Worktree/branch free; CLARIFICATIONS.md exists.
- E: guard faults 1, 2 not repeated; 4/8 recur as B1, B2.

## NOT CHECKED
Runs; borrows in on_mb_data; impostor events (F5); SERVICES retry; "16:40:49".

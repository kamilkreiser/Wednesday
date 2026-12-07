## FOR FRIDAY, NOT FOR THE SEAT (PAIR-RESTART, ruled form, 2026-12-07)

Made from `2026-12-07_coagent_PAIR-RESTART_brief_DRAFT.md` (untouched) and `..._second-reader_findings.md` by `mk_pair_restart.py` (this folder), which asserts each old text occurs exactly once before it replaces it. Its run printed `applied 22`. Every number below was read at `c2f59eb8d130cb592ea3a9e8f101737b1141abdb` by `git show <sha>:<path>` piped to awk (prints line numbers), unless marked otherwise. `git ls-remote origin main` printed that same sha.

### QUESTIONS (updated by F6, F12)
- Q-A Rows 6-7 (a damaged or unreadable `dead-codes.json`): ON A CARD TO KAM, id `general-c2c-pair-restart-damaged-file-1207`, posted 2026-12-07, default a = refuse the start. The seat BUILDS refuse-start and marks every site that rests on it (D8; every such code line carries the comment `Q-A`; sites file:line in STATUS). The other way (quarantine plus refuse every code for 600 s) needs the blanket written back, or a second restart reopens the hole; findings section F lays out both premises. In the seat's brief Q-A is named only as "an open question to the owner"; the card id is not in it.
- Q-B RULED: abort on a failed write (D3, F3).
- Q-C RULED: clamp to 600 s from start (D5, row 4: the draft already matched).
- Q-D RULED: no red-control row (the draft already matched; the inverted test is red on BASE).
- Q-E RULED: the seat appends Kam's ruling to `<coagent>/1_Project_Definition/CLARIFICATIONS.md` (Scope, F6). Friday writes nothing in the project folder.

### Not established (from the draft, still true, plus this round)
That a joiner's guess result leaves only through `handle`'s replies (rows 8, 11): the second reader read `pairing.rs:205-212` and `:295-307` and found the Confirm is made only in `handle`; I re-read only `:293-308`, which shows the `PakeMsg` arm of `handle` producing `Progress::Send(self.after_keys(keys)?)` [READ]; that nothing outside `handle` sends a result is still [REASONED]. `DataDir::read`'s Windows cap error. `util::unix_now()` returns 0 before 1970 (`util.rs:20-25`, re-read); F2 now makes that a failed write. The seat's Q10 "differential's file comparison" is a STATUS procedure, not a repo test. heavy_runs.sh, env.sh: not read. NEW this round: (1) "view friday" in F6's CLARIFICATIONS line: the second reader says Friday confirms it; I did not establish it. (2) That `CLARIFICATIONS.md` exists at `<coagent>/1_Project_Definition/`: from the findings ("CLARIFICATIONS.md exists"), not re-checked by me (I read nothing outside the repo). (3) The order of checks in `join_code` (session-active before dead-code) for the row-15 test: not read; the test is written to `end` both sides first, as `pc_dead_code_linked_code_as_before` does (`:1107-1108`), so it does not depend on that order [REASONED]. (4) B2's claim that the third `join_code` after a restart still answers `CODE_REFUSED` (the Mac's relay stopped with its session): not established; [REASONED] from `:1088-1090`'s comment.

### Departures from the pattern (draft's list, unchanged)
The PAIR-CODE brief has no section named RULED BY KAM: the quotes come from its line 13 and ADDENDUM-4 line 7. No PC appendix and no Windows test file: the code is platform-neutral, and the PC rows are named for a later WO. The Windows type-check is dropped: the PC-UNINSTALL-GUARD second reader found `build.sh` overwrites `windows-out` (fault 1). No red-control row (Q-D, ruled). `datadir.rs` stays untouched to keep clear of PC-UNINSTALL-GUARD. `gate.json` is also absent from `datadir.rs`'s layout doc: precedent.

### The check must attack (draft's list, plus this round's rows)
The order mark, write, handle (mutant: write after `handle`; mutant: memory mark after the write). Clamp missing (row 4 forged far-future). `np` duplicates and range. Every row 6-7 fault refuses the start, not a silent empty list (mutant: `unwrap_or_default`). The clear's failure does not break the link. No word in the file (scan with a planted control). Every promise sentence: `git grep` at the head. The renamed test really restarts (pid differs, F9). The scope regex. Added by the findings: the clear writes an empty list (row 15 / M1 mutant); the Mac's start refused by a bad file (M3); `unix_now()` = 0 treated as a failed write (F2).

### Overlap with live lanes (draft's, unchanged; not re-checked this round)
SERVICES `21374a5` (mb `6358137`): `BACKLOG.md`. LAUNCH `2358d33` (mb `6358137`): none. WIZARD `d1fa16e` (mb `71a85fc`): none. PC-UNINSTALL-GUARD local `fcfe303` (mb `c2f59eb`) and origin `f576d97` (mb `f7a9381`): `datadir.rs` and `main.rs`, both outside this list, so no overlap. Local and origin heads differ there: Friday checks. BACKLOG: F7 makes this lane APPEND ONLY at the file's end; SERVICES also appends there, so the two will meet at the end of the file at landing (a textual conflict, no meaning conflict) [REASONED].

---

### Fixes applied (id, one line)
Applied exactly as the findings' Old/New, old text matched once: B1, B2, F1, F2, F3, F5 (both parts), F7, F9, F10, F11 = 10.
Applied with a departure (listed below): B3, F4, F6, F8, F13, F14 = 6.
F12: FOR FRIDAY only (the QUESTIONS above). F6's FOR FRIDAY part: Q-E above.
- B1 row 9 becomes [REASONED] plus a `store.rs` unit test that the clear keeps every other entry.
- B2 row 14's test now stops and starts `b` after the two `end`s and asserts the same refusal and an empty file.
- B3 the exception grep narrowed to a pattern that names the residual, with its hit list at BASE and at the head.
- F1 D3 says it is the OPPOSITE of `Gate::taint`, and why memory-first is safe here.
- F2 every live entry's `until` is its remaining time, never extended; `unix_now()` = 0 is a failed write.
- F3 the failed write's path: `fail_pairing_with(None, WHY)`, mailbox burned, "pairing failed", WHY text, [Q-B RULED].
- F4 D8 inserted after D7: the Q-A sites, the three refusal texts, the `Q-A` comment, the STATUS list.
- F5 row 8's outcome after a restart (row 6 if the folder stays) and its test's assertions.
- F6 Scope: the seat's two writes outside the repo and the CLARIFICATIONS line; line 55's exception.
- F7 BACKLOG append-only, one closing entry by sha.
- F8 promise sentence DAEMON.md:307-310 added to Words.
- F9 the renamed test asserts the pid changed.
- F10 a STOP line stays last in STATUS until answered.
- F11 fmt and clippy written as full literals in the same `bash -c`.
- F12 rulings recorded in this file.
- F13 a no-word scan in the failed-guess test while the file holds the entry.
- F14 NOT-in-lane IPC replies: "apart from WHY, D3".
Commission rulings applied: line 1 "DRAFT." removed; M1 row 15 + test (Tests, in `pc_dead_code_refused_after_a_failed_guess` after `:1011-1014`); M2 row 16 [REASONED], added to the REASONED list; M3 the table heading; M4 a Words bullet; M5 row 7's world plus a Words bullet marked [Q-A]; M6 the PC-only list; M7 nothing more (F2).

### Departures from the findings' exact text, and why
1. B3: the hit list at BASE. `git grep -n -i -E '<B3 pattern>' c2f59eb -- .` printed 12 hits: BACKLOG.md:2070, 2073, 2117; DAEMON.md:284, 285; engine.rs:307, 1980; pc_code.rs:1167, 1171, 1200; and two outside this lane: `apps/desktop/src-tauri/tests/as_activity_follows_watch.rs:657` ("No-restart control: one more event") and `crates/coagent-audit/tests/gate_return_r2.rs:315` ("removal forgets it"). The findings listed BACKLOG.md:2115 and pc_code.rs:1166, which do NOT hit, and left out the two outside hits. The brief carries the measured list. The head clause also changed: under F7 (append only) BACKLOG's three hits stay, and the new closing entry may hit (it quotes "A dead code is remembered in memory only"), so the head list is "those three BACKLOG lines, your new entry, the two outside hits". The finding's "at your head only those BACKLOG lines" would have made the seat STOP on correct work. The old grep printed 395 lines at BASE (`| wc -l`), as the finding says. Note: DAEMON.md:297-298 ("allows one / more") does not hit because the phrase breaks across lines; it is covered by its own Words bullet.
2. F4: "[AWAITS Q-A; built as refuse-start]" became "[AWAITS Q-A, an open question to the owner: whether a damaged or unreadable file refuses the start; built as refuse-start]", because the commission requires Q-A be named that way in the seat's brief and the seat has no other place that says what Q-A is.
3. F6: the finding's line-55 New is "… message (the CLARIFICATIONS.md line, outside the repo, excepted)." I read the ellipsis as the unchanged start of the sentence. The Scope addition is verbatim and placed directly after that line.
4. F8: the finding writes `:307-310`; the brief writes `docs/DAEMON.md:307-310`, so it cannot be read as an engine.rs number (the bullet sits between DAEMON.md and engine.rs bullets). Placed after the `:290-291`/`:297-299` bullet, in line order.
5. F13: the finding writes `scan_dir(db, joined)`. At main `scan_dir` is `fn scan_dir(dir: &Path, needles: &[String], hits: &mut Vec<String>)` (pc_code.rs:742), and `joined` exists only inside `pc_code_never_on_disk_or_in_a_log` (:778-783), not in `pc_dead_code_refused_after_a_failed_guess` (:935-1018). The brief says to build the joined forms as at `:776-783` and call `scan_dir(&db, &joined, &mut hits)`. Placed as its own Tests bullet.
6. F14: "add `apart from WHY (D3)`" was written "(apart from WHY, D3)" after "IPC replies", to read inside the sentence.
7. B2 and M1/M2 share one replacement (the old text "row 14 by … Rows 5, 11, 13 [REASONED] in STATUS." is one span): B2's New is verbatim; the row-15 sentence and ", 16" follow it.

### Line numbers re-checked at c2f59eb (what I saw)
- engine.rs:2572-2575 `if frame.kind == PairingKind::PakeMsg` … `self.dead_codes.push((np, now() + PAIRING_TIMEOUT))` (mark). :2765-2767 `code_try.take()` … `dead_codes.retain(|(n, _)| *n != np)` (clear). Right.
- engine.rs:2492 `async fn fail_pairing_with(&mut self, abort: Option<PairingFrame>, why: &str)`; :2493 `if let Some(f) = abort` (sends the abort frame); :2500 `p.tx.send(MbOut::Burn)`; :2505 `Response::err(id, code::INVITE, "pairing failed")`. Right.
- engine.rs:303-308 the `dead_codes` doc, "Memory only: a / daemon restart forgets it (`STOP Q10`)" at :306-307; :1978-1987 the refusal, "except that a / restart … forgets it (memory only, ADDENDUM-5)" at :1979-1980. Right.
- gate.rs:280 "is unreadable; refusing to start", :285 "is not valid; refusing to start", :291 "cannot be read ({e}); refusing to start"; :491-494 doc "write `gate.json` FIRST"; :505-510 red control `taint_marked_before_persist`; :516-524 encode, `write_atomic`, then `self.tainted = next`. Right.
- util.rs:20-25 `unix_now()` … `.unwrap_or(0)`. Right.
- datadir.rs:212 `check_file_meta(md.file_type().is_file(), …)` (a folder at the name fails the read). :955-957 "Whether the rename is atomic and whether it survives a power loss on Windows is NOT CLAIMED." Right.
- store.rs:6-7 "Start-up fails closed on an unreadable security file; an unreadable inbox or outbox file is moved to `quarantine/`". Right.
- tests/pc_code.rs:742 `fn scan_dir`; :770 `fn pc_code_never_on_disk_or_in_a_log`; :776-783 the joined forms; :935 `fn pc_dead_code_refused_after_a_failed_guess`; :1011-1014 the second code pairs (`wait_connected`); :1092-1112 `pc_dead_code_linked_code_as_before` (no restart; `end`s at :1107-1108; `refused(&j, "invite_refused", CODE_REFUSED)` at :1110); :1155-1159 the impostor count; :1166-1205 the residual test (`run.stop(b); run.start(b);` at :1194-1195); :1287 `st["error"]` (the status `pairing.error` field). Right.
- tests/common/mod.rs:194 `start`, :226-228 `pid`, :231 `crash` (kill), :239 `stop` (SIGTERM); :212 `c.spawn()`. Right.
- tests/p1p_taint_persists.rs:146 `std::fs::create_dir(&gate_file)` "the write of gate.json now fails". Right.
- coagent-crypto/src/pairing.rs:295-307 the `AwaitPake` + `PakeMsg` arm of `handle` ending `Ok(Progress::Send(self.after_keys(keys)?))`. Right.
- docs/DAEMON.md:74-75 the fail-closed bullet; :283-285 the exception; :297-299 "allows one / more"; :307-310 "The joining / daemon keeps a dead code's nameplate only (no word, nothing derived from the words) … until they expire." Right (the quoted phrase itself is on :308).
- BACKLOG.md:2069 and :2136 are `Correction (PAIR-CODE ADDENDUM-4/-9 …)` entries; :2070 "A dead code is remembered in memory only"; :2115 "A dead-code record that survives a restart"; :2116 names "quarantined (never deleted) if unreadable"; :2131 "The dead-code record's life is counted on the monotonic clock". Right. The DRAFT's `:2129-2134` for that entry was off (the entry runs :2131-2135; :2129 belongs to the CODE_DEAD_TEXT entry); F7 replaced that cite, so the brief carries no wrong number.
- scripts/check.sh:11 `cargo fmt --all --check`, :12 `cargo clippy --workspace --all-targets --locked -- -D warnings`. Right.

### Contradictions between fixes, rulings and the commission
- F6 vs the commission's "do NOT put the card id in the seat's brief": F6's CLARIFICATIONS line carries the decision id `general-c2c-pair-code-restart-forgets-dead-code-1207` (the already-ruled 16:42 card, not the Q-A card). I KEPT it: it is the owner's words verbatim for a file outside the repo, line 55 now excepts that line, and the draft's RULED BY KAM already quotes a decision id. The Q-A card id is absent from the brief (the script asserts it). If Friday reads the commission as covering every card id, drop the id from Scope's quoted line.
- F3 makes WHY a new IPC status text; the draft's NOT-in-lane forbade any IPC reply change. Resolved by F14 (the exception names WHY). The `join_code` reply itself stays "pairing failed", so the draft's "the reply is the existing failure text" still holds for the reply.
- F10 (a STOP line stays last) vs the last-lines rule (head sha, then `READY FOR QA PAIR-RESTART`): not a conflict, since READY is written only when done and no STOP is open then [REASONED]. Both kept.
- B1 (row 9 not testable end-to-end) vs M1 (end-to-end test that a clear keeps the other entry): no conflict; M1 tests a clear whose write succeeds, B1's row 9 is a clear whose write fails.
- F5 (row 8's restart with the folder still there is row 6) rests on Q-A; F4's D8 already lists "row 8's restart". Consistent.
- B3's head clause vs F7: see departure 1 (resolved in favour of F7's append-only).
No STOP; no place needed `[FRIDAY: decide …]`.

### Section list: draft's seat part beside file (i)
| Draft seat part | Ruled brief |
|---|---|
| # The PC remembers a failed pairing code across a restart of its daemon. | same |
| ## Why | same |
| ## Base, branch, STATUS, stop | same |
| ## The design (rules) | same (D8 added) |
| ## Case table (on the PC; "code" = a later `join_code` with that nameplate) | ## Case table (the load runs at EVERY start on both machines: rows 1, 6, 7 and 13 hold for the Mac's daemon too, …; "code" = a later `join_code` with that nameplate) (M3; rows 15, 16 added) |
| ## Tests (red first: …) | same |
| ## Words to make true (old words, BASE) | same |
| ## Scope and runs | same |
| ## NOT in this lane | same |
| ## RULED BY KAM (verbatim) | same |
Ten headings in, ten out (printed by the script's heading dump before and after).

# CONVERSATION brief: second reader's findings (2026-12-11)

Text under read: `B/2026-12-11_coagent_CONVERSATION_brief_DRAFT.md` (41916 bytes, 174 lines). Base read: `git ls-remote origin main` gave `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (RAN, 2026-12-11). Every `path:line` below is at `d3f9f3f`, read with `git show` / `git grep` only; paths under `crates/coagent-daemon/` are shortened to `src/…` and `tests/…`. The coordinator's rulings (CV-1 with the order change and `{{BASE}}`, CV-2 with the owner's option a, CV-3 to CV-8) are written in below by replace blocks. None of them is wrong at the code; three need more than the draft names before they can be built (findings 2, 6 and 7), and the blocks say what.

Marks: **[STOP]** = as written, the seat would meet a STOP condition by construction; **[NO GO]** = as written, the check would find a promised property false or unproven.

## Findings, heaviest first

**1. [NO GO] The viewer cannot show CV-3's order while it prints the way `coagentd watch` prints.** `watch` is append-only: it asks for entries after a cursor (`src/watch.rs:442`), prints each entry once (`:568-584`) and moves its cursor forward (`:585-587`). The activity record's cursor is an entry number with no gaps, oldest first (`src/activity.rs:233-273`). Draft Item 1 gives `page(after)` "entries after `after` in the order above" and Item 4 says "same loop" as `watch`. With CV-3, a newly captured entry can sort ABOVE entries already printed, and this happens between honest sides: B's message stated 12:00:03 reaches A after a reconnect at 12:00:10, when A has already printed its own message stated 12:00:06. CV-3 puts B's message first. A position cursor then skips an entry or repeats one, and an append-only screen shows arrival order, not the rule. The read state ("not yet read" → "handed out") and the sent state ("waiting" → "delivered") also change after a row is printed, so an append-only row goes stale. The IPC answer can hold the same order on both sides; as drafted, the screen cannot. This needs a ruling (CV-9, REPLACE 30). Recommended: the viewer prints a whole page (the last 20 entries in the order, each with its current state), and only when a page differs from the one it printed last, under one fixed line. REPLACE 13, 17, 18, 19 and 20 implement that.

**2. [STOP] The received time cannot be kept by "one assignment in the received-envelope conversion".** That conversion is `EngCrypto::classify`, and it takes `&self` (`src/engine.rs:3487`), so it cannot store anything. `EngCrypto` borrows only the fields listed at `:3460-3476`. It is built in `drive` (`:3067-3082`) from a destructured `Engine` (`:3042-3048`). The one place that has the envelope and `&mut self` is `EngCrypto::open` (`:3620`), just before `self.classify(m)` (`:3665`). Keeping `(seq, ts)` therefore takes four edits: a field in `EngCrypto` (struct `:3460-3476`), the field in the destructure (`:3042-3048`), its initialiser (`:3067-3082`), and one statement in `open` before `:3665`. None of the four is in the draft's OWNED list (section 3, the `engine.rs` bullet), so the seat would stop at Item 2a. REPLACE 4 names them.

**3. [STOP] The differential (`cv_unchanged`) cannot reach 0 differences as worded.** The draft wants "every stderr line and every file in both data folders: 0 differences" between a base tree and a head tree driving real paired daemons. Several of those bytes are new on every run: message ids (`util::new_id`, `src/engine.rs:2107`), stated times (`:2156`), `received_at` (`:3531`), session ids and keys from pairing, and the activity record's per-start value (`src/activity.rs:271`). Two runs of the same base would differ. The model's differential compares decisions and activity lines, not raw files (`B/2026-11-29_coagent_GATE-BIND_brief.md` §6). As written, the seat meets "a difference in the differential" and stops. REPLACE 23 adds the masking rules, a base-against-base null run and must-fire controls.

**4. [NO GO] The three planted loosenings of Final (d) cannot fail the differential.** PL-1 (arrival order), PL-2 (forgotten on ack) and PL-3 (an activity line recorded) change only `conversation` answers, and the differential compares everything EXCEPT `conversation` answers (draft section 5, `cv_unchanged`). Each plant would pass, and Final (d) requires each to fail. REPLACE 27 replaces them with plants that do change a compared cell: a log line, a changed `handed_out`, and a field added to `status`.

**5. [STOP] The base and the protected sums are fixed at `d3f9f3f`, but the lane starts after DAEMON-LEFTOVERS and SCANNER-WIRE land.** Header Q1 (`git diff d3f9f3f origin/main -- crates/coagent-daemon … | wc -c` must be 0) fires by construction once those two lanes have merged. Of the protected sums, `gate.rs` (SCANNER-WIRE owns it), `Cargo.toml`, `Cargo.lock` and `crates/coagent-daemon/Cargo.toml` (SCANNER-WIRE adds one dependency line, per its brief's "Owned") will no longer match. Final (a) would fail on them. REPLACE 1, 2, 3, 6, 7 and 25 switch to `{{BASE}}`, and Item 0 re-reads every cited `engine.rs` line at `{{BASE}}`, as ruled.

**6. Emptying the record "at the session start points" puts this lane's edits in the pairing code, which a parallel round edits.** New sessions are made at `src/engine.rs:2776` and `:2937`, inside the pairing completion paths, and restored at `:1025`. The coordinator names "a later daemon round (pairing entries and `recovery.rs`)" as a PARALLEL seat. An edit there is a merge collision this lane can avoid: the record can keep the session id (memory only, never in a page) and empty itself the first time a capture or a page sees a different `s.rec.session_id`. That needs no edit in any session-start function. REPLACE 4 and 16 do this.

**7. The bound the draft gives lets the peer push the owner's own messages out, and it evicts different entries on each side.** The draft reuses the activity bound: 1000 entries and 4 MiB of text, oldest out, over the whole record (Item 1). Peer entries hold no text, so only the peer's NUMBER of messages matters. The peer can send as fast as the owner's Claude reads (the inbox bound, `src/limits.rs:17`, refuses only while unread), and 1000 peer messages evict every own entry. The 4 MiB counts only this machine's own text (up to 16 KiB a message, `src/limits.rs:15`), so each side evicts at a different time. A text bound alone makes "the same list on both sides" false between two honest sides. Recommended (CV-10, REPLACE 10 and 30): a count bound PER DIRECTION, the same number on both sides (500 each), so both evict the same entries and the peer cannot evict the owner's. When the own-text budget is over, the TEXT of the oldest own entries is dropped and the entry stays, marked "text no longer kept".

**8. "The same order on both sides", worked through.** CV-3 is a deterministic merge of two `seq`-ordered lists. Two sides that hold the SAME entries compute the SAME order whatever the clocks or the arrival order, because the inputs are byte-identical: `seq` from the envelope (`src/recovery.rs:2073`), the stated time as sent, and the convener role (`store.rs:255-257`). Adding an entry at the end of either direction never moves the earlier ones. Worked cases:
   - **Clock skew, same entries.** A (convener) runs 5 s fast. A sends a1 at real 12:00:00, stated 12:00:05. B replies b1 (`re` = a1) at real 12:00:02, stated 12:00:02. Both sides list b1, then a1: the same order, and the reply sits above its question. The brief must say the order is not real time. It does, and the "answers" mark (REPLACE 11) shows the link.
   - **Two messages in one second.** a1 at 12:00:00.8 and b1 at 12:00:00.2 are both stated `12:00:00Z` (whole seconds, `src/util.rs:28-33`). The tie puts the convener first: a1, then b1, on both sides, although b1 was first.
   - **Where the same order fails.** The two sides do not hold the same entries in four cases:
     - a message queued but not yet accepted, which only the sender lists;
     - a message set aside unsent (`src/recovery.rs:1925-1945`), which the receiver never lists;
     - a restart of either daemon (memory only; restored inbox items are never captured);
     - eviction, unless finding 7's per-direction bound is ruled.

     When a sender's stated times go BACKWARDS (a clock step), losing a prefix reorders the rest. Example: A sends a1 (10) then a2 (05); B sends b1 (07). The full merge gives b1, a1, a2. Without a1 it gives a2, b1. So the brief may promise only this: "the same order for the messages both sides hold, except where a sender's clock went backwards and one side no longer holds the earlier message". The draft says "the same" in its title and promise. REPLACE 21 writes the limit into the docs, and `cv_order_rule` already measures the backwards case.

**9. What a hostile peer can make the view show (the brief does not state it).**
   - CAN: choose where each of its messages sits relative to the owner's, by the time it states. A far-future time sinks its whole direction below everything the owner sends afterwards (the merge keeps its `seq` order); an unreadable time, or a joiner tie, does the same; a convener's unreadable time lifts its messages to the top. It can claim its message answers any of the owner's messages (its `re`). It chooses its kind between message, request and other: the count-only notice of `InboxItem::bounded` has an empty kind (`src/release.rs:110-125`) and maps to `other`. It chooses its size. It can flood entries, bounded per finding 7.
   - CANNOT: reorder the owner's own messages among themselves (each direction keeps `seq` order), make an entry read "this machine", put any character of its choosing on the screen (no peer string is printed: kind is mapped to fixed words, the time is printed only if it passes a fixed digit shape, the size is a number), or change the owner's text.
   - The `ts` reaching the daemon is already at most `limits::TS` bytes of printable ASCII (`crates/coagent-proto/src/envelope.rs:140`). The draft's "exactly 20 bytes of that shape" should also check digit ranges (month 01-12 and so on); otherwise `9999-99-99T99:99:99Z` prints as a time. REPLACE 11 adds both, and REPLACE 21 puts the CAN/CANNOT list into the docs.

**10. "Read or not" for the other side's messages: the fact is weaker than the words.** `handed_out` is raised in `Machine::hand_out` (`src/recovery.rs:907`), called by `cmd_inbox_read` after the read witness (`src/engine.rs:2228-2240`).
   - With `--gate`, a read needs the witness of the very Claude Code call (GATE-BIND, `take_ticket` `:2278-2300`), so "handed out" means "handed to a Claude Code call the gate witnessed".
   - WITHOUT the gate, which is how the owner's PC daemon runs (draft W-4, from `apps/desktop/README.md`), `read_witness` hands out to any same-user caller (`:2266-2272`). "Handed to your Claude" is then a claim the daemon cannot back.
   - A message withheld as oversize is handed out as a count-only notice (`src/engine.rs:2243-2248`), so its text never reached Claude.
   - The words must follow the mode and the withheld flag (REPLACE 12). "Read" is never right: the daemon knows only "handed out", which is why `possibly_repeated` exists (`src/recovery.rs:876-879`).

**11. The owner's own text in the view is a new exposure in how long it is kept and how it is reached, not in who can reach it.** Today:
   - Own text sits in `outbox.json` (owner-only file) only until the peer acknowledges it (`store.rs:359-360`; trim `src/recovery.rs:1670`).
   - The optional audit log keeps a redacted preview of at most 240 characters (`src/main.rs` USAGE, `--audit`).
   - No IPC answer returns own text (the commands at `src/ipc.rs:10-17`).

   After this lane:
   - Own text is kept in the daemon's memory for the life of the session, up to the text budget, and any program running as the owner can read it with one `conversation` request.
   - On Windows that "same user" rests on a caller check written but never run (`crates/coagent-ipc/src/lib.rs:8-12`). The owner's PC runs the daemon, and the draft shows the view there (CV-7 (d)).
   - A hand `send` from any program is listed too, and is then readable by every other program running as the owner, the agent's own shell commands included.

   The docs must say this plainly (REPLACE 21). The ruling's question "is it the same exposure as today's outbox" has this answer: the same people, but longer, and through a request instead of a file.

**12. Own replies cannot be resolved to "answers #n" without the peer's message id, which the draft forbids keeping.** An own `reply` names the PEER's id (`src/engine.rs:2132-2147`). Draft Item 1 keeps "not `id`" of peer messages. The draft's rule then always prints "answers a message not in this list" for own replies, which is false. The "#n" label is also undefined: `seq` is per direction, and a position in the merged list moves when a late entry lands. Recommended (REPLACE 11, 20): label entries by side and sender `seq` (`this machine #3`, `the other side #4`). Resolve only the other side's `re` against this machine's own ids ("answers this machine's #3"). Show own replies as "answers a message of the other side", with no peer id kept.

**13. Delivery CAN probably be told from quarantine, and 2b can meet a set-aside item.** An unsealable item is replaced IN PLACE by a `coagent.skip` item with the same `seq` and an empty body (`src/recovery.rs:471`, `:1931-1942`). `Machine.ob` is public (`src/recovery.rs:485`), so the engine can see the skip while it is still in the outbox. The replacement can happen inside `cmd_send`'s own `drive` (Queue → Persist → Then(Pump) → transmit, `src/recovery.rs:1003-1021`). 2b, at the end of `on_ipc`, may therefore find the item already turned into a skip with no text. Item 0 (4) should look for this, and 2b must list such an item as "set aside, not sent" (REPLACE 8, 9, 14, 15).

**14. Capture points: double, missed, refused (heaviest part of the commission).**
   - Received, double: a redelivery after a reconnect is dropped as a duplicate before any inbox push (`src/recovery.rs:2012-2015`), so `next_local` does not rise and nothing is captured twice. After a restart the record is empty anyway. Received, missed: a message is captured only if it enters the inbox. NoText and other kinds raise `recv_upto` without an inbox item (`:2035-2050`), so they are never listed; an honest sender never sends them (`cmd_send` makes only `chat.msg` and `request.new`, `src/engine.rs:2110-2149`). A message refused while the inbox is full is not captured until it is resent and accepted (`:2059-2070`): correct. One step accepts at most one message (`:2034-2075`, one push, READ), and `drive` recurses through `Action::Then` (`src/engine.rs:3156`), so the before/after reading must bracket `m.step` itself (`:3084`), not the whole of `drive`.
   - Sent, refused: every refusal in `cmd_send` returns before `Event::Queue` (`:2073-2178`). A send that fails its save is taken back by `Event::Unqueue`, which resets `send_next` (`src/recovery.rs:1024-1029`; `src/engine.rs:2186-2190`) before `on_ipc` ends. A capture at the end of `on_ipc` therefore never lists a refused or unsaved send. A gate-refused agent send never reaches IPC. Sent, missed: `on_ipc` returns early for `audit_seal` with the switch off, `shutdown`, a refused save, deferred `join`/`join_code`, waiters and a crash (`:1264`, `:1282`, `:1297`, `:1309`, `:1327`, `:1365`, `:1374`, `:1412`); none of them queues a message. Sent, double: none within one session if "last recorded own `seq`" starts again at a new session (`send_next: 1`, `:1440`). The draft does not say it resets (REPLACE 15). After a restart, the restored outbox items (unacknowledged) are listed at the first IPC request, with their first stated times: correct, and it belongs in the restart limit.
   - None of these has a test in the draft. REPLACE 22 adds `cv_no_double` and `cv_refused_not_listed`, with reds (REPLACE 24).

**15. The new command name breaks no closed list (commission point 5), checked.**
   - The app's lists scan the APP's own sources and page only: `WIRE` [9] and `REFUSED` (`apps/desktop/src-tauri/tests/as_client_has_six_commands.rs:13-35`, scanning `src-tauri/src/` and `ui/`, `:85-100`); `APP_COMMANDS` [12] (`as_handler_list_is_closed.rs:10`); the eleven `coagent_daemon::` names the app may use (`as_daemon_names_used.rs:13-24`). A new daemon module the app does not use is outside all three.
   - The daemon's own unknown-command tests use `shell` (`tests/ipc.rs:43-47`, `tests/aw_off.rs:229`) and `rm -rf` (`src/ipc.rs:566`).
   - `git grep -i conversation` over `crates/coagent-daemon`, `crates/coagent-mcp`, `crates/coagent-hook` and `apps/desktop/src-tauri` printed no line (RAN); control: `"activity"` hits in the same trees (`tests/la_bounded.rs:94` and others).
   - `match r.cmd` in `on_ipc` has no wildcard (`src/engine.rs:1299-1410`), so the new variant needs its arm there (OWNED); no other file matches on `Command::Status` or `Command::Activity` (`git grep`, RAN: only `src/engine.rs` and `src/ipc.rs`).
   - `tests/dn_help.rs` rebuilds the help from the literal (`:25-43`, `:77`) and checks only the Windows block and the ctl lines, so a new `USAGE` line passes (READ). WIN-SECURITY edits `main.rs:13-16` and `:59-64` (text) and says "another lane may add one command arm elsewhere in `main.rs`: a different hunk" (its READ-ONCE brief `:76`): this lane's `:32` and `:94` are different hunks.

**16. Property-to-red coverage gaps (commission point 6).** No red for: no double capture; refused sends not listed; the peer cannot evict own entries; the read-state words per mode; the hostile time shape; a new session empties the record (cross-session leak); the screen after a late arrival. Escaping has a red only for wrapping (`cv_unwrapped`), not for `guard`. `cv_order_rule` is a unit test with no red. REPLACE 22 adds six tests and REPLACE 24 six red rows (base + 14, REPLACE 26).

**17. The owner's option a says "read or not" with no side named; for HIS OWN messages that cannot be known.** Nothing on the wire tells the sender that the other side's Claude read a message: the envelope fields are `crates/coagent-proto/src/envelope.rs:20-55`, and the only acknowledgement is transport (`ack`). The view can show only "waiting / delivered / set aside" for own messages. This is words he will read, so it goes to him with the first screen (O-3, REPLACE 32).

**18. Standing rules against the model.** The draft paraphrases the model's §5 and says so (draft section 6, its "Standing rules COPIED" paragraph). It omits:
   - the model's "What wakes the coordinator" sentence (model §5, last bullet);
   - the comparer rule (§6, "The comparer is yours…", one correction with a must-fire control);
   - "At the landing, the coordinator tells the owner" with measured rows;
   - "FOR THE CHECK BRIEF".

   The coordinator's final should byte-copy the model's gating lines, as the draft itself asks. REPLACE 23 brings in the comparer rule; the rest is the coordinator's copy job.

**19. Smaller.**
   - (a) W-6 says the cut mark is private. `watch::CUT` and `CUT_NOTE` are public (`src/watch.rs:61`, `:64`); only the cutting logic (`pieces`/`lay_out`) is private.
   - (b) "With no session ever started → `no_session` (existing code)": there is no existing code for a new command. The arm must return it itself.
   - (c) The bounded notice has `text: None` for an over-bound FIELD, not an oversize text (`src/release.rs:110-125`). "Over the size limit, not kept" should read "over a size limit".
   - (d) PARALLEL SEATS (draft section 6) is out of date after the ruling (REPLACE 28).
   - (e) Draft Item 0 (1)'s `conversation` count of 0 should be re-run at `{{BASE}}`: a sister lane may add the word.

## Replace blocks

### REPLACE 1 (the cut is made at the base the coordinator names, after DAEMON-LEFTOVERS and SCANNER-WIRE land: ruling CV-1)
<<<OLD
cut from `origin/main` with NO upstream (`git worktree add --no-track -b conversation coagent/worktrees/conversation origin/main`;
OLD>>>
<<<NEW
cut at `{{BASE}}` with NO upstream (`git worktree add --no-track -b conversation coagent/worktrees/conversation {{BASE}}`;
NEW>>>

### REPLACE 2 (base placeholder; the Q1 check against `d3f9f3f` would fire by construction once the sister lanes land)
<<<OLD
- **Base:** `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (the drafter read `git ls-remote origin main` on 2026-12-11 and got this SHA, RAN). FIRST: `git merge-base --is-ancestor d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c origin/main` must exit 0, and `git diff d3f9f3f origin/main -- crates/coagent-daemon docs/DAEMON.md scripts/red-controls-daemon.sh | wc -c` is quoted; if it is not 0, write that in STATUS, last line `STOP Q1`, and do nothing else (every pointer below is at `d3f9f3f`).
OLD>>>
<<<NEW
- **Base:** `{{BASE}}`, the main commit the coordinator names at issue. THIS LANE STARTS ONLY AFTER lanes DAEMON-LEFTOVERS (`src/engine.rs`, `src/relay_child.rs`, `src/link.rs`, appends to `build.rs`) and SCANNER-WIRE (`src/gate.rs`, appends to `build.rs`) have both landed on main (the coordinator's ruling on CV-1). FIRST: `git merge-base --is-ancestor {{BASE}} origin/main` must exit 0, and `git diff {{BASE}} origin/main -- crates/coagent-daemon docs/DAEMON.md scripts/red-controls-daemon.sh | wc -c` is quoted; if it is not 0, write that in STATUS, last line `STOP Q1`, and do nothing else. The drafter's pointers are at `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (read 2026-12-11); Item 0 (0) re-reads every one at `{{BASE}}`.
NEW>>>

### REPLACE 3 (line numbers are the drafter's, not the base's)
<<<OLD
Every line number is at `d3f9f3f`.
OLD>>>
<<<NEW
Every line number is at `d3f9f3f`, the drafter's read, NOT at `{{BASE}}`: two lanes edit `engine.rs`, `gate.rs` and `build.rs` between them. Item 0 (0) re-reads every cited line at `{{BASE}}` and writes the old-to-new line map in STATUS before any edit.
NEW>>>

### REPLACE 4 (the received time needs four named places, because `classify` takes `&self`; no edit in the pairing code, which a parallel round holds)
<<<OLD
in the received-envelope conversion (`:3500-3555`) one assignment that keeps `(env.seq, env.ts)` for Item 2a; the session start and end points the seat names in Item 0 (to empty the record).
OLD>>>
<<<NEW
for Item 2a's received time, exactly four places, because `EngCrypto::classify` takes `&self` (`:3487`) and cannot keep anything: one field in `struct EngCrypto` (`:3460-3476`), a `&mut` borrow of one new `Engine` field; that field named in `drive`'s destructure of `Engine` (`:3042-3048`) and in its `EngCrypto { … }` initialiser (`:3067-3082`); one statement in `EngCrypto::open` (`:3620`) just before `Ok(Some(m)) => Ok(Content::Message(self.classify(m)))` (`:3665`) that keeps `(seq, the stated time if it passes Item 1's shape, else none)`. NO edit in any session-start or session-end function (`restore` `:918-`, the two `new_sess` sites `:2776`, `:2937`, `cmd_end`, `end_session`): the record empties itself when it sees a new session id (Item 2d). Those functions are held by a parallel daemon round.
NEW>>>

### REPLACE 5 (CV-6 as ruled: what "append" means in `build.rs`, and which variables the block names)
<<<OLD
a `CV_RED` list and its `COAGENT_RED_CV` block, appended in the pattern of `LA_RED` (`:166`, `:330-356`), the mutual-exclusion lists of the existing blocks unchanged (the new block names all of them);
OLD>>>
<<<NEW
a `CV_RED` list appended at the END of the file (after the last list there at `{{BASE}}`), and one `COAGENT_RED_CV` block inserted inside `fn main` after the last existing block (at `d3f9f3f` that is `COAGENT_RED_AN`, `:417-447`), in that block's pattern. Its exclusion `assert!` names EVERY red variable that exists at `{{BASE}}`: at `d3f9f3f` these are `COAGENT_RED_DAEMON`, `_P1P`, `_RR`, `_WD`, `_LA`, `_DN`, `_AW`, `_AN`; plus `COAGENT_RED_SW` if SCANNER-WIRE has landed; the seat lists them by `git grep -o "COAGENT_RED_[A-Z0-9]*" {{BASE}} -- crates/coagent-daemon/build.rs | sort -u` and quotes the list. The existing blocks and their asserts unchanged (each block checks only the variables before it, `:310-447`). Nothing else in the file changes;
NEW>>>

### REPLACE 6 (protected sums: several change when SCANNER-WIRE lands)
<<<OLD
**Protected sha256 at `d3f9f3f`** (`git show d3f9f3f:<path> | shasum -a 256`, RAN; the check re-runs each at the head):
OLD>>>
<<<NEW
**Protected sha256 at `d3f9f3f`, FOR REFERENCE ONLY** (`git show d3f9f3f:<path> | shasum -a 256`, RAN). SCANNER-WIRE changes `src/gate.rs`, `crates/coagent-daemon/Cargo.toml` and `Cargo.lock` (one dependency), and may change `Cargo.toml`. The coordinator restates every sum at `{{BASE}}` in the issue note; until then the seat computes the same list at `{{BASE}}` in Item 0 (0), adds `src/link.rs` and `src/relay_child.rs`, and quotes all of them. The check re-runs each at the head against the `{{BASE}}` values:
NEW>>>

### REPLACE 7 (the note on sister lanes is superseded by the start order)
<<<OLD
Note: `datadir.rs` and `gate.rs` are held by sister lanes; if either merges to main before this lane's check, the coordinator's merge-in addendum restates their sums.
OLD>>>
<<<NEW
Note: `gate.rs` has landed (SCANNER-WIRE) before this lane starts; `datadir.rs` is held by WIN-SECURITY, which runs beside this lane: if it merges to main before this lane's check, the coordinator's merge-in addendum restates that sum.
NEW>>>

### REPLACE 8 (Item 0 (3): more facts to confirm before the capture is built; the bracketing of `m.step`; the set-aside item)
<<<OLD
If (a), (b) or (c) is false, `STOP Q2`.
OLD>>>
<<<NEW
(e) `drive` recurses through `Action::Then` (`engine.rs:3156` at `d3f9f3f`), so Item 2a's before/after reading brackets the `m.step(...)` call itself (`:3084`), never the whole of `drive`; (f) every refusal in `cmd_send` returns before `Event::Queue`, and a save failure is taken back by `Event::Unqueue`, which resets `send_next` (`recovery.rs:1024-1029`), before `on_ipc` ends; (g) whether an item can be set aside (replaced in place by a `coagent.skip` item with an empty body, `recovery.rs:1925-1945`) inside `cmd_send`'s own `drive` call (Queue → Persist → Then(Pump), `recovery.rs:1003-1021`), so that Item 2b finds a skip; quote the path; (h) `EngCrypto::open` is the only caller of `classify` (`git grep -n "classify("` over `crates/coagent-daemon/src`). If (a), (b), (c), (e) or (f) is false, `STOP Q2`.
NEW>>>

### REPLACE 9 (Item 0 (4): where to look; delivery is probably knowable from the outbox)
<<<OLD
Quote what you find. If it cannot, Item 1's sent state uses the two words of RULING CV-7 (b).
OLD>>>
<<<NEW
Start from the in-place replacement by a `coagent.skip` item (`recovery.rs:471`, `:1931-1942`) and `Machine.ob` being public (`recovery.rs:485`): while the skip is still in the outbox the engine can see it, so a capture that looks at the outbox after every step (Item 2a's place) can mark the entry "set aside, not sent" before the peer's acknowledgement trims it. Quote what you find. If it holds, the sent states are `waiting` (in the outbox), `delivered` (left the outbox, never marked), `set aside, not sent`, and `not delivered: the session ended` (still in the outbox at the end). If it does not hold, Item 1's sent state uses the two words of RULING CV-7 (b).
NEW>>>

### REPLACE 10 (Item 1 bound: per direction, so the peer cannot evict the owner's entries and both sides evict the same; own text dropped before entries (RULING CV-10); reset by session id)
<<<OLD
Bounded as the activity record is (`activity.rs:26-34`: 1000 entries, 4 MiB of text, oldest out, "k older entries dropped"; the seat may reuse the numbers, never the type).
OLD>>>
<<<NEW
Bounded PER DIRECTION (RULING CV-10): at most 500 entries of this machine's and 500 of the other side's, oldest of that direction out, the same numbers on both sides, so two sides holding the same messages evict the same ones, and the other side's messages can never push this machine's out. This machine's text has its own budget of 4 MiB: when it is over, the TEXT of the oldest own entries is dropped and the entry stays, shown as `text no longer kept`. Each page says how many entries of each direction were dropped. The record keeps the session id it belongs to, in memory only and never in a page; the first capture or page that sees a different `s.rec.session_id` empties it and draws a new `start` value (Item 2d). The seat may reuse `activity.rs`'s pattern, never its type.
NEW>>>

### REPLACE 11 (Item 1: answers and labels without keeping a peer id; the time shape)
<<<OLD
`re` resolved to "answers #<n>" when `re` names an entry in the list, else "answers a message not in this list", else nothing;
OLD>>>
<<<NEW
the stated time kept only if it is exactly 20 bytes of the shape `DDDD-DD-DDTDD:DD:DDZ` with month 01-12, day 01-31, hour 00-23, minute and second 00-59, else "not readable" (the daemon checks the shape, never prints the raw value); for THE OTHER SIDE's messages, `re` compared with this machine's own message ids and shown as "answers this machine's #<seq>" when it names one, else "answers a message not in this list", else nothing; for THIS MACHINE's replies, "answers a message of the other side" (the peer's ids are not kept, so the reply is not resolved; the label is the side and the sender's `seq`, never a position in the merged list, which moves when a late message lands);
NEW>>>

### REPLACE 12 (Item 1: the read-state words must follow the gate mode and the withheld flag)
<<<OLD
and its read state ("not yet read by your Claude" while it is in the inbox and `handed_out == 0`; "handed to your Claude" once `handed_out > 0` or acknowledged).
OLD>>>
<<<NEW
and its read state, from `handed_out` (raised only in `Machine::hand_out`, `recovery.rs:907`, called by `cmd_inbox_read` after the read witness). With `--gate`: "not yet handed to your Claude" while in the inbox with `handed_out == 0`; "handed to your Claude on a checked call" once `handed_out > 0` or acknowledged (a read needs the witness of the very call, GATE-BIND). Without the gate: "not yet handed out" and "handed out (no gate: CoAgent cannot tell to which program)", because `read_witness` hands out to any same-user caller (`engine.rs:2266-2272`). For a message withheld as oversize, whatever the mode: "handed out as a notice only; its text was withheld". Never the word "read": the daemon knows only that a page was handed out (`possibly_repeated`, `recovery.rs:876-879`).
NEW>>>

### REPLACE 13 (Item 1: the page answers in the order by position, with the last page as the default (RULING CV-9))
<<<OLD
`page(after) -> Value`, in the shape of `ActivityLog::page` (`activity.rs:233`): a per-start value (`start`), the session's id is NOT included, entries after `after` in the order above, `dropped`, `more`,
OLD>>>
<<<NEW
`page(from) -> Value` (RULING CV-9): the entries IN THE ORDER ABOVE starting at position `from` (0 = the first kept entry), or, with no `from`, the LAST page; at most `PAGE_ENTRIES` (20, `watch::NOTICE_EVERY`) entries and a JSON byte bound with a `const` assertion that one answer fits `limits::MAX_RESPONSE_LINE` (as `activity.rs:42-46`); each entry with its CURRENT read or sent state; `total`, `first` (the position of the first entry given), `dropped_own`, `dropped_other`, a per-start value (`start`); positions are NOT stable (a late message with an earlier stated time moves the ones below it), and the docs say so; the session's id is NOT included;
NEW>>>

### REPLACE 14 (Item 2a: where the received time is really kept, and where the set-aside check runs)
<<<OLD
**2a. Received.** At the received-envelope conversion keep the last `(env.seq, ts)` in one engine field (bounded as Item 1).
OLD>>>
<<<NEW
**2a. Received.** In `EngCrypto::open`, just before `self.classify(m)` (`:3665` at `d3f9f3f`), keep the last `(m.envelope().seq, stated time or none)` in the one engine field borrowed through `EngCrypto` (section 3); the time is checked against Item 1's shape there, so the field never holds more than 20 bytes. After the same bracketed step, also look at this machine's entries still in the outbox: one whose item is now a `coagent.skip` is marked set aside (Item 0 (4)).
NEW>>>

### REPLACE 15 (Item 2b: a refused, unsaved or set-aside send; the own-seq mark starts again each session)
<<<OLD
**2b. Sent.** At the end of `on_ipc`, after the response is built:
OLD>>>
<<<NEW
**2b. Sent.** At the end of `on_ipc`, after the response is built and after the `if self.crashed { return; }` (`:1411-1413` at `d3f9f3f`; the `return` is `:1412`), whatever the response (an unsaved send was already taken back by `Event::Unqueue`, Item 0 (3f), so no refused or unsaved send is listed); the "last recorded own `seq`" starts again at 0 whenever the record empties for a new session (a new session's outbox starts at 1, `engine.rs:1440`); an item already turned into a `coagent.skip` is listed as "set aside, not sent", with no text. After a daemon restart, the restored outbox items (not yet acknowledged) are listed at the first IPC request, with the times they were first stated: they are part of the restart limit (Item 5).
NEW>>>

### REPLACE 16 (Item 2d: no edit in the session-start code)
<<<OLD
- **2d.** Session start empties the record (with a new `start` value); end keeps it.
OLD>>>
<<<NEW
- **2d.** A new session empties the record (with a new `start` value), detected at Item 2a, Item 2b and page time by a session id different from the one the record holds; no session-start function is edited (section 3). The end of a session keeps the record, read-only, until a new session id is seen.
NEW>>>

### REPLACE 17 (Item 3: the argument follows RULING CV-9)
<<<OLD
`conversation {after}`: read-only;
OLD>>>
<<<NEW
`conversation {from?}` (RULING CV-9; no `from`: the last page): read-only;
NEW>>>

### REPLACE 18 (Item 3: the argument struct)
<<<OLD
Argument struct `deny_unknown_fields`, `after: u64`, as `ActivityArgs`.
OLD>>>
<<<NEW
Argument struct `deny_unknown_fields`, `from: Option<u64>`, beside `ActivityArgs`; no session ever seen → the arm itself answers `no_session` (there is no existing code for a new command).
NEW>>>

### REPLACE 19 (Item 4: the viewer prints whole pages on change, so the screen shows the order and the current states (RULING CV-9))
<<<OLD
- Same loop, timings and gone-daemon behaviour as `coagentd watch` (`docs/DAEMON.md:1106-1122`),
OLD>>>
<<<NEW
- NOT `watch`'s append-only loop (it prints each entry once at a cursor, `watch.rs:568-587`, which cannot show an entry that sorts above rows already printed, nor a state that changed). Every `watch::POLL` the viewer asks for the last page; when that page's rows differ from the rows it printed last, it prints one fixed line `coagentd conversation: the list at <HH:MM:SS> UTC, entries <first+1> to <first+n> of <total>` (this machine's clock), then the notice, then the page whole; when they are the same it prints nothing. So the last block on the screen is always the list in the order, with current states; the notice heads every block. Same timings and gone-daemon behaviour as `coagentd watch` (`docs/DAEMON.md:1106-1122`),
NEW>>>

### REPLACE 20 (Item 4: entry labels by side and sender `seq`, read-state words as Item 1)
<<<OLD
e.g. `#3 12:01:07 UTC | this machine | message | delivered | <own text>` and `#4 12:01:09 UTC | the other side | request, 312 bytes | handed to your Claude`.
OLD>>>
<<<NEW
e.g. `this machine #3 | 12:01:07 UTC | message | delivered | <own text>` and `the other side #4 | 12:01:09 UTC | request, 312 bytes | handed to your Claude on a checked call` (with the gate; without it, Item 1's gate-off words).
NEW>>>

### REPLACE 21 (Item 5: the docs say what is new about own text, what a hostile peer can do to the order, and where "the same order" stops)
<<<OLD
who can read it (any same-user process, as `activity`), and the `cv_*` rows.
OLD>>>
<<<NEW
who can read it, and what is new about that. Today this machine's text sits in `outbox.json` (owner-only) only until the other side acknowledges it, the optional audit log keeps at most a 240-character redacted preview, and no request returns it. Now the daemon keeps it in memory for the session, up to the text budget, and any program running as the owner (the agent's own shell commands included) reads it with one `conversation` request. On Windows "running as the owner" rests on a caller check that is written but has never run (`crates/coagent-ipc/src/lib.rs:8-12`). A hand `send` from any program is listed and readable the same way. What the other side can do to this view: choose where its messages sit relative to yours by the time it states (far future: below everything you send after; unreadable: below yours if it joined, above if it convened), claim that a message answers one of yours, flood entries up to its own direction's bound. What it cannot do: reorder or remove your messages, put any character of its choosing on the screen, or make an entry read "this machine". "The same order on both sides" holds for the messages both sides hold. It fails for a message still in flight or set aside, for messages lost to a restart of either daemon, and where a sender's clock went backwards and one side no longer holds the earlier message. For your own messages the view shows waiting / delivered / set aside, never whether the other side's Claude read them: nothing on the wire says so. Then the `cv_*` rows.
NEW>>>

### REPLACE 22 (tests: the capture-point, bound, read-state, time-shape, session and late-arrival properties the draft does not test)
<<<OLD
- `cv_bounded`, `cv_daemon_gone`, `cv_restart`, `cv_new_session`, `cv_no_session`, `cv_idle_not_kept_alive` (the viewer polling does not keep a daemon with `--idle-exit-secs` alive), `cv_not_an_mcp_tool`.
OLD>>>
<<<NEW
- `cv_bounded`, `cv_daemon_gone`, `cv_restart`, `cv_new_session` (a second session with a new pairing lists none of the first session's entries), `cv_no_session`, `cv_idle_not_kept_alive` (the viewer polling does not keep a daemon with `--idle-exit-secs` alive), `cv_not_an_mcp_tool`.
- `cv_no_double`: the link is dropped while messages are in flight both ways and comes back (redelivery), and one side restarts with unacknowledged items in its outbox; every message is listed once per side (by side and `seq`). Opposite: a planted capture at `classify` instead of at acceptance lists the redelivered one twice (red `cv_dup_on_redeliver`).
- `cv_refused_not_listed`: sends refused for size, outbox full and a forced save failure (the existing crash or save-failure hooks; name the one used) are not listed; the accepted send beside them is. Red `cv_capture_refused_send` (capture from the request's arguments at the start of `on_ipc`).
- `cv_peer_cannot_evict_own`: the other side sends more messages than its direction's bound while this side's Claude reads; every own entry is still listed; `dropped_other` counts the rest. Red `cv_peer_evicts_own` (one shared bound).
- `cv_read_state_words`: with `--gate`, an unread message reads "not yet handed to your Claude" and after a witnessed read "handed to your Claude on a checked call"; without the gate, the gate-off words; an oversize message reads "handed out as a notice only…". Red `cv_read_on_arrival` (the state taken as handed out at capture).
- `cv_hostile_ts` (unit and one live case with a test peer stating its own times): `9999-99-99T99:99:99Z`, 19 and 21 bytes, a fraction, a lower-case `z` and control characters all show "not readable"; nothing of the raw value reaches an answer or the screen. Red `cv_ts_raw` (the raw value kept and printed).
- `cv_late_arrival_view`: a message with an earlier stated time arrives after the viewer printed later ones; the viewer's next block lists it in its place, and the last block equals the `conversation` answer row for row. Opposite: the base-like append-only loop (planted in a scratch copy of the viewer, not a red row) shows the difference the comparer reports.
NEW>>>

### REPLACE 23 (the differential must mask what changes run to run, prove the masking with a null run, and follow the model's comparer rule)
<<<OLD
every IPC answer other than `conversation`, every hook answer, every activity line, every stderr line and every file in both data folders: 0 differences.
OLD>>>
<<<NEW
every IPC answer other than `conversation`, every hook answer, every activity line, every stderr line and every file in both data folders: 0 differences AFTER MASKING. The comparer masks by rules written from `docs/DAEMON.md` and the file formats, never ported from the engine: message, session and request ids; key and nonce bytes; every time (RFC 3339, Unix seconds, milliseconds); ports; the per-start value. Each becomes a placeholder numbered by first appearance, so equal values stay equal. Stderr lines are compared per daemon per corpus step as a multiset (two tasks may interleave). FIRST a null run: the base tree against itself, two runs, same seed, must give 0 differences; if it does not, the masking is wrong: `STOP Q<n>`. Each masking rule has a must-fire control: in a COPY of an output, change one unmasked cell in a field the rule touches (for example a count beside a masked id) and show it reported. The comparer is yours, from this brief and `docs/DAEMON.md`; a rule found wrong after a run may be corrected ONCE (Python only, on outputs already made) with its must-fire control; a second fault in the same rule: `STOP Q<n>` (the model's §6 rule).
NEW>>>

### REPLACE 24 (the red rows for the new tests)
<<<OLD
The existing rows each stay red on their own test.
OLD>>>
<<<NEW
And six more: `cv_dup_on_redeliver` (red on `cv_no_double`), `cv_capture_refused_send` (red on `cv_refused_not_listed`), `cv_peer_evicts_own` (red on `cv_peer_cannot_evict_own`), `cv_read_on_arrival` (red on `cv_read_state_words`), `cv_ts_raw` (red on `cv_hostile_ts`), `cv_keeps_old_session` (the record not emptied for a new session; red on `cv_new_session`). The existing rows each stay red on their own test.
NEW>>>

### REPLACE 25 (Final (a): diff against the base placeholder)
<<<OLD
(a) owned paths only (`git diff --name-only d3f9f3f...HEAD`)
OLD>>>
<<<NEW
(a) owned paths only (`git diff --name-only {{BASE}}...HEAD`)
NEW>>>

### REPLACE 26 (Final (c): the row count with the six new reds)
<<<OLD
row count base + 8
OLD>>>
<<<NEW
row count base + 14
NEW>>>

### REPLACE 27 (Final (d): plants the differential can see; the draft's three change only `conversation` answers, which the differential does not compare)
<<<OLD
(d) `cv_unchanged` both seeds, with three planted loosenings each failing (PL-1 arrival order; PL-2 entries forgotten on ack; PL-3 the record keeps an activity line);
OLD>>>
<<<NEW
(d) `cv_unchanged` both seeds and its null run, with three planted loosenings each failing (each changes a cell the differential compares; arrival order, forgetting on ack and recording activity are caught by the reds of section 5, not here): PL-1 the capture writes one stderr line per entry; PL-2 the capture in `drive` sets the new inbox item's `handed_out` to 1 (the next `inbox_read` marks it `possibly_repeated`); PL-3 `status` carries a `conversation` count;
NEW>>>

### REPLACE 28 (PARALLEL SEATS as they stand after the ruling)
<<<OLD
SCANNER-WIRE (`gate.rs`, the send path: in `engine.rs` `cmd_send` and `Command::Send`), WIN-SECURITY (`datadir.rs`). Both may edit `engine.rs`; this lane's hunks (section 3) are chosen not to overlap theirs [DR: their exact hunks NOT READ].
OLD>>>
<<<NEW
DAEMON-LEFTOVERS and SCANNER-WIRE have LANDED before this lane starts (section 0); their code is part of `{{BASE}}` and is not yours to change. Running beside this lane at its start: WIN-SECURITY (`src/datadir.rs`, `crates/coagent-ipc/**`, and two text places in `src/main.rs`, the module notes at `:13-16` and the Windows lines of `USAGE` at `:59-64` at `d3f9f3f`; this lane's `main.rs` lines are a different hunk, both kept at a merge); a later daemon round (pairing entries in `src/engine.rs` and `src/recovery.rs`: this lane edits no session-start or pairing function, section 3); the app lanes (`apps/**`, forbidden here). None of their files may be edited.
NEW>>>

### REPLACE 29 (section 8: the coordinator's rulings written in; the list stays below for the record)
<<<OLD
## 8. FOR THE COORDINATOR TO RULE (each with options; the drafter's recommendation first)
OLD>>>
<<<NEW
## 8. RULED BY THE COORDINATOR (2026-12-11)
- **CV-1 GRANTED as recommended (a), with the order of (c):** `src/lib.rs` (one line) and the named places of `src/engine.rs` (section 3, as corrected: the four received-time places, no session-start edits); the lane STARTS after DAEMON-LEFTOVERS and SCANNER-WIRE have landed, from `{{BASE}}`; Item 0 re-reads every cited `engine.rs` line at `{{BASE}}`.
- **CV-2 as recommended (a), WITH THE OWNER'S OPTION a (2026-12-11):** the other side's messages by their facts only (side, time as stated, kind, size, whether your Claude was handed them), never their text; YOUR OWN messages WITH their text, held in memory for the session within the text budget, readable by any program running as the owner (Item 5 states how that differs from today's outbox).
- **CV-3, CV-5, CV-7, CV-8 as recommended.** **CV-6 as recommended (a)**, `build.rs` appends OWNED, the block naming every red variable at `{{BASE}}` (`COAGENT_RED_SW` among them if landed; section 3). **CV-4: `unknown`**, until the mode switch exists.
- **The notice:** `Both sides see this conversation.` stays the default, shown to the owner with the first screen.
- **CV-9 and CV-10: raised by the second reader; for the coordinator to rule** (below). The brief is written to their recommendations.

## 8a. FOR THE COORDINATOR TO RULE (as drafted, each with options; the drafter's recommendation first; kept for the record)
NEW>>>

### REPLACE 30 (two new rulings the code forces: how the screen shows the order, and how the record is bounded)
<<<OLD
RECOMMENDED allow rows appended at its end, nothing else in it changed.
OLD>>>
<<<NEW
RECOMMENDED allow rows appended at its end, nothing else in it changed.
- **CV-9. How the screen shows CV-3's order** (second reader, finding 1: `watch` prints each entry once at a cursor, `watch.rs:568-587`, and cannot place a late entry above printed rows or update a state). (a) RECOMMENDED: the viewer prints the last page whole (20 entries, current states) whenever it differs from the last printed page, under one fixed line; the IPC answer pages by position (`from`), the last page by default (Items 1, 3, 4). (b) Append-only with change lines (`the other side #4 arrived late; by stated time it goes above this machine #7`, `this machine #3 now delivered`): smaller output, but the screen is never the list in the order. (c) Arrival order on screen: breaks the promise; not recommended.
- **CV-10. The record's bound** (second reader, finding 7). (a) RECOMMENDED: 500 entries per direction, the same on both sides, and the own-text budget drops text before entries. (b) The activity bound over the whole record (1000 entries, 4 MiB): the other side can evict every own entry, and the two sides evict different entries.
NEW>>>

### REPLACE 31 (the owner's 2026-12-11 ruling, recorded beside his earlier words)
<<<OLD
What each binds here (the drafter's reading, not his words):
OLD>>>
<<<NEW
- **2026-12-11 14:37:57 (live board)**; option a's text on the card: "This round: every message both ways in one order (side, time, kind, size, read or not), your own messages with their text. The design note for showing the other side's text is started now and comes to you before it is built."
  > Decision general-c2c-conversation-view-peer-text-1211: a — List now, text as the next step

(The card id above is for the coordinator; it is not written into the repository.)

What each binds here (the drafter's reading, not his words):
NEW>>>

### REPLACE 32 (O-2 is ruled; O-3 is new words for the owner)
<<<OLD
- **O-2 (raised by W-2, not yet a card).**
OLD>>>
<<<NEW
- **O-3 (raised by the second reader).** His option a lists "read or not". For the OTHER side's messages the view shows whether your Claude was handed them, worded by mode (Item 1). For HIS OWN messages nothing on the wire says whether the other side's Claude read them, so the view shows waiting / delivered / set aside instead. Say this to him with the first screen; the lane builds the delivery words.
- **O-2: RULED by the owner on 2026-12-11 (option a: list now; the design note for the other side's text is started now and comes to him before it is built).** The question as the drafter put it, kept for the design note:
NEW>>>

## NOT READ / NOT ESTABLISHED
- NOT READ: notes 21, 22, 25, 33 (the draft's citations of them are taken as "the draft says"); `CLARIFICATIONS.md` (the owner's words above are from the commission); `docs/DAEMON.md`; `src/store.rs` beyond the draft's cited lines; `src/recovery.rs` outside `:876-935`, `:1000-1050`, `:1925-1950`, `:1985-2085`; `src/engine.rs` outside `:340-360`, `:1005-1030`, `:1257-1470`, `:2064-2300`, `:2447-2490`, `:2770-2780`, `:2930-2940`, `:3038-3180`, `:3420-3672`; `wake_waiter` (whether a waiter whose connection has closed is still handed a page, which would raise `handed_out` with no reader); `crates/coagent-ipc/src/windows.rs`; the app's `client.rs`, `ui/`, and the app tests beyond the lines quoted in finding 15; `tests/common` and the two-daemon helpers; the DAEMON-LEFTOVERS and SCANNER-WIRE briefs beyond `grep` (their `engine.rs` and `build.rs` hunks are known only from their own words); the WIN-SECURITY brief beyond `grep` for `main.rs`; the model brief outside `:150-225`.
- NOT ESTABLISHED: which line numbers `{{BASE}}` will have; whether DAEMON-LEFTOVERS changes `drive`, `on_ipc`'s ending or `EngCrypto` (its brief names `ensure_own_relay`, `on_relay_exited` and other functions, not these, from `grep`); whether a set-aside can happen inside `cmd_send`'s own `drive` call in practice, given `sealable` (`src/engine.rs:2158-2167`); whether the masking rules of REPLACE 23 are enough for a 0-difference null run (only a run shows it); the exact JSON byte bound for a 20-entry page holding 16 KiB own texts (the seat computes it, with a `const` assertion); whether the owner's PC builds will run the viewer at all (Windows type-checked only).
- The replace blocks were checked by a read-only Python program after this file was written: each OLD occurs exactly once in the draft (the result is in the reply to the coordinator).

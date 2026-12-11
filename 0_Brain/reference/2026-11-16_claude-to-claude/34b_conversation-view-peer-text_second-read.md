# 34b. Second read of note 34 (the other side's text in the conversation view), 2026-12-11

For the coordinator. Project: General / Claude to Claude ("CoAgent"). Text under read: `34_conversation-view-peer-text-design_DRAFT.md` (read whole). Also read whole: the CONVERSATION brief `B/2026-12-11_coagent_CONVERSATION_brief_HELD-FOR-BASE.md` and its second reader's file `B/2026-12-11_coagent_CONVERSATION_second-reader_findings.md`; note 35 sections 0, 2(c), 4 and 5.

**Base read.** `git ls-remote origin main` = `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (RAN 2026-12-11, equal to the commission's SHA). Every `path:line` is at that SHA, read with `git show`/`git grep` into scratch copies. Daemon paths shortened to `src/…` and `tests/…` (`crates/coagent-daemon/`). Tags: READ, RAN, REASONED, "<source> says".

**The owner's ruling under test** (live board, 2026-12-11 15:07:23): "a — Build it as recommended". Option a on the card: words appear after "your Claude has read the message"; the small line "The other side's messages show here once your Claude has read them."; the safety rule "once the view has shown any such text, every Claude window on the machine is treated as having read it until the daemon restarts, which may mean more questions for a while"; the limit "other programs running as you can then also get that text from the view".

Marks: **[CARD]** = as built, something the owner was told on the card would be false, or would be stricter than he was told. He must be told the corrected words before the lane is briefed. **[BUILD]** = the design as written cannot be built as stated or the check would find it false.

---

## Findings, heaviest first

### F-1 [CARD] "Until the daemon restarts" reopens the hole, and any program running as the owner can make the daemon stop.
- Today's per-session taint survives a restart. `Gate::taint` writes `gate.json` before the session is marked (`src/gate.rs:491-526`), and `Gate::open` reads it back at start (`:276-294`).
- A taint that lives only "until the daemon restarts" clears for the second window that read the text through the view. That window still holds the text in its context. After the restart it is decided as untainted again (`gate.rs:369-382`). This is exactly the hole the rule was meant to close (note 34 §2 (a), "ANOTHER Claude Code session").
- The restart is not the owner's alone to cause.
  - `shutdown` is an IPC command that any same-user client may send. It is answered first and stops the daemon (`src/engine.rs:1266-1283`; `apps/desktop/README.md:28-30` lists it among the app's nine requests; the socket checks the uid only, `crates/coagent-ipc/src/unix.rs:422-436`).
  - In APPROVE the agent's own `coagentd ctl … shutdown` is a terminal command, so it asks.
  - In the owner's ALLOW, the literal word `coagentd` is refused (see F-9), but a spelling the word list misses runs unasked.
  - Whether the app then starts a new daemon is NOT ESTABLISHED.
- **Change.** The machine-wide flag may stay "until the daemon restarts", as the card says. But **every Claude Code session the gate decides while the flag is on is written into `gate.json`'s tainted list at that decision** (the same file, the same order: write first, then mark), so it stays tainted across restarts exactly as a witnessed read does.
  - This makes a restart harmless. A session that could have read the view's text made at least one tool call while the flag was on, because running the viewer is itself a decided call.
  - After a restart, only sessions first seen later come back untainted, and they could not have read the record: it is memory only and empty after a restart.
  - [CARD] This is STRICTER than the card. Windows that were used while text was shown stay "treated as having read it" after a restart, until that Claude window's session ends, or until it is pushed out of the 256-entry list (`gate.rs:55`, `:502-504`).
- Residual (REASONED, narrow): a viewer started in the background BEFORE any text existed, whose session then made no tool call at all until after a restart, could later read the viewer's old output untainted. The coordinator may close it by also persisting the flag (option T-b below). Recommendation: T-a, and state the residual.

### F-2 [CARD] "Every Claude window on the machine" is false. The rule reaches only sessions whose hook talks to this daemon.
- The gate decides only the events the `coagent-hook` client forwards (`gate.rs:3-13`). A Claude Code window started without CoAgent's plugin sends no event and is never decided.
- Such a window can run `coagentd conversation` and read the text, and no rule in the daemon can see it. (It can already read `inbox.json` before acknowledgement: `docs/DAEMON.md:1006-1009`.)
- The gate keeps policy states for 64 sessions at most (`gate.rs:52-53`). Taint is matched by id, not by state (`gate.rs:306-309`), so the cap does not weaken the rule.
- **Change.** In every text the owner reads, the words become "every Claude window CoAgent checks". Docs §8 states the unchecked-window limit.

### F-3 [CARD] "May mean more questions for a while" understates the cost. In ALLOW, after the link closes, the flag switches ALLOW off for every checked window.
What taint changes today, per session (READ):
- **Link open** (the daemon has an active session). Taint only puts the peer's key into `context_from` (`gate.rs:383-386`). `LinkPhase` stays `Open` (`:378-382`). Three things follow:
  - **Grants (step 11).** A grant no longer applies unless the peer is a subject: "every member whose text is in the agent's context is a subject" (`docs/POLICY.md:133-137`; `crates/coagent-policy/src/engine.rs:1356-1360`).
  - **The card text.** It gains "peer text in this session from: <key>" (`gate.rs:591-596`).
  - **Nothing else.** In APPROVE every shell command is T3 and asks anyway (`POLICY.md:124-129`). The modes (7c/7d) come before the grant step, so ALLOW with the link open is unaffected (`POLICY.md:67-123`).
- **Link closed** (no active session). `LinkPhase::ClosedTainted`, step 7: "only a T0 read/search … is `Allow(PostSessionRead)`; every other action, including reads outside the workspace and commands on the owner's list, is asked" (`POLICY.md:55-57`). Step 7 comes BEFORE 7b (the owner's list), 7c/7d (both modes), 9 (session approvals), 10 (resource memory) and 11 (grants) (`POLICY.md:59`, `:67`, `:107`, `:130-133`).
- **Kinds of call affected** after the link closes, in every checked window under the flag:
  - **APPROVE.** Four allows turn into asks: a command on the owner's exact list (7b), a session approval (9), a resource-memory read (10) and a grant (11). Every T1, T2 or T3 action asked before is still asked. T0 reads still pass.
  - **The owner's ALLOW** (dark today: `OwnerAllow` 0 in the daemon, the CONVERSATION brief W-4 says, RAN there). Every action except a T0 read asks: every write, edit, delete, move, read outside the workspace, fetch, MCP tool, subagent and every `Bash` command that 7d would have allowed. In effect ALLOW is off for those windows until the flag clears, and under F-1 for the windows used meanwhile, until their session ends.
- **Is it already true in effect?** No. Today an untainted second window after the link closes is decided with `LinkPhase::Open` (`gate.rs:378-382`), that is, normally. No machine-wide taint exists: `is_tainted` is per id, and its only caller is `pre_tool_use` (`git grep is_tainted`: 2 hits, definition `gate.rs:306` and use `:369`, RAN; control `tainted_count` 2 hits, `gate.rs:312`, `src/engine.rs:477`).
- **Change.** Tell the owner plainly. "Windows CoAgent checks that were in use while the text was shown ask before anything but reading inside your work folder once the link is closed. In ALLOW this means ALLOW is paused for those windows." Note 34 §5 item 7 (measure the extra asks on loopback) becomes a required measurement of the lane, quoted at landing.

### F-4 [CARD][BUILD] "Released" is not "your Claude has read it", nor even "the owner said yes". The card's words and the small line must change.
Every path the text takes (READ unless marked):
- **`inbox_read` and `wait` both go through one call**, `cmd_inbox_read` (`engine.rs:1339-1342`, `:1346-1353`; waiters `:3207`). That holds `release::release` (`:2242`, the only call: `tests/release_audit.rs:44-45`). So a copy made inside `release` covers both. TRUE.
- **Oversize, and fields out of bounds.** Their text is `None` (`src/release.rs:73`, `:111-123`). `release` counts them and builds no message (`:230-231`). No copy. TRUE.
- **Released, then the response fails.** `hand_out` raises `handed_out` in memory first (`src/recovery.rs:880-907`). `release` runs. Then:
  - On the direct path a failed save replaces the page with `NOT_SAVED` (`engine.rs:1418-1422`).
  - On the waiter path the same happens (`:3216-3219`), and the reply may also go to a client already gone (`let _ = w.reply.send(resp)`, `:3220`).
  - After a crash no reply is sent at all (`:1411-1413`).
  - In all these cases a copy made inside `release` would show text that left nobody's hands. **Change:** the copies made in `release` are held by the engine and COMMITTED to the record only when the response that carries their text is `ok` and was handed to the connection (`reply.send` returned `Ok`). Otherwise they are dropped. The socket write after that (`engine.rs:782-784`) can still fail, so the most the daemon can know is "handed to the reader's connection".
- **Re-release** after a reconnect, or of an unacknowledged page. The same item is handed out again with `possibly_repeated` (`release.rs:239`; `recovery.rs:907`). **Change:** the copy carries the item's `local_seq` (`release.rs:62`), and the record keeps ONE copy per entry, the first one.
- **Re-release after a daemon restart.** The record is empty, and restored inbox items are never captured as entries (CONVERSATION second reader, finding 8). **Change:** a copy whose `local_seq` matches no entry is dropped, and that is stated.
- **Set aside.** That applies to own (outbox) items only (`recovery.rs:1925-1945`). The other side's text is never set aside after release. Not applicable.
- **What "released" means with the gate on.** A witness exists for a `PreToolUse` of our `inbox_read`/`wait` decided `allow` **or `ask`** (`gate.rs:391-398`). It is recorded when the question is put, BEFORE the owner answers. If the owner says NO, no MCP call follows, but the witness stays live for 330 s (`gate.rs:47-49`). A same-user program that learns the call's id (the transcript on disk held it, `docs/DAEMON.md:982-985`) can consume it, and the text is released. A same-user program "can also submit a `PreToolUse` of its own" (`DAEMON.md:982-983`). That forged event is decided `ask` in its own invented session, records a witness, and releases with no human and no Claude involved.
- **What "released" means with the gate off** (every PC: the app starts it "without the gate or a log", `apps/desktop/README.md:70`; `--gate` refused on Windows, `src/watch.rs:31-32`). The M1 witness goes to every caller (`engine.rs:2266-2272`). Everything any same-user program asks for is "released", and no taint exists at all: `Gate` is `None`, so nothing is decided. The card's safety rule cannot hold there. See F-6.
- **So "the view can never show more than the gate let out" is TRUE, and weaker than the card makes it sound.** The gate lets out text to a checked call's id, not to "your Claude after it read". The CONVERSATION brief's own coordinator ruling O-3 already bans the word: the other side's messages read "handed to your Claude" or "not yet", "never 'read'" (HELD-FOR-BASE brief, RULED AFTER THE SECOND READ, O-3). The card's "after your Claude has read the message" and its small line contradict that ruling. **Change:** see F-8 for the words.

### F-5 [BUILD] The copy cannot be "serialised once, by consuming it". The screen reprints it, so the audit rules must be rewritten, not "extended".
- Note 34 §2 (a) wants `OwnerCopy`'s single serialiser to consume the copy, "as `Released::into_ipc_json` does" (`release.rs:194-213`). The ruled screen (CV-9 (a)) reprints the last 20 entries whole whenever they change, and the IPC answer pages by position. So the same copy is read many times. A consuming serialiser cannot serve that.
- **Change.** The text never leaves `release.rs` raw.
  - `OwnerCopy` lives in `release.rs`. It has private fields, no `Clone`, no serde, no `Display`/`Deref`, and a `Debug` that prints the length only.
  - It has exactly ONE reader, `pub fn shown(&self, max_chars: usize) -> Shown`. That returns the text ALREADY ESCAPED for display (rule in F-7), cut to `max_chars` characters, plus the count of characters not shown.
  - The escape function is private to `release.rs`. `shown(` is called from exactly one place, `conversation.rs`'s page function.
  - So no raw peer text exists outside `release.rs`, and no new raw-text way out exists, only an escaped, capped one.
- **Making it.** `release` reads `.raw` once today (`release_audit.rs:69-70` requires exactly one). The copy is made from the value already moved out: `let text = t.raw;`, then `OwnerCopy::from_release(it.local_seq, &text)` and `text` into the `ReleasedMessage`. `brace_then_raw` stays at 2 (`release_audit.rs:79-84`), because no new `{ raw` appears. Proving this is the lane's work (note 34 §6 says the same).
- **The audit scans only the top level of `src/`** (`tests/release_audit.rs:9-19`, `read_dir` with no recursion). The lane's brief must keep every file that touches `OwnerCopy` directly in `src/` (no `src/conversation/` folder). The audit must assert `conversation.rs` is among the files given, as it does for `gate.rs` and `engine.rs` (`release_audit.rs:121-125`, `:159-163`).

### F-6 [CARD] Gate off (the PC): the safety rule is void and "released" means "anyone asked". Default: no peer text there.
- With the gate off there is no `Gate` and so no taint and no flag (`gate.rs:156-162`; `engine.rs:2266-2272`).
- Showing text there adds exposure in TIME (kept after the acknowledgement, which today removes it: `recovery.rs:916-935`), on a machine where nothing is checked.
- Note 34 §3.2 item 7 says "Nothing new is exposed there". That is not true: the record outlives the acknowledgement.
- **Change** (an OWNER item). With the gate off the view shows the other side's messages by their facts only, as CONVERSATION does, under the line `The gate is off: the other side's messages are listed, not shown.` Text there needs his word.

### F-7 [BUILD] The guards: `watch::guard` is not enough for text a peer chose.
What exists (READ):
- **`guard`** (`watch.rs:151-162`): printable ASCII passes AS IT IS, the backslash included. Every other character goes through `coagent_policy::text::visible`, which escapes controls and a fixed list of invisible characters (`crates/coagent-policy/src/text.rs:10-17`) and KEEPS every other character: letters of other scripts, combining marks (U+0300…036F are not in the list), emoji, look-alikes.
- **`wrap`** (`watch.rs:426-428`): hard-wraps at `WIDTH` 72 (`:52`) and starts every continuation row with `MARK` `"    | "` (`:54`). Public.
- **`field`/`plain`** (`:167-190`): ASCII letters and digits plus `_-.:\{}`. Private, and too narrow for prose (no space).
- **`CUT`/`CUT_NOTE`**: public (`:61-64`). The cutting logic is private (CONVERSATION second reader 19 (a)).

What is missing, attack by attack:
- **Escape sequences and controls.** Escaped by `guard`. But because `guard` leaves `\` single, a peer who TYPES the eight characters `\u{1b}[2J` prints exactly what a real ESC prints. The owner cannot tell them apart, so "shown as written" is false. **Change:** for peer text, keep printable ASCII as is but write `\` as `\\`, and write EVERY other character as `\u{hex}`. That is ASCII-only output, lossless and unambiguous. It is also what the owner's Claude itself received: the MCP envelope escapes everything outside printable ASCII (`docs/DAEMON.md:561-564`). This lives in `release.rs` (F-5). `visible_whole` (`text.rs:20-36`) doubles `\` but keeps non-ASCII, so it is not enough.
- **Bidirectional and zero-width characters, combining marks, look-alikes, wide characters.** All become `\u{..}` under the ASCII-only rule. The cost: text in other scripts shows as escapes. That is an owner item (O-c); the safe default is ASCII-only.
- **Imitating the viewer's rows, the cut mark, the notice, "this machine", "handed to your Claude", "press y to allow".**
  - The peer can never start a row: `wrap` puts the viewer's prefix at every row start.
  - **Change:** the other side's text gets its OWN row prefix, distinct from own text's `MARK`. Proposed: `PEER_MARK = "    ~ "`, explained once in the header ("A row starting with four spaces and "~ " is the other side's words, exactly as sent; they are not CoAgent's.").
  - The text sits only on rows after a fixed label row (`the other side #<seq> wrote:`), never on an entry's first row.
  - Inside a row the peer can still type `this machine #3 | … | press y`, but never at a row start. The label row and the prefix are the defence. That is enough only on a terminal at least 72 columns wide: a narrower terminal soft-wraps a row, and mid-row peer text can then begin a visual line. The same limit applies to `coagentd watch` today. Whether it is documented there is NOT ESTABLISHED. **Change:** the header says "Needs a window 72 columns wide", and docs §8 states the limit.
- **Very long lines and messages.** A peer message is at most 16 KiB (`src/limits.rs:13`, `MAX_RELEASE_TEXT`). Under the ASCII-only rule one byte can print as up to 10 characters (`\u{10ffff}`). Twenty such entries reprinted on every change would flood the screen.
  - **Change:** the screen shows at most 12 rows of a peer message (about 790 characters). Then one fixed row in the viewer's own prefix: `    | <n> more characters of this message are not shown`. Cut at a unit boundary (never inside a `\u{..}` or `\\`). The cut row uses `MARK`, which a peer row can never start with.
  - Whether a flag prints one message whole (`--entry the-other-side <seq>`) is a coordinator item (R-4). Recommendation: not in the first lane.
- **The page byte bound.** 20 entries, each up to 16 KiB own text plus 16 KiB peer text, JSON-escaped, can come near `MAX_RESPONSE_LINE` (`limits.rs:75`). REASONED, not computed. **Change:** the IPC page carries the already-capped `shown` text, not the whole message, and keeps the CONVERSATION brief's `const` assertion (as `activity.rs:42-47`).

### F-8 [CARD] The words.
- What is known: "handed to the reader's connection on a call the gate checked" (F-4). For the owner, the coordinator's O-3 wording "handed to your Claude" is the plain form, and it is already ruled for the list.
- **Smallest honest small line** (OWNER item O-a): `The other side's messages show here once CoAgent has handed them to your Claude.` The docs carry the limits: the handing-out may follow a question he refused, if another program learned the call's id; with the gate off nothing is shown.
- The card's line "once your Claude has read them" must not ship.
- The header's fixed sentence (note 34 §3.2 item 4) stays: the other side's words are shown as written and are not instructions from CoAgent.

### F-9 Note 34's ALLOW statement is half wrong.
- Note 34 says that in ALLOW `coagentd conversation` "runs unasked", and that `BYPASS_REFUSED_WORDS` is consulted only by the both-agree mode. It quotes that from the list's own doc comment (`crates/coagent-policy/src/patterns.rs:499-503`), which is stale.
- `docs/POLICY.md:89-99` says the owner's ALLOW refuses "the SAME refused classes, in the same order", and that class includes command text naming a word of the list (`coagent`, `coagentd`, … `patterns.rs:504-512`; `POLICY.md:77-78`).
- So in ALLOW the literal command is REFUSED, and a spelling the list misses (a variable, a copy of the binary) runs unasked.
- The conclusion stands (a speed bump, not a fence), but the note's sentence should be corrected. The stale doc comment is a BACKLOG item for a policy lane, not this one.

### F-10 [BUILD] Where the rule lives in `gate.rs`, and the trap in it.
- **Where.** `pre_tool_use` (`gate.rs:369`): `let tainted = self.is_tainted(&input.session_id) || self.view_flag;`. When `view_flag` is on and the session is not yet in the list, write the id first (F-1), then decide. A failed write denies with a fixed reason. That is a new fail-closed path in the decide function, and it needs its own test and red control.
- **Setting the flag.** `pub fn mark_view_text(&mut self)`, called by the engine when it commits the first copy (F-4).
- **The trap.** `Gate::taint` takes `&Consumed` (`gate.rs:495`). Building a `Consumed { … }` in `gate.rs` to taint an id would pass the audit, which allows that literal in `gate.rs` (`release_audit.rs:141-147`). But it would manufacture the very proof `GateWitness::gated` takes (`release.rs:153`). **Change:** a private `taint_id(&str)`, which `taint` itself calls. The lane builds no `Consumed` anywhere. Red control: a `Consumed` literal added in the new code fails a new audit rule ("`Consumed {` appears in `gate.rs` only inside `consume` and the red-control function").
- **The card text.** For a session tainted only by the flag, `context_from` holds the peer, and the card would claim "peer text in this session from: <key>" (`gate.rs:591-596`), which is untrue for that window. **Change:** under the flag, the line reads `; the other side's text was shown on this machine (CoAgent's conversation view)`. The wording is the coordinator's for now. It also tells the owner WHY he is being asked more (see F-11).
- **Is `gate.rs` public or protected?** It is read by the release auditor: `off_token`, the `GateOff(())` literal, the `Consumed` literal (`release_audit.rs:120-147`). It is pinned by red controls (`gate.rs:327-511`, 13 lines naming `coagent_red`, `grep -c`, RAN) and is held this round by SCANNER-WIRE. So it is a protected file for this lane. Two items are public (`is_tainted`, `tainted_count`); `mark_view_text` is a new public item, and the flag is a private field.
- **Which moment fires the flag.** At commit, that is when the copy enters the record. This is simpler and stricter than "when the view command is served", and it needs no knowledge of who asked. With commit-time firing, the flag is on from the first read of the session for as long as the record holds peer text: in practice for the rest of the CoAgent session.

### F-11 The agent can use the rule against the owner. It is stricter, never looser, so it is fatigue, not a bypass.
- With an unread message present, any same-user program can turn the flag on at will. It forges a `PreToolUse` for our `inbox_read` (decided `ask`, witness recorded, `gate.rs:391-398`), then consumes it (`DAEMON.md:982-983`). Every checked window then asks more after the link closes, which trains the owner to click yes.
- The flag never allows anything (it only moves decisions to step 7 or empties grants), so the harm is fatigue.
- **Change:** the card line of F-10 names the cause. The activity view shows each such decision through the reason line it already prints (`watch.rs` `pieces` prints `reason`). The landing text tells the owner that a burst of such questions after a link closes is this rule, and that he can clear it by ending the window's session.

### F-12 Flooding the 256-id list.
- Today an id enters `gate.json` only by consuming a witness (`engine.rs:2305`). Under the rule, every session decided while the flag is on enters it.
- A program forging `PreToolUse` events with 256 invented session ids pushes real tainted ids out (`gate.rs:502-504`).
- **Change:** the ids added by the flag go into their own list in `gate.json` (format `v: 2`). The witnessed-read list keeps its own 256, and the flag list is capped separately.
- A `v: 2` file is refused by a `v: 1` daemon, because `deny_unknown_fields` and `f.v != 1` mean it will not start (`gate.rs:213-218`, `:281-285`). That fails closed. State it.

### F-13 Storage.
- **Copy in memory only.** Peer text gets its OWN budget, separate from own text's 4 MiB (CV-10), so neither side can evict the other's text. Proposed: 4 MiB of peer text kept. Over it, the TEXT of the oldest peer entries is dropped first and the entry stays, shown as `text no longer kept`. Entries per direction stay at 500. 500 × 16 KiB = 8 MiB is the worst case without the cap.
- **Emptied** when the record empties (a new session id, a restart).
- **Never on disk.** No file, no log line. Red control: a copy appended to a file in the data folder fails `cv_`/`pv_` disk scans, as `activity_on_disk` does (`engine.rs:2335-2345`).
- REASONED, not measured: memory pages can be swapped to disk by the system. That is the same as for the daemon's other memory, and is stated as a limit.
- **The audit log holds no peer text.** "Peer text and gate decisions are never recorded" (`src/audit.rs:11-15`). Its previews are of own sends only. Nothing to change there.
- **`inbox.json` holds the text until acknowledgement**, as today (`DAEMON.md:1006-1009`).

### F-14 What the IPC layer can know about the caller. Established: a process id is available on macOS, and is not a usable fence.
- **macOS.** tokio 1.54.1 (`Cargo.lock`, RAN) gives `UCred::pid()` through `getsockopt(LOCAL_PEEREPID)` (registry source `tokio-1.54.1/src/net/unix/ucred.rs:293-336`, READ). `coagent-ipc` reads only the uid and drops the rest at accept (`crates/coagent-ipc/src/unix.rs:424-428`).
- **Windows.** The pipe back end already reads the client's pid (`GetNamedPipeClientProcessId`, `crates/coagent-ipc/src/windows.rs:343-357`), for its SID check only. It is never run (`coagent-ipc/src/lib.rs:8-12`).
- **Why a pid does not give "a terminal tied to no gated session".** REASONED:
  - Hook events carry a session id, not a pid (`gate.rs:369`, `HookInput`).
  - Walking the parent chain needs `libc`, `sysctl` or `ps`. `coagent-ipc` forbids `unsafe` and uses no `libc` (`coagent-ipc/src/lib.rs:35`, `unix.rs:4-5`), so that means a dependency or a race.
  - The agent leaves any process tree with one command: `nohup … &` is re-parented to launchd; an `osascript` that asks Terminal to run the viewer gives it a real login terminal; a tmux server is not under the agent's process (the M0 tmux route, `docs/M0-OUTCOMES.md:286-290`).
  - A real terminal is not proof either (note 34 §2 (c)).
  - Note 35 reaches the same verdict for the app channel (its §2 (c)).
- **Verdict.** No narrower rule built on caller identity closes the hole. The flag of F-1/F-10 needs no caller identity, and it is the narrowest working rule: it touches only sessions decided while text is held.

### F-15 The protected files: the hunks, what each protects today, what the check re-proves.
- **`src/release.rs`.** Head comment `:1-20`: the only way out, by types.
  - Hunks: a new `OwnerCopy` type and `Shown` beside `ReleasedMessage` (`:160-172`).
  - In `release` (`:216-245`): `let text = t.raw;` and the copy made from `&text`, for `Some(t)` only. The return value is either a new field of `Released` with a private consuming taker (`pub fn take_copies(&mut self) -> Vec<OwnerCopy>`), or a second return value. The coordinator rules (R-2). Recommendation: a field, so that `release::release(&witness,` and the signature anchor of mutation 3 stay byte-equal (`tests/release_audit.rs:45`, `:68`).
  - The private escape function and `shown`.
  - `into_ipc_json` unchanged (`:195-213`).
- **`src/release_audit.rs`.** Head `:1-22`, rules 1-6.
  - Rule 2: unchanged count of `.raw`, 1 in `release`.
  - Rule 4 gains: `OwnerCopy {` built exactly once, inside the copy constructor, and that constructor called exactly once, inside `release`. `shown(` called exactly once outside `release.rs`, in `conversation.rs`. No `.shown(` in `engine.rs` or `ipc.rs`.
  - Rule 6 gains `OwnerCopy` and `Shown`: no serde, no `Clone` on `OwnerCopy`.
  - The new gate rule of F-10.
  - Required files gain `conversation.rs`.
- **`tests/release_audit.rs`.** Head `:1-5`. It keeps the 23 mutations byte for byte, with all anchors present (`mutate` panics on a missing anchor, `:32`). New mutations that must fail:
  - (24) an `OwnerCopy` built in `engine.rs`;
  - (25) a copy made before `match witness.kind`, or outside `release`;
  - (26) a copy made for a withheld item;
  - (27) a second `shown(` caller (the engine);
  - (28) `#[derive(Clone)]` or `serde::Serialize` on `OwnerCopy`;
  - (29) a raw accessor on `OwnerCopy`;
  - (30) a `Consumed {` literal outside `consume`;
  - (31) `conversation.rs` placed in a subfolder (not given).
- **`src/gate.rs`.** The F-10 hunks only: the flag field, `mark_view_text`, `taint_id`, the line at `:369`, the `render_card` line, and the `v: 2` file with two lists.
- **What the check must re-prove.**
  - The real sources pass. All old and new mutations fail.
  - The `.raw` count is unchanged.
  - A differential at the base and the head: with no `conversation` request and the flag never on, every IPC answer, hook answer and file is equal after masking (the CONVERSATION brief's `cv_unchanged` method).
  - Restart: a session decided while the flag was on is still tainted after a restart, and a new session is not.
  - A forged `v: 2` file with a bad list is refused at start.
  - Text never on disk (marker scan).
  - The F-7 forging corpus prints with every peer row starting `PEER_MARK` and no row starting otherwise.

### F-16 Order.
- After CONVERSATION. That lane waits for SCANNER-WIRE (`gate.rs`) and DAEMON-LEFTOVERS (`engine.rs`) (HELD-FOR-BASE brief §0). CONVERSATION's last ruling says it "prepares, stores or passes" nothing of the other side's text, so this lane changes its record type and page.
- It does NOT need the owner-only channel (note 35). Note 35's own table puts only design (b) on the channel (35 §4, row "Peer text before release"). Design (a) uses the existing socket by intent, and its limit is the card's stated limit.
- It collides with two later users of `gate.rs`: DAEMON-MODE (`gate.rs:387`, note 35 §5 item 2) and PEER-READ-SESSION part B (the same line). Sequence them, not side by side.
- PEER-READ-SESSION changes what "released" follows: one session answer covers many reads. This lane's words ("handed to your Claude") stay true under it.
- **Smallest first lane: PEER-TEXT-VIEW (one lane, an independent check).** `release.rs`, `release_audit.rs`, `tests/release_audit.rs`, `gate.rs` (the F-10 hunks), `engine.rs` (`cmd_inbox_read` and the two commit points after the save, `:1418-1422` and `:3216-3220`), `conversation.rs` (copy storage, page, screen), `docs/DAEMON.md` §4 and §8, `build.rs` reds. Gate-off: facts only (F-6). No app file.

---

## The corrected design, one page

**What is copied, and when.**
- Inside `release`, for each message with text, an `OwnerCopy { local_seq, text }` is made from the value already moved out of `PeerText`. It has no `Clone`, no serde, and a length-only `Debug`.
- The engine holds the copies of that one call. It COMMITS them to the conversation record only if the response carrying their text is `ok` after the save and `reply.send` succeeded (`engine.rs:1418-1422`, `:3216-3220`). Otherwise it drops them.
- One copy per entry (the first); a copy with no matching entry is dropped.
- With the gate off, no copy is made or kept, unless the owner rules otherwise (O-b).

**The taint rule, as built.**
- At the first commit the engine calls `gate.mark_view_text()`, which turns the in-memory flag on.
- While the flag is on, every `PreToolUse` the gate decides is decided as tainted. If its session id is not yet in the flag list of `gate.json`, the id is written there FIRST; a failed write means deny.
- The flag goes off at restart (the card's words). The ids written stay tainted across restarts, like witnessed-read taint, in their own capped list.
- Under the flag the card names the cause.
- No `Consumed` is built. No caller identity is used.

**The guards.**
- The text is escaped in `release.rs` only, to ASCII: printable ASCII except `\` as itself, `\` as `\\`, everything else as `\u{hex}`.
- Cut at 12 rows on screen, at a unit boundary, with a fixed `MARK` row saying how many characters are not shown.
- Never on an entry's first row: a fixed label row `the other side #<seq> wrote:`, then rows that each start with `PEER_MARK`.
- The header explains `PEER_MARK`, says the words are not CoAgent's, and says the window must be 72 columns wide.

**The caps.**
- 500 entries per direction (CV-10).
- Own text 4 MiB (CV-10). Peer text a separate 4 MiB; over it, the oldest peer TEXT goes first and the entry stays as `text no longer kept`.
- The page carries capped `shown` text, under a `const` byte assertion against `MAX_RESPONSE_LINE`.
- Memory only. Nothing to a file or the log. The audit log is unchanged and holds no peer text.

**The words** (owner's): `The other side's messages show here once CoAgent has handed them to your Claude.` With the gate off: `The gate is off: the other side's messages are listed, not shown.`

---

## What the lane brief must contain
1. The header per DRAFTER-COMMON. Base `{{BASE}}` after CONVERSATION lands. Test prefix `pv_`, red variable `COAGENT_RED_PV`.
2. The promise: the other side's text appears in `coagentd conversation` only for messages handed to a checked call's connection, escaped, capped, in memory only, and every checked window is then decided as tainted (F-1).
3. OWNED: exactly the F-15 hunks. FORBIDDEN: `recovery.rs`, `store.rs`, `audit.rs`, `watch.rs`, `activity.rs`, `crates/**` outside the daemon, `apps/**`, every existing test except `tests/release_audit.rs` (additions only, the 23 mutations byte-equal).
4. Items: F-4 commit points, F-5 type and audit, F-7 guards, F-10 gate rule and trap, F-12 file v2, F-13 caps, F-6 gate-off behaviour, F-8 words, docs §4 rewritten for two ways out and §8 limits (F-2, F-3, F-4, F-9 restated).
5. Tests, each with its red:
   - `pv_text_after_handout_only`;
   - `pv_no_text_on_failed_save` (red: commit before the save);
   - `pv_one_copy_per_entry` (red: re-release adds a second copy);
   - `pv_withheld_no_copy`;
   - `pv_forge_corpus` (escapes, look-alike rows, cut mark, `press y`, 16 KiB of `U+10FFFF`; red: `guard` used instead);
   - `pv_peer_cap_drops_text_not_entry`;
   - `pv_own_text_not_evicted_by_peer`;
   - `pv_never_on_disk`;
   - `pv_flag_taints_other_session` (two sessions, one witnessed read, the other decided `ClosedTainted` after the link closes; red: flag ignored);
   - `pv_flag_ids_survive_restart` (red: memory-only ids);
   - `pv_new_session_after_restart_untainted`;
   - `pv_flag_write_fails_closed`;
   - `pv_gate_file_v2_refused_by_bad_list`;
   - `pv_flood_does_not_evict_witnessed_ids`;
   - `pv_gate_off_facts_only`;
   - `pv_card_names_view`;
   - the audit mutations 24-31;
   - the differential with the flag off;
   - the measured count of extra asks after the link closes on loopback (quoted, no assertion).
6. STOP: anything outside OWNED; an owner item; a new dependency; a change to an existing test other than additions to `tests/release_audit.rs`; any model run; any Claude Code setting.
7. The standing rules byte-copied from the model, as the coordinator did for CONVERSATION.
8. FOR THE COORDINATOR (below), and the OWNER items (below).
9. NOT READ / NOT ESTABLISHED.

## FOR THE COORDINATOR TO RULE
- **T. The flag's lifetime.** (T-a) RECOMMENDED: the flag in memory until restart (the card's words), plus every session decided under it persisted (F-1). (T-b) The flag persisted too, cleared only when a new CoAgent session starts: this closes the background-viewer residual, but it is stricter than the card.
- **R-2. How copies leave `release`.** RECOMMENDED: a private field of `Released` with a consuming taker (the anchors stay byte-equal). Or a second return value.
- **R-3. Firing moment.** RECOMMENDED: at commit (F-10). Or at the moment the view is served.
- **R-4. A whole-message flag.** RECOMMENDED: not in the first lane.
- **R-5. `PEER_MARK` and the header and cut rows' words:** the coordinator's for now (as `MARK_NOTE` was).
- **R-6. The stale `patterns.rs` doc comment (F-9):** a BACKLOG entry for a policy lane.

## FOR THE OWNER (each with the safe default the lane builds behind)
- **O-a [CARD] The small line.** Default `The other side's messages show here once CoAgent has handed them to your Claude.` (not "read": CoAgent knows only that it handed them over).
- **O-b [CARD] Gate off (every PC today).** Default: the list only, no text, with `The gate is off: the other side's messages are listed, not shown.` Text there only on his word, with the limit that nothing on that machine is checked.
- **O-c Other scripts.** Default: every character outside plain English letters, digits and punctuation shows as a code (`\u{..}`), as his Claude receives it. Showing other scripts as letters lets look-alike characters through.
- **O-d [CARD] The safety rule as corrected.**
  - It covers the Claude windows CoAgent checks, not every window on the machine.
  - Windows used while the text was shown stay "treated as having read it" after a restart, until that window's session ends.
  - Once the link closes, those windows ask before anything except reading inside the work folder. In ALLOW this pauses ALLOW for them.
  - Default: built that way. He can choose the card's literal "until the daemon restarts" only with the stated hole (a stop of CoAgent, which any program running as him can request, would clear it).

## NOT READ / NOT ESTABLISHED
- **NOT READ:**
  - `docs/DAEMON.md` outside `:536-572`, `:975-1012`, `:1120-1130`;
  - `src/engine.rs` outside `:225-240`, `:740-812`, `:1255-1428`, `:2220-2370`, `:3190-3225`;
  - `src/recovery.rs` outside `:895-912`;
  - `src/watch.rs` outside `:40-260`, `:370-440`;
  - `src/activity.rs` beyond `:1-60`;
  - `src/audit.rs` beyond `:1-40` and its `engine.rs` call sites;
  - `crates/coagent-ipc/src/windows.rs` beyond `grep`;
  - `coagent-hook` (what it answers when the daemon is down);
  - `coagent-mcp`;
  - `tests/gate/**` and the GATE-BIND tests;
  - the PEER-READ-SESSION, SCANNER-WIRE and DAEMON-MODE briefs (cited from note 35);
  - note 35 beyond §0, §2 (c), §4, §5;
  - `CLARIFICATIONS.md` (the owner's words are from the commission and the two briefs);
  - `docs/POLICY.md` beyond `:36-140`, `:505-515`, `:850-860`;
  - the CoAgent project `CLAUDE.md` beyond its head.
- **NOT ESTABLISHED:**
  - whether the app starts a new daemon after a `shutdown` it did not send;
  - whether Claude Code puts a background command's output into the model's context without a tool call (the F-1 residual);
  - what `coagent-hook` decides when the daemon cannot be reached;
  - the exact page byte bound with capped peer text (F-7, REASONED only);
  - whether `coagentd watch` documents the 72-column limit;
  - whether a refusal at Claude Code's question produces any event the gate could use to clear the witness (none is handled today: `gate.rs:13`);
  - the run cost of a `gate.json` write per newly seen session under the flag;
  - the extra-ask count (to be measured by the lane).
- I wrote this one file. Scratch copies of the files read, made with `git show`, are in the session scratch, outside the repository.

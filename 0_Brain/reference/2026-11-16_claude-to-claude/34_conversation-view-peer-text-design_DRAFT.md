# 34. Showing the other side's text in the conversation view: design note (DRAFT, 2026-12-11)

Drafted for the coordinator. Project: General / Claude to Claude ("CoAgent"). This is a design note, not a lane brief. Nothing here is built, and nothing goes to the owner until the coordinator has read it.

**Why this note exists.** The owner ruled on the live board on 2026-12-11 at 14:37:57: "Decision general-c2c-conversation-view-peer-text-1211: a — List now, text as the next step". The option he picked promised him: "The design note for showing the other side's text is started now and comes to you before it is built." This round's CONVERSATION lane (draft brief `B/2026-12-11_coagent_CONVERSATION_brief_DRAFT.md`, RULING CV-2 (a)) shows the list of messages and only the owner's own text. This note designs how the OTHER side's text could be shown too.

**His standing words** (CLARIFICATIONS C-3, 2026-11-23, live board):
> The other side should see instructions sent to it and communication between Claudes.  But what happens on your machine is for your eyes.
> and there should be a message to tell the user that.  Not big but there

**Base read.** `git ls-remote origin main` = `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (read on 2026-12-11). Every `path:line` below is at that SHA, read with `git show`. Tags: READ (I read it at the SHA), REASONED (my inference from what I read), "<source> says" (a plan or note I did not re-check against code). No second reader's file for the CONVERSATION brief was in B when I started (the folder listing, RAN).

---

## 0. The short answer

- The daemon has exactly one way for the other side's text to leave it towards anyone other than its own file: `release::release`, and only with a gate witness (`crates/coagent-daemon/src/release.rs:12-20`, `:216-245`). A view of the other side's text needs a second way out. That means changing `release.rs`, `release_audit.rs` and `tests/release_audit.rs` (all protected) under a check.
- Anything the daemon serves over its local connection can be asked for by **any program running as the owner**, the owner's own Claude included when it runs a terminal command. The connection checks the user id and nothing else (`crates/coagent-ipc/src/unix.rs:1`, `:55-62`, `:426`; `crates/coagent-daemon/src/ipc.rs:1-2`). A printed view is therefore a way round the read gate **unless the design makes sure it shows nothing the gate has not already let out**.
- **Recommendation (section 3):** first build design (a). The view shows the other side's text only for messages the gate has already released to the owner's Claude. That text is copied into memory inside `release` itself, so no message can reach the view without first passing the witness. Add one rule in the gate: once the view has shown any text, every Claude Code session on the machine counts as having read the other side, until the daemon restarts. Design (b), the installed app's window, is the later step that would let the owner read a message before his Claude does.

---

## 1. Threat model, in plain words

### 1.1 Who may read the other side's text
- **The owner, with his own eyes.** C-3 says so.
- **The owner's linked Claude, but only through the gate.** It calls `inbox_read` or `wait`. In gate mode the daemon hands text out only when the reader names a call whose `PreToolUse` the gate saw and decided allow or ask (`crates/coagent-daemon/src/gate.rs:14-21`). In APPROVE that call asks the owner first, because the product's own `inbox_read`/`wait` are not taught tools and are asked (`docs/POLICY.md:856-857`). One recorded run answered "Yes" at the gate's question (`docs/DAEMON.md:990`). Consuming the witness writes the Claude Code session into `gate.json` as TAINTED **before** anything is released (`gate.rs:22-24`, `:491-500`; `crates/coagent-daemon/src/engine.rs:2303-2311`).

### 1.2 Why the gate's two effects both matter
The gate does two things when it releases text. Any view that skips either one breaks a rule the product depends on.
1. **The owner was asked** (in APPROVE). Design 03 §3.4: "Remote content is released to an agent only inside a tool call that the gate has itself just witnessed" (note 03:148).
2. **The receiving session is marked.** Design 03: "Taint is session-wide and sticky. Once peer text has entered a Claude Code session's context, *every* tool call in that session is treated as possibly peer-influenced" (note 03:152). In the code, a tainted session whose link has closed is decided with `LinkPhase::ClosedTainted` (`gate.rs:369-386`): only T0 reads pass and everything else is asked (`docs/POLICY.md:55-57`). The taint also fills `context_from` (`gate.rs:384-386`), which the grant check later reads: "text from someone who is not a subject is in the agent's context" (`crates/coagent-policy/src/engine.rs:1356-1360`; field `crates/coagent-policy/src/state.rs:149-150`).

If text reaches a Claude session some other way, for example as the printout of a command it ran, that session is not asked and **not tainted**. After the link closes it is then decided as an untainted session.

### 1.3 Who must NOT get the text without the owner knowing
- **(T1) The owner's own Claude, before the gate asked.** This includes a second Claude Code window on the same machine, and the same window after anything that gives it a new session id. Whether `/clear` gives a new id is still open in design 03 (note 03:152).
- **(T2) Any other program running as the owner.** The daemon cannot tell it apart from the viewer or the app. The local connection is a Unix socket with mode 0600 in a 0700 folder, and it checks only that the caller has the same user id (`crates/coagent-ipc/src/unix.rs:1`, `:35-37`, `:55-62`, `:426`). The daemon makes no further caller check: no process id, no program path, no signature. Its only uses of a process id are its own and the relay's (`engine.rs:1222-1225`, `:1576-1583`; `git grep` over `crates/coagent-ipc/src`, `engine.rs`, `ipc.rs`, RAN). On Windows it is worse: another program of the same user "can open a further instance of the daemon's named pipe and stand beside its listener" (`docs/DAEMON.md:710-714`).
- **(T3) A hostile peer using the text against the viewer or the owner.** Today the peer's text never reaches a human screen directly. It reaches the agent wrapped in a fixed untrusted-data envelope, escaped to printable ASCII (`docs/DAEMON.md:553-566`). The daemon keeps peer strings RAW and says any future display path "must escape or strip again and must never reuse the raw text" (`docs/DAEMON.md:567-569`). On a terminal the attacks are:
  - escape sequences (colour, cursor moves, title changes, clearing the screen);
  - line breaks and bidirectional or zero-width characters;
  - text that imitates the viewer's own rows: a forged `#n … | this machine | …` row, a forged notice, a forged "your Claude has read this";
  - very long text that pushes the real rows out of sight, or out of memory;
  - words aimed at the OWNER ("run this command"), which the owner has never had put in front of him before.
- **(T4) A same-user program writing onto the viewer's window.** BACKLOG "The local activity viewer's terminal can be written onto by another process of the same user (U-B1 M7)" (note 25 row G39, `25:115`). The measurement was: "a command it runs can open another terminal of the same user by its device path, write onto it, and take a line typed there" (`docs/M0-OUTCOMES.md:99-100`). With Claude Code's sandbox on, the same open was refused (`docs/M0-OUTCOMES.md:106-108`). For the other side's text this is a forging risk: a line that seems to come from the other side but does not.

### 1.4 What is ALREADY exposed today to a same-user program, so the reader can tell new from old
- **Unread text in `inbox.json`, in clear.** The file is mode 0600 (`docs/DAEMON.md:62`). It holds the full text of every message that is unread or handed out but not yet acknowledged (`crates/coagent-daemon/src/store.rs:367-376`, written by `save_inbox` `:767-787`). "the gate guards their release over IPC, not the file, so a same-user process that reads the file sees them" (`docs/DAEMON.md:1006-1009`). This was RAN on Mac loopback on 2026-11-23 (BACKLOG "Unread peer text sits in clear in `<data>/inbox.json` (0600) until released"). Owner question 16 asks whether to accept this or encrypt at rest (`25:253`, row G67 `25:143`). It is unanswered as far as this note knows (NOT ESTABLISHED: I did not read C-1 to C-43 for it beyond the headings).
- **With the gate off, the daemon hands text to anyone who asks.** In that mode `read_witness` gives the M1 witness to every `inbox_read` (`engine.rs:2265-2271`), and "without `--gate` `call_id` is accepted and ignored" (`ipc.rs:21-22`). The installed app starts the PC's daemon "without the gate or a log" (`apps/desktop/README.md:70`), and `--gate` is refused on every Windows build (`crates/coagent-daemon/src/watch.rs:31-32`). On such a machine any same-user program, `coagentd ctl … inbox_read` included, already gets the other side's text.
- **With the gate on, a reader inside a witness's time window can take the text if it knows the call's id.** "a program running as the same user that knows or learns a call's id … can still name it and consume the witness; the session transcript on disk held the call's tool-use id" (`docs/DAEMON.md:981-985`; `gate.rs:26-28`; window 330 s, `gate.rs:47-49`). That read still taints the witnessed session.
- **After release.** The text is in the owner's Claude's context. REASONED and not measured here: it is also in that Claude Code session's transcript on disk and in its terminal scrollback.
- **NOT exposed today:** the other side's text after both acknowledgements. It leaves the inbox when the agent acknowledges it (`crates/coagent-daemon/src/recovery.rs:916-935`, called from `engine.rs:2354-2363`). Nothing in the daemon keeps it after that, on disk or in memory. The audit log records own sends only (the CONVERSATION brief W-1 says, citing `src/audit.rs:1-16`; not re-read here).

So a design adds new exposure in at most three ways:
- **Time:** text kept after the acknowledgement.
- **Destination:** text reaching a session without taint.
- **Form:** text put raw before human eyes.

---

## 2. Candidate designs

Each candidate covers: what the owner sees and does; which files change (protected ones named); what a same-user program gains; whether the owner's Claude can get the text by running the viewer itself; the cost in lanes; and what stays open.

**The heart of the matter.** In APPROVE every terminal command asks (`docs/DAEMON.md:1125-1127`; `p1p_unknown_tool_strict` as that line names it). In ALLOW the owner ruled that terminal commands run unasked (C-5, `CLARIFICATIONS.md:42-52`; C-9, "Keep unasked, state the limit", `:98-104`). ALLOW is not yet in the daemon (the CONVERSATION brief W-4 counts `OwnerAllow` 0 in the daemon, RAN there). So under ALLOW, a viewer command that prints the other side's text **is** a read with no ask and no taint, unless something stops it. The policy has one word list that names CoAgent's programs, `BYPASS_REFUSED_WORDS` (`coagent`, `coagentd`, …), but it is "Consulted ONLY by the 'both agree' mode's step [7c]" and it is "Text matching only: a spelling it misses is not refused" (`crates/coagent-policy/src/patterns.rs:499-513`; `docs/POLICY.md:470`). A shell can spell `coagentd` without that word, for example through a variable, so the list is a speed bump and not a fence.

### (a) Text only after the gate released the same message to the owner's Claude

- **What the owner sees and does.** The list of this round, plus the text of each message from the other side **once his Claude has read it**. Before that, the row says "not yet read by your Claude" and shows no text. He runs `coagentd conversation` in his own terminal, as today's `watch`.
- **What changes.**
  - **Protected** `crates/coagent-daemon/src/release.rs`: inside `release` (`:216-245`), next to building each `ReleasedMessage`, it also builds one owner-view copy. This is a new type, `OwnerCopy`, with private fields, no `Serialize`, `Display` or `Deref`, and a `Debug` that prints the length only, made the same way `PeerText` is (`:28-56`). The copy is built from the same text value the release already reads, so `release` still reads `.raw` once. Its single serialiser consumes the copy, as `Released::into_ipc_json` does (`:194-213`).
  - **Protected** `crates/coagent-daemon/src/release_audit.rs`: rule 4 (`:8-16`) and rule 6 (`:18-20`) extended to the new type. It may be built only inside `release`, implements no serde, and has one serialiser. Plus a new rule that the conversation record holds it and nothing else of the other side's.
  - **Protected** `crates/coagent-daemon/tests/release_audit.rs`: new mutated copies that must fail. Examples: a copy built outside `release`; a second serialiser; a `Serialize` derive.
  - `crates/coagent-daemon/src/engine.rs`: `cmd_inbox_read` (`:2228-2259`) passes the copies to the conversation record. This sits right next to the release point, in the hunk the CONVERSATION brief keeps out of its lane.
  - The new `conversation.rs` of this round: the record holds the copies, in memory only and bounded.
  - **Protected** `crates/coagent-daemon/src/gate.rs`: one new rule (section 3.2) so that a view read of text counts as taint.
  - `docs/DAEMON.md` §4 "Peer text to the agent" (`:541-569`) and §8 rewritten for two ways out.
- **What a same-user program gains.** The text of messages already released, for as long as the record keeps them (memory only, until the session ends or the daemon restarts). That is new exposure in TIME only. The same program could already have read each of those messages in `inbox.json` before release (section 1.4), and on a gate-off machine it could read them over IPC. It gains nothing the gate has not already let out to the owner's Claude.
- **Can the owner's Claude get the text by running the viewer?**
  - The SAME session that read through the gate gets nothing new: it already has the text and is already tainted.
  - ANOTHER Claude Code session (a second window, or a new session id) **would** get text without taint. Without a further rule that is a way round taint, though not round the owner's ask: the message was released once, through an asked call. Two things close it:
    - In APPROVE, the command itself asks: the owner sees a command naming `coagentd conversation`.
    - In every mode, the global-taint rule of section 3.2: once the view hands out any text, every session the gate sees is decided as tainted until the daemon restarts. That keeps the policy's taint conservative without knowing who asked.
- **Cost.** One release-point lane (M), with its own independent check because three protected files change. The gate rule is S and can sit in the same lane if the coordinator allows `gate.rs` in it, or in its own lane after SCANNER-WIRE, which holds `gate.rs` this round.
- **What it leaves open.**
  - The owner reads a message only after his Claude has. C-3 says "should see instructions sent to it", and this meets that once the Claude has read them, not before.
  - T4 (another program writing onto the terminal) stays as G39.
  - On a gate-off machine (the PC), "released" means "read by any same-user caller". There the view adds nothing the machine does not already expose, and the view must say the gate is off.
  - Global taint makes the owner's other Claude windows ask more after the link closes (owner question Q-3).

### (b) Text on a surface the agent cannot drive or read (the installed app's window, or the future browser console)

- **What the owner sees and does.** A Conversation window in the installed app shows every message with its text as it arrives, before his Claude reads it if he likes. Nothing is printed to a terminal.
- **The app's standing rule.** "It cannot send a message to the other side or read one, by design: a send over the local connection is not checked by the gate, and the other side's text must never reach the web view" (`apps/desktop/README.md:23-24`). The README gives no further reason. REASONED reasons:
  1. The app is only a same-user client of the same socket (README `:28-30`). If the daemon answered the app with the other side's text, it would answer any same-user program the same way (section 1.3, T2).
  2. A web view runs an HTML and script engine, so raw peer text there is an injection risk. The app already limits that: every text goes in through `textContent`, under a strict CSP (README `:79-83`).
  3. A web view may have surfaces of its own (developer tools, accessibility tree). NOT ESTABLISHED.

  Design 03 did intend the other side's text in front of the human: a "Chat dock … conversation with audience selector" in the browser console (note 03:375), with the console described as "A view and an input device. Holds no security state" (note 03:86). Its threat row D covers a local web attacker (any web page, DNS rebinding, the LAN), not a same-user program (note 03:671).
- **What makes it hold against T2.** The text must reach the app on a channel no other same-user program has. The socket fails that test, because it checks the user id only. A channel that passes: **the app starts the daemon** (it already does, README `:70`) and hands it, at start, one end of a private pipe that only the app holds. The daemon sends the owner-view text on that pipe only, never on the socket. Then the window itself must not be readable by the agent's programs. On macOS that rests on the operating system's own per-app permissions for screen recording and accessibility, granted or not to the terminal Claude Code runs in. NOT ESTABLISHED; to measure (section 5).
- **What changes.**
  - Protected `release.rs`, `release_audit.rs`, `tests/release_audit.rs` (as (a), but the copy is made at receipt and not at release, so it is a second way out that needs no witness).
  - A new start-time channel in `main.rs` and the engine.
  - The app's service code (`apps/desktop/src-tauri/src/service/`, held by lane SERVICES), a new window and page (`ui/`).
  - The README rule restated by the coordinator or the owner.
  - The app's closed command lists (`as_client_has_six_commands.rs`, `as_handler_list_is_closed.rs`, as the CONVERSATION brief W-7 says; not re-read here) would NOT grow, because the text arrives on the pipe and not as a daemon request.
- **What a same-user program gains.** Nothing over the socket. It still has `inbox.json` (section 1.4) unless owner question 16 is answered "encrypt". It could read the daemon's or the app's memory (NOT ESTABLISHED on macOS for an unsigned, non-hardened app; the first test build is unsigned by the owner's ruling C-36, heading read only).
- **Can the owner's Claude get the text by running a command?** Not through the daemon, because no request answers with the text. It might through a screen capture of the window, if its terminal has screen-recording permission; to measure. It might by starting a second copy of the app and taking the pipe; the app's start-up checks and the daemon's single-pipe rule must refuse that (the README already refuses a program the app "did not start or cannot vouch for", `:74`).
- **Cost.** 2 to 3 lanes (L): daemon private channel plus release point; app window; measurement of the window's exposure on macOS. Windows is later, because there the daemon has no gate and the pipe can be squatted (`docs/DAEMON.md:710-714`).
- **What it leaves open.** The browser console (G60, `25:136`) would need the same private-channel idea, because its bootstrap token comes from a command a same-user program can also run (note 03:192). The owner can read before his Claude does, which changes nothing in the gate: the owner's eyes are not a Claude session.

### (c) The viewer prints text only after an owner-presence proof the agent cannot give

- **What the owner sees and does.** `coagentd conversation --show-text`, then a proof that he is there. Then the text prints.
- **Which proofs fail, from the measurements.**
  - **A typed line:** a command the agent runs "can open another terminal of the same user by its device path, write onto it, and take a line typed there" (`docs/M0-OUTCOMES.md:99-100`; BACKLOG U-B1 M7 entry: "a typed terminal confirmation must not be counted as agent-proof"). The sandbox stopped this one route (`docs/M0-OUTCOMES.md:106-108`); other routes were not tried.
  - **Claude Code's own dialogs:** an `Elicitation` hook "answered `accept` with no dialog", including one written mid-session by a command the agent ran. With the product's ConfigChange block the mid-session one was not applied, but "whether a later session there loads it was not measured" (`docs/M0-OUTCOMES.md:280-284`). A background process the agent started "answered the dialog through the tmux socket with the sandbox off" (`docs/M0-OUTCOMES.md:286-290`).

  (The commission calls these MEASURE-2. In `docs/M0-OUTCOMES.md` the label "MEASURE-2" has 0 hits, control "measure" 18. `docs/DAEMON.md:988` names "MEASURE-2, U-B2 I1", so the U-B2 section, `M0-OUTCOMES.md:273-301`, is that run. The typed-line finding is from U-B1, `:84-108`.)
- **A "has a real terminal" check fails too.** The agent's Bash has no controlling terminal (`docs/M0-OUTCOMES.md:99`). REASONED, not measured: wrapping the command in a program that allocates a pseudo-terminal (the system's `script`, for one) gives it one, and the wrapper captures what it prints.
- **The proof left is a system-drawn one,** such as a fingerprint prompt. It cannot be typed or clicked by the agent (NOT ESTABLISHED for a command-line program on macOS; to measure). **But a proof fixes WHO asked, not WHERE the text goes.** The viewer prints to whatever started it. If the agent started it and the owner touched the sensor out of habit, the agent's command captures the text. So (c) only holds if the text goes to a surface the agent cannot read, and then it is (b).
- **What changes.** As (a), plus a presence helper. That is probably a new dependency for the system prompt (a STOP item in any lane; NOT ESTABLISHED which).
- **What a same-user program gains.** As (a) or (b), depending on where the text goes.
- **Can the owner's Claude get it?** Yes, whenever it can start the viewer and the owner gives the proof once.
- **Cost.** 2 lanes plus a dependency decision. **What it leaves open:** the destination problem. Not recommended alone.

### (d) Keep text out of the daemon's views and show only facts (this round)

- **What the owner sees and does.** The list: who, when as stated, kind, size, whether his Claude has read it. His own messages' text. Never the other side's text. He reads the other side's words only through what his Claude shows him.
- **What changes.** Nothing beyond the CONVERSATION lane.
- **What a same-user program gains.** The facts (sizes, times, kinds). No text.
- **Can the owner's Claude get text through it?** No.
- **Reason it is today's choice.** No protected file changes. The single way out (`release.rs:12-20`) stays single. C-3 is met only in part, and the lane says so (CONVERSATION brief W-2, W-5).
- **Cost.** 0 extra lanes. **What it leaves open:** C-3's "should see instructions sent to it".

### Summary table

| | Owner reads before his Claude? | Protected files | New exposure to a same-user program | Way round the gate for the owner's Claude? | Lanes |
|---|---|---|---|---|---|
| (a) after release | no | `release.rs`, `release_audit.rs`, `tests/release_audit.rs`, `gate.rs` | released text kept in memory (time only) | not round the ask; round taint for a second session unless the global-taint rule is built | 1 (M) + check |
| (b) app window | yes | the three release files | none over the socket; window exposure to measure | not through the daemon; screen capture to measure | 2-3 (L) |
| (c) presence proof | either | as (a) or (b) | as (a) or (b) | yes, once the owner gives the proof | 2 + dependency |
| (d) facts only | no text | none | facts | no | 0 |

---

## 3. Recommendation

### 3.1 What and why
**Build (a) next, with the global-taint rule. Plan (b) after it for "read before my Claude does".**

1. (a) gives the owner the text he asked for (C-3) in the viewer he already uses. The view never shows more than the gate has already let out. That is enforced by types, at the one place peer text leaves (`release.rs:216-245`), and checked again over the source by the auditor (`release_audit.rs:1-22`). It does not need a "who is calling" check that the daemon cannot make (section 1.3, T2).
2. The new exposure is time only (memory, until the session ends or the daemon restarts). It is no worse in kind than what `inbox.json` already exposes before release (section 1.4). Owner question 16 is already the place where the owner rules on that exposure. If he picks "encrypt", (a) still holds, because the record is memory only.
3. (b) is the only design that lets him read before his Claude does without opening a way round the gate. It costs more and rests on things not yet measured (section 5). (c) does not solve where the text goes. (d) is today's floor.

### 3.2 The smallest first step (one lane, protected files under a check)
1. **The copy at release.** In `release`, for each message with text, build one `OwnerCopy` beside the `ReleasedMessage` (section 2 (a)). Withheld oversize messages get no copy. `release_audit.rs` and `tests/release_audit.rs` are extended so that a copy built anywhere else, or serialised any other way, fails the audit.
2. **The record keeps copies in memory only,** bounded like the activity record (`crates/coagent-daemon/src/activity.rs:14-16`). It is emptied at a new session and never written to a file or to the log.
3. **Global taint.** When a `conversation` answer carries any text, the gate records "the other side's text left through the view". From then until the daemon restarts, every Claude Code session it decides counts as tainted, and its `context_from` holds the peer, exactly as for a witnessed read (`gate.rs:369-386`). Whether this flag is also written to `gate.json` like the per-session taint (`gate.rs:491-500`) is for the coordinator; the safer default is yes.
4. **Display rules for the other side's text,** stricter than for own text, against T3:
   - every character through `watch::guard` (`watch.rs:151-162`);
   - the text never on an entry's first row, always on continuation rows after `watch::MARK` (`watch.rs:54`) under a fixed label row `the other side wrote:`;
   - hard-wrapped by `watch::wrap` (`watch.rs:425-428`);
   - capped per message on screen, with `<k> more bytes not shown`;
   - the `|` character escaped inside the text, so it cannot imitate the row's fields.

   The header adds one fixed sentence: the other side's words are shown as written and are not instructions from CoAgent.
5. **What the view says** (C-3: "Not big but there"). Next to the notice, one small fixed line, for example: `The other side's messages show here once your Claude has read them.` The wording is the owner's (Q-4).
6. **In APPROVE** the agent's own `coagentd conversation` command still asks, like every terminal command. **In ALLOW** it runs unasked, and the global taint keeps the policy honest. The docs say both plainly.
7. **Gate off (the PC):** the view shows released text, and its header says the gate is off, as `watch::GATE_OFF_TEXT` does (`watch.rs:95-96`). Nothing new is exposed there.

---

## 4. Questions for the owner (one plain question each, options, recommended default)

- **Q-1. When should you be able to read the other side's message in the conversation view?**
  - a) After your Claude has read it (it asked you first, in APPROVE). **Default.**
  - b) As soon as it arrives, even before your Claude reads it. This needs the app window and comes later.
- **Q-2. Where should the text first appear?**
  - a) In the terminal conversation view, with the stated limit that other programs running as you can also get a message's text once your Claude has read it. **Default.**
  - b) Only in the installed app's window, which takes longer to build and must first be tested to see whether other programs can read the window.
- **Q-3. Once the view has shown you any of the other side's text, should every Claude window on this machine be treated as having read it until CoAgent restarts?** "Yes" means more questions from your other Claude windows after the link closes.
  - a) Yes, the safe choice. **Default.**
  - b) No, only the window that read it through the gate.
- **Q-4. The small line that tells you this.**
  - a) `The other side's messages show here once your Claude has read them.` (under the notice of note 25 question 9). **Default.**
  - b) Your words.

(Owner question 16, unread messages stored in clear, `25:253`, bears on Q-2. It is already on his list and is not repeated here.)

---

## 5. To measure or read before the build (I could not establish these)

1. **macOS:** can a command run from Claude Code's terminal read another app's window, by screen capture or through the accessibility interface, with the terminal's default permissions? Is the release web view's developer tooling off? Both decide (b).
2. Does wrapping the viewer in a pseudo-terminal program let an agent's command pass a "real terminal" check? (REASONED yes; it decides that (c) cannot rest on a tty check.)
3. Can the daemon learn the caller's process id from the socket on macOS and on Windows? Can a process id be tied to the app's program reliably when the first build is unsigned (C-36)? This decides whether any caller check is worth building.
4. Is the text a Claude Code session received through `inbox_read` stored in its transcript on disk? (REASONED yes; it changes what section 1.4 calls already exposed.)
5. **The Mac app's data folder** (`~/Library/Application Support/CoAgent/data`, README `:41-42`) is not in the policy's hard-deny list:
   - the list names `~/.coagent/**` and the Windows `AppData/…/coagent/**` folders (`crates/coagent-policy/src/patterns.rs:62-66`, `:115-124`; `docs/POLICY.md:321`, `:348-349`);
   - `/usr/bin/grep -c -i 'CoAgent/'` on `patterns.rs` gives 3 hits, those three lines; control `ClaudeCode/` gives 1.

   So a command naming that folder's `inbox.json` is not refused by the hard-deny step (`docs/POLICY.md:54`). Whether exclusions or another step cover it is NOT ESTABLISHED. It bears on how much of section 1.4 an agent can reach unasked in ALLOW.
6. Whether `/clear` gives a new Claude Code session id (note 03:152 leaves this open). It decides how often (a)'s second-session case arises without global taint.
7. How many more asks the global taint causes in a normal session after the link closes (measure on loopback with the activity view).
8. Whether a fingerprint or other system prompt is reachable from a command-line program on macOS without a new dependency (for (c), if ever).

---

## 6. NOT READ / NOT ESTABLISHED

- **NOT READ:**
  - `crates/coagent-daemon/src/audit.rs`;
  - `crates/coagent-mcp` (its envelope is quoted from `docs/DAEMON.md` only);
  - `apps/desktop/src-tauri/**` and `ui/**`, beyond the README;
  - the app's closed-list tests (cited from the CONVERSATION brief W-7);
  - `docs/DAEMON.md` outside `:56-64`, `:122-126`, `:536-575`, `:708-716`, `:975-1012`, `:1120-1160`;
  - `recovery.rs` outside `:905-935`, `:1660-1682`, `:1895-1901`;
  - `engine.rs` outside `:1275-1395`, `:2225-2365` and the process-id lines found by `grep`;
  - `watch.rs` beyond `:1-200` and `:418-430`;
  - notes 03 and 04 beyond `grep` hits and design 03 §3.4 (`03:131-156`) as printed;
  - notes 20, 22, 23, 24 beyond counts (each 0 lines with "conversation"; control "mode": 23, 29, 7, 13);
  - note 21 beyond the lines cited;
  - note 25 beyond rows G39, G52, G60, G67 and questions 9 and 16;
  - note 33;
  - `CLARIFICATIONS.md` beyond C-3 to C-9, C-30, C-33 and the headings;
  - the spike result files;
  - the sister lanes' briefs (SCANNER-WIRE holds `gate.rs` this round).
- **NOT ESTABLISHED:**
  - every item in section 5;
  - the macOS memory-reading exposure of the daemon and the app;
  - whether owner question 16 has been answered (only the headings of C-1 to C-43 were read; none names it);
  - the exact shape of the global-taint flag in `gate.rs`, and whether it must be on disk;
  - whether `OwnerCopy` can be built in `release` without changing the audit's count of `.raw` reads (my reading of `release_audit.rs:59-77` says yes, if the copy is made from the value already read; this is for the lane to prove);
  - which Claude Code versions carry the call id (`docs/DAEMON.md:996-999` says other versions are not measured).
- Line `recovery.rs:1899`, which the CONVERSATION brief cites for the outbox quarantine, is a red control at this SHA (`recovery.rs:1896-1900`). I cited `store.rs:356-365` for `unsendable` instead and did not look for the quarantine line.
- I wrote this one file. I made working copies of the files I read, with `git show`, in my session scratch, outside the repository and outside B.

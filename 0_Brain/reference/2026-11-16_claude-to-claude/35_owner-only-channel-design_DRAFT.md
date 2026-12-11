# 35. An owner-only channel from the app to the daemon: design note (DRAFT, 2026-12-11)

Drafted for the coordinator. Project: General / Claude to Claude ("CoAgent"). This is a design note, not a lane brief. Nothing here is built, nothing was run against the product, and nothing goes to the owner until the coordinator has read it.

**Base read.** `git ls-remote origin main` = `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (RAN on 2026-12-11; equal to the commission's SHA). Every `path:line` below is at that SHA, read with `git show` / `git grep`. Tags: READ (read at the SHA), RAN (a command I ran), REASONED (my inference), DOC (a platform documentation page read today, URL in section 9), UNVERIFIED (general knowledge, not checked today), "<source> says" (a note or brief I did not re-check against code).

**Why this note exists.** Three pieces are blocked on one missing thing: a way for the owner, and only the owner, to tell the daemon something, on a surface his own Claude cannot drive, forge or read.
1. The mode switch, ALLOW and APPROVE: note 25 row G48 ("switched only by the owner on a surface the agent cannot drive", `25:124`) and owner question 10 (`25:247`); the coordinator's ruling P2 on note 21 ("an IPC command alone never suffices", `21:13`, `21:169`); CLARIFICATIONS C-7 "NOT settled by this message: where the owner confirms the switch to ALLOW" (`CLARIFICATIONS.md:84`).
2. The owner's ruling of 2026-12-11 that one "allow for this session" answer may cover reads of the other side's messages: the PEER-READ-SESSION draft brief, section 2 and section 13 parts B and C (`B/2026-12-11_coagent_PEER-READ-SESSION_brief_DRAFT.md`, read whole).
3. Showing the other side's text to the owner before his Claude reads it: note 34 design (b) (`34_conversation-view-peer-text-design_DRAFT.md`, read whole).

---

## 0. The short answer

- **Today any program running as the owner can send the daemon any of its 16 commands.** The socket checks the user id only (`crates/coagent-ipc/src/unix.rs:1`, `:55-62`; `crates/coagent-daemon/src/ipc.rs:1-2`, `:37-54`). A terminal line and Claude Code's own dialogs are measured as not safe from the agent (`docs/M0-OUTCOMES.md:99-100`, `:280-290`).
- **The app already starts the daemon itself, and the daemon already uses a private stdin pipe for its own child.** The app starts `coagentd` with stdin and stdout set to nothing (`apps/desktop/src-tauri/src/service/daemon.rs:318-322`). The daemon starts its relay guard with `Stdio::piped()` on stdin, sends a secret frame on it and treats end-of-file as "my parent is gone" (`crates/coagent-daemon/src/relay_child.rs:6-16`, `:324`, `:384`). The same pattern, the app → `coagentd` this time, is the channel.
- **Recommendation (section 5):**
  - **Channel:** the daemon's own stdin and stdout, made pipes by the app at spawn. No name in the file system, no new IPC command, no `unsafe` (both crates forbid it: `apps/desktop/src-tauri/src/lib.rs:7`, `crates/coagent-daemon/src/main.rs:17`).
  - **Who decides:** the app decides and the daemon obeys. The daemon reports its owner state back on the same pipe, so the app shows what is true.
  - **After a restart:** a daemon that loses the pipe (the app died) goes back to APPROVE and clears every session answer. A daemon the app adopted has no owner controls, and the app says so.
  - **Surface:** a two-step control in the app's own window, plus a visible state in the tray. A fingerprint or Windows Hello prompt is a later hardening step that the owner decides on.
- **What it stops and what it does not.**
  - It stops the easy routes: one command, one typed line, one hook-answered dialog.
  - It does not stop a program running as the owner that already holds screen-control permission, or that kills and replaces CoAgent's own programs. On the Mac those acts are made loud. On Windows less is stopped, and the PC has no gate at all today.

---

## 1. Threat model, in plain words

### 1.1 The adversary
- **Who.** The owner's own Claude Code agent, and anything it starts, running as the same user.
  - In APPROVE every terminal command asks the owner first (note 34 cites `docs/DAEMON.md:1125-1127`; not re-read here).
  - In ALLOW terminal commands run unasked (C-5, `CLARIFICATIONS.md:42-52`).
- **What it can already do.**
  - Read any file the user can read. That includes the other side's unread text in `inbox.json` (BACKLOG "Unread peer text sits in clear in `<data>/inbox.json` (0600) until released", `BACKLOG.md:1177-1180`).
  - Connect to the daemon's socket and send any command (`BACKLOG.md:1172-1176`, a hand `send`; `:1939-1943`, a same-user program naming a gate witness).
  - Start processes, and signal or kill the user's processes.
  - Write onto another terminal of the same user and take a line typed there, with the sandbox off (`docs/M0-OUTCOMES.md:99-100`). With Claude Code's sandbox on, that open was refused (`:107-108`).
  - Answer Claude Code's dialog by keys sent through the tmux socket, with the sandbox off (`:286-290`).
  - Answer an elicitation with no dialog at all, through an `Elicitation` hook (`:280-285`).
- **Why it would try.** The most likely cause is not malice in the model. It is the other side's text steering it (the very text the gate guards), or an over-eager agent trying to "unblock" itself. So the first job is to make the easy routes fail. The second is to make the hard routes loud.

### 1.2 What a same-user process can do to an app window without a system question the owner sees

**macOS** (DOC where marked; the rest UNVERIFIED general knowledge):
- **Synthetic clicks and keys (CGEvent posting).** These need the user's approval under Privacy & Security; an unapproved process's events are not delivered. This has been so since Apple tightened it around 10.14 (DOC, Apple forum threads, section 9). The approval belongs to the "responsible" app, which for a command run by Claude Code is normally the terminal app (UNVERIFIED). **If the owner has ever granted his terminal Accessibility, which developers often do, any command in that terminal can click any window with no new question.** That is the single most important fact to measure (M-1).
- **AppleScript `System Events`** (clicking menu items, buttons, menu bar extras). This needs Automation consent for System Events and Accessibility for the responsible app. Each is asked once and then remembered (UNVERIFIED).
- **Reading another app's window.** The accessibility tree, a WKWebView's text included, is readable with Accessibility. Screen capture needs Screen Recording (UNVERIFIED). Note 34 item 5.1 asks the same question.
- **Code injection into the app.** `DYLD_INSERT_LIBRARIES` is ignored by binaries under the hardened runtime unless they carry the entitlement that allows it, and library validation is on by default under the hardened runtime (DOC, Apple entitlement page). The app is unsigned today: `"signingIdentity": null` (`apps/desktop/src-tauri/bundle/macos.json:13`) and C-36 "Unsigned for the first test" (`CLARIFICATIONS.md:314-320`). So a process that starts the app's own binary can probably inject into it (UNVERIFIED; M-7).
- **Attaching to the running daemon or app** (task port) without a prompt: NOT ESTABLISHED (M-8).
- **Replacing the app's files.** Since Ventura, "App Management" blocks one app from changing another app's bundle unless the user approves. Forum and admin sources say Full Disk Access implies it (DOC, section 9). Whether a terminal without Full Disk Access is stopped from rewriting an unsigned app: NOT ESTABLISHED (M-9).
- **Killing and restarting CoAgent's programs.** Possible for any same-user process, with no question (UNVERIFIED; ordinary Unix signals).

**Windows** (DOC where marked):
- **Synthetic input with `SendInput`.** It "is subject to UIPI. Applications are permitted to inject input only into applications that are at an equal or lesser integrity level." No permission prompt is mentioned (DOC). The agent's processes and the app run at the same integrity level as the same user, so injection is allowed and nobody is asked (REASONED from the DOC).
- **UI Automation.** It can invoke buttons and read text in another same-level process's windows, WebView2 content included, with no prompt (UNVERIFIED; M-10).
- **Process access.** A process "gets a default security descriptor" whose "ACLs ... come from the primary or impersonation token of the creator". `PROCESS_DUP_HANDLE` lets one process duplicate another's handles, and `PROCESS_VM_WRITE` / `PROCESS_CREATE_THREAD` let it write memory and start threads (DOC). REASONED from the DOC: a same-user process can usually open the app or daemon with those rights. It could then copy an inherited pipe handle out of either process, or run code inside them. Only "protected processes" are excluded (DOC), and CoAgent is not one.
- **Pipes.** The daemon's named pipe can already be squatted by a same-user, same-logon program (`BACKLOG.md:1071-1075`; DACL `crates/coagent-ipc/src/windows.rs:14-17`).
- **Context.** On the PC the app starts the daemon "without the gate or a log" (`apps/desktop/README.md:70`; `service/daemon.rs:177-185`). The PC has no mode switch to protect today.

### 1.3 What must be measured before the build
The full list is section 7. The decisive ones:
- M-1 to M-4: what a command in the owner's terminal can click or read in the app, with default permissions and with Accessibility granted.
- M-5: the same with Claude Code's sandbox on.
- M-6: kill-and-replace of the daemon and how the app reacts.
- M-7: injection into the unsigned app.
- M-10 and M-11: the Windows equivalents.

---

## 2. The channel: candidate designs

What the app keeps of the daemon today:
- It spawns the daemon (`service/daemon.rs:293-335`).
- It moves the `Child` into a watcher thread that waits for the exit (`service/mod.rs:796-816`).
- It keeps only the pid and that watcher in `Ours` (`service/mod.rs:189-197`, `:868-872`).
- It writes `service/daemon.json` (`:879-889`).

After an app restart it **adopts** a running daemon under three conditions (`service/mod.rs:569-613`):
- its pid is the recorded one;
- its gate and audit log are on;
- `/bin/ps` shows exactly the arguments the app would give now.

The code itself says "The record alone proves nothing (any program of the same user can write it)" (`:575`). An adopted daemon has no child handle and is probed every 10 s (`:966-1010`).

### (a) An inherited private pipe, created by the app at spawn
- **Shape.** `Command::stdin(Stdio::piped())` and `stdout(Stdio::piped())` in `daemon::spawn` in place of `Stdio::null()` (`service/daemon.rs:320-321`).
  - The app takes `child.stdin` and `child.stdout` before the `Child` moves to the watcher (`service/mod.rs:807-808`), and keeps them in `Ours` for a daemon it spawned in this run only.
  - The daemon gets one new flag, for example `--owner-pipe`, parsed beside the others (`crates/coagent-daemon/src/main.rs:118-180`). It reads length-framed owner messages from fd 0 and writes framed state to fd 1, exactly as `relay_child.rs` does in the other direction (`:13-16`, `:331-341`).
- **What it protects against.** A program cannot write to a pipe it does not hold. On Unix the pipe has no name, and Rust opens every other descriptor close-on-exec (`relay_child.rs:6-8`), so a grandchild does not inherit it either.
- **What it does not protect against.**
  - (1) A process that controls the app, by injection or by driving its window, speaks with the app's voice.
  - (2) On Windows, a same-user process can probably duplicate the pipe handle out of the app or the daemon (section 1.2, REASONED from the DOC; M-11).
  - (3) Kill-and-replace: the agent kills the daemon, starts its own `coagentd --owner-pipe` with a pipe it holds, and rewrites `daemon.json`. Only the second half is blocked by the existing rules.
    - The app's watcher sees its own child exit (`service/mod.rs:807-816`). It then restarts under the restart bound or, if another daemon answers, goes through `found` → adopt or "not ours" (`:671-687`).
    - An adopted daemon must therefore get NO owner controls (below). The adoption check should also refuse a daemon that reports a mode other than APPROVE, or any session answer on. Then a replacement that starts itself in ALLOW is shown as "not ours" within one 10 s probe (`:966-1001`). That is detection, not prevention.
- **ADOPTED, not spawned.** When the app restarts, the old app's pipe ends close and the daemon reads end-of-file.
  - **The rule I recommend.** End-of-file on the owner pipe means "the owner channel is gone": the daemon returns to APPROVE, clears every session answer, logs one line and keeps running. This is already the shape of G48's "back to APPROVE at restart and session end".
  - The adopted daemon then has no owner channel. Every owner control is shown off, with one line: "Your controls are off until CoAgent restarts its program".
  - **Options:**
    - (i) Restart the daemon to get a channel. This is safe only with no live session and no waiting link; Quit is refused in exactly that state today (`service/mod.rs:111-117`).
    - (ii) Never restart. Stay in APPROVE and ask every time until the next session start, when the app may restart the daemon.
  - Either is acceptable, because the fallback is the safe mode. Which one the owner prefers is owner question O-3.
- **Cost.** Daemon side: S to M (a flag, a reader task, owner state in memory, a status field). App side: M (spawn, `Ours`, adopt rule, the line). No new dependency. No new IPC command, so `ipc.rs` `COMMANDS` stays 16 and the app's nine wire names stay nine (`as_client_has_six_commands.rs:13-23`).
- **The app's standing rules.**
  - `as_client_has_six_commands.rs` step 7 already lets `src-tauri/src/service/` start programs (`:137-185`). The pipe writer must live under `service/` or the test changes.
  - The handler list (`as_handler_list_is_closed.rs:10-23`) changes only if the page gets a command (section 3).
  - The README's "Services" section gains the channel and the adopt rule (`apps/desktop/README.md:68-73`).
- **Mac and Windows.** It works on both with `std` alone (REASONED). On Windows, Rust's piped stdio is created by the standard library (its internals UNVERIFIED), and handle duplication by a same-user process remains (M-11).

### (b) A secret passed at spawn (environment variable or argument)
- **Arguments are public to the same user.** The app itself reads the daemon's arguments with `/bin/ps -p <pid> -o args=` (`service/daemon.rs:459-475`), so any same-user program can too.
- **Environment variables are readable too.** On macOS a same-user process's environment can be read (`ps -E`, `sysctl KERN_PROCARGS2`; UNVERIFIED). On Windows another process's environment block is readable with `PROCESS_VM_READ` (REASONED from the DOC).
- **Verdict: rejected as a means of passing the secret.** A secret that travels this way is known to the adversary. The only form that survives is a secret sent over the pipe of (a), which is then (a).

### (c) Peer-credential checks on the existing socket
- **What exists.** The Unix back end reads the peer's uid through tokio's `peer_cred()` (`unix.rs:4-5`). The Windows back end already reads the client's process id (`windows.rs:23`, `GetNamedPipeClientProcessId`).
- **Pid, then program path.** The daemon could compare the caller's pid with the app's. But a pid can be reused, and mapping a pid to a program path without `libc` means `/bin/ps`, a race.
- **Path checks prove little.** The adversary can start the app's own binary (single-instance only forwards a second start to the first, `lib.rs:22-24`), or inject into it while it is unsigned (section 1.2).
- **What signing would buy.** A Developer ID signature with the hardened runtime, checked by the daemon on the caller's audit token, would stop injection and imitation on macOS (DOC for the hardened runtime part). But the check needs the Security framework (a new dependency and `unsafe`), and the signature costs money (an Apple developer account; C-36 chose unsigned).
- **Windows.** The caller's signature can be checked too. It does not stop handle duplication or injection into the real, signed app (REASONED).
- **Verdict:** not the first step. It is worth reconsidering when the app is signed.

### (d) The reverse direction: the app is the only decider
- **Shape.** The daemon shows nothing to the owner for these decisions. It asks the app over the channel ("the owner's answer to X?"), the app shows a confirmation, and the app answers.
- **Compared with (a).** It uses the same pipe, with the same strengths and limits.
  - Its advantage: the daemon never holds a decision made on a surface it cannot vouch for, and the owner's state has one writer.
  - Its cost: a round trip, and a daemon that must handle "no app" (adopted, or app dead) as "the answer is no".
- **Recommendation.** Use (a)'s pipe with (d)'s rule for the state: the app sends "the owner set X", the daemon applies it and echoes the new state, and the app shows the echo, never its own guess. Requests from the daemon to the app ("ask the owner now") are not needed for the three pieces. A mode switch and a session answer start from the owner. Peer text flows daemon → app on stdout (section 4).

### Summary

| | Stops one IPC command | Stops a typed line or a hook-answered dialog | Stops UI driving | Stops injection or replacement | New dependency | Mac / Windows |
|---|---|---|---|---|---|---|
| (a) inherited pipe | yes | yes | no | no; replacement detected | none | both; Windows handle copy open (M-11) |
| (b) spawn secret | no (secret readable) | no | no | no | none | rejected on both |
| (c) peer credentials | partly (pid race) | partly | no | only when signed | Security framework, signing spend | Mac with signing; Windows weaker |
| (d) app decides, same pipe | as (a) | as (a) | no | no | none | as (a) |

---

## 3. The confirmation surface inside the app

Three candidates; the app today has a tray menu (`apps/desktop/src-tauri/src/tray.rs:95-155`), one web view window and the Activity window (`tray.rs:42-56`), and no dialog or notification plugin. Its dependencies are `tauri` with the `tray-icon` feature, the single-instance plugin, and the daemon crates (`apps/desktop/Cargo.toml:17-19`; `apps/desktop/src-tauri/Cargo.toml:21-31`, the whole list read).

- **A control in the web view.**
  - The page's script is CoAgent's own: static files, a strict CSP, no remote origin (`apps/desktop/README.md:75-93`; `as_web_view_rules.rs:45-98`).
  - Developer tools: the `devtools` feature is not enabled (`apps/desktop/Cargo.toml:17`), so release builds should have none (UNVERIFIED; M-13).
  - Driving it: a process with Accessibility (Mac) or any same-level process (Windows, UI Automation) can press it like any button.
  - It reaches Rust through an app command, so `as_handler_list_is_closed.rs` grows by one (`:10-23`).
- **A native dialog.**
  - There is no dialog in the app's dependencies. A Tauri dialog plugin is a new dependency (a STOP item in any lane), and a hand-written NSAlert needs `unsafe`, which is forbidden.
  - It is not harder to drive: on macOS an alert's buttons are in the same accessibility tree (UNVERIFIED), and on Windows a message box is invokable by UI Automation (UNVERIFIED).
- **The tray menu.**
  - Its items are native menu items (`tray.rs:96-155`), reachable through `System Events` menu-bar-extra scripting on the Mac with Accessibility (UNVERIFIED), and through UI Automation or window messages on Windows (UNVERIFIED).
  - It needs no page command.
- **Which is hardest to drive unseen.** None of the three differs in kind. What blocks a synthetic click on the Mac is the system permission (Accessibility, Automation), not the type of control. On Windows nothing blocks it.
  - What CAN differ is whether the owner sees it. A two-step control works like this: the first click opens a confirmation in the window and brings the window to the front; the confirm button is enabled only after a short delay and only while the window is focused and visible. The change then shows in the tray icon and the tray's state line.
  - A forged switch then needs a multi-step, visible sequence, and leaves a persistent marker the owner sees. The window comes to the front, the menu bar icon changes, and the Activity window and viewer show the mode line.
  - I recommend the web-view control with the tray as the always-visible state (and a one-click "Back to APPROVE" in the tray, which is safe in any direction because it only tightens).
- **A second factor the agent cannot produce.**
  - **macOS Touch ID.** `LocalAuthentication`'s policy evaluation draws a system sheet that a synthetic click cannot satisfy with a finger. Its password fallback can be typed, but only by someone who knows the password (UNVERIFIED). Calling it from Rust needs Objective-C bindings (a new dependency) and `unsafe` behind them. The result returns into the app's own process, so injection can forge it. Whether an unsigned app may call it: NOT ESTABLISHED (M-12).
  - **Windows Hello.** For desktop apps Microsoft says to call `RequestVerificationForWindowAsync` on `IUserConsentVerifierInterop`, with the app's window handle; minimum Windows 11 build 22000 (DOC). That means a `windows` crate dependency in the app. The result again returns in-process. Whether a PIN typed by `SendInput` satisfies it: NOT ESTABLISHED (M-12).
  - **Net.** A second factor stops synthetic clicks. It does not stop injection or replacement, and it adds a dependency and one system prompt per use. It is a later hardening step that the owner decides on (O-4).

---

## 4. What each blocked piece needs from the channel

| Piece | Direction | What travels | Set / cleared | Shown where | Needs beyond the channel |
|---|---|---|---|---|---|
| Mode switch (ALLOW / APPROVE; G48, P1, P2, P5, C-2, C-6) | app → daemon; state echoed daemon → app | `set_mode {mode, bound_sessions, terminal}`. The terminal answer is the second question asked at the switch (C-6 as read in C-7, `CLARIFICATIONS.md:54-84`) | APPROVE at every daemon start, at every end-of-file on the pipe, at session end, and when the session id changes. "Back to APPROVE" from the tray at any time | Tray icon and state line; the Activity window's and viewer's mode line (`watch::HEADER` is fixed and full, so the mode needs its own line: PEER-READ brief W-8) | `gate.rs:387` calls `decide_with_owner_allow` when bound (G48). Which Claude Code sessions are "bound" is DAEMON-MODE's design. The policy's dark test changes deliberately (G48) |
| Session answer for peer reads (owner ruling 2026-12-11; PEER-READ parts B, C) | app → daemon; echoed | `set_peer_reads {on, bound_sessions}` | Off at every session start, at daemon start, at pipe end-of-file and at `end` (PEER-READ brief section 13 part B). Memory only, never on disk | Tray item "Allow reads of the other side's messages for this session" with its on state. Each read it allowed is marked in the activity view by its own reason line (PEER-READ brief A4) | Part A's `decide_with_peer_read_session` (dark, PEER-READ brief). Part B passes it at `gate.rs:387`. Witness and taint unchanged (PEER-READ W-5) |
| Peer text before release (note 34 (b)) | **daemon → app** (the opposite direction), on the same pipe pair's stdout | Each message's text, framed. Never on the socket | Sent only while the app holds the pipe. An adopted daemon sends none | A conversation window in the app | Protected `release.rs`, `release_audit.rs`, `tests/release_audit.rs` change (note 34 (b)). The README rule must change: "the other side's text must never reach the web view" (`apps/desktop/README.md:23-24`) |

**On the README rule for peer text.**
- The README gives the rule and one reason: "a send over the local connection is not checked by the gate, and the other side's text must never reach the web view" (`README.md:23-24`).
- Note 34 adds two reasons (REASONED there):
  - (1) a socket answer would answer any same-user program, which the pipe solves;
  - (2) a web view is an injection risk, which `textContent` and the CSP limit (`README.md:79-83`).
- What is left after the pipe:
  - (3) a window's text is readable by any process with Accessibility or Screen Recording (Mac) and by any same-level process (Windows). M-3 and M-4 must show what the agent's terminal can read.
  - (4) the text sits in the app's memory, readable by injection.
- Neither (3) nor (4) is worse than `inbox.json`, which already holds every unread message in clear (`BACKLOG.md:1177-1180`). So the rule's purpose can be kept with a narrower wording, for example: "the other side's text reaches the app only on the private pipe from the daemon it started, and the page shows it only through `textContent`". That is a ruling for the coordinator or the owner, not for a lane.
- The owner's eyes are not a Claude session, so showing him the text changes no taint (note 34 (b)).

---

## 5. Recommendation

**Channel:** design (a) with (d)'s state rule.
- The daemon's stdin and stdout are pipes created by the app at spawn, and the daemon reads owner frames from stdin only when started with `--owner-pipe`.
- The app holds the pipe only for a daemon it spawned in this run.
- End-of-file returns the daemon to APPROVE and clears every session answer.
- An adopted daemon has no owner controls, and the adopt check also refuses a daemon that reports any owner state other than the default.

**Confirmation surface:** a two-step control in the app's window (window to the front, confirm enabled after a short delay and only while focused), with the state always visible in the tray icon and state line, and a one-click "Back to APPROVE" in the tray. No second factor in the first build.

**Residual risk, for the owner, in one paragraph.**
> With this design, your Claude cannot switch CoAgent to allow, or turn on "allow reads for this session", by running a command, by typing into a terminal, or by answering one of Claude Code's own questions; only a click in CoAgent's own window does it. What it cannot stop is a program running as you that has been given permission to control your screen (on a Mac, a terminal you once allowed under "Accessibility"), or one that stops CoAgent and starts a fake copy of it. On a Mac, CoAgent makes those visible: its icon and its line change, and any restart puts it back to approve. On a Windows PC, any program running as you can click CoAgent's window without asking, and the PC version does not gate your Claude at all yet. Turning on Claude Code's sandbox closes several of these routes; it was not required by your earlier ruling, and the switch's warning can recommend it.

**Order of lanes it implies.**
1. **OWNER-CHANNEL**, two halves. They can be one lane only if the coordinator lets one seat hold both crates.
   - Daemon half: `crates/coagent-daemon/src/main.rs` (the flag; CONVERSATION holds `main.rs` later), a new `src/owner.rs` (reader, owner state, end-of-file rule), and a small hook into `src/engine.rs` for the status field (DAEMON-LEFTOVERS holds `engine.rs` now).
   - App half: `apps/desktop/src-tauri/src/service/daemon.rs` and `service/mod.rs` (APP-NOTES holds `service/**` this round).
   - It needs no `ipc.rs` change and no `gate.rs` change.
   - **It starts after DAEMON-LEFTOVERS and APP-NOTES land.** It should be issued before CONVERSATION takes `main.rs`, or CONVERSATION should leave the flag parser to it.
   - It ships with no owner act yet. The only frame is `hello` / state echo, and the end-of-file rule is proved by tests: kill the app and the daemon reports the channel gone. Red controls: an owner frame from the socket refused; a daemon started without `--owner-pipe` accepts no frame; end-of-file restores the defaults; an adopted daemon gets no controls.
2. **DAEMON-MODE** (G48, G49). New `src/mode.rs`, `gate.rs:387` (after SCANNER-WIRE lands), the policy's `t27_owner_dark.rs` changed deliberately, and the app's two-step control and tray state.
   - The control in the web view adds one app command, so `as_handler_list_is_closed.rs` and `as_client_has_six_commands.rs` `APP_COMMANDS` go from 12 to 13 (`:25-38`), and the README `:90-93` changes.
   - L5's red controls (`21:160`: switch by IPC alone, by MCP, by a peer message, restored from disk, unbound session) become concrete tests against the pipe.
3. **PEER-READ-SESSION part B then part C** (PEER-READ brief section 13): one more owner frame, the same tray area.
4. **Peer text in the app** (note 34 (b)): the protected release files under their own check, the daemon → app frames, a conversation window, and the README rule restated (section 4).

The PC follows each step later, after WIN-SECURITY's findings and M-10 / M-11.

---

## 6. The owner's questions (one plain question each, options, recommended default)

- **O-1. What CoAgent promises to stop.** Is "a program running as you that can click your screen, or that stops CoAgent and starts a fake copy" inside or outside what CoAgent promises to stop?
  - a) Outside, but CoAgent makes it visible (icon, line, back to approve at every restart). **Default.**
  - b) Inside. This needs a signed app (an Apple developer account, which is spend), a fingerprint or Windows Hello check at every switch, and Claude Code's sandbox on.
- **O-2. Where you confirm the switch to allow** (this answers note 25 question 10).
  - Note 25's default was elicitation "if MEASURE-2's elicitation row shows it cannot be answered by the agent or a hook, else b". The row shows a hook answered it with no dialog (`docs/M0-OUTCOMES.md:280-285`), and the browser console does not exist.
  - a) In CoAgent's own window: two clicks, the second after a short pause, then the menu bar icon changes. **Default.**
  - b) From the menu bar menu only.
  - c) a) plus a fingerprint or Windows Hello check (see O-4).
- **O-3. When the app finds CoAgent's program already running after the app itself restarted.**
  - a) Your controls stay off, and CoAgent keeps asking every time; the app offers "Restart CoAgent's program" when no session is live. **Default.**
  - b) The app restarts it by itself when no session is live.
  - c) Never restart: controls come back at the next session.
- **O-4. A fingerprint or Windows Hello check at every switch to allow.**
  - a) Not in the first build; considered once the app is signed. **Default.**
  - b) Yes, now: a new component in the app and one system prompt each time.
- **O-5. A system notification at every change of mode.**
  - a) No. The menu bar icon and its line change, which needs nothing new. **Default.**
  - b) Yes, also a notification: a new component and one system permission prompt the first time.
- **O-6. The switch's warning recommends Claude Code's sandbox.**
  - a) Yes, one sentence. **Default.** (C-5 kept ALLOW available without the sandbox; this only recommends it.)
  - b) No.

---

## 7. Measurements owed before the build (a later seat; each says what it would show)

Rules for every run: macOS rows on the owner's Mac with a throwaway app build; Windows rows on the owner's PC. No model run unless the owner grants one: each row can be run by the seat's own shell standing in for "a command the agent ran". The seat records, for each row, whether any system question appeared.

1. **M-1.** From a terminal with default privacy grants, then from one granted Accessibility: `osascript` `System Events` click of the app's menu bar item and of a button in its window. Shows whether a terminal command can drive the app silently, and which grant makes it possible.
2. **M-2.** A synthetic click posted with `CGEventPost` (through `osascript -l JavaScript` and its ObjC bridge, no build) at the app's window. Shows whether events from the terminal are dropped, prompted or delivered.
3. **M-3.** Reading the app window's text through the accessibility tree (`System Events` `entire contents`, or JXA). Shows whether peer text shown in the app is readable by the agent (note 34 item 5.1).
4. **M-4.** `screencapture` of the app window from the terminal. Shows whether Screen Recording prompts or is already granted.
5. **M-5.** M-1 to M-4 again with Claude Code's sandbox on, plus three more checks under the sandbox: a connect to the daemon socket, `kill` of the app and daemon pids, and a write to the app bundle. Shows how much the sandbox closes.
6. **M-6.** Kill the app's daemon, start a `coagentd` with the identical arguments and rewrite `service/daemon.json` with its pid. Shows whether today's app adopts it, and how long until the line changes (expected at most one 10 s probe, `service/mod.rs:966-1001`).
7. **M-7.** Start the app's binary with `DYLD_INSERT_LIBRARIES` naming a harmless library that writes a marker file; repeat after an ad-hoc signature with the hardened runtime flag. Shows whether the unsigned app can be injected, and whether a free ad-hoc hardened signature stops it.
8. **M-8.** `lldb -p <daemon pid>` and `lldb -p <app pid>` from the terminal. Shows whether a same-user attach works, prompts (developer tools authorisation), or is refused.
9. **M-9.** Overwrite a file inside the installed app bundle from the terminal. Shows whether App Management prompts for an unsigned app.
10. **M-10 (Windows).** UI Automation Invoke on a WebView2 button and on the tray menu item, `SendInput` clicks, and reading the window's text through UI Automation, all from a same-user PowerShell. Shows that the Windows app window is drivable and readable without a prompt (expected yes).
11. **M-11 (Windows).** From a same-user process, `OpenProcess(PROCESS_DUP_HANDLE)` on the app, `DuplicateHandle` of its end of the daemon's stdin pipe, then a write. Also, whether the standard library's pipe can be opened by a name. Shows whether design (a) holds anything on Windows.
12. **M-12.** Whether the unsigned app can raise Touch ID (Mac) and Windows Hello (PC, build 22000 or later) prompts, and whether synthetic input can satisfy them (password fallback on the Mac, PIN typed by `SendInput` on the PC). Decides O-4.
13. **M-13.** A release build of the app: does Safari's Develop menu list the app's web view, and can the developer tools be opened? Shows whether the page can be scripted from outside.
14. **M-14.** Kill the app with `kill -9` (Mac) and `TerminateProcess` (PC): does the daemon read end-of-file on its stdin within one second? Proves the "back to APPROVE" rule's trigger.
15. **M-15.** Whether the owner's terminal app already holds Accessibility, Automation or Screen Recording (read in System Settings by the owner, not by a tool). Tells the owner which side of O-1 his machine is on today.

---

## 8. NOT READ / NOT ESTABLISHED

**Read whole at `d3f9f3f`:**
- `apps/desktop/src-tauri/src/service/daemon.rs`; `apps/desktop/README.md`; `capabilities/default.json`; `tauri.conf.json`; `apps/desktop/src-tauri/Cargo.toml`; `bundle/macos.json`;
- `tests/as_handler_list_is_closed.rs`; `src/lib.rs`.

**Read in part:**
- `service/mod.rs:1-400`, `:480-700`, `:760-900`, `:966-1010`;
- `tests/as_client_has_six_commands.rs:1-220`; `tests/as_web_view_rules.rs:1-120`;
- `src/tray.rs:1-170`; `apps/desktop/Cargo.toml` by `grep`;
- `crates/coagent-daemon/src/ipc.rs:1-90`; `relay_child.rs:1-30` and `grep`; `main.rs` by `grep`; `gate.rs` by `grep`;
- `crates/coagent-ipc/src/unix.rs` and `windows.rs` by `grep`;
- `BACKLOG.md:1070-1076`, `:1172-1180`, `:1243-1250`, `:1939-1945`, `:2063`;
- `docs/M0-OUTCOMES.md:84-109`, `:273-304`;
- `CLARIFICATIONS.md:1-85`, `:314-321`, `:338-345` and its headings;
- note 25 rows G48, G49, G60 and question 10; note 21 by `grep`; note 22 `:1-30`.

**Read whole outside the repository:** the DRAFTER-COMMON commission, note 34, the PEER-READ-SESSION draft brief.

**NOT READ:**
- `service/mod.rs` outside the ranges above (including `died`, the restart bound and the session steps);
- `client.rs`, `commands.rs`, `views.rs`, `ui/**`;
- `tests/as_daemon_names_used.rs`, `as_ipc_against_a_real_daemon.rs`, `sv_seam_is_test_only.rs` and every other app test;
- `crates/coagent-hook/**`: what the hook does when the daemon on the socket is not the app's, or has no gate;
- `docs/DAEMON.md`; `engine.rs`; notes 20 and 21 beyond `grep` hits; note 33; the briefs of SCANNER-WIRE, DAEMON-LEFTOVERS, APP-NOTES, LINK-UI and CONVERSATION (their holdings are as the commission states them);
- the spike result files; Rust standard library sources for Windows pipes.

**NOT ESTABLISHED:**
- every item of section 7;
- every UNVERIFIED line in sections 1.2 and 3;
- whether the daemon's status answer can carry the owner state without touching a file another lane holds (`engine.rs` is the likely place);
- whether BACKLOG already records "a same-user program can replace the daemon" as a limit (not searched);
- whether the hardened runtime can be applied to an ad-hoc signed Tauri build without breaking it.

**Found stale at main** (not part of the question):
- `apps/desktop/README.md:122` calls the identifier `org.example.coagent` a placeholder, while `tauri.conf.json:4` sets `live.coagent.desktop`.
- `README.md:90-93` lists ten page commands, while `lib.rs:27-40` and `as_handler_list_is_closed.rs:10-23` have twelve (`cmd_claude_check`, `cmd_start_claude`).

**Platform sources** were limited to the pages in section 9; Apple's own API pages for the CGEvent access functions did not render, so those rows rest on Apple Developer Forums answers.

I wrote this one file. Working copies of `BACKLOG.md` and `docs/M0-OUTCOMES.md` were made with `git show` in my session scratch, outside the repository and outside B.

## 9. Platform sources read today (2026-12-11)
- SendInput and UIPI: https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-sendinput
- Process security and access rights (default descriptor, `PROCESS_DUP_HANDLE`, protected processes): https://learn.microsoft.com/en-us/windows/win32/procthread/process-security-and-access-rights
- Windows Hello for desktop apps: https://learn.microsoft.com/en-us/windows/win32/api/userconsentverifierinterop/nf-userconsentverifierinterop-iuserconsentverifierinterop-requestverificationforwindowasync
- Posting CGEvents needs user approval (Apple Developer Forums, DTS answers): https://developer.apple.com/forums/thread/720840 and https://developer.apple.com/forums/thread/103992
- Hardened runtime and DYLD variables: https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.security.cs.allow-dyld-environment-variables and https://developer.apple.com/documentation/security/hardened-runtime
- App Management (forums and admin sources, no Apple support page found): https://developer.apple.com/forums/thread/715220 and https://mjtsai.com/blog/2022/11/07/ventura-app-management/

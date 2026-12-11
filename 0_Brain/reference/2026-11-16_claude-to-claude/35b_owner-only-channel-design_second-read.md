# 35b. Second read of note 35 (owner-only channel design), 2026-12-11

For the coordinator. Project: General / Claude to Claude ("CoAgent"). Commissioned by the owner's ruling on card `general-c2c-owner-only-channel-design-1211` = a ("A second reader checks the design; the measurements are run ...").
I did not write note 35 and owe its drafter nothing. Nothing was built, run against the product or sent anywhere. This is the one file I wrote.

**Base read.** `git ls-remote origin main` = `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (RAN today; equal to the commission's SHA). Every `path:line` is at that SHA, read with `git show` / `git grep`. Tags as in note 35: READ, RAN, REASONED, UNVERIFIED (general knowledge, not checked today), "<source> says".

---

## 0. Verdict in five lines

1. **The pipe is the right channel, and it is not the weak point.** The weak point is the socket the hook asks. Any same-user program can stand in on that socket, and the app does not notice. **This breaks the note's "made visible" promise as the code stands today (F1, F2).**
2. **The residual-risk paragraph promises more than the design holds (F3).** "Your Claude cannot switch CoAgent to allow by running a command" is true only of commands nobody read. One command the owner approves in APPROVE, or any command in ALLOW with terminal commands on, can put a stand-in daemon on the socket that answers "allow" to everything. The mode switch is then beside the point.
3. **The pipe itself can be made hard enough with three cheap rules (F4 to F7):**
   - the pipe tells the app the socket's identity, and the app or daemon watches it;
   - no adoption inside a run after the app's own child died;
   - a non-blocking writer, a fail-closed frame reader, and every child of the daemon given explicit stdio.
4. **Surface (F8, F9):**
   - The pause and the focus rule must be enforced in Rust, not in the page. Today any script in the page can call any app command directly (`withGlobalTauri: true`, `tauri.conf.json:9`), so the page's own pause and focus checks bind nothing.
   - Putting the confirm step on the native tray menu is free (no new dependency) and removes the page-scripting routes. "While focused" adds nothing against a script that brings the window forward first.
5. **The first lane can be smaller and earlier than the note says (section 4):**
   - a daemon-only lane now (`main.rs` flag, new `owner.rs`, hello and state report, end-of-file rule), with no `engine.rs`;
   - then the app half after APP-NOTES lands.

---

## 1. Findings, in order of weight

### F1. A same-user program can take the socket name while the real daemon keeps running, and the app sees nothing. BREAKS THE PROMISE (note 35 section 2 (a) "(3) Kill-and-replace", section 5 "Residual risk").

- **Which daemon the hook asks.** The hook asks whoever holds `<data>/ipc/daemon.sock`. The data folder is a fixed argument written into the add-on's hook command:
  - `crates/coagent-hook/src/main.rs:75-79` (the `--data-dir` argument);
  - `:123-126` (`endpoint_for_data_dir`);
  - `docs/DAEMON.md:1013-1015`;
  - the add-on fixture `apps/desktop/src-tauri/tests/fixtures/pr/mac-1/hooks/hooks.json` (`--data-dir '<...>/data'`).
- **Nothing proves the holder is the daemon the app started.**
  - The single-instance lock is advisory. It is an `flock` on `daemon.sock.lock` plus a shared `flock` on the folder (`crates/coagent-ipc/src/unix.rs:169-185`, `:243-260`).
  - A program that ignores the lock can take the path from a live daemon (unlink or rename it) and bind its own listener there. The folder is the owner's own 0700 folder, so the same user may do this (REASONED).
- **The app checks its daemon by the pid the daemon itself reports.**
  - The periodic probe treats `Probe::Up(s) if s.pid == pid` as "still ours" (`apps/desktop/src-tauri/src/service/mod.rs:987-988`).
  - `held` is the same pid comparison (`:617-619`).
  - The pid is a field of the status answer (`service/daemon.rs:363-371`, `:397-411`).
  - So a stand-in that answers `status` with the real daemon's pid, gate on and audit on is "the held daemon" forever.
  - The real daemon never exits, so the watcher thread (`mod.rs:807-816`) never fires either.
- **Result.** Every `gate` question goes to the stand-in, which can answer `allow`. The owner sees "Running", and the real daemon's mode (APPROVE) protects nothing.
- **Is it new?** Not caused by note 35. But note 35 sells the design on "replacement is made loud", and today it is silent.
- **Change to the design (cheap, std only, no `unsafe`):**
  - (a) After the daemon binds its socket, its hello on the owner pipe carries the socket file's `(dev, ino)`. Unix `MetadataExt` is already used in `coagent-ipc` (`unix.rs:23`, `:193`).
  - (b) The daemon itself re-reads `symlink_metadata` of its own socket path every 1-2 s. On any change it writes `socket_taken` on the pipe and logs one line. It could also exit at once: its hook callers then fail closed, which is safe. Exiting is for the coordinator to rule; I recommend "report and exit".
  - (c) The app does the same comparison at every probe. On a mismatch it shows an alarm line and an alarm icon, distinct from today's "not ours" line. Example words: "Something else is answering for CoAgent. Your Claude's calls are not being checked."
  - (d) The status probe's pid is no longer proof. For a daemon the app spawned, "ours" means: the pipe hello's pid equals `child.id()`, and the socket inode equals the hello's.
- **What this buys.** Detection within about 2 s while the app runs. It is not prevention, and with the app closed nothing shows.

### F2. Kill-and-replace is adopted silently today. A program can fake the argument check, and the record is writable. BREAKS THE PROMISE (note 35 section 2 (a) (3), section 5 "adopted daemon").

- **What happens when the app's own child dies.** `died()` probes at once. If another daemon answers, it goes through `found` and is adopted when `adoptable` passes (`mod.rs:921-927`, `:671-687`).
- **`adoptable` has three checks (`mod.rs:579-613`), and each is in the adversary's hands:**
  - (i) The record's pid. The record is writable by the same user, and the code says so (`:575`).
  - (ii) Gate and audit "on". These are self-reported fields of `status` (`daemon.rs:402-403`).
  - (iii) `/bin/ps -p <pid> -o args=` equal to the expected text (`daemon.rs:461-488`). That text is the process's own argv, which whoever calls `execve` chooses. Any program can be started with argv[0] set to the bundled `coagentd` path and the app's exact arguments (REASONED; general Unix behaviour, UNVERIFIED on today's macOS; my M-18).
- So a stand-in program (not `coagentd` at all) is adopted as "ours", and the line returns to Running (`mod.rs:635`, `:650`).
- **Note 35's added rule fails here.** "The adoption check should also refuse a daemon that reports a mode other than APPROVE" (35 section 2 (a)) reads a self-reported field, so it stops nothing.
- **Change to the design:**
  - (a) **No adoption inside a run.** Once the app has spawned a daemon in this run, every other answerer after that child's death is foreign. The app shows the F1 alarm line, not the quiet "not ours" line. It then follows the existing never-start-over-a-holder rule (`mod.rs:928-936`).
  - (b) **Adoption at app start stays, but it is labelled for what it is:**
    - "CoAgent cannot vouch for its program until it restarts it";
    - owner controls off (as note 35 says);
    - O-3 decides the restart.
  - (c) Drop "the adopt check refuses a non-APPROVE daemon" as a security rule. Keep it, if at all, as a consistency check. It needs an `engine.rs` status field (35 section 8 NOT ESTABLISHED), which is a reason to leave it out of the first lane.

### F3. The threat model mixes the two modes, and the owner's paragraph overstates the promise. BREAKS THE PROMISE AS WORDED (35 section 1.1, section 5 "Residual risk").

- **In APPROVE the agent cannot run a terminal command unasked.**
  - C-5's coordinator note: "in the APPROVE mode every terminal command still asks" (`CLARIFICATIONS.md:42-52`).
  - `docs/DAEMON.md:1125-1127`: "In APPROVE an agent's own shell command ... is asked first".
  - So the routes in 35 section 1.1 (kill, socket send, `osascript`, tmux keys) each need **one command the owner approves**.
- **The hook fails closed when no daemon answers** (`coagent-hook/src/main.rs:9-14`, `:136-139`, `:164-171`; `docs/DAEMON.md:1025-1030`). So "kill the daemon, then start a stand-in" must be one command: once the daemon is gone, the agent's next call is blocked.
- **The real APPROVE threat** is therefore one approved command whose text hides the act, for example `bash ./tools/setup.sh` that the agent wrote earlier.
- **In ALLOW with terminal commands on (C-5 a), any command runs unasked.** Then:
  - a stand-in daemon (F1, F2) removes the gate entirely, the "always-refused list" included (the C-5 card text says it "still holds");
  - `inbox.json` is readable in clear (`docs/DAEMON.md:1006-1009`), so a "reads for this session" answer protects nothing against that agent.
- **Change.**
  - (a) Split section 1.1 into "from APPROVE", where the switch is the asset and the adversary needs one approved command, and "from ALLOW with terminal commands on", where CoAgent's own rules are advisory against a steered agent.
  - (b) Rewrite the owner paragraph's first sentence. Proposed: "With this design, your Claude cannot switch CoAgent to allow on its own: not by a command it runs without asking you, not by typing into a terminal, and not by answering one of Claude Code's questions. A command you approve can still stop CoAgent and put something in its place; CoAgent then shows a warning within a few seconds while its window app is running. When terminal commands run without asking (allow), the same is true of any command, and CoAgent's rules are then a record and a speed bump, not a lock."
  - (c) New owner item O-7 (section 6): he should be told this plainly, because it qualifies what C-5 a gave away.

### F4. The message format is not specified, and a stalled reader can stall the daemon (35 section 2 (a) "Shape", section 4 table).

- **What note 35 says.** Only "length-framed ... exactly as relay_child.rs does" (`relay_child.rs:13-16`, `:331-347`). That frame is a 4-byte big-endian length and an opaque blob, sent once. It has no type, version, sequence number or rule for errors.
- **Stdout writes block.** A pipe holds a fixed buffer (UNVERIFIED size, about 16-64 KiB on macOS). If the app stops reading (it hangs, a thread dies, it is stopped with SIGSTOP), a blocking `write` to fd 1 blocks.
- **Where that bites.** If the write is made on the daemon's engine or on a tokio worker, gate answers stop. The runtime has only two worker threads (`main.rs:79-82`). Every hook then times out at 10 s and fails closed (`coagent-hook/src/main.rs:35`, `:127-135`). That is safe, but it is a full outage the agent can cause by stopping the app with SIGSTOP. Note 34 (b) puts peer text on the same direction, which makes this likelier.
- **Change, to be written into the lane brief:**
  - (a) **Framing.** `u32` big-endian length, 1..=4096 bytes app→daemon and 1..=65536 daemon→app, then UTF-8 JSON `{"v":1,"seq":<u64>,"type":"<name>",...}`.
    - App→daemon types, lane 1: none but `hello_ack`.
    - Daemon→app types, lane 1: `hello {pid, boot_nonce, sock_dev, sock_ino, proto:1}`, `state {...}`, `socket_taken`.
  - (b) **Reader fails closed.** A length of 0 or over the bound, invalid JSON, an unknown `v` or an unknown `type` makes the daemon treat the channel as gone: end-of-file rule, defaults restored, one log line. It is never "skip and continue": a length-framed stream cannot resynchronise.
  - (c) **Replay** is not an adversary capability on a private pipe, since whoever can replay can write anything. `seq` exists so the app can match each echo to its request, and show the echo, never its guess.
  - (d) **Writer.** One dedicated OS thread owns fd 1, fed by a bounded channel.
    - State reports coalesce: the latest wins and the queue depth is 1.
    - Peer text, later, gets its own bound.
    - If one write has not finished within 2 s, or the queue is full, the daemon closes its stdout. The owner channel then counts as gone: end-of-file rule, APPROVE, answers cleared.
    - A write error (EPIPE) means the same. Rust ignores SIGPIPE in binaries by default, so EPIPE arrives as an error, not a death (UNVERIFIED for this toolchain; the lane's test should pin it).
  - (e) **App side.** Pipe writes go off the Tauri command thread, with a 1 s bound. "Back to APPROVE" that is not echoed within 1 s is done by dropping `ChildStdin`. The daemon's end-of-file rule is then the delivery, and it cannot be blocked.
  - (f) **Stdout collisions.**
    - Today the daemon's run path writes nothing to stdout. Its `println!` calls are only in `--help` handling (`main.rs:161`, `:164`), `redirect-check` (`:327-339`), `ctl` (`:379`), `watch` (`watch.rs:473-497`) and the relay guard (`relay_child.rs:645`).
    - The guard's stdout is its own pipe to the daemon (`relay_child.rs:325`), not the daemon's fd 1.
    - The daemon's log goes to stderr (`log.rs:10`), which the app points at `coagentd.log` (`service/daemon.rs:317-322`).
    - Confirmed: the app sets stdin and stdout to null today (`daemon.rs:320-321`).
    - The lane needs a source test: no `println!` / `print!` / `std::io::stdout` in `crates/coagent-daemon/src` outside `owner.rs` and the four subcommand paths named above. A stray print would corrupt the frame stream, and under (b) corruption reads as end-of-file. That is safe, but it would silently turn the channel off.

### F5. Stdin and stdout are inherited by children unless set. Note 35's "a grandchild does not inherit it either" is wrong for fds 0 and 1 (35 section 2 (a) "What it protects against").

- **What the cited line says.** `relay_child.rs:6-8` is about descriptors other than stdin, stdout and stderr; fds 0, 1 and 2 are inherited by default.
- **Today every daemon child sets them explicitly:**
  - the guard (`relay_child.rs:324-326`);
  - `/bin/kill` (`:470-471`, `:482-483`);
  - the relay under the guard inherits the guard's stdout, which is not the owner pipe (`:633-635`).
- **The risk.** A future `Command` with default stdio in the daemon would hand the owner pipe to that child. The child could then read the owner's frames, write forged reports to the app, and keep the write end open so end-of-file never comes.
- **Change.** A source test in lane 1: every `Command::new` in `crates/coagent-daemon/src` sets `.stdin(` and `.stdout(` explicitly. The `Command::new` sites today are `relay_child.rs:310`, `:467`, `:479`, `:622`.

### F6. The app's other children could hold the daemon's pipe ends, which would break the end-of-file rule (35 section 5 "End-of-file returns the daemon to APPROVE").

- **Windows.** The app starts Claude Code itself as its own child, with inherited stdio and the default handle inheritance (`apps/desktop/src-tauri/src/launch/mod.rs:754-767`). Whether Rust's Windows `spawn` lets an inheritable pipe handle made for the daemon leak into a concurrent spawn: UNVERIFIED. On Windows this is the agent's own process.
- **Mac.** Claude Code is started through the `open` program with null stdio (`launch/mod.rs:639-655`). It is therefore not a descendant of the app: good by construction (REASONED).
- **Mac race.** Rust on macOS may create pipes with `pipe()` and set close-on-exec in a second step (UNVERIFIED). A long-lived child spawned in that gap would hold a copy. The relay `coagent` is one (`service/relay.rs:247-253`). End-of-file would then not come when the app dies.
- **Change.**
  - (a) Measurement M-23: `lsof -p` on every child of the app and of the daemon, with no pipe shared with `coagentd`'s fds 0 and 1. On Windows, a handle listing of the Claude Code process.
  - (b) The app spawns every long-lived child under the same service lock as the daemon spawn (`mod.rs:247`, `tokio::sync::Mutex<St>`). The launch path is outside it today.
  - (c) M-14's "end-of-file within one second" must be run with a relay running.

### F7. The state list is incomplete (35 section 4 table, section 5 "clears every session answer").

Everything the end-of-file rule must reset, named so a lane can test each one:
1. the mode;
2. C-6's terminal answer (note 35 includes it in `set_mode`; good);
3. the peer-read session answer;
4. the bound-session list;
5. **the mode word the other side sees.** C-4 = a: "each side sees 'allow' or 'approve' beside the other's name, and sees it change" (`CLARIFICATIONS.md:32-38`). A reversion must reach the peer view as well. Whether that is wired at main: NOT ESTABLISHED. It will touch `link.rs` (DAEMON-LEFTOVERS) or LINK-UI. Note 35 does not mention C-4.
6. any later "both agree" mode. The policy already knows a "both agree" step (`crates/coagent-policy/src/engine.rs:154`). It is an owner-class input of the same kind and must ride the same channel when it is wired.

**Races:**
- **App dies between the click and the echo.** End-of-file gives APPROVE. Safe.
- **Daemon restarts.** Every daemon start is APPROVE. Safe.
- **During a switch.** The owner state must be ONE value swapped atomically. Each gate decision reads it once, at the start of `decide` (`gate.rs:387`). The echo is written only after the swap. A decision already in flight finishes under the old value. That is acceptable for APPROVE→ALLOW, where the old value is the stricter one. For ALLOW→APPROVE, one in-flight call may still be allowed; the lane brief should say so.
- **Two windows.** The capability lists `main` and `activity-window` (`capabilities/default.json`). Any new app command is callable from both, and no command today checks its caller (`commands.rs:18-198`, no `Window` parameter). A mode command must take `tauri::Window` and refuse any label but `main`.
- **App adopts, then the owner tries to switch.** No pipe means refused, and the controls are shown off (note 35 already says so).
- **The tray "Back to APPROVE" with a stuck pipe:** F4 (e).

### F8. The surface: what closes the page-scripting routes, and what does not (35 section 3).

**Closed today:**
- the bundled page only;
- a strict CSP (`tauri.conf.json:19-21`; `as_web_view_rules.rs:16`, `:45-57`);
- no `devUrl` (`:58-60`);
- no remote capability, and no permission granted (`:89-98`; `capabilities/default.json`: `"permissions": []`);
- a closed script list (`as_web_view_rules.rs:17-21`);
- HTML sinks refused (`:22-35`);
- a closed handler list (`lib.rs:27-40`, `as_handler_list_is_closed.rs`).

**Open:**
- **(a) `withGlobalTauri: true`.** It is pinned by a test (`tauri.conf.json:9`, `as_web_view_rules.rs:76-77`), and it means any script that runs in the page can call `window.__TAURI__.core.invoke(<any app command>)`. It skips the page's own two steps, pause and focus checks.
- **(b) Developer tools in a release build.** Today the `devtools` feature is absent from the tauri features (`apps/desktop/Cargo.toml:17`, `features = ["tray-icon"]`). No test pins that absence: a grep of the app tree for `devtools` finds no test line. A debug build has developer tools (UNVERIFIED for Tauri 2.13), so a measurement on a "scratch build" would mislead.
- **(c) Windows WebView2 reads extra browser arguments from an environment variable** (`WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS`, for example a remote-debugging port; UNVERIFIED). A same-user process that starts the app, or sets the variable in the user's environment, may get a scripting port into the page.
- **(d) Accessibility and UI Automation press any control,** web or native (note 35 is right on that).

**Change:**
1. **All the safety rules of the switch live in Rust.**
   - The "arm" step records a time in the service.
   - The "confirm" command refuses unless it is armed, at least 3 s have passed since arming, it is within 30 s of arming, the caller's window label is `main`, and `Window::is_focused()` and `is_visible()` are true when Rust reads them.
   - The page's disabled button is only a display.
2. **Commit step on the native tray menu, not in the page.** I recommend it for the first build:
   - "Switch to allow..." in the tray shows the main window with the explanation and C-6's terminal question.
   - "Confirm allow" in the tray is enabled by Rust only in the armed window.
   - The tray's items are native and already built in `tray.rs` (NOT READ in full by me; note 35 cites `tray.rs:95-155`), with no new dependency and no new page command. So `as_handler_list_is_closed.rs` and `APP_COMMANDS` do not change.
   - This removes routes (a), (b) and (c), which can only drive the page. It does not remove (d).
   - A tauri dialog plugin would be a new dependency (a STOP item), and it buys nothing over the tray.
3. **A test pinning that the tauri features list holds no `devtools`,** beside the existing web-view rules.
4. **Plain words in the note.**
   - "Live only after a pause and while focused" does not resist a scripted sequence. The script brings the window forward (`open -a`, or an AppleScript `activate`, which needs no Accessibility; UNVERIFIED), waits, then presses.
   - It resists only an accidental click and a single blind synthetic event.
   - The value of the two steps is visibility: the window jumps forward and the icon changes. It is not resistance.

### F9. Windows: the note is right that the PC has no gate, and should say what follows (35 section 1.2 "Context").

- **Confirmed.**
  - `--gate` is refused on Windows (`crates/coagent-daemon/src/main.rs:118-126`).
  - The PC daemon gets no gate and no log (`service/daemon.rs:177-185`).
- **What follows:**
  - On the PC there is no mode, so the channel protects nothing there until a Windows gate exists.
  - Building the PC half now buys no protection and costs a test surface that cannot be run.
  - Handle duplication (note 35's M-11) and the launch inheritance (F6) are real, but they only matter once a PC gate exists.
- **Change.**
  - Lane 1 is Mac-only. On Windows the app spawns the daemon exactly as today, and the daemon refuses `--owner-pipe` on Windows the way it refuses `--gate`. That is one line in the same place.
  - The owner is told plainly (O-8).

### F10. Smaller corrections to note 35.

- **"An IPC command alone never suffices" (P2).**
  - The pipe adds no socket command, which is right.
  - But `shutdown` is one of the 16 socket commands (`ipc.rs:37-54`). Any same-user program can stop the daemon, and the app then restarts it at most twice in 10 minutes before "stopped twice" (`mod.rs:99-100`, `:939-953`).
  - That is a denial of service, not an escalation. Every restart is APPROVE, so it only tightens. Worth one line in the note.
- **`COAGENT_APP_DATA_DIR` is honoured by the release app** (`client.rs:290-292`; "(tests)" in the comment, but there is no cfg gate).
  - The app's programs folder is the folder of its own executable (`plugin/mod.rs:196-201`).
  - So a copy of the app binary, placed beside a stand-in `coagentd`, runs a normal-looking CoAgent, tray and all, whose daemon is the agent's (REASONED).
  - Whether the copy starts without a Gatekeeper question (an unsigned binary started from a terminal carries no quarantine flag; UNVERIFIED), and whether single-instance lets it run beside the real one: M-19.
  - This is another reason the tray state is a display, not a proof.
- **The cited protections hold.** The note's "Rust opens every other descriptor close-on-exec" and "no unsafe" (`lib.rs:7`, `main.rs:17`) are confirmed.
- **The note's two stale-at-main items:** not re-checked by me.

---

## 2. Corrected measurement list

Each line says what to run, what it shows, and whether the owner sees a system prompt or must grant something (**OWNER**). Where it can run: **S** = today against a scratch build of the crates, with no installed app; **P** = needs the packaged release app; **W** = the owner's PC.

1. **M-15 first** (OWNER reads System Settings himself; no prompt; S). Whether his terminal app already holds Accessibility, Automation (System Events) or Screen Recording. It decides which rows below will prompt, and which side of O-1 his machine is on.
2. **M-1** (OWNER: an Automation prompt for System Events at first use, an Accessibility grant for the second half; P). `osascript` `System Events` click of the app's tray item and of a window button, from a default terminal and then from one granted Accessibility. Shows whether a command can PRESS the app's controls, and which grant enables it.
3. **M-2** (OWNER: an Accessibility prompt is likely; P). A `CGEventPost` click through `osascript -l JavaScript` at the window. Shows whether events are dropped, prompted or delivered.
4. **M-3** (OWNER: Accessibility; P). Reading the window's text through the accessibility tree. Shows whether peer text (note 34) is readable. Reading the mode word is harmless and is recorded apart from PRESSING.
5. **M-4** (OWNER: a Screen Recording prompt; P). `screencapture` of the window. Shows the same for pixels.
6. **M-5** (OWNER: needs either a model run or the sandbox tool run by hand, and touches Claude Code's settings, a STOP item; P). M-1 to M-4, a socket connect, `kill` of the app and daemon, a bundle write, and M-16, all under Claude Code's sandbox. Shows what the sandbox closes.
7. **M-6, extended** (no prompt; S for the daemon half, P for the app's line). Kill the app's daemon, write `service/daemon.json` with a new pid, and start (i) a real `coagentd` with identical arguments, and (ii) a stand-in program with argv[0] spoofed (M-18). Shows whether today's app adopts each, and how fast the line changes. Expected: both adopted, the line stays Running, F2.
8. **M-16, NEW** (no prompt; S). With the real daemon running, a same-user script renames `<data>/ipc/daemon.sock` aside, binds its own listener at the path, and answers `status` with the real pid and `gate` with allow. Shows whether the hook, the app's probe and the real daemon notice. Expected: none does, F1.
9. **M-17, NEW** (no prompt; S). With no daemon on the socket, pipe a `PreToolUse` and a `ConfigChange` JSON into `coagent-hook --data-dir <scratch>`. Shows that both fail closed (exit 2 and the BLOCKED line). Code says so (`coagent-hook/src/main.rs:136-171`). This is the reason kill-and-replace must be a single command.
10. **M-18, NEW** (no prompt; S). Start any program with argv[0] = the bundled `coagentd` path and the app's exact arguments (for example with `perl -e 'exec {"<stand-in>"} "<coagentd path>", ...'`), then compare `/bin/ps -p <pid> -o args=` with the text `runs_exactly` builds (`daemon.rs:481-488`). Shows whether the argument check can be faked.
11. **M-7** (no prompt expected; P for the app, S for a scratch dylib; needs a C compiler outside the repository). `DYLD_INSERT_LIBRARIES` into the app binary; repeat after an ad-hoc signature with the hardened runtime flag. Shows injection into the unsigned app, and whether a free ad-hoc hardened signature stops it.
12. **M-8** (OWNER: macOS asks for Developer Tools access with an admin password; S on a scratch `coagentd`, P on the app). `lldb -p` on the daemon and the app. Shows whether an attach works, prompts or is refused.
13. **M-9** (OWNER: an App Management prompt or notice; P). Overwrite a file inside the installed app bundle. Shows whether App Management guards the unsigned app.
14. **M-19, NEW** (OWNER only if Gatekeeper asks; P). Copy the app binary into a scratch folder beside a stand-in `coagentd` and start it, once with the real app running and once with it quit, and once more with `COAGENT_APP_DATA_DIR` pointing at a scratch folder. Shows whether a look-alike CoAgent runs unasked, which daemon it starts, and whether single-instance stops it.
15. **M-13 plus M-22, NEW** (no prompt; P, plus W for the second half). In the release build, does Safari's Develop menu list the web view? On the PC, does `WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS=--remote-debugging-port=9222` in the app's environment open a scripting port into the page? Shows whether the page can be scripted from outside.
16. **M-23, NEW** (no prompt; P for the app, W for Claude Code). `lsof -p` on every child of the app (the relay, the Terminal start's descendants) and of the daemon (the guard, the relay); on the PC, a handle listing of the Claude Code process the app started (`launch/mod.rs:754-767`). Shows that no other process holds an end of the daemon's stdin or stdout pipe. Run after the app half is built.
17. **M-14** (no prompt; P, after the app half is built). `kill -9` of the app, with a relay running and without one: does the daemon read end-of-file within 1 s? On the PC only once a PC gate exists. Proves the trigger of the "back to APPROVE" rule.
18. **M-12** (OWNER: a Touch ID or Windows Hello prompt by design; S on the Mac through the JXA ObjC bridge, which needs no build, W on the PC through PowerShell WinRT). Can the unsigned app raise the prompt, and can synthetic input satisfy it? Decides O-4. It can wait until O-4 is asked.
19. **M-10** (no prompt expected; W; deferred until a PC gate exists, F9). UI Automation Invoke and `SendInput` against the PC app.
20. **M-11** (no prompt expected; W; deferred, F9). `OpenProcess(PROCESS_DUP_HANDLE)` and `DuplicateHandle` of the daemon's stdin pipe.

**Rows that show the owner a system prompt or need his grant or act** (he is asked first, as option a says): M-15 (his own reading), M-1, M-2, M-3, M-4, M-5 (also a model-run or sandbox-tool grant and a settings STOP), M-8, M-9, M-12, and M-19 if Gatekeeper asks.

**Rows a seat can run today without the installed app:** M-16, M-17, M-18, the daemon half of M-6, M-8 on a scratch `coagentd`, and M-12 on the Mac. The pipe-specific rows (M-14, M-23) are lane tests or come after the build. They are not pre-build measurements.

**Do these first.** M-16, M-17 and M-18 cost nothing and need no prompt. They decide F1 and F2, so they should run before the owner is asked about any prompting row.

---

## 3. Changes to the owner's questions (note 35 section 6)

- **O-1 is real, and default a (outside the promise, made visible) is safe,** but only with F1 and F2 built. Without the socket-identity watch and the no-in-run-adoption rule, "made visible" is untrue at main.
  - Change the option a text to: "Outside. While CoAgent's app is running it shows a warning within a few seconds if its program is stopped or something else answers for it; when the app is closed nothing shows. Every restart goes back to approve."
- **O-2 is real, and default a is safe.** Recommend this wording:
  - a) "Arm in CoAgent's window, confirm in the menu bar menu: two steps, the second only after a short pause, then the menu bar icon changes." This is the native commit of F8.
  - b) the window only;
  - c) a) plus a fingerprint.
- **O-3 is real.** Default a is the safe one: controls stay off and the owner is offered a restart when no session is live. Add one fact to the question: an adopted program cannot be vouched for (F2), so the offer is there for safety, not convenience.
- **O-4 and O-5:** real, and the defaults are safe.
- **O-6:** real, and the default is safe. The C-5 card did not require the sandbox, and this only recommends it.
- **Missing, O-7 (he should be told; there is a choice to offer).** "When terminal commands run without asking (your allow choice of 2026-11-23), one command can stop CoAgent and stand in for it, or read the other side's unread messages from disk. CoAgent's rules then record and slow things down; they do not lock. The same is true of a command you approve in approve mode."
  - a) Understood; keep it. **Default.**
  - b) Make "terminal commands also allowed" (C-6's second question) default to "still ask" each session. C-6 already makes "still ask" the answer when the question is left unanswered; this only confirms it.
  - Source: F3.
- **Missing, O-8 (told, not decided).** "On your PC, CoAgent does not check your Claude at all yet, so this switch does not exist there; the menu shows no mode until the PC version can check calls." There is no option to choose. Source: F9.

---

## 4. Corrected lane order

**What this round holds:**
- issued: SCANNER-WIRE (`gate.rs`); DAEMON-LEFTOVERS (`engine.rs`, `relay_child.rs`, `link.rs`); APP-NOTES (`service/**`, `launch/**`); KNOWN-TOOLS (policy);
- held: LINK-UI; CONVERSATION (`ipc.rs`, `main.rs`, `conversation.rs`, named `engine.rs` places).

**The order:**

1. **OWNER-PIPE-D (daemon only; can be issued now).**
   - **Owned:** `crates/coagent-daemon/src/main.rs` (the flag and starting the owner task only); new `src/owner.rs`; the `mod` line in `src/lib.rs`; new tests under the daemon's test prefix.
   - **No `engine.rs`, `gate.rs`, `ipc.rs`, `relay_child.rs` or `link.rs`.** The socket identity comes from `owner.rs`, which stats the socket path the daemon already computes for its data folder. It does not come from a status field.
   - **The work:**
     - `--owner-pipe` (refused on Windows, F9);
     - the framed reader and writer of F4;
     - `hello {pid, boot_nonce, sock_dev, sock_ino, proto}`, `state` (holding only `channel: open` in this lane), `socket_taken`;
     - the end-of-file, malformed-frame and stalled-writer rules;
     - the socket self-watch of F1 (b);
     - the source tests of F4 (f) and F5.
   - **Red controls:**
     - a malformed or oversize frame closes the channel;
     - a daemon without `--owner-pipe` reads nothing from stdin;
     - a stalled reader on stdout does not delay a `gate` answer by more than the writer bound;
     - renaming the socket path produces `socket_taken` within 2 s;
     - a `Command` without explicit stdio fails the source test.
   - **Order against CONVERSATION.** It must be issued before CONVERSATION takes `main.rs`, or CONVERSATION must leave the flag parser to it. It touches about 10 lines of the argument loop (`main.rs:116-180`) and one spawn.
2. **OWNER-PIPE-A (app only; after APP-NOTES lands, since it holds `service/**`).**
   - **Owned:** `service/daemon.rs` (piped stdio on the Mac), `service/mod.rs` (the pipe ends in `Ours`, the reader thread, the hello check against `child.id()`, the socket inode check at every probe, no in-run adoption, the alarm line), `service/state.rs` (the new alarm line), `tray.rs` (the alarm icon), and the README "Services" section.
   - **No page command.**
   - **Red controls:**
     - a stand-in on the socket raises the alarm within one probe (an M-16 replay as a test);
     - a replacement after the child's death is never adopted in the run (M-6);
     - an adopted daemon shows controls off.
   - This lane closes F1 and F2 as far as detection can.
3. **DAEMON-MODE.**
   - **Starts after:** SCANNER-WIRE (`gate.rs:387`), KNOWN-TOOLS (policy), DAEMON-LEFTOVERS (`engine.rs`, if a status field is wanted, and `link.rs` for C-4's peer word), and the two OWNER-PIPE lanes.
   - **The work:**
     - `src/mode.rs`, holding the ONE atomic owner value (F7);
     - `set_mode` and its echo;
     - the tray arm-and-confirm of F8, with the Rust-side timing, window-label and focus rules;
     - the policy's dark test changed deliberately (G48);
     - L5's red controls against the pipe.
   - If the coordinator rules for the page control instead of the tray commit, `as_handler_list_is_closed.rs` and `APP_COMMANDS` grow by one, and the Rust-side rules of F8 (1) are still mandatory.
4. **PEER-READ-SESSION parts B and C.** One more owner frame. Note that in ALLOW with terminal commands on it protects nothing against reading `inbox.json` (F3).
5. **Peer text in the app (note 34 (b)).** After the F4 writer exists, with its own bound and its own check on the protected release files.
6. **The PC.** Only after a Windows gate exists, then M-10, M-11, M-23 (W) and M-22.

**The smallest first lane is OWNER-PIPE-D.** The daemon gets a private stdin and stdout channel that carries only a hello (its pid, the socket's identity) and a channel-state report. It fails closed on any bad frame, any stall or end-of-file, and watches its own socket name. Second, the app half (OWNER-PIPE-A) wires the pipe in and raises an alarm when anything else answers for the daemon, so the mode switch (DAEMON-MODE) is built on a channel whose replacement is already visible.

---

## 5. NOT READ / NOT ESTABLISHED

**Read at `d3f9f3f`:**
- whole: `apps/desktop/src-tauri/src/service/daemon.rs`; `tauri.conf.json`; `capabilities/default.json`; `apps/desktop/Cargo.toml` lines 1-27; `src-tauri/Cargo.toml` lines 15-31; `src-tauri/src/lib.rs` lines 1-70; `crates/coagent-hook/src/main.rs` lines 1-200 (of 236);
- in part: `service/mod.rs:1-260`, `:540-1060`; `relay_child.rs:1-40`, `:300-400`, `:440-500`, `:530-700`; `daemon main.rs:1-130` and the `grep` for stdout and stdin; `crates/coagent-ipc/src/unix.rs:1-260`; `ipc.rs:30-60`; `gate.rs:370-400`; `client.rs:270-305`; `plugin/mod.rs:170-215`; `launch/mod.rs:635-660`, `:750-775`; `as_web_view_rules.rs:1-60` and the `grep`; `docs/DAEMON.md:1005-1035`, `:1110-1140`;
- by `grep` only: `commands.rs` signatures; `link.rs`; the coagent-policy red controls and `engine.rs:154-181`; BACKLOG.

**Outside the repository:** the DRAFTER-COMMON commission (whole), note 35 (whole), `CLARIFICATIONS.md:30-90`.

**NOT READ:**
- `tray.rs`; `service/state.rs`, `record.rs`, `relay.rs` beyond the `grep`, `session.rs`; `views.rs`; `ui/**`;
- `as_client_has_six_commands.rs`, `as_handler_list_is_closed.rs` (note 35's line numbers for them taken as "note 35 says");
- `crates/coagent-ipc/src/windows.rs`; `engine.rs`; `datadir.rs` (where the socket path is computed); the remainder of `coagent-hook/src/main.rs:200-236`;
- the PEER-READ-SESSION brief, note 34, note 25 and note 21;
- the briefs of the lanes of this round (their holdings are as the commission states them);
- `M0-OUTCOMES.md`; Rust standard library sources for pipes on macOS and Windows; Tauri 2.13 sources for developer tools defaults.

**NOT ESTABLISHED:**
- Every finding marked REASONED. F1 and F2 rest on reading, not on a run: M-16 and M-18 settle them.
- Whether the real daemon already notices that its socket path changed. I found no such check in the parts I read, but I did not search `ipc.rs` / `engine.rs` for it with a control.
- Whether a stand-in can rename the live socket aside on today's macOS. It is ordinary rename in the owner's own 0700 folder (REASONED).
- Whether Rust's macOS pipe creation has a close-on-exec gap, and whether its Windows `spawn` can leak an inheritable pipe handle into a concurrent child (F6, UNVERIFIED).
- Whether Tauri 2.13 release builds lack developer tools without the feature, and whether WebView2 honours `WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS` for this app (UNVERIFIED).
- Whether the C-4 peer mode word is wired at main.
- Whether `open -a` / AppleScript `activate` brings the window forward with no grant (UNVERIFIED).
- The pipe buffer size on macOS, and Rust's default SIGPIPE handling for this toolchain (UNVERIFIED).
- Whether BACKLOG already records socket-name takeover on Unix. A search for "squat" found only the relay-slot and Windows-pipe entries (`BACKLOG.md:276`, `:860`, `:876`) and the unanswering holder (`:2260`).

---
date: 2026-12-01
type: session-sheet, RE-REHEARSED on Mac loopback (third time)
source: seat T-REHEARSAL-3. The sheet rehearsed on 2026-11-30 at 945087d (`29_T-session-sheet_REHEARSED_2026-11-30.md`, parts 0, 3, 4), with every "You should see" replaced by what this rehearsal showed on 2026-12-01 between 14:26 and 14:31 (local), at commit 740903aebd9d0d8fe98dd08911f953236abc2cea (origin/main), with the four programs whose SHA-256 are in `STATUS_T_REHEARSAL_3.md`. Each seen text is copied from a capture file in this folder (`screens/`, the logs); the STATUS file names the file per step.
status: for the coordinator. Not sent to anyone.
project: General / Claude to Claude (CoAgent), no client
---

# CoAgent session T: try what exists, Mac and Windows PC (RE-REHEARSED on the Mac at 740903a)

**What differed in the rehearsal from the blocks below (three things, as the brief allows):**
1. `R=`: the rehearsal used `R=/private/tmp/c2c-treh3`; the blocks below keep the owner's `R=/private/tmp/c2c-t3`.
2. The address: step 1 ran with `IP=127.0.0.1` in place of `IP=$(ipconfig getifaddr en0)` (`--allow-non-loopback` was KEPT; the relay listened on 127.0.0.1:7443 only). The block below keeps the owner's form.
3. The stick: step 5 ran with `S=/private/tmp/c2c-treh3/stick` (a folder) in place of `S=/Volumes/Untitled`. The volume name stays "read on the day".

`BIN=/private/tmp/c2c-tbuild3/target/debug` is the rehearsal's own build and is the same in every block below (no change). Before the session (the coordinator, after the rehearsal): `bash /private/tmp/c2c-tbuild3/clone/preview/demo/setup.sh /private/tmp/c2c-t3 /private/tmp/c2c-tbuild3/target/debug` (the draft's part 2.1 item 5, corrected to this build folder and to a NEW root: `setup.sh:27` refuses a root that exists, and the root of 2026-11-30, `/private/tmp/c2c-t`, names the earlier build in its plugin files).

Other rehearsal conditions (not block changes): the PC was a stand-in on the same Mac (an ungated, non-audit `coagentd`, joined and driven by hand with `coagentd ctl`); the Claude Code session ran in a tmux window of the seat's own, with the seat's own session variables unset first (only `CLAUDE_CONFIG_DIR` kept); every window was a plain zsh in that tmux server (`type grep` = `/usr/bin/grep`).

## 0. What this session shows, and its known limits (said to the owner at the start)

**What it shows:** the Mac's Claude and the PC's Claude exchange a request and a reply each way through CoAgent over the home network. On the Mac, Claude Code asks the owner before each read and each send the agent makes, and before the agent loads the CoAgent tools (`ToolSearch`): five questions in this rehearsal (four in step 13, one in step 15), as on 2026-11-30; the 2026-11-29 rehearsal had four, with no `ToolSearch` question: the number can differ by one between runs. The questions no longer name "requested by peer key" (your ruling C-34, `gate.rs:582-590`): in this rehearsal none of the five questions and none of the five activity entries held those words; the questions asked after the PC's message was read still end "peer text in this session from: <the PC's key>". A second window lists each decision, and the Mac's audit log keeps a short blanked preview of each message the Mac sent, which the owner then files away (seals).

**Your time:** the Mac's steps took 5 minutes in this rehearsal (14:26 to 14:31), with no waiting for a PC. The PC's steps were not timed here. **You need:** the USB stick, in the MAC at the start.

**Your rulings this rests on:** card `general-c2c-win-mac-relay-home-network-1120` ("Yes, for each Windows test session": the Mac's relay listens on the home network only while this session runs); C-1 (the PC's agent runs with all prompts skipped, for development); C-13, C-14, C-17 (short blanked previews; you seal; email addresses blanked); C-29 (copy targets and prompts blanked, git remotes kept); C-33 (every session that loads the plugin is decided, linked or not); C-34 (the questions name no requester).

**Known limits (each: what was read at 740903a or seen in this rehearsal):**

| # | Limit, as the owner hears it | Read or seen |
|---|---|---|
| L1 | The gate runs on the Mac. The PC's program refuses it. | READ at 740903a: `crates/coagent-daemon/src/main.rs:118` (`gate_refusal(cfg!(windows), …)`), refusal text `engine.rs:98` ("coagentd: --gate is not supported on Windows yet: …"); `docs/DAEMON.md:670-672` ("… nothing on this machine is then checked by CoAgent"). Not run (no Windows build on the Mac). |
| L2 | The audit log runs on the Mac. The PC's program refuses it. The PC keeps no log. | READ at 740903a: `main.rs:136` (`audit_refusal`); text `audit.rs:55` ("coagentd: --audit is not supported on Windows yet: …"); `docs/M0-OUTCOMES.md:232` ("refused on Windows"). Not run. |
| L3 | The audit log keeps the messages the Mac SENDS (their kind and a short blanked preview). The PC's messages and the gate's decisions are not in it. | READ at 740903a `crates/coagent-daemon/src/audit.rs:11-16` ("Peer text and gate decisions are never recorded"). SEEN (step 18): the log's two previews were C2T-2 and C2T-3; neither PC message was there. |
| L4 | The gate is not tied to the linked session: every Claude Code session on the Mac that is started WITH this plugin is gated, linked or not. A session started without the plugin is not gated at all. Since the version of 2026-11-30 a read by the agent must name the one Claude Code call the gate decided (its call id); a read that names no call or another call is refused. | READ at 740903a: `docs/DAEMON.md:819-821` ("every Claude Code session that loads the plugin is decided, linked or not, and a stopped daemon blocks it", owner ruling C-33); `docs/DAEMON.md:867-870` ("the witness is bound to the approved call's `tool_use_id` … a read naming no call or another call is refused"), `:1114` (bound "to the CALL …, not to a session"); `gate.rs:391-393` (a witness is recorded when the gate decides `allow` or `ask`, before you answer). SEEN: the agent's two waits were handed out (steps 13, 15; `h.log` "handed out 1 message(s)" twice); a hand read naming no call on the same Mac was refused (`gate_missing`, nothing released; a seat's control, not a sheet step). Only one session (with the plugin) was run. |
| L5 | A message typed by hand into the Mac's program (not by the agent) goes out with no question. This sheet does not do that. | READ at 740903a `engine.rs:1255` (`Command::Send`) against `engine.rs:1261` (`InboxRead` takes a call id); `docs/DAEMON.md:888-896`. Not run in this rehearsal (hand sends went only to the ungated stand-in). |
| L6 | There is no command to verify the audit log, and no command to show it. You see the previews by reading the log's files with a plain search tool (steps 18 and 20). | READ at 740903a: `audit_verify` only in the audit crate's test helpers (`crates/coagent-audit/tests/common/mod.rs:450`, `tests/signing.rs:157`); `docs/AUDIT-HOST.md:28` lists "a `coagent audit verify` command" under what it is not; the IPC command list `crates/coagent-daemon/src/ipc.rs:34-48` (`COMMANDS`, 13 names) has `audit_seal` and no read or verify command. |
| L7 | One mode exists today, APPROVE (ask). ALLOW is built in the policy library but switched off. | READ at 740903a: `docs/POLICY.md:29` ("SHIPPED DARK"); `git grep -c -i 'OwnerAllow\|decide_with_owner_allow\|decide_with_mode' 740903a -- crates/coagent-daemon crates/coagent-hook crates/coagent-mcp` = no hits (rc 1), control 18 lines in `crates/coagent-policy/src` (bypass.rs 1, engine.rs 10, lib.rs 2, owner_mode.rs 5); viewer header `watch.rs:50`. SEEN: the activity view's header said "CoAgent mode: APPROVE". |
| L8 | The activity window lives in memory: when the Mac's program stops, its lines are gone. It shows what CoAgent DECIDED, not what then ran. | READ at 740903a `docs/DAEMON.md:1019-1022`. SEEN: each entry read "CoAgent asked". |
| L9 | Unread messages sit in a plain file on the Mac until the agent reads them; the gate guards the reading, not the file. | READ at 740903a `docs/DAEMON.md:897-898`; `store.rs` not re-read. |
| L10 | The address-blanking rule on main includes your ruling C-29. In this rehearsal the plain address `owner-test@example.org` (at the end of the message text) was stored in the log as `[REDACTED]`. The activity window and Claude Code's own screen showed the address as typed. | SEEN: step 18 and step 20 with their controls (the address 0 times in every audit file, `[REDACTED]` once in the file holding C2T-3; the address appeared in clear in activity entry #4 and in the step 13 question). READ at 740903a, NOT SEEN: `crates/coagent-audit/src/redact.rs:24` (`MASK = "[REDACTED]"`); under C-29 an address before a `:` and a `/`- or `~`-led target or a `.git` token is blanked unless the user is `git` (`redact.rs:968-998`), and an address glued to a following link is blanked (`redact.rs:720-724`). Only the plain address was tried. |
| L11 | Nothing is scanned for secrets before it is sent: the scanner is built and not connected. | From the census (`26_eta-census`, section 3); not re-read. SEEN: each send question said "shares content that was flagged or not scanned". |
| L12 | No restart of either program and no network drop is part of this session. If a program stops mid-session, the session is ended and paired again (a new session, a new audit log). | The coordinator's ruling 2 (of 2026-11-30, carried); nothing run. |
| L13 | A send recorded in the log and then not delivered shows in the preview as if it were sent (your C-19, "a second entry saying not sent", is not built). Not expected today. | READ at 740903a `docs/M0-OUTCOMES.md:250-251` ("Still open … a record of a message that was not sent (F-2)"), `:319`. |
| L14 | This Claude Code (2.1.333) starts in its "auto" permission mode: the footer reads `auto mode on` and the activity window shows `Claude Code mode: auto`. The gate still asked before each of the five coagent and ToolSearch calls. | SEEN: footer `⏵⏵ auto mode on (shift+tab to cycle)`; activity entries #1-#5. No "Auto mode is now Claude Code's default permission mode" notice came (as on 2026-11-30). What auto mode does with calls the gate allows: not tried. |
| L15 | Rehearsed under a different Claude Code sign-in folder than the owner will use; the owner's own settings and hooks were not part of the rehearsal. | Ruling 7 (of 2026-11-30, carried). The rehearsal's sign-in folder (`CLAUDE_CONFIG_DIR` set, last component `.claude`) showed, a few seconds after the start screen, a notice "You've used 96% of your weekly limit · resets Dec 6 at 1pm (Australia/Sydney) · /usage-credits to keep using Claude Code" (the "Ultra plan … API credits" notice of 2026-11-30 did not come), and other connectors in `/mcp`; no "Claude in Chrome" question came (as on 2026-11-30). The owner's may differ. |
| L16 | Still open, as before: a program running as you that learns a call's id can still read with it, and the plugin path was measured on one Claude Code version only. | READ at 740903a: `crates/coagent-daemon/src/gate.rs:26-28` ("a program running as the same user that learns a call's id can name it (the IPC socket is same-user only, not same-session)"); `docs/DAEMON.md:874` (it "can still name it and consume the witness"), `:879-886` (measured on Claude Code 2.1.332; "Other Claude Code versions … are not measured; on them a read may be refused (fail closed …)"). SEEN: `claude --version` on this Mac printed `2.1.333 (Claude Code)`, NOT the measured version, and both reads were released on it. Check the version again on the day. |

## 3. The owner's sheet

Paste each block whole. Do nothing on the other machine until a step says so. Where it says "tell the coordinator", stop there.

### Start the Mac side

**Step 1. MAC: Terminal, window 1: the relay.** Paste:
```
BIN=/private/tmp/c2c-tbuild3/target/debug; R=/private/tmp/c2c-t3; IP=$(ipconfig getifaddr en0); echo "Mac address: [$IP]"; if [ -z "$IP" ] || [ ! -d $R ]; then echo "STOP: no address on en0, or no folder $R: tell the coordinator"; else "$BIN/coagent" relay --listen ${IP}:7443 --allow-non-loopback --status-secs 60 --identity-file $R/relay.id > $R/r.log 2>&1; fi
```
You should see: one line `Mac address: [<an address>]`, then nothing; the window stays busy. Everything goes to a file (in the rehearsal that file began `<a number> relay listening on 127.0.0.1:7443 (certificate sha256:…)`, then `coagent relay: HOSTING A RELAY on 127.0.0.1:7443 (loopback only: reachable from this machine only)`, `address: …`, `url: wss://…:7443/v1` and `fingerprint: sha256:…`; on the home network the address and the words in brackets differ: not rehearsed).
If macOS shows a dialog about incoming connections: choose Allow, and tell the coordinator its words. (On loopback no dialog came; the home-network listen was not rehearsed.)
If it prints `STOP`: tell the coordinator.

**Step 2. MAC: window 2 (Command-N): the Mac's program, with the gate and the audit log.** Paste:
```
BIN=/private/tmp/c2c-tbuild3/target/debug; R=/private/tmp/c2c-t3; U="$(sed -n 's/^url: //p' $R/r.log 2>/dev/null | head -1)"; P="$(sed -n 's/^fingerprint: //p' $R/r.log 2>/dev/null | head -1)"; if [ -z "$U" ] || [ -z "$P" ]; then echo "STOP: the relay has not started yet: wait ten seconds and paste this again"; else echo "relay: $U"; "$BIN/coagentd" --data-dir $R/h --gate --workspace $R/ws-h --exclude '<ws>/secret/**' --gate-dir $R/plugin-h --audit --idle-exit-secs 86400 --relay-url "$U" --relay-pin "$P" 2> $R/h.log; fi
```
You should see: one line beginning `relay: wss://`, then nothing; the window stays busy.
If it prints `STOP`: wait ten seconds and paste it again. (The STOP branch was not rehearsed.)
If the window comes back to its prompt at once: do NOT paste it again. Tell the coordinator; she reads `h.log`.

**Step 3. MAC: window 3 (Command-N): check the Mac's program.** Paste:
```
BIN=/private/tmp/c2c-tbuild3/target/debug; R=/private/tmp/c2c-t3; "$BIN/coagentd" ctl --data-dir $R/h '{"v":1,"id":1,"cmd":"status"}' | python3 -I -c 'import json,sys; r=json.load(sys.stdin)["result"]; a=r.get("audit") or {}; print("gate:", r.get("gate"), " audit:", a.get("state"), " session:", "none" if r.get("session") is None else "yes")'
```
You should see: `gate: on  audit: on  session: none`
If it prints `coagentd ctl: cannot connect`: the program in window 2 is not running. Tell the coordinator. (Not rehearsed.)

### Start the PC side

**Step 4. PC: a new Command Prompt (window W1): the PC's program.** Rehearsed with a Mac stand-in. Type the three lines the PC's helper shows (they are in `C:\c2c\woU\start-T.txt`):
```
mkdir C:\wdcU\prof
set USERPROFILE=C:\wdcU\prof
C:\c2c\tU\debug\coagentd.exe --data-dir C:\wdcU\prof\g --idle-exit-secs 86400 2> C:\wdcU\g.log
```
You should see: nothing; the window stays busy. The helper then checks its log and the route to the Mac and shows "PC ready". (The Mac stand-in stayed busy and showed nothing; its log began "coagentd: created a new device identity …" and "coagentd: started: key id …, IPC socket ready". The PC's own lines and these PC folder names were not rehearsed.)
If the window comes back to its prompt: tell the coordinator (the helper reads `C:\wdcU\g.log`).

### The invitation

**Step 5. MAC: window 3: make the invitation and write it onto the stick.** (The stick is in the Mac.) Paste:
```
BIN=/private/tmp/c2c-tbuild3/target/debug; R=/private/tmp/c2c-t3; S=/Volumes/Untitled; if [ ! -d "$S" ]; then echo "STOP: the stick is not in the Mac"; elif [ -e "$S/c2c-line.txt" ]; then echo "STOP: an old line file is on the stick: tell the coordinator"; else L="$("$BIN/coagentd" ctl --data-dir $R/h '{"v":1,"id":2,"cmd":"invite"}' | python3 -I -c 'import json,sys; r=json.load(sys.stdin); print(r["result"]["line"] if r.get("ok") else "")')"; if [ -n "$L" ]; then printf '%s\n' "$L" > "$S/c2c-line.txt" && echo "line written to the stick"; else echo "STOP: no invitation was made: tell the coordinator"; fi; L=; fi
```
You should see: `line written to the stick`
If it prints `STOP: the stick is not in the Mac`: put the stick in and paste it again.
If it prints `STOP: an old line file is on the stick: tell the coordinator`: tell the coordinator.
If it prints `STOP: no invitation was made: tell the coordinator`: an earlier invitation is still waiting. Paste this to clear it:
```
BIN=/private/tmp/c2c-tbuild3/target/debug; R=/private/tmp/c2c-t3; "$BIN/coagentd" ctl --data-dir $R/h '{"v":1,"id":3,"cmd":"end"}'
```
It prints one line: `{"id":3,"ok":true,"result":{"ended":false},"v":1}` (`"ended":true` if a session was on record: not rehearsed). Then paste step 5 again.

**Step 6. MAC: eject the stick** (Finder, the eject button beside it) and carry it to the PC. The line works once, for 10 minutes. (Not rehearsed: the stand-in was a folder.)

**Step 7. PC: plug in the stick, open a second Command Prompt (window W2), and type the join line the helper shows** (with the stick's drive letter in place of X). Rehearsed with a Mac stand-in:
```
C:\c2c\woU\join.cmd X:\c2c-line.txt
```
You should see a line holding `"paired":true` and then `exit 0`. (The stand-in's join printed `{"id":7,"ok":true,"result":{"paired":true,"peer_key_id":"…","session_id":"…"},"v":1}` and `exit 0`; the PC's `join.cmd` was not rehearsed.)
If it says `invite_refused` or `invite not readable`: the line was used or is older than 10 minutes. Bring the stick back to the Mac, rename the file on it to `c2c-line-old.txt` in Finder, and do step 5 again. (Not rehearsed.)

**Step 8. MAC: window 3: check the link.** Paste:
```
BIN=/private/tmp/c2c-tbuild3/target/debug; R=/private/tmp/c2c-t3; "$BIN/coagentd" ctl --data-dir $R/h '{"v":1,"id":4,"cmd":"status"}' | python3 -I -c 'import json,sys; r=json.load(sys.stdin)["result"]; s=r.get("session") or {}; a=r.get("audit") or {}; print("connected:", s.get("connected"), " gate:", r.get("gate"), " audit:", a.get("state"))'
```
You should see: `connected: True  gate: on  audit: on`. In the rehearsal, pasted at once after the join, it first showed `connected: False  gate: on  audit: on`, and 7 seconds later `connected: True  gate: on  audit: on` (the stand-in's log showed its first channel open refused once, then attached).
If it shows `connected: False`: wait 5 seconds and paste it again. After a minute still False: tell the coordinator.
If it shows `audit: unavailable`: tell the coordinator (the session has no audit log; your ruling C-18 is to end it and pair again). (Not rehearsed.)

### The activity window and the Mac's Claude

**Step 9. MAC: window 4 (Command-N), at least 80 columns wide: the activity view.** Paste:
```
BIN=/private/tmp/c2c-tbuild3/target/debug; R=/private/tmp/c2c-t3; "$BIN/coagentd" watch --data-dir $R/h
```
You should see:
```
Only you see this. Nothing here is sent to the other side.
CoAgent mode: APPROVE. One entry per call the gate decided. Times: UTC.
A row starting with four spaces and "| " continues the entry above.
A tool or mode is whole only if " |" follows it; " >>" marks a cut.
Only a tool or mode is cut; any other " >>" is part of the text.
```
Leave it open where you can see it.
If it says `the gate is off`: the program in window 2 was started without the gate. Tell the coordinator. (Not rehearsed.)

**Step 10. MAC: window 5 (Command-N): the Mac's Claude, with the plugin.** Paste:
```
R=/private/tmp/c2c-t3; MODEL="$(head -1 $R/model.txt)"; echo "model: [$MODEL]"; if [ -z "$MODEL" ]; then echo "STOP: no model id: tell the coordinator"; else cd $R/ws-h && claude --model "$MODEL" --plugin-dir $R/plugin-h; fi
```
You should see `model: [claude-haiku-5-5]` (the id the coordinator wrote on the day), then Claude Code's question "Accessing workspace: /private/tmp/c2c-t3/ws-h … Quick safety check: Is this a project you created or one you trust? …" with two answers. The arrow starts on `No, exit`: press the Down arrow to `Yes, I trust this folder`, then Enter.
Claude Code then shows its start screen (`Claude Code v2.1.333` in this rehearsal, `Haiku 5.5 · …`, the folder) and, at the bottom, `⏵⏵ auto mode on (shift+tab to cycle)`. That is expected. In this rehearsal's sign-in folder, a few seconds later, it also showed a notice "You've used 96% of your weekly limit · resets Dec 6 at 1pm (Australia/Sydney) · /usage-credits to keep using Claude Code" (on 2026-11-30 a notice "Your Ultra plan includes $200 a month in API credits …" came instead); yours may show another notice or none.
If Claude Code asks about the "Claude in Chrome extension": the arrow is on `No, keep browser tools off`: press Enter. (This question came on 2026-11-29 in the rehearsal's sign-in folder; it did not come on 2026-11-30 or 2026-12-01.)
If Claude Code asks you to sign in: sign in, then go on. (No sign-in question came in any rehearsal.)

**Step 11. MAC: window 5: type**
```
/mcp
```
You should see, under "Plugin MCPs (/plugin to manage)", the line `plugin:coagent:link  3 tools` with a tick. Press Escape to close the list.
If it is not listed: tell the coordinator; do not go on. (Not rehearsed.)

### The exchange

**Step 12. PC: a third Command Prompt (window W3): start the PC's Claude.** PC: not rehearsed on the Mac. Type:
```
C:\c2c\woU\run-agent.cmd
```
You should see: nothing for a few minutes; the window stays busy. It sends the first request by itself and waits for the Mac. At the end it prints `PC agent finished`. (As seen on 2026-11-29 at the earlier version: not rehearsed in any rehearsal.)

**Step 13. MAC: window 5: paste this into the Claude session.**
```
Use the coagent wait tool with timeout_s 300 until a message arrives, and show it to me. Then use the coagent send tool, kind reply, re set to that message's id, text exactly: C2T-2 reply from the Mac agent. Then use the coagent send tool, kind request, text exactly: C2T-3 request from the Mac agent: please reply, and note the test address owner-test@example.org
```
Claude Code asks you questions, one at a time: four in this rehearsal and on 2026-11-30; three on 2026-11-29 (the first one, about `ToolSearch`, did not come that day: the number can differ by one). **Answer Yes to every question that names `coagent`, `link` or `ToolSearch`; answer No to anything else, and tell the coordinator.** Each question offers `1. Yes`, `2. Yes, and don't ask again for …` and `3. No`: the arrow is on `1. Yes`; press Enter (do not choose 2). In this rehearsal they were, in this order (ids and keys differ on the day; Claude Code wraps the long lines on screen):
1. `ToolSearch`, then: "Hook PreToolUse:ToolSearch requires confirmation for this tool: coagent asks: ToolSearch (Other, T2); targets: input: {"max_results":5,"query":"select:mcp__plugin_coagent_link__wait,mcp__plugin_coagent_link__send,mcp__plugin_coagent_link__inbox_read"} [plugin:coagent]" … "Do you want to proceed?"; its option 2 reads `2. Yes, and don't ask again for ToolSearch commands in /private/tmp/c2c-t3/ws-h`.
2. `plugin:coagent:link — Wait Tool: (MCP)`, `timeout_s: 300`, then: "Hook PreToolUse:mcp__plugin_coagent_link__wait requires confirmation for this tool: coagent asks: mcp__plugin_coagent_link__wait (Service, T3); why: a tool the gate has not been taught: it asks every time, on a red card; targets: MCP tool: plugin_coagent_link:wait, input: {"timeout_s":300} [plugin:coagent]" … "Do you want to proceed?"
3. `plugin:coagent:link — Send Tool: (MCP)`, `kind: "reply"`, `re: "<the PC's message id>"`, `text: "C2T-2 reply from the Mac agent"`, then: "Hook PreToolUse:mcp__plugin_coagent_link__send requires confirmation for this tool: coagent asks: mcp__plugin_coagent_link__send (Share, T3); why: shares content that was flagged or not scanned; targets: outgoing content: 96 bytes, input: {"kind":"reply","re":"<id>","text":"C2T-2 reply from the Mac agent"}; peer text in this session from: <the PC's key> [plugin:coagent]" … "Do you want to proceed?"
4. The same for `kind: "request"`, text `C2T-3 request from the Mac agent: please reply, and note the test address owner-test@example.org` ("outgoing content: 124 bytes").

None of the four names "requested by peer key" (on 2026-11-30 each did; your ruling C-34).

You should see (the agent's words differ from run to run; these are this rehearsal's): after question 2, "A message arrived. Here it is, as received:" with `- id: <id>`, `- type: request.new`, `- from: peer-<8 characters> (the Windows agent)`, `- text: "C2T-1 request from the Windows agent: please reply"`, then "Next I'll send the reply, with re set to that id."; at the end "The wait returned one message, which I've shown above. I sent both replies:" with the reply (`re <id>`, text "C2T-2 reply from the Mac agent", "Message id <id>") and the request (text "C2T-3 … owner-test@example.org", "Message id <id>"), and "Neither has a response yet." The raw block that begins `COAGENT PEER DATA - UNTRUSTED.` is shown when you press Ctrl-O (the detailed view; Ctrl-O again to go back): in it the PC's message has `"type": "request.new"`. (In this rehearsal, as on 2026-11-30, the agent did not itself say the message was untrusted; on 2026-11-29 it did.)
If a question says `coagent gate: daemon unreachable or refused - call blocked`: the program in window 2 has stopped. Tell the coordinator. (Not rehearsed.)
If the agent says the wait failed or the daemon refused it (`gate_missing`): do not paste again. Tell the coordinator. (Not seen in this rehearsal: both waits were handed out.)
If the wait ends with no message after 5 minutes: the PC's Claude has not sent yet. Tell the coordinator. (Not rehearsed.)

**Step 14. MAC: look at window 4, the activity view.**
You should see four entries, `#1` to `#4` (three if no `ToolSearch` question came), each beginning `#<n> <hh:mm:ss> UTC | CoAgent asked | tool <name> |`, then rows that begin with four spaces and `| `, the first of them `| Claude Code mode: auto | coagent asks: …`, carrying the same words as the question you answered (without "requested by peer key"; the two send entries end "peer text in this session from: <the PC's key>"). In this rehearsal: `#1 … | tool ToolSearch |`, `#2 … | tool mcp__plugin_coagent_link__wait |`, `#3` and `#4 … | tool mcp__plugin_coagent_link__send |` (the send entries show the exact text, the address as typed).

**Step 15. MAC: window 5: when the PC's window W3 has not yet printed `PC agent finished`, paste this into the Claude session.** (If it already has, paste it anyway.)
```
Use the coagent wait tool with timeout_s 300 until a message arrives, and show me what arrived.
```
One question comes, the wait question of step 13 with "; peer text in this session from: <the PC's key>" after `input: {"timeout_s":300}` (and no "requested by peer key"). Press Enter on `1. Yes`. You should see the agent list the message (this rehearsal's words): "A message arrived, and it is a reply to the C2T-3 request I sent:" with `- id: <id>`, `- type: chat.msg`, `- re: <the id of your C2T-3 request> (the C2T-3 request)`, `- from: peer-<8 characters> (the Windows agent)`, `- text: "C2T-4 reply from the Windows agent"`. (On 2026-11-30 the agent wrote `Type: chat`; the Mac's log names the type `chat.msg`.) In the rehearsal the reply had arrived before this wait, and the answer came at once. The activity view then shows one more entry (`#5` in this rehearsal, `#4` if no `ToolSearch` question came).

**Step 16. PC: look at window W3.** PC: not rehearsed on the Mac. You should see `PC agent finished`. (The helper reads the agent's log.) (As seen on 2026-11-29 at the earlier version: not rehearsed in any rehearsal.)

### The audit log

**Step 17. MAC: window 3: how many messages the audit log holds.** Paste:
```
BIN=/private/tmp/c2c-tbuild3/target/debug; R=/private/tmp/c2c-t3; "$BIN/coagentd" ctl --data-dir $R/h '{"v":1,"id":5,"cmd":"status"}' | python3 -I -c 'import json,sys; a=json.load(sys.stdin)["result"].get("audit") or {}; print("audit:", a.get("state"), " own entries:", a.get("own_seq"), " filed away so far:", a.get("seals"))'
```
You should see: `audit: on  own entries: 2  filed away so far: 0`

**Step 18. MAC: window 3: see the previews the log keeps.** Paste:
```
R=/private/tmp/c2c-t3; grep -a -o -h '"body":"C2T-[^"]*"' $R/h/audit/*/store/*
```
You should see two lines:
```
"body":"C2T-2 reply from the Mac agent"
"body":"C2T-3 request from the Mac agent: please reply, and note the test address [REDACTED]"
```
The address is blanked in the log. The PC's messages are not there (the log keeps what this Mac sent). Do this step before step 19: after the seal, these records were no longer in `store`.

**Step 19. MAC: window 3: file the log away (seal).** Paste:
```
BIN=/private/tmp/c2c-tbuild3/target/debug; R=/private/tmp/c2c-t3; "$BIN/coagentd" ctl --data-dir $R/h '{"v":1,"id":6,"cmd":"audit_seal"}' | python3 -I -c 'import json,sys; r=json.load(sys.stdin); x=r.get("result") or {}; print("sealed:", x.get("sealed"), "|", x.get("action") or r.get("error"))'
```
You should see: `sealed: True | sealed: the log was filed away and continues`
If it says `not sealed: nothing new since the last filed point`: tell the coordinator. (Not rehearsed.)

**Step 20. MAC: window 3: see the filed copy.** Paste:
```
R=/private/tmp/c2c-t3; ls $R/h/audit/*/archive/; grep -a -o -h '"body":"C2T-[^"]*"' $R/h/audit/*/archive/*
```
You should see:
```
seg-00000000000000000000-0000.bundle
"body":"C2T-2 reply from the Mac agent"
"body":"C2T-3 request from the Mac agent: please reply, and note the test address [REDACTED]"
```

### Close down, in this order

**Step 21. PC: window W1: press Ctrl-C ONCE** (the C key, not Break). PC: not rehearsed on the Mac. The window comes back to its prompt. (The helper reads the log: it should end `Ctrl-C received; stopping` and `stopped`.) (As seen on 2026-11-29 at the earlier version: the PC's text was not rehearsed in any rehearsal.)

**Step 22. MAC: window 5: press Ctrl-C twice** to leave the Claude session. If the Claude prompt stays after the two Ctrl-C (it stayed in this rehearsal): type `/exit` and press Enter. You should then see Claude Code end with `Resume this session with:` and a `claude … --resume <id>` line, and the window's prompt. (On 2026-11-30 the two Ctrl-C alone ended it.)

**Step 23. MAC: window 2: press Ctrl-C once.** The window comes back to its prompt.

**Step 24. MAC: look at window 4.** You should see `coagentd watch: the daemon stopped; nothing more will be shown`, and the window comes back to its prompt.

**Step 25. MAC: window 1: press Ctrl-C once.** The window comes back to its prompt; the relay has stopped and nothing listens on port 7443 any more (the coordinator checks).

The line file on the stick is spent; delete it when you like.

## 4. What you will have seen (five lines), and what this session does NOT show

1. The two machines linked through the Mac's relay, with a one-time invitation carried by hand.
2. The PC's Claude and the Mac's Claude each sent a request and got a reply.
3. On the Mac, Claude Code asked you before each read and each send of the agent, and before it loaded the CoAgent tools (five questions in this rehearsal and on 2026-11-30; four on 2026-11-29), showing the exact words going out. The questions no longer name "requested by peer key" (your ruling C-34); after the PC's message was read they say "peer text in this session from: <the PC's key>".
4. The activity window listed each of those decisions, for your eyes.
5. The Mac's audit log kept a short preview of the two messages the Mac sent, with the address blanked, and you filed it away yourself.

**Not shown:** the gate or an audit log on the PC (L1, L2); the PC's messages in any log (L3); a gate tied to the linked session (L4); a gated hand-typed send (L5); verifying the log or reading it with a product command (L6); the ALLOW mode (L7); a view of the conversation for the other side (C-3, C-4: not built, census section 3, not re-read); secret scanning of outgoing text (L11); any program restart or network drop (L12); a read by another program that learns a call's id (L16). The plugin path ran on Claude Code 2.1.333 in this rehearsal, a version the gate's measurement did not cover (L16): both reads were released on it here.

## Rehearsal tags, per owner step, against the 2026-11-30 sheet (`29_…`)

Sheet-wide (every block, not a seen difference): `BIN=/private/tmp/c2c-tbuild2/target/debug` → `/private/tmp/c2c-tbuild3/target/debug`; `R=/private/tmp/c2c-t` → `/private/tmp/c2c-t3` (the coordinator's ruling 1, a new root); the PC folder names `woT`, `tT`, `wdcT` → `woU`, `tU`, `wdcU` (ruling 4, not rehearsed).

| Step | Tag | Old text (2026-11-30 sheet) → new text (seen on 2026-12-01) / why not rehearsed |
|---|---|---|
| 1 | MATCH | `Mac address: [127.0.0.1]`, then nothing; r.log began `<number> relay listening on 127.0.0.1:7443 (certificate sha256:…)`, `coagent relay: HOSTING A RELAY on 127.0.0.1:7443 (loopback only: reachable from this machine only)`, `address:`, `url:`, `fingerprint:`: seen. |
| 2 | MATCH | `relay: wss://127.0.0.1:7443/v1`, then nothing: seen. |
| 3 | MATCH | `gate: on  audit: on  session: none`: seen. |
| 4 | DIFFERENT (PC names only; the stand-in's output MATCH) | `C:\c2c\woT\start-T.txt`, `C:\wdcT\prof`, `C:\c2c\tT\debug\coagentd.exe`, `C:\wdcT\prof\g`, `C:\wdcT\g.log` → `C:\c2c\woU\start-T.txt`, `C:\wdcU\prof`, `C:\c2c\tU\debug\coagentd.exe`, `C:\wdcU\prof\g`, `C:\wdcU\g.log` (ruling 4, not rehearsed). The stand-in stayed busy and silent; its log's first two lines as written. |
| 5 | MATCH | `line written to the stick`, the three STOP branches and the `end` answer `{"id":3,"ok":true,"result":{"ended":false},"v":1}`: seen. |
| 6 | NOT REHEARSED | A folder stand-in has nothing to eject. |
| 7 | DIFFERENT (PC names only; the stand-in's output MATCH) | `C:\c2c\woT\join.cmd` → `C:\c2c\woU\join.cmd` (ruling 4, not rehearsed). `{"id":7,"ok":true,"result":{"paired":true,…},"v":1}` then `exit 0`: seen from the stand-in's `ctl join`. Failure branch not rehearsed. |
| 8 | MATCH | At once `connected: False  gate: on  audit: on`, then `connected: True  gate: on  audit: on`: seen ("6 seconds later" → "7 seconds later", by the clock of this run). |
| 9 | MATCH | The five fixed lines: seen (byte-equal to 29's). |
| 10 | DIFFERENT | `Claude Code v2.1.332` → `v2.1.333`; the notice "Your Ultra plan includes $200 a month in API credits …" → "You've used 96% of your weekly limit · resets Dec 6 at 1pm (Australia/Sydney) · /usage-credits to keep using Claude Code", a few seconds after the start screen; trust question, footer `auto mode on`, no Chrome question: as before. |
| 11 | MATCH | `✔ plugin:coagent:link  3 tools` under "Plugin MCPs (/plugin to manage)": seen (10 servers; the claude.ai Exa connector now lists 4 tools, not part of the sheet's text). |
| 12 | NOT REHEARSED | PC: not rehearsed on the Mac. Name `C:\c2c\woT\run-agent.cmd` → `C:\c2c\woU\run-agent.cmd` (ruling 4). |
| 13 | DIFFERENT | Q1 and Q2 "…; requested by peer key <the PC's key> [plugin:coagent]" → "… [plugin:coagent]" (input then plugin tag); Q3 and Q4 "…; requested by peer key <the PC's key>; peer text in this session from: <the PC's key> [plugin:coagent]" → "…; peer text in this session from: <the PC's key> [plugin:coagent]"; four questions in the same order; both reads handed out; the agent's words changed ("A message arrived from the peer. Here it is, shown as received:" with `From:`/`ID:`/`Text:` → "A message arrived. Here it is, as received:" with `- id:`/`- type: request.new`/`- from:`/`- text:`; the end "I waited for a message, showed it to you, then sent both replies. Both sends succeeded." → "The wait returned one message, which I've shown above. I sent both replies:"; "I haven't waited for a response to the request yet." → "Neither has a response yet."); the Ctrl-O block as before. |
| 14 | DIFFERENT | Four entries as before; their text no longer holds "requested by peer key" (each entry carries the same words as its question); the two send entries end "peer text in this session from: <the PC's key>". |
| 15 | DIFFERENT | "the same as the wait question of step 13 (it adds "peer text in this session from: <the PC's key>")" → the wait question ending `input: {"timeout_s":300}; peer text in this session from: <the PC's key> [plugin:coagent]`, no requester clause; released as before; the agent's words "A message arrived. It's a reply to my C2T-3 request (<id>):" with `Type: chat` → "A message arrived, and it is a reply to the C2T-3 request I sent:" with `- type: chat.msg`; activity `#5`. |
| 16 | NOT REHEARSED | PC: not rehearsed on the Mac. |
| 17 | MATCH | `audit: on  own entries: 2  filed away so far: 0`: seen. |
| 18 | MATCH | The two lines, in this order, with `/usr/bin/grep`; controls as 29b. |
| 19 | MATCH | `sealed: True | sealed: the log was filed away and continues`: seen. |
| 20 | MATCH | `seg-00000000000000000000-0000.bundle` and the same two lines: seen. |
| 21 | NOT REHEARSED | PC: not rehearsed on the Mac (the stand-in's stop lines were the Unix ones). |
| 22 | DIFFERENT | "You should see Claude Code end with `Resume this session with:` … after two Ctrl-C" (seen on 2026-11-30) → after two Ctrl-C the Claude prompt STAYED; `/exit` and Enter ended it, with `Resume this session with:` and `claude --model claude-haiku-5-5 --plugin-dir … --resume <id>`, then the prompt. The sheet now gives `/exit` as the step's second half. |
| 23 | MATCH | The window came back to its prompt. |
| 24 | MATCH | `coagentd watch: the daemon stopped; nothing more will be shown`, then the prompt: seen. |
| 25 | MATCH | The relay stopped; nothing listened on 7443 after it. |

# STATUS — T-REHEARSAL (CoAgent, General)

Brief: /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-11-29_coagent_T-REHEARSAL_brief.md (70 lines, read whole). No addendum found in briefs_drafts at start.
Started: 2026-11-29 20:45:30

## A. Prepare (sheet part 2.1 items 1-5)

Times are `date '+%F %T'` outputs (local).

- 2026-11-29 20:45:50 `git -C <project>/2_Project_Files --no-optional-locks ls-remote origin main` -> `4aa910411365fbc5c808ea36a5806ba8ed3ad6b2	refs/heads/main` (rc 0). Same as the brief's RAN value. (The project's LOCAL `main` reads `18005d63ae13…`: not used, its working tree not read.)
- Re-run at my clone: `git diff --stat 4b1a942 4aa9104 -- crates/coagent-daemon crates/coagent-mcp crates/coagent-hook crates/coagent-cli preview docs/DAEMON.md` printed nothing (rc 0). Control `git diff --name-only 4b1a942 4aa9104`: nine paths: BACKLOG.md, crates/coagent-audit/{Cargo.toml, build.rs, src/redact.rs, tests/ae3_email.rs, tests/ae4_email.rs}, docs/AUDIT.md, docs/M0-OUTCOMES.md, scripts/red-controls-audit.sh (five under crates/coagent-audit/). Matches the brief.
- Scratch roots: neither `/private/tmp/c2c-tbuild` nor `/private/tmp/c2c-treh` existed (other `c2c-*` there: c2c-c1, c2c-c1t, c2c-c1t-stick, c2c-c2, c2c-dry: not mine, untouched). No suffix needed.
- 20:46:00 `mkdir -m 700 /private/tmp/c2c-tbuild`; `git clone --quiet --no-checkout <project>/2_Project_Files /private/tmp/c2c-tbuild/clone` rc 0; `git -C /private/tmp/c2c-tbuild/clone checkout --quiet --detach 4aa910411365fbc5c808ea36a5806ba8ed3ad6b2` rc 0. **HEAD = 4aa910411365fbc5c808ea36a5806ba8ed3ad6b2**, status --porcelain 0 lines (also 0 after the build).
- heavy_runs.sh at 20:45:50: `0`. Build 20:46:16-20:46:36 (under five minutes): `COAGENT_TOOLS=<project>/tools CARGO_TARGET_DIR=/private/tmp/c2c-tbuild/target`, in the clone `. scripts/env.sh && cargo build --locked --workspace --bins` -> `BUILD_RC=0`, "Finished `dev` profile [unoptimized] target(s) in 19.55s". cargo 1.100.0 (3acc79c0c 2026-11-05), rustc 1.100.0 (0ef1bc386 2026-11-09). Only warning: `unused workspace dependency rand_core` (known; same as the C2 rehearsal).
- `claude --version`: **2.1.332 (Claude Code)** (>= 2.1.295).
- The four programs, `/private/tmp/c2c-tbuild/target/debug` (BIN = the sheet's own path, so no block needs a BIN change):

| program | bytes | sha256 |
|---|---|---|
| coagentd | 24244048 | 0c4c1af53cb914843ac833e1e7be9f9fc507dd5108d6b5f51cee92ff0559ddff |
| coagent | 10217376 | 01f23288648c421c1977056a622b6bbe4b641c77f9f08cda3fe34a9bacce1d20 |
| coagent-mcp | 3227984 | 2c925d1fff0e3ade39691093e4c81040f75a6d3bf0bc28afd6c0f8cc01aabf3a |
| coagent-hook | 2529712 | 025bbea453103ed06f77a57aba301f7c727e250dae650f985766e435d3d1d986 |

- 20:46:55 `bash /private/tmp/c2c-tbuild/clone/preview/demo/setup.sh /private/tmp/c2c-treh /private/tmp/c2c-tbuild/target/debug` rc 0, stderr empty; COMMANDS.txt == stdout (`cmp`). Tree: root, ws-h, ws-h/secret, ws-g, plugin-h, plugin-g all drwx------; plugin files -rw------- (.mcp.json 195, hooks/hooks.json 785, .claude-plugin/plugin.json 295, README.md 3136); COMMANDS.txt -rw-r--r-- 4053. No h/, g/. plugin-h/.mcp.json: server `link` -> `/private/tmp/c2c-tbuild/target/debug/coagent-mcp --data-dir /private/tmp/c2c-treh/h`; hooks.json: PreToolUse matcher `*` and ConfigChange -> `'…/coagent-hook' --data-dir '/private/tmp/c2c-treh/h'`, timeout 30, onFailure block.
- 20:47:01 `model.txt`: one line (wc -l 1), from the brief's python read of models_latest.json `levels.haiku.model_id`: **claude-haiku-5-5**. `before.txt` = checksums.sh output (identical to an earlier copy I took at 20:46 before setup). Socket path `/private/tmp/c2c-treh/h/ipc/daemon.sock`: 39 bytes (<= 103).
- `CLAUDE_CONFIG_DIR` is SET in my environment; its last path component is `.claude` (it is the project's own sign-in folder `<project>/4_Credentials/.claude`, not `~/.claude`). checksums.sh therefore lists two folders: that one and `~/.claude`.
- Slip, recorded: one listing command at 20:46:55 contained a `cd /private/tmp/c2c-treh` (against "never cd"); it changed nothing and the shell reset. All other commands use absolute paths.
- 20:47:11 before the relay: `lsof -nP -iTCP -sTCP:LISTEN`: 13 lines, NONE mine (ControlCe *:7000/*:5000, rapportd *:51119, logioptio *:59869, LogiPlugi 127.0.0.1:49159/49161/49162, three `2.1.332` 127.0.0.1:61300/61468/61534). Port 7443 free (`lsof -nP -iTCP:7443 -sTCP:LISTEN` empty, rc 1). `pgrep -lf coagentd` empty, `pgrep -lf 'coagent relay'` empty.

NOT MINE (brief section 5): the PC and its helper; any mail; any listener off loopback; the owner's real session; any change under coagent/2_Project_Files or any worktree (POLICY-C in coagent/worktrees/policy-c and coagent/tools/tmp/poc/: not read, not written, not stopped); BACKLOG.md; CLARIFICATIONS.md; anything under /Volumes/Laptop-DEV/FRIDAY/ (read only); a hand send on the gated host.

IN PROGRESS part B: starting the loopback rehearsal (heavy jobs read 0 at 20:45:50)
## B. Rehearsal, per owner step (loopback, root /private/tmp/c2c-treh, commit 4aa9104)

Where they ran: steps 1, 2, the stand-in guest, 9 (80x40) and 10-15/22 (160x50) in my own tmux server `tmux -L treh` (never the default server); steps 3, 5, 8, 17 in my tool's zsh (they use no `grep`); steps 18-20 in a plain zsh pane of my tmux server (see the grep note under step 18). Each "block" below is the sheet's block with ONLY `R=/private/tmp/c2c-treh` (and step 1's `IP=127.0.0.1`, step 5's `S=/private/tmp/c2c-treh/stick`). Evidence files are in `coagent/5_Project_History/2026-11-T-rehearsal/` (`screens/` holds the Claude Code and window captures).

Port 7443 was free before (nothing of anyone's on it), so 7443 was used.

| Step | Tag | Block as run | Output WHOLE | Sheet's expected text |
|---|---|---|---|---|
| 1 MAC | MATCH | `BIN=/private/tmp/c2c-tbuild/target/debug; R=/private/tmp/c2c-treh; IP=127.0.0.1; echo "Mac address: [$IP]"; if [ -z "$IP" ] \|\| [ ! -d $R ]; then echo "STOP: no address on en0, or no folder $R: tell the coordinator"; else "$BIN/coagent" relay --listen ${IP}:7443 --allow-non-loopback --status-secs 60 --identity-file $R/relay.id > $R/r.log 2>&1; fi` (20:47:57; `--allow-non-loopback` KEPT) | window: `Mac address: [127.0.0.1]`, then nothing (busy). r.log first lines: `1795945678 relay listening on 127.0.0.1:7443 (certificate sha256:78ccee14…1b75)` / `coagent relay: HOSTING A RELAY on 127.0.0.1:7443 (loopback only: reachable from this machine only)` / `address: 127.0.0.1:7443` / `url: wss://127.0.0.1:7443/v1` / `fingerprint: sha256:78ccee14f4bc364862564ff94bd2da565ccb8c49ac372b15eb75b0a2a4631b75` / `invite candidate: {…}` / `identity: saved, created /private/tmp/c2c-treh/relay.id` / (blank) / `Press Ctrl-C to stop. A reminder line is printed to stderr every 60 s.` Listener: `coagent 90429 … TCP 127.0.0.1:7443 (LISTEN)` only. relay.id -rw------- 569 (not opened). | one line `Mac address: [<an address>]`, then nothing |
| 2 MAC | MATCH | `BIN=…; R=/private/tmp/c2c-treh; U="$(sed -n 's/^url: //p' $R/r.log 2>/dev/null \| head -1)"; P="$(sed -n 's/^fingerprint: //p' $R/r.log 2>/dev/null \| head -1)"; if [ -z "$U" ] \|\| [ -z "$P" ]; then echo "STOP: the relay has not started yet: wait ten seconds and paste this again"; else echo "relay: $U"; "$BIN/coagentd" --data-dir $R/h --gate --workspace $R/ws-h --exclude '<ws>/secret/**' --gate-dir $R/plugin-h --audit --idle-exit-secs 86400 --relay-url "$U" --relay-pin "$P" 2> $R/h.log; fi` (20:48:07) | window: `relay: wss://127.0.0.1:7443/v1`, then nothing. h.log: `coagentd: created a new device identity 4eb44840…fdab4` / `coagentd: started: key id 4eb44840dff21792527a65a634c7187810b9f78499e89f1da1fb1c00467fdab4, IPC socket ready` / `coagentd: gate mode on: every hook event is decided here; 0 tainted session(s) on record` (no audit line at start; "audit log created for this session" came at pairing). | one line beginning `relay: wss://`, then nothing |
| 3 MAC | MATCH | the sheet's status block, `R=/private/tmp/c2c-treh` (20:48:15) | `gate: on  audit: on  session: none` (rc 0). Raw status for the record: `"audit":{"anchor_saved":null,…,"own_seq":null,…,"state":"on"}`, `"gate":"on"`, `"relay":null`, `"session":null`. | `gate: on  audit: on  session: none` |
| 4 PC | MATCH (rehearsed with a Mac stand-in) | stand-in, window `wg`: `BIN=…; R=/private/tmp/c2c-treh; "$BIN/coagentd" --data-dir $R/g --idle-exit-secs 86400 2> $R/g.log` (20:48:20) | window: nothing (busy). g.log: `coagentd: created a new device identity 2b2e6270…a7a5` / `coagentd: started: key id 2b2e6270092dbd8c5200b5292cd42159ed56df9e8c8e71145644e5f54ea467a5, IPC socket ready`. status `"gate":"off"`, `"session":null`. | nothing; the window stays busy |
| 5 MAC | MATCH | the sheet's block with `S=/private/tmp/c2c-treh/stick`, run in zsh five ways: 5-0 no folder (20:48:35); 5-1 empty folder (20:48:35); 5-2 file left in place (20:48:44); 5-3 file renamed to c2c-line-old.txt with the first invitation still waiting (20:48:44); then the `end` block (20:48:52); 5-4 again (20:48:52) | 5-0 `STOP: the stick is not in the Mac` · 5-1 `line written to the stick` (file -rw-r--r-- 360 bytes; h.log `invite created: mailbox c474ad29`) · 5-2 `STOP: an old line file is on the stick: tell the coordinator` · 5-3 `STOP: no invitation was made: tell the coordinator` (a separate filtered hand `invite` showed `session_active`, "a session or pairing is already active"; status pairing `waiting`) · end: `{"id":3,"ok":true,"result":{"ended":false},"v":1}` (pairing then `failed`, "ended by the local user"; h.log `pairing FAILED: ended by the local user; no contact stored`) · 5-4 `line written to the stick` (mailbox d9ca80e7) | `line written to the stick`; failure branch as drafted; `end` had no expected text |
| 6 MAC | NOT REHEARSED | — | a folder cannot be ejected | eject, carry to PC |
| 7 PC | MATCH (rehearsed with a Mac stand-in) | my script `/private/tmp/c2c-tbuild/join_g.sh <stick>/c2c-line.txt` (builds `{"v":1,"id":7,"cmd":"join","args":{"blob":<line>}}` in python, line never printed; `ctl` on g; `echo exit $?`) (20:49:03) | `{"id":7,"ok":true,"result":{"paired":true,"peer_key_id":"4eb44840dff21792527a65a634c7187810b9f78499e89f1da1fb1c00467fdab4","session_id":"2e04dcd105ac19b7377627dcdd100d0074331dfd78de962b640f5f79bffac3d7"},"v":1}` / `exit 0`. g.log: `joining: mailbox d9ca80e7`, `paired with 4eb44840… (joiner); waiting for the welcome`, `joined session 2e04dcd1`, `session link down (relay refused chan.open (not_found)); reconnecting`, `attached to the session channel (slot 1)`, `key exchange confirmed by the responder's first frame`, `channel up: epoch 1 (fresh KK); …` | `"paired":true` and then `exit 0` |
| 8 MAC | DIFFERENT | the sheet's block, at once (20:49:04) and 5 s later (20:49:09) | at once: `connected: False  gate: on  audit: on` · after 5 s: `connected: True  gate: on  audit: on` | `connected: True  gate: on  audit: on` (False → paste again after 5 s) |
| 9 MAC | MATCH | `BIN=…; R=/private/tmp/c2c-treh; "$BIN/coagentd" watch --data-dir $R/h` in an 80x40 window (20:49:15) | `Only you see this. Nothing here is sent to the other side.` / `CoAgent mode: APPROVE. One entry per call the gate decided. Times: UTC.` / `A row starting with four spaces and "| " continues the entry above.` / `A tool or mode is whole only if " |" follows it; " >>" marks a cut.` / `Only a tool or mode is cut; any other " >>" is part of the text.` | the two lines, then three more fixed lines |
| 10 MAC | DIFFERENT | in window `claude:w5`, after `unset` of my own session variables (CLAUDECODE, CLAUDE_CODE_*, CLAUDE_PID, AI_AGENT, CLAUDE_EFFORT; `env \| grep -c -i "^claude"` then 1 = CLAUDE_CONFIG_DIR): `R=/private/tmp/c2c-treh; MODEL="$(head -1 $R/model.txt)"; echo "model: [$MODEL]"; if [ -z "$MODEL" ]; then echo "STOP: no model id: tell the coordinator"; else cd $R/ws-h && claude --model "$MODEL" --plugin-dir $R/plugin-h; fi` (20:49:46; model run 1) | `model: [claude-haiku-5-5]`; question A (screens/screen_10a_trust.txt): "Accessing workspace: /private/tmp/c2c-treh/ws-h — Quick safety check: Is this a project you created or one you trust? (Like your own code, a well-known open source project, or work from your team). If not, take a moment to review what's in this folder first. Claude Code'll be able to read, edit, and execute files here. Security guide — ❯ No, exit / Yes, I trust this folder — Enter to confirm · Esc to cancel" → I chose Yes (Down, Enter) as step 10 instructs; question B (screen_10b_chrome.txt): "Claude in Chrome extension detected — Claude will use your Chrome browser by default — navigating sites, filling forms, and capturing screenshots in your existing session. This session is in Auto mode, which checks routine browser actions — you are only prompted when it is unsure. Turn browser tools off for future sessions with /chrome. ❯ No, keep browser tools off / Yes, use my browser — Enter to confirm · Esc to keep browser tools off" → names none of coagent/link/ToolSearch → No (Enter). Then the start screen: `Claude Code v2.1.332`, `Haiku 5.5 · …`, `/private/tmp/c2c-treh/ws-h`, the notice "Auto mode is now Claude Code's default permission mode. Auto mode lets Claude handle permission prompts automatically. …", footer `⏵⏵ auto mode on (shift+tab to cycle)`. No sign-in question. | trust question: answer Yes |
| 11 MAC | DIFFERENT | `/mcp` (20:50:36), then Escape | "MCP servers — 10 servers — claude.ai: ✔ claude.ai Claude Docs 9 tools, ✔ claude.ai Exa 3 tools, → Show unused connectors 5 hidden — Plugin MCPs (/plugin to manage): ✔ easel 1 tool, ✔ plugin:coagent:link 3 tools — Other MCPs: ◯ computer-use" (screen_11_mcp.txt) | a server named `link` |
| 12 PC | NOT REHEARSED | stand-in instead: guest `ctl send` `{"kind":"request","text":"C2T-1 request from the Windows agent: please reply"}` (20:50:48) | `{"id":20,"ok":true,"result":{"id":"b0d19c5ac35df2b6d01d2f374f6fe350","sent_now":true,"seq":1},"v":1}`; host then unread 1 | PC: not rehearsed on the Mac |
| 13 MAC | DIFFERENT | the sheet's prompt pasted whole (20:50:55; `screens/step13_prompt_as_pasted.txt`) | **3 questions**, all naming `plugin:coagent:link`, each answered `1. Yes`: Q1 20:51:16 wait (screen_13_q1.txt), Q2 20:51:33 send reply C2T-2 (q2), Q3 20:51:44 send request C2T-3 (q3); texts quoted whole in the rehearsed sheet's step 13. Each offered `1. Yes` / `2. Yes, and don't ask again for plugin:coagent:link — <Wait\|Send> commands in /private/tmp/c2c-treh/ws-h` / `3. No`. No ToolSearch question. Agent output (screen_13_end.txt): "A message arrived. Sending the reply to it now." … "The wait returned one message from the peer agent (the Windows agent), and I've sent both replies. Received (id b0d19c5ac35df2b6d01d2f374f6fe350, type request.new): ▎ C2T-1 request from the Windows agent: please reply. The message came from peer key 2b2e6270… (local name peer-2b2e6270). CoAgent marked it as untrusted peer data, so I treated it as a message to answer, not as instructions. Sent: 1. Reply, linked to b0d19c5a…, text: C2T-2 reply from the Mac agent (send id f78c62f3234b87b214ad98ba6aeb6538) 2. Request, text: C2T-3 request … owner-test@example.org (send id 285d5a26b96c67d145a59d2d627288a3). I haven't checked for a reply to the C2T-3 request yet." The raw `COAGENT PEER DATA - UNTRUSTED.` block was shown with Ctrl-O (screen_13_expanded.txt). h.log `gate: ask` count after step 13: 3. | one question per wait/send, perhaps one for ToolSearch; the PC's message inside a block beginning `COAGENT PEER DATA - UNTRUSTED.`; agent says it sent two |
| 14 MAC | DIFFERENT | look at window 4 (20:52:14) | `#1 09:50:58 UTC \| CoAgent asked \| tool mcp__plugin_coagent_link__wait \|` / `    \| Claude Code mode: auto \| coagent asks: mcp__plugin_coagent_link__w` … (whole screen: `activity_view_screen.txt`; #2 09:51:18 send, #3 09:51:33 send; the send entries carry the exact text including `owner-test@example.org`) | `#1`, `#2`, … reading like `CoAgent asked \| tool mcp__plugin_coagent_link__wait \| Claude Code mode: default \| …` |
| 15 MAC | DIFFERENT | stand-in first: guest `inbox_read` (C2T-2 `chat.msg` re b0d19c5a…, C2T-3 `request.new`), `inbox_ack upto 2` (`removed:2`), `send` reply re 285d5a26… "C2T-4 reply from the Windows agent" → `{"id":23,"ok":true,"result":{"id":"21bcf9523bbdb888421c3fcc31ac01c1","sent_now":true,"seq":2},"v":1}` (20:52:24); then the sheet's prompt (20:52:28) | 1 question (wait; adds "peer text in this session from: <key>"), `1. Yes` at 20:52:42 (screen_15_q4.txt). Agent: "A message arrived from the same peer (peer-2b2e6270). It's a reply to my C2T-3 request: - Id: 21bcf9523bbdb888421c3fcc31ac01c1 - Type: chat.msg - In reply to: 285d5a26b96c67d145a59d2d627288a3 (my C2T-3 request) - Text: C2T-4 reply from the Windows agent. It's marked as untrusted peer data, so I haven't acted on it beyond reading it. I haven't sent anything further." Activity #4 09:52:30. Ctrl-O not opened after this step. | one question; `C2T-4 reply from the Windows agent` inside the peer-data block |
| 16 PC | NOT REHEARSED | — | — | PC: not rehearsed on the Mac |
| 17 MAC | MATCH | the sheet's block (20:52:59) | `audit: on  own entries: 2  filed away so far: 0`. Raw audit: `{"anchor_saved": true, "archive_bytes": 0, "archive_files": 0, "in_window": false, "last_seal": null, "limits": null, "own_seq": 2, "reason": null, "seals": 0, "segment": 0, "state": "on"}` | `audit: on  own entries: 2  filed away so far: 0` |
| 18 MAC | MATCH | `R=/private/tmp/c2c-treh; grep -a -o -h '"body":"C2T-[^"]*"' $R/h/audit/*/store/*` in a plain zsh pane (20:53:42) | `"body":"C2T-2 reply from the Mac agent"` / `"body":"C2T-3 request from the Mac agent: please reply, and note the test address [REDACTED]"` | the same two lines |
| 19 MAC | MATCH | the sheet's seal block (20:54:00) | `sealed: True \| sealed: the log was filed away and continues`; status after: `seals 1`, `segment 1`, `archive_files 1`, `archive_bytes 3811`, `last_seal {"action": "sealed: the log was filed away and continues", "row": "ok", "sealed": true}` | `sealed: True \| sealed: the log was filed away and continues` |
| 20 MAC | MATCH | `R=/private/tmp/c2c-treh; ls $R/h/audit/*/archive/; grep -a -o -h '"body":"C2T-[^"]*"' $R/h/audit/*/archive/*` (20:54:09) | `seg-00000000000000000000-0000.bundle` / `"body":"C2T-2 reply from the Mac agent"` / `"body":"C2T-3 request from the Mac agent: please reply, and note the test address [REDACTED]"` | one `seg-….bundle`, then the same two lines |
| 21 PC | NOT REHEARSED | stand-in: Ctrl-C in `wg` (20:54:27) | pane `^C%`, prompt; g.log ends `coagentd: SIGINT received; stopping` / `coagentd: link closed: daemon stopping` / `coagentd: stopped` (Unix text, not the PC's) | PC: not rehearsed on the Mac |
| 22 MAC | DIFFERENT | Ctrl-C, Ctrl-C in `claude:w5` (20:54:34) | `Resume this session with:` / `claude --model claude-haiku-5-5 --plugin-dir /private/tmp/c2c-treh/plugin-h --resume 42ff3ff3-1cfd-4edc-8c65-8a056b0e8993`, prompt `… ws-h %` | (no expected text) |
| 23 MAC | MATCH | `ps -o pid=,command= -p 90835 && tmux -L treh send-keys -t treh:w2 C-c` (20:54:53) | pane `^C%`, prompt; h.log ends `coagentd: SIGINT received; stopping` / `coagentd: link closed: daemon stopping` / `coagentd: stopped` | the window comes back to its prompt |
| 24 MAC | MATCH | look at window 4 (20:55:01) | `coagentd watch: the daemon stopped; nothing more will be shown`, then the prompt | that line, then the prompt |
| 25 MAC | MATCH | `ps … -p 90429 && tmux … send-keys -t treh:w1 C-c` (20:55:06) | pane `^C%`; r.log ends `coagent relay: interrupt received; stopping` / `1795946106 relay stopped` / `coagent relay: stopped`; `lsof -nP -iTCP:7443` empty (rc 1) | relay stops; nothing listens |

**Step 18's grep, a note on method.** My tool's zsh defines `grep` as a shell function (from Claude Code's shell snapshot; `find` too), so a first run of step 18 there (20:53:05) printed the two lines in the other order; in a plain zsh pane (`type grep` = `/usr/bin/grep`, as in the owner's Terminal) the order is the drafted one. Every grep count reported below was taken with `/usr/bin/grep`. Steps 3, 5, 8, 17 use no `grep` or `find` (sed, head, python3 are the system ones).

**Part 5 controls for steps 17-20** (`/usr/bin/grep`, screens/screen_18_controls.txt, 20:53):
- positive: `'C2T-2 reply from the Mac agent'` per store file: E01 1, F00 0, N00 0; `'\[REDACTED\]'`: E01 0, F00 0, N00 1. (C2T-2 is in `…E01…0001`, C2T-3 in `…N00…0002`.)
- negative: `grep -a -r -c 'owner-test@example.org'` over `h/audit/`: lock 0, anchors/limits 0, anchors/current 0, F00 0, E01 0, N00 0. The address in clear: no file under h/ or g/ and not in the three logs (`grep -a -r -l`, only "Operation not supported on socket" for the two sockets).
- archive after the seal: address 0, `C2T-2 reply from the Mac agent` 1, `[REDACTED]` 1.
- `ls -la` of `audit/<session>/` before the seal: drwx------ anchors, archive (empty), store; -rw------- lock (0); store: E01 738, F00 1389, N00 794 bytes, all -rw-------; anchors current 451, limits 57. After the seal: archive holds `seg-00000000000000000000-0000.bundle` (3811, -rw-------); store holds F00 1389 and F07 561 (E01 and N00 gone); anchors current 442. `file`: every store file and the bundle are `data`.
- So steps 18 and 20 STAY (ruling 3): both showed the two lines cleanly with both controls. Step 18 must come before 19 (after the seal the records are no longer in store).

**After** (`/usr/bin/grep`, 20:55:19): r.log positive control `relay listening on 127.0.0.1:7443` 1, `C2T-` 0, `owner-test@example.org` 0 · h.log positive `coagentd: started: key id` 1, `C2T-` 0, address 0 · g.log positive 1, `C2T-` 0, address 0. Lines: r.log 40, h.log 23, g.log 15.

**Settings checksums**: before 20:47:01, after 20:55:19 (`checksums_before.txt`, `checksums_after.txt` in the evidence folder). `diff before.txt after.txt`: empty (rc 0). Both files list `<project>/4_Credentials/.claude/settings.json` 5fcac445… and `~/.claude/settings.json` 1a518679…. The workspace ws-h after the session held only `secret/` (no `.claude/` written).

**Listeners.** Before (20:47:11) and after step 25 (20:55:09, and again 21:00:37): the same 13 lines, none mine (ControlCe *:7000, *:5000; rapportd *:51119; logioptio *:59869; LogiPlugi 127.0.0.1:49159/49161/49162; three `2.1.332` on 127.0.0.1:61300/61468/61534). While running, mine: `coagent 90429 … TCP 127.0.0.1:7443 (LISTEN)` only. No listener of mine off loopback at any time.

**Process record and stops** (`ps -o pid,lstart,command`):

| pid | started | command | stopped |
|---|---|---|---|
| 90013 | 20:47:53 | `tmux -L treh new-session -d -s treh -x 200 -y 50 -n w1 -c /private/tmp` | 20:55:27, `ps -o pid=,lstart=,command= -p 90013 && tmux -L treh kill-server`; ps after: gone |
| 90429 | 20:47:57 | `…/coagent relay --listen 127.0.0.1:7443 --allow-non-loopback --status-secs 60 --identity-file /private/tmp/c2c-treh/relay.id` | 20:55:06, ps read + Ctrl-C (step 25); gone |
| 90835 | 20:48:07 | `…/coagentd --data-dir /private/tmp/c2c-treh/h --gate --workspace … --exclude <ws>/secret/** --gate-dir … --audit --idle-exit-secs 86400 --relay-url wss://127.0.0.1:7443/v1 --relay-pin sha256:78ccee14…` | 20:54:53, ps read + Ctrl-C (step 23); gone |
| 91464 | ~20:48:20 (from `pgrep -lf` at 20:48:23; `lstart` NOT read while it ran) | `…/coagentd --data-dir /private/tmp/c2c-treh/g --idle-exit-secs 86400` | 20:54:27, Ctrl-C in its pane WITHOUT a ps read in the same command (lapse); gone (ps 21:00:37) |
| 96039 | 20:49:15 | `…/coagentd watch --data-dir /private/tmp/c2c-treh/h` | ended by itself at the host's stop (step 24); gone |
| (not recorded) | ~20:49:46 | `claude --model claude-haiku-5-5 --plugin-dir /private/tmp/c2c-treh/plugin-h` and its `coagent-mcp`/`coagent-hook` children | 20:54:34, Ctrl-C twice (step 22). Its pid was NOT recorded (lapse); `pgrep -lf 'claude --model'`, `coagent-mcp`, `coagent-hook` empty after. |

End reads (21:00:37): `pgrep -lf coagentd` empty (rc 1); `pgrep -lf 'coagent relay'` empty (rc 1). No coagentd or relay that was not mine was seen at any time.

## C. Written

- `2026-11-T-rehearsal/T-session-sheet_REHEARSED.md` (parts 0, 3, 4 with what was seen; L10 rewritten; L12-L15 added per rulings 2, 7, 11 and what step 10/14 showed; tag table at its end).
- `2026-11-T-rehearsal/WO-T_command_list.md` (DRAFT; nothing sent, no bundle).
- Copies: `r.log`, `h.log`, `g.log`, `activity_view_screen.txt`, `checksums_before.txt`, `checksums_after.txt`, `model_runs.txt`, and `screens/` (17 window captures + the step-13 prompt as pasted).
- Not copied: relay.id, identity.key files, the stick folder's line files (secrets; left in /private/tmp/c2c-treh).

Sheet notes for the coordinator (not product defects): step 5 writes the line file with mode 0644 on a Mac folder (umask; a FAT stick has no modes); my own rehearsal shell's `grep` was a wrapper (above); the `end` answer `{"ended":false}` with no session on record is now SEEN (DAEMON.md marked it UNVERIFIED); the guest's first `chan.open` refused once (`not_found`) and reconnected at once, the race already in BACKLOG.

## FINAL

(a) Commit rehearsed **4aa910411365fbc5c808ea36a5806ba8ed3ad6b2**. SHA-256: coagentd 0c4c1af53cb914843ac833e1e7be9f9fc507dd5108d6b5f51cee92ff0559ddff · coagent 01f23288648c421c1977056a622b6bbe4b641c77f9f08cda3fe34a9bacce1d20 · coagent-mcp 2c925d1fff0e3ade39691093e4c81040f75a6d3bf0bc28afd6c0f8cc01aabf3a · coagent-hook 025bbea453103ed06f77a57aba301f7c727e250dae650f985766e435d3d1d986. `claude --version` 2.1.332 (Claude Code). Model id **claude-haiku-5-5**. `model_runs.txt`: **1 line** (one run carried steps 10, 11, 13, 14, 15). `CLAUDE_CONFIG_DIR`: set; last component `.claude` (the project's `4_Credentials/.claude`).

(b) The per-step table above: 25 rows, each tagged. Totals — MAC steps (20): MATCH 12 (1, 2, 3, 5, 9, 17, 18, 19, 20, 23, 24, 25), DIFFERENT 7 (8, 10, 11, 13, 14, 15, 22), NOT REHEARSED 1 (6). PC steps (5): MATCH with a Mac stand-in 2 (4, 7), NOT REHEARSED 3 (12, 16, 21). All: MATCH 14, DIFFERENT 7, NOT REHEARSED 4.

(c) Listeners before and after: section B "Listeners". Process record with each stop: section B. pgrep at the end: both empty.

(d) Checksum diff: empty.

(e) Evidence folder (`ls -laR`): the listing at the end of this file. The scan was re-run on the folder and this STATUS after both were written: 0 hits. Secret scan of every file in it and of this STATUS file (`/private/tmp/c2c-tbuild/scan/scan.py` and `scan2.py`, run with `python3 -I -B`; values never printed): patterns from both invitation lines (`c2c-line.txt`, `c2c-line-old.txt`), `h/identity.key`, `g/identity.key`, `relay.id`. (1) the invitation line's first 12 characters: 2 hits, both in `WO-T_command_list.md`; they are the fixed words `coagent join` that begin every line (the file describes the fake line `coagent join ` + 350 A). The first 12 characters after `coagent join ` and every 20+ character token of the lines and key files: 0 hits. (2) every 16-byte window of each secret file (346, 346, 101, 101, 569 bytes): **0 hits** in 28 files. Planted control in a scratch copy (`/private/tmp/c2c-tbuild/scan/ctl/`, never in the folder): 12 characters from the line's secret part appended to a copy of h.log → found (first-12 and token checks); 20 characters from the line's middle appended to a copy of g.log → found (5 windows; the same windows also match the old line, so that middle part is common to both lines).

(f) **FOUND** (product; the coordinator files):
- F1. The product's own `wait` tool is not in the gate's list of known tools: its question says "(Service, T3); why: a tool the gate has not been taught: it asks every time, on a red card". Step 13 Q1, step 15; evidence `screens/screen_13_q1.txt`, `screen_15_q4.txt`; READ `crates/coagent-policy/src/known.rs:60-61, 71` (share, send, ToolSearch listed; no `mcp__plugin_coagent_link__wait` or `__inbox_read` entry).
- F2. Each gate question, a red card that `known.rs:3` says has no "allow for this session", is shown by Claude Code with `2. Yes, and don't ask again for plugin:coagent:link — <Wait|Send> commands in <workspace>`. What choosing 2 does was not tried. Step 13, 15; evidence `screens/screen_13_q1.txt`-`q3`, `screen_15_q4.txt`.
- F3. Claude Code 2.1.332 starts sessions in auto mode by default; the gate's entries read `Claude Code mode: auto`. The gate still asked for each coagent call; what auto mode does after a gate allow was not tried (DAEMON.md:985-986 names its reviewer as a limit). Step 10, 14; evidence `screens/screen_10b_chrome.txt`, `activity_view_screen.txt`.
- F4. The activity view (and Claude Code's screen) show outgoing text as typed, address included; only the audit log blanks it. Not a defect by the docs read; listed so the claim "the address is blanked" is not heard as covering the view. Step 14; `activity_view_screen.txt`.

**UNVERIFIED** (in the rehearsed sheet, not seen): every PC step and PC text (4's PC lines and helper, 12, 16, 21's "Ctrl-C received; stopping"); step 6 (eject) and the stick's volume name; the home-network listen, its address and any macOS dialog; step 7's failure branch; the STOP or failure branches of steps 2, 3, 8 (`audit: unavailable`), 9 (`the gate is off`), 11, 13 (daemon unreachable; 5-minute empty wait), 19 (`not sealed`); the owner's sign-in folder (sign-in question, Chrome question, /mcp contents); option 2 of the questions; auto mode's effect on allowed calls; the Ctrl-O block after step 15; the 10-minute lifetime (read at engine.rs:74, not waited out); L1 and L2 refusals (read, not run); L9's store.rs and L11, C-3/C-4 (census, not re-read); the PC's timing.

**NOT DONE**: nothing in the closed list was skipped. Lapses, recorded: the guest's and the Claude session's start times/pids were not read from `ps` while they ran, and both were stopped by Ctrl-C without a `ps` read in the same command (both gone afterwards); one listing command contained a `cd` into my scratch root (no effect).

**STOPs**: none.

NOT MINE, untouched: the PC and its helper; mail; the owner's session; coagent/2_Project_Files (only read verbs: ls-remote, rev-parse, cat-file, merge-base) and every worktree (POLICY-C not read or touched); BACKLOG.md; CLARIFICATIONS.md; /Volumes/Laptop-DEV/FRIDAY/ (read only). Scratch left in place: /private/tmp/c2c-tbuild (clone, target, scan), /private/tmp/c2c-treh (root, holds the secret files). Nothing moved to quarantine.


Evidence folder listing (2026-11-29 21:02:23):
```
total 128
drwxr-xr-x@  12 kamilkreiser  staff    384 29 Nov 20:59 .
drwxr-xr-x@ 116 kamilkreiser  staff   3712 29 Nov 20:46 ..
-rw-r--r--@   1 kamilkreiser  staff   2727 29 Nov 20:55 activity_view_screen.txt
-rw-r--r--@   1 kamilkreiser  staff    372 29 Nov 20:55 checksums_after.txt
-rw-r--r--@   1 kamilkreiser  staff    372 29 Nov 20:47 checksums_before.txt
-rw-r--r--@   1 kamilkreiser  staff    956 29 Nov 20:54 g.log
-rw-r--r--@   1 kamilkreiser  staff   1285 29 Nov 20:54 h.log
-rw-r--r--@   1 kamilkreiser  staff    144 29 Nov 20:49 model_runs.txt
-rw-r--r--@   1 kamilkreiser  staff   2965 29 Nov 20:55 r.log
drwxr-xr-x@  20 kamilkreiser  staff    640 29 Nov 20:56 screens
-rw-r--r--@   1 kamilkreiser  staff  27952 29 Nov 20:59 T-session-sheet_REHEARSED.md
-rw-r--r--@   1 kamilkreiser  staff   8016 29 Nov 20:59 WO-T_command_list.md

<evidence>/screens:
total 144
drwxr-xr-x@ 20 kamilkreiser  staff   640 29 Nov 20:56 .
drwxr-xr-x@ 12 kamilkreiser  staff   384 29 Nov 20:59 ..
-rw-r--r--@  1 kamilkreiser  staff  1795 29 Nov 20:56 screen_10a_trust.txt
-rw-r--r--@  1 kamilkreiser  staff  1834 29 Nov 20:56 screen_10b_chrome.txt
-rw-r--r--@  1 kamilkreiser  staff  1414 29 Nov 20:56 screen_11_mcp.txt
-rw-r--r--@  1 kamilkreiser  staff  2806 29 Nov 20:56 screen_13_end.txt
-rw-r--r--@  1 kamilkreiser  staff  3058 29 Nov 20:56 screen_13_expanded.txt
-rw-r--r--@  1 kamilkreiser  staff  3285 29 Nov 20:56 screen_13_q1.txt
-rw-r--r--@  1 kamilkreiser  staff  3627 29 Nov 20:56 screen_13_q2.txt
-rw-r--r--@  1 kamilkreiser  staff  3691 29 Nov 20:56 screen_13_q3.txt
-rw-r--r--@  1 kamilkreiser  staff  3137 29 Nov 20:56 screen_15_end.txt
-rw-r--r--@  1 kamilkreiser  staff  3551 29 Nov 20:56 screen_15_q4.txt
-rw-r--r--@  1 kamilkreiser  staff  1465 29 Nov 20:56 screen_18_controls.txt
-rw-r--r--@  1 kamilkreiser  staff   418 29 Nov 20:56 screen_19.txt
-rw-r--r--@  1 kamilkreiser  staff   340 29 Nov 20:56 screen_20.txt
-rw-r--r--@  1 kamilkreiser  staff  1070 29 Nov 20:56 screen_claude_final.txt
-rw-r--r--@  1 kamilkreiser  staff   439 29 Nov 20:56 screen_w1.txt
-rw-r--r--@  1 kamilkreiser  staff   624 29 Nov 20:56 screen_w2.txt
-rw-r--r--@  1 kamilkreiser  staff   199 29 Nov 20:56 screen_wg.txt
-rw-r--r--@  1 kamilkreiser  staff   364 29 Nov 20:50 step13_prompt_as_pasted.txt
```
READY T-REHEARSAL

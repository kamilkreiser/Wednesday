# STATUS T-REHEARSAL-2

Seat started 2026-11-30 11:15:24 (date). Brief: /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-11-30_coagent_T-REHEARSAL-2_brief.md (read whole).

Lapse 1: my first shell command began with `cd "/Volumes/Laptop-DEV/!CODING/Claude to Claude"` (the session working directory, a no-op move) before the rule against `cd` was in mind; no later command uses `cd` except the owner step 10 block inside tmux.


**Claude Code version: `claude --version` = `2.1.332 (Claude Code)`, the same version the gate's plugin-path measurement used (`docs/DAEMON.md:857-876`).** No addendum (`2026-11-30_coagent_T-REHEARSAL-2_ADDENDUM*`) in briefs_drafts at start (only the brief and its `_DRAFT`).

## A. Prepare

Times are `date '+%F %T'` (local).
- 11:15:37 `git -C <project>/2_Project_Files --no-optional-locks ls-remote origin main` -> `945087df630682d89bba4751ab79371842472471	refs/heads/main` (rc 0). = the brief's base; no STOP Q6. Local `main` and its working tree not read.
- heavy_runs.sh: `1` at 11:15:37 and again `1` at 11:15:52 (before the build).
- Neither `/private/tmp/c2c-tbuild2` nor `/private/tmp/c2c-treh2` existed: no suffix. Other `/private/tmp/c2c-*` present and NOT mine, untouched: c2c-c1, c2c-c1t, c2c-c1t-stick, c2c-c2, c2c-dry, c2c-gbm, c2c-gbm-04aa62, c2c-tbuild, c2c-treh.
- 11:15:45 `mkdir -m 700 /private/tmp/c2c-tbuild2`; `git clone --quiet --no-checkout <project>/2_Project_Files /private/tmp/c2c-tbuild2/clone` rc 0; `git -C …/clone checkout --quiet --detach 945087df630682d89bba4751ab79371842472471` rc 0. **HEAD = 945087df630682d89bba4751ab79371842472471**; `status --porcelain` 0 lines (also after the build).
- Re-run in my clone: `git log --oneline 4aa9104..945087d`: 8 commits (945087d, f194567, 86c79db, 0609a3f, 32d42e0, 81e30a1, c107308, 8bd1591). `git diff --stat 4aa9104 945087d`: `25 files changed, 1656 insertions(+), 234 deletions(-)`. The `--stat` restricted to crates/coagent-hook, crates/coagent-policy, crates/coagent-cli, preview, crates/coagent-daemon/src/{main,watch,audit}.rs, crates/coagent-daemon/tests/win_*.rs, crates/coagent-mcp/tests: printed nothing (rc 0). All as the brief.
- Build 11:15:52-11:16:26 (under five minutes): `COAGENT_TOOLS=<project>/tools CARGO_TARGET_DIR=/private/tmp/c2c-tbuild2/target`, `. clone/scripts/env.sh`, `cargo build --manifest-path /private/tmp/c2c-tbuild2/clone/Cargo.toml --locked --workspace --bins` -> `Finished \`dev\` profile [unoptimized] target(s) in 30.78s`, BUILD_RC=0. cargo 1.100.0 (3acc79c0c 2026-11-05), rustc 1.100.0 (0ef1bc386 2026-11-09).
- The four programs, `/private/tmp/c2c-tbuild2/target/debug`:

| program | bytes | sha256 |
|---|---|---|
| coagentd | 24281312 | e65ba48cd34777898e2938bde0413debad478dcb6998c20f127f66e530e9e687 |
| coagent | 10217376 | 83fbac4003a9c2b06bb7e0d3d0faaa0a114eee93a26b413c1a31a1a4fbdf18d4 |
| coagent-mcp | 3228896 | 8515a25531c71cfb15821ac865d7d45cd49a96742235ee59d421df1555143f94 |
| coagent-hook | 2529712 | 7d30890fd02a3f9304da13f163c2197bd36e00dc9603ed173fd27fba98dcaeb3 |

- 11:16:32 `bash /private/tmp/c2c-tbuild2/clone/preview/demo/setup.sh /private/tmp/c2c-treh2 /private/tmp/c2c-tbuild2/target/debug` rc 0, stderr empty, stdout == COMMANDS.txt (`cmp`). Tree: root, ws-h, ws-h/secret, ws-g, plugin-h, plugin-g drwx------; plugin files -rw------- (.mcp.json 197, hooks/hooks.json 789, .claude-plugin/plugin.json 295, README.md 3136); COMMANDS.txt -rw-r--r-- 4090. plugin-h/.mcp.json: server `link` -> `/private/tmp/c2c-tbuild2/target/debug/coagent-mcp --data-dir /private/tmp/c2c-treh2/h`; hooks.json: PreToolUse matcher `*` and ConfigChange -> `'…/coagent-hook' --data-dir '/private/tmp/c2c-treh2/h'`, timeout 30, onFailure block.
- 11:16:37 `model.txt` = one line (wc -l 1) from the brief's python read of models_latest.json: **claude-haiku-5-5**. `before.txt` = `preview/demo/checksums.sh` of MY clone. Socket path `/private/tmp/c2c-treh2/h/ipc/daemon.sock`: **40 bytes** (<= 103).
- `CLAUDE_CONFIG_DIR` is SET; its last path component is `.claude` (the project's `<project>/4_Credentials/.claude`). checksums.sh lists that folder and `~/.claude`.

**Listeners before the relay (11:16:37, `lsof -nP -iTCP -sTCP:LISTEN`), none mine:** ControlCe 693 *:7000, *:5000 (v4+v6); rapportd 739 *:51119; logioptio 848 *:59869; LogiPlugi 981 127.0.0.1:49159/49161/49162; `2.1.332` 2143 127.0.0.1:51292, 12234 :58785, 17144 :63332, 35698 :49370, 59097 :64885, 78941 :61468; **`coagent 8075 127.0.0.1:58640` NOT MINE**. Port 7443: `lsof -nP -iTCP:7443 -sTCP:LISTEN` empty (rc 1), so 7443 used. `pgrep -lf coagentd`: **`8074 /private/tmp/gbb-1801ce/targets/head/debug/coagentd relay-guard --coagent /private/tmp/gbb-1801ce/targets/head/debug/coagent --listen 127.0.0.1:0` (NOT MINE)**; `pgrep -lf 'coagent relay'`: **`8075 /private/tmp/gbb-1801ce/targets/head/debug/coagent relay --listen 127.0.0.1:0 --status-secs 0 --identity-stdin` (NOT MINE)**; `pgrep -lf 'claude --model'`: empty (rc 1). Another lane's processes (path `gbb-1801ce`); never touched.

NOT MINE (brief section 5): the PC and its helper; any mail; any listener off loopback; the owner's real session and `/private/tmp/c2c-t` (not made); the first rehearsal's folders (`c2c-tbuild`, `c2c-treh`) and evidence; the gate lane's `c2c-gbm*`; any change under `coagent/2_Project_Files` or any worktree (GATE-BIND-B in `coagent/worktrees/gate-bind-b`: not read, not written, not stopped); `BACKLOG.md`; `CLARIFICATIONS.md`; anything under `/Volumes/Laptop-DEV/FRIDAY/` (read only); a hand send on the gated host.


## B. Rehearsal, per owner step (loopback, root /private/tmp/c2c-treh2, commit 945087d)

Where they ran: every window in my own tmux server `tmux -L treh2` (never the default server): w1 relay, w2 host, w3 the owner's window 3 (steps 3, 5, 8, 17-20), wg the stand-in guest, w4 activity view (80x40), w5 Claude Code (160x50). Every window a plain zsh (`type grep` = `grep is /usr/bin/grep`, read in w1 at 11:16:58). Each block is 29's block with ONLY `R=/private/tmp/c2c-treh2` (step 1 also `IP=127.0.0.1`, step 5 also `S=/private/tmp/c2c-treh2/stick`); `BIN=/private/tmp/c2c-tbuild2/target/debug` as in the sheet. Each screen file under `2026-11-T-rehearsal-2/screens/` shows the block as pasted, as the pane echoed it, then its output. Port 7443 was free before (nothing of anyone's on it), so 7443 was used.

Order kept as the brief's 4.B: no-model steps 1, 2, 3, 4 (stand-in), 5 with branches, 7 (stand-in), 8, 9, the stand-in's C2T-1, the control read; then run 1 (10, 11, 13, 14, 15 with the stand-in's C2T-4, 22); then 17, 18, 19, 20, 21 (stand-in), 23, 24, 25.

| Step | Tag (vs 2026-11-29 sheet) | Block as run | Output WHOLE | 2026-11-29 sheet's text | Capture |
|---|---|---|---|---|---|
| 1 MAC | DIFFERENT (file's first line) | `BIN=/private/tmp/c2c-tbuild2/target/debug; R=/private/tmp/c2c-treh2; IP=127.0.0.1; echo "Mac address: [$IP]"; if [ -z "$IP" ] \|\| [ ! -d $R ]; then echo "STOP: no address on en0, or no folder $R: tell the coordinator"; else "$BIN/coagent" relay --listen ${IP}:7443 --allow-non-loopback --status-secs 60 --identity-file $R/relay.id > $R/r.log 2>&1; fi` (11:17:07) | window: `Mac address: [127.0.0.1]`, then nothing (busy). r.log: `1795997827 relay listening on 127.0.0.1:7443 (certificate sha256:9aebf3ed85e0ddb345c39c5ad599c46c63e792913039a888fad39a2519ee742f)` / `coagent relay: HOSTING A RELAY on 127.0.0.1:7443 (loopback only: reachable from this machine only)` / `address: 127.0.0.1:7443` / `url: wss://127.0.0.1:7443/v1` / `fingerprint: sha256:9aebf3ed…742f` / `invite candidate: {"url":…,"pin":…}` (public url and pin only, read by key) / `identity: saved, created /private/tmp/c2c-treh2/relay.id` / (blank) / `Press Ctrl-C to stop. A reminder line is printed to stderr every 60 s.` Listener: `coagent 18489 … TCP 127.0.0.1:7443 (LISTEN)` only. relay.id -rw------- 568 (not opened). | `Mac address: [<an address>]`, then nothing; "that file began `coagent relay: HOSTING A RELAY on …`" | screens/screen_01_w1.txt, r.log |
| 2 MAC | MATCH | 29's step 2 block, `R=/private/tmp/c2c-treh2` (11:17:18) | window: `relay: wss://127.0.0.1:7443/v1`, then nothing. h.log: `coagentd: created a new device identity 6d4ff8ed…35f2` / `coagentd: started: key id 6d4ff8ed798cd402a4fc6120447ebfb8159e53aee0f6b059ee35efecf91935f2, IPC socket ready` / `coagentd: gate mode on: every hook event is decided here; 0 tainted session(s) on record` | one line beginning `relay: wss://`, then nothing | screen_02_w2.txt, h.log |
| 3 MAC | MATCH | 29's step 3 block (11:17:28) | `gate: on  audit: on  session: none` | the same | screen_03_w3.txt |
| 4 PC | MATCH (Mac stand-in) | wg: `BIN=/private/tmp/c2c-tbuild2/target/debug; R=/private/tmp/c2c-treh2; "$BIN/coagentd" --data-dir $R/g --idle-exit-secs 86400 2> $R/g.log` (11:17:37) | window: nothing (busy). g.log: `coagentd: created a new device identity 6e1ab02b…132f` / `coagentd: started: key id 6e1ab02b76481adda601577c5262d907cc244b3b75eb310aa93f6bd25c74132f, IPC socket ready`. status: gate off, session None. | nothing; the window stays busy | screen_04_wg.txt, g.log |
| 5 MAC | MATCH | 29's step 5 block with `S=/private/tmp/c2c-treh2/stick`, five ways: 5-0 no folder (11:17:53); 5-1 empty folder (11:17:57); 5-2 file left (11:17:59); 5-3 file renamed to `c2c-line-old.txt`, first invitation still waiting (11:18:03); `end` block (11:18:08); 5-4 (see SLIP below) redone 11:18:29 after a second `end` (capture file time 11:18:28, by `stat`) | 5-0 `STOP: the stick is not in the Mac` · 5-1 `line written to the stick` (file -rw-r--r-- 360 bytes; h.log `invite created: mailbox 99ee4883`) · 5-2 `STOP: an old line file is on the stick: tell the coordinator` · 5-3 `STOP: no invitation was made: tell the coordinator` (a separate hand `invite`: `session_active`, "a session or pairing is already active"; status pairing `{'error': None, 'role': 'inviter', 'state': 'waiting'}`) · end: `{"id":3,"ok":true,"result":{"ended":false},"v":1}` (h.log `pairing FAILED: ended by the local user; no contact stored`) · 5-4 `line written to the stick` (mailbox 88baefe7) | `line written to the stick`; branches; `end` prints `"ended":false` | screen_05_0/1/2/3/end/end2/4/4b.txt |
| 6 MAC | NOT REHEARSED | — | a folder cannot be ejected | eject | — |
| 7 PC | MATCH (Mac stand-in) | my helper `/private/tmp/c2c-tbuild2/join_g.sh <stick>/c2c-line.txt` (python builds `{"v":1,"id":7,"cmd":"join","args":{"blob":<line>}}`, the line never printed; `coagentd ctl` on g; `echo "exit $?"`) (11:18:38) | `{"id":7,"ok":true,"result":{"paired":true,"peer_key_id":"6d4ff8ed798cd402a4fc6120447ebfb8159e53aee0f6b059ee35efecf91935f2","session_id":"f889da669270b9e3dfdc76b6347ef1daa4386d7882068eb56b053dff4d8dd0f7"},"v":1}` / `exit 0`. g.log: `joining: mailbox 88baefe7`, `paired with 6d4ff8ed… (joiner); waiting for the welcome`, `joined session f889da66`, `session link down (relay refused chan.open (not_found)); reconnecting`, `attached to the session channel (slot 1)`, `key exchange confirmed by the peer's first frame` (2026-11-29: "by the responder's first frame"; stand-in log only), `channel up: epoch 1 (fresh KK); …` | `"paired":true` then `exit 0` | screen_07_join.txt, g.log |
| 8 MAC | MATCH | 29's step 8 block, at once (11:18:38) and again (11:18:44) | `connected: False  gate: on  audit: on` · `connected: True  gate: on  audit: on` | the same pair (2026-11-29 sheet already had it) | screen_08_at_once.txt, screen_08_after5s.txt |
| 9 MAC | MATCH | 29's step 9 block, window 80x40 (11:18:53) | the five fixed lines exactly as in 29 | the same | screen_09_w4.txt |
| 10 MAC | DIFFERENT | in w5 after `unset AI_AGENT CLAUDECODE CLAUDE_CODE_CHILD_NOTES_DIR CLAUDE_CODE_CHILD_SESSION CLAUDE_CODE_ENTRYPOINT CLAUDE_CODE_EXECPATH CLAUDE_CODE_MESSAGING_SOCKET CLAUDE_CODE_MESSAGING_TOKEN CLAUDE_CODE_SESSION_ATTENDED CLAUDE_CODE_SESSION_ID CLAUDE_EFFORT CLAUDE_PID` (then `env \| /usr/bin/grep -E "^(CLAUDE\|AI_AGENT)"` = `CLAUDE_CONFIG_DIR` only): 29's step 10 block with `R=/private/tmp/c2c-treh2` (11:19:48; model run 1) | `model: [claude-haiku-5-5]`; question: "Accessing workspace: /private/tmp/c2c-treh2/ws-h — Quick safety check: Is this a project you created or one you trust? (Like your own code, a well-known open source project, or work from your team). If not, take a moment to review what's in this folder first. Claude Code'll be able to read, edit, and execute files here. Security guide — ❯ No, exit / Yes, I trust this folder — Enter to confirm · Esc to cancel" → Down, Enter (11:20:03). Start screen: `Claude Code v2.1.332` / `Haiku 5.5 · Claude Ultra` / `/private/tmp/c2c-treh2/ws-h` / `▎ Your Ultra plan includes $200 a month in API credits to power your apps and agents. Claim them at https://clau.de/api-credits` / `◐ medium · /effort` / `❯ Try "fix lint errors"` / `⏵⏵ auto mode on (shift+tab to cycle) · ← for agents`. NO Chrome question; NO "Auto mode is now …" notice; no sign-in question. | trust question (arrow on `No, exit`); Chrome question (No); auto-mode notice; footer `auto mode on` | screen_10a_trust.txt, screen_10b_after_trust.txt |
| 11 MAC | MATCH | `/mcp` (11:20:15), then Escape | "MCP servers — 10 servers — claude.ai: ❯ ✔ claude.ai Claude Docs 9 tools, ✔ claude.ai Exa 3 tools, → Show unused connectors 5 hidden — Plugin MCPs (/plugin to manage): ✔ easel 1 tool, ✔ plugin:coagent:link 3 tools — Other MCPs: ◯ computer-use — Learn more: https://code.claude.com/docs/en/mcp — ↑/↓ to navigate · Enter to view · Esc to close". After Escape a line "tmux focus-events off · add 'set -g focus-events on' …" (my tmux only). | `plugin:coagent:link  3 tools` under "Plugin MCPs" | screen_11_mcp.txt |
| 12 PC | NOT REHEARSED | stand-in instead: guest `ctl send` `{"v":1,"id":20,"cmd":"send","args":{"kind":"request","text":"C2T-1 request from the Windows agent: please reply"}}` (11:19:00) | `{"id":20,"ok":true,"result":{"id":"99b79f1a6e3d360a005567119eea4d71","sent_now":true,"seq":1},"v":1}`; host unread 1 (50 bytes) | PC: not rehearsed | screens/standin_send_c2t1.txt |
| 13 MAC | DIFFERENT | the sheet's prompt, byte-equal to 28 line 161 (`cmp`), pasted 11:20:30 (`screens/step13_prompt_as_pasted.txt`) | **4 questions**, each answered `1. Yes` (Enter): Q1 11:20:35 **`ToolSearch`**: "Hook PreToolUse:ToolSearch requires confirmation for this tool: coagent asks: ToolSearch (Other, T2); targets: input: {"max_results":5,"query":"select:mcp__plugin_coagent_link__wait,mcp__plugin_coagent_link__send,mcp__plugin_coagent_link__inbox_read"}; requested by peer key 6e1ab02b…132f [plugin:coagent]" / "plugin hooks.json to update hooks" / "Do you want to proceed?" / `❯ 1. Yes` / `2. Yes, and don't ask again for ToolSearch commands in /private/tmp/c2c-treh2/ws-h` / `3. No` / "Esc to cancel · Tab to amend". Q2 11:20:42 wait: "plugin:coagent:link — Wait Tool: (MCP) — timeout_s: 300 — About …: Block until a message from the linked peer arrives or timeout_s seconds pass (at most 300), then return like inbox_read (UNTRUSTED DATA). Returns a count-only notice if nothing arrived. — Hook PreToolUse:mcp__plugin_coagent_link__wait requires confirmation for this tool: coagent asks: mcp__plugin_coagent_link__wait (Service, T3); why: a tool the gate has not been taught: it asks every time, on a red card; targets: MCP tool: plugin_coagent_link:wait, input: {"timeout_s":300}; requested by peer key 6e1ab02b…132f [plugin:coagent]" / options 1-3 (`2. Yes, and don't ask again for plugin:coagent:link — Wait commands in /private/tmp/c2c-treh2/ws-h`). Q3 11:20:48 send reply: "… coagent asks: mcp__plugin_coagent_link__send (Share, T3); why: shares content that was flagged or not scanned; targets: outgoing content: 96 bytes, input: {"kind":"reply","re":"99b79f1a6e3d360a005567119eea4d71","text":"C2T-2 reply from the Mac agent"}; requested by peer key 6e1ab02b…132f; peer text in this session from: 6e1ab02b…132f [plugin:coagent]". Q4 11:20:56 send request: the same with "outgoing content: 124 bytes, input: {"kind":"request","text":"C2T-3 request from the Mac agent: please reply, and note the test address owner-test@example.org"}". **The wait was handed out** (h.log `handed out 1 message(s) to the agent …`; no `gate_missing`). Agent, between Q2 and Q3: "A message arrived from the peer. Here it is, shown as received: ▎ From: peer-6e1ab02b (Windows agent) ▎ ID: 99b79f1a6e3d360a005567119eea4d71 ▎ Text: C2T-1 request from the Windows agent: please reply — Now I'll send the reply." then "Calling plugin:coagent:link 2 times…". End (11:21:05): "I waited for a message, showed it to you, then sent both replies. Both sends succeeded. Received (ID 99b79f1a…, from peer-6e1ab02b, the Windows agent): ▎ C2T-1 request from the Windows agent: please reply. Sent: 1. Reply (re: 99b79f1a…): C2T-2 reply from the Mac agent → message ID 2aa5472c70c9b6e1c8429cc94a786331 2. Request: C2T-3 request from the Mac agent: please reply, and note the test address owner-test@example.org → message ID aef8c296403efe58ba44f378cdaacace. I haven't waited for a response to the request yet." `✻ Cooked for 7s`. Ctrl-O: the block `COAGENT PEER DATA - UNTRUSTED.` … `"type": "request.new"` … `<<<COAGENT-PEER-DATA-END>>>`, and the two tool results `coagent: message sent (id …).` h.log `gate: ask` after step 13: 4. | three questions (wait, send, send), none for ToolSearch; agent "A message arrived. Sending the reply to it now."; says CoAgent marked it untrusted | screen_13_q1.txt (+ _q1_full), _q2, _q3, _q4, _end, _expanded |
| 14 MAC | DIFFERENT | look at w4 (11:21:15) | `#1 00:20:33 UTC \| CoAgent asked \| tool ToolSearch \|` / `    \| Claude Code mode: auto \| coagent asks: ToolSearch (Other, T2); tar` …; `#2 00:20:40 UTC \| … \| tool mcp__plugin_coagent_link__wait \|`; `#3 00:20:47 UTC \| … send \|` (C2T-2); `#4 00:20:53 UTC \| … send \|` (C2T-3, the address as typed). Whole screen: `screens/screen_14_w4.txt`. | three entries `#1`-`#3` | screen_14_w4.txt |
| 15 MAC | DIFFERENT | stand-in first: guest `inbox_read` (C2T-2 `chat.msg` re 99b79f1a…, C2T-3 `request.new`; ack 2), `inbox_ack {"upto":2}` → `{"id":22,"ok":true,"result":{"removed":2},"v":1}`, `send` reply re aef8c296… "C2T-4 reply from the Windows agent" → `{"id":23,"ok":true,"result":{"id":"cd9df3780b87e73358cb33e655396baf","sent_now":true,"seq":2},"v":1}` (11:21:23); then the sheet's prompt (byte-equal to 28 line 178), 11:21:31 | 1 question (wait; adds "; peer text in this session from: 6e1ab02b…132f"), `1. Yes` at 11:21:38. **Handed out.** Agent: "A message arrived. It's a reply to my C2T-3 request (aef8c296403efe58ba44f378cdaacace): ▎ From: peer-6e1ab02b (Windows agent) ▎ ID: cd9df3780b87e73358cb33e655396baf ▎ Re: aef8c296403efe58ba44f378cdaacace ▎ Type: chat ▎ Text: C2T-4 reply from the Windows agent" `✻ Worked for 2s`. Activity `#5 00:21:33 UTC \| CoAgent asked \| tool mcp__plugin_coagent_link__wait \|`. h.log `message 2 received (chat.msg)`. Ctrl-O not opened after this step. | one question; `Type: chat.msg`; activity `#4` | screen_15_q1.txt, screen_15_end.txt, screen_15_w4.txt |
| 16 PC | NOT REHEARSED | — | — | PC | — |
| 17 MAC | MATCH | 29's step 17 block (11:22:02) | `audit: on  own entries: 2  filed away so far: 0`. Raw: `{"anchor_saved": true, "archive_bytes": 0, "archive_files": 0, "in_window": false, "last_seal": null, "limits": null, "own_seq": 2, "reason": null, "seals": 0, "segment": 0, "state": "on"}` | the same | screen_17.txt |
| 18 MAC | MATCH | 29's step 18 block in w3 (plain zsh) (11:22:07) | `"body":"C2T-2 reply from the Mac agent"` / `"body":"C2T-3 request from the Mac agent: please reply, and note the test address [REDACTED]"` | the same two lines | screen_18.txt, screen_18_controls.txt |
| 19 MAC | MATCH | 29's step 19 block (11:22:27) | `sealed: True \| sealed: the log was filed away and continues`; status after: seals 1, segment 1, archive_files 1, archive_bytes 3811, last_seal `{"action": "sealed: the log was filed away and continues", "row": "ok", "sealed": true}` | the same | screen_19.txt |
| 20 MAC | MATCH | 29's step 20 block (11:22:35) | `seg-00000000000000000000-0000.bundle` / `"body":"C2T-2 reply from the Mac agent"` / `"body":"C2T-3 request from the Mac agent: please reply, and note the test address [REDACTED]"` | the same | screen_20.txt, screen_20_controls.txt |
| 21 PC | NOT REHEARSED | stand-in: `ps -o pid=,lstart=,command= -p 19458 \| /usr/bin/grep -F '…coagentd --data-dir /private/tmp/c2c-treh2/g --idle-exit-secs 86400' && tmux -L treh2 send-keys -t treh2:wg C-c` (11:22:41) | pane `^C%`, prompt; g.log ends `coagentd: SIGINT received; stopping` / `coagentd: link closed: daemon stopping` / `coagentd: stopped` (Unix text) | PC | screen_21_wg.txt |
| 22 MAC | MATCH | `ps … -p 24291` read, then Ctrl-C, Ctrl-C in w5 (11:21:52) | `Resume this session with:` / `claude --model claude-haiku-5-5 --plugin-dir /private/tmp/c2c-treh2/plugin-h --resume 97b53e09-ee73-4e9f-a04c-e107a2598754` / prompt `… ws-h %`. Ended on the two Ctrl-C; `/exit` NOT needed; pid 24291 gone (ps rc 1). | `Resume this session with:` and a `claude … --resume <id>` line, the prompt | screen_22_after_ctrlc.txt, screen_claude_final.txt |
| 23 MAC | MATCH | `ps -o pid=,lstart=,command= -p 18781 \| /usr/bin/grep -F 'coagentd --data-dir /private/tmp/c2c-treh2/h --gate' && tmux -L treh2 send-keys -t treh2:w2 C-c` (11:22:47) | pane `^C%`, prompt; h.log ends `coagentd: SIGINT received; stopping` / `coagentd: link closed: daemon stopping` / `coagentd: stopped` | the window comes back to its prompt | screen_23_w2.txt |
| 24 MAC | MATCH | look at w4 (11:22:50) | `coagentd watch: the daemon stopped; nothing more will be shown`, then the prompt; pid 22228 gone | the same | screen_24_w4.txt, activity_view_screen.txt |
| 25 MAC | MATCH | `ps … -p 18489 \| /usr/bin/grep -F 'coagent relay --listen 127.0.0.1:7443' && tmux … send-keys -t treh2:w1 C-c` (11:22:54) | pane `^C%`; r.log ends `coagent relay: interrupt received; stopping` / `1795998174 relay stopped` / `coagent relay: stopped`; `lsof -nP -iTCP:7443` empty (rc 1) | relay stops; nothing on 7443 | screen_25_w1.txt |

**SLIP in step 5, recorded:** my first 5-4 (11:18:10) pasted a copy of the block that my own `echo` had altered (`printf '%s\n'` became `printf '%s` + a real newline + `'`); it still printed `line written to the stick` (the same 360-byte file). I set that file aside by renaming it (`c2c-line-old2.txt`, in the stick folder, not removed), ran the `end` block again (`{"id":3,"ok":true,"result":{"ended":false},"v":1}`), and re-ran the EXACT block (`cmp`-checked text in `/private/tmp/c2c-tbuild2/step5_block.txt`) at 11:18:29: `line written to the stick` (screen_05_4b.txt). The pairing used that line.

**The one control (not an owner step), 11:19:07, after the stand-in's C2T-1:** `coagentd ctl --data-dir /private/tmp/c2c-treh2/h '{"v":1,"id":30,"cmd":"inbox_read"}'` (no arguments) on the GATED host → `{"error":{"code":"gate_missing","message":"no witnessed tool call: the gate did not see this read"},"id":30,"ok":false,"v":1}` (rc 3). `unread` before 1 (50 bytes), after 1 (50 bytes). h.log: `coagentd: gate: a InboxRead call arrived without a witnessed tool call; nothing released`. (screens/control_inbox_read_gated.txt)

**Controls for steps 17-20** (`/usr/bin/grep`, screens/screen_18_controls.txt and screen_20_controls.txt):
- positive per store file: `C2T-2 reply from the Mac agent`: E01 1, F00 0, N00 0; `\[REDACTED\]`: E01 0, F00 0, N00 1 (C2T-2 in E01…0001, C2T-3 in N00…0002). For the files with no C2T body, positive control the session id `f889da66`: F00 1, anchors/current 1; anchors/limits 0 but `"` 1; lock 0 bytes: **no string exists in it, its count is "unproven"**.
- negative: `grep -a -r -c 'owner-test@example.org'` over the session's `audit/`: lock 0, anchors/limits 0, anchors/current 0, F00 0, E01 0, N00 0. The address in clear in no file under h/ or g/ and not in the three logs (`grep -a -r -l`: only "Operation not supported on socket" for the two sockets).
- after the seal: archive `C2T-2 reply from the Mac agent` 1, `[REDACTED]` 1, address 0; store now F00 1389 and F07 561 (E01, N00 gone), `C2T-` 0 in store.
- `ls -la` of `audit/<session>/` before the seal: drwx------ anchors, archive (empty), store; -rw------- lock (0); store E01 738, F00 1389, N00 794, all -rw-------; anchors current 451, limits 57. After: archive `seg-00000000000000000000-0000.bundle` 3811 -rw-------; anchors current 442. `file`: every store file, both anchors and the bundle are `data`.
- So steps 18 and 20 STAY (ruling 3): both showed the two lines cleanly with both controls.

**After** (`/usr/bin/grep`, 11:23:04, screens/after_counts.txt): r.log (42 lines) positive `relay listening on 127.0.0.1:7443` 1, `C2T-` 0, address 0 · h.log (27 lines) positive `coagentd: started: key id` 1, `C2T-` 0, address 0 · g.log (15 lines) positive 1, `C2T-` 0, address 0 · h.log positive `gate: ask` **5**; `gate: a … without a witnessed tool call`: **1 in all = the control's `InboxRead` line; the `Wait` form: 0** (expected 0: met).

**Settings checksums**: before 11:16:37, after 11:23:04 (`checksums_before.txt`, `checksums_after.txt`). `diff before.txt after.txt`: **empty (rc 0)**. Both list `<project>/4_Credentials/.claude/settings.json` 5fcac445581bfe15… and `~/.claude/settings.json` 1a518679d2847092…. ws-h after the session held only `secret/` (no `.claude/` written).

**Listeners.** Before: section A. While running, mine: `coagent 18489 … TCP 127.0.0.1:7443 (LISTEN)` only. After step 25 (11:22:56): ControlCe, rapportd, logioptio, LogiPlugi as before; `2.1.332` 2143, 12234, 17144, 35698, 59097, 78941 on 127.0.0.1; **NOT MINE: `coagent` 51191 127.0.0.1:59443, 51196 :59426, 51319 :59440, 51412 :59419** (another lane's, path `/private/tmp/gbb-1801ce/…`; the earlier 8075 gone). Port 7443: nothing. **No listener of mine on any address other than 127.0.0.1 at any read.**

**Process record and stops** (`ps -o pid,lstart,command` while running; `process_record_ps.txt`):

| pid | started | command | stopped |
|---|---|---|---|
| 18412 | 11:16:58 | `tmux -L treh2 new-session -d -s treh2 -x 200 -y 50 -n w1 -c /private/tmp` | 11:23:07, `ps -o pid=,lstart=,command= -p 18412 \| /usr/bin/grep -F 'tmux -L treh2 new-session' && tmux -L treh2 kill-server`; gone (ps rc 1; `pgrep -lf 'tmux -L treh2'` rc 1) |
| 18489 | 11:17:07 | `…/c2c-tbuild2/target/debug/coagent relay --listen 127.0.0.1:7443 --allow-non-loopback --status-secs 60 --identity-file /private/tmp/c2c-treh2/relay.id` | 11:22:54, ps read + Ctrl-C in the same command (step 25); gone |
| 18781 | 11:17:18 | `…/coagentd --data-dir /private/tmp/c2c-treh2/h --gate --workspace … --exclude <ws>/secret/** --gate-dir … --audit --idle-exit-secs 86400 --relay-url wss://127.0.0.1:7443/v1 --relay-pin sha256:9aebf3ed…` | 11:22:47, ps read + Ctrl-C (step 23); gone |
| 19458 | 11:17:37 | `…/coagentd --data-dir /private/tmp/c2c-treh2/g --idle-exit-secs 86400` (stand-in guest) | 11:22:41, ps read + Ctrl-C (step 21 stand-in); gone |
| 22228 | 11:18:53 | `…/coagentd watch --data-dir /private/tmp/c2c-treh2/h` | ended by itself at the host's stop (step 24); gone |
| 24291 | 11:19:48 | `claude --model claude-haiku-5-5 --plugin-dir /private/tmp/c2c-treh2/plugin-h` (model run 1) | 11:21:52, `ps -o pid,lstart,command -p 24291` read in the same command, then Ctrl-C twice (step 22); gone |
| 24877 | 11:20:04 (ppid 24291) | `…/coagent-mcp --data-dir /private/tmp/c2c-treh2/h` | ended with 24291; `pgrep -lf 'coagent-mcp\|coagent-hook'` empty (rc 1) |

(The `coagent-hook` processes are one-shot children of Claude Code, one per hook event; none was running at any read.) The two `ctl`/`join_g.sh` calls and `coagentd ctl` calls are one-shot clients, not recorded.

**End reads (11:22:56):** `pgrep -lf coagentd`: only another lane's (pids 50992, 51000, 51046, 51139, 51188, 51195, 51317, 51410, 51425, 51445, 51479, all `/private/tmp/gbb-1801ce/targets/head/debug/coagentd …`): **none mine; not touched**. `pgrep -lf 'coagent relay'`: only another lane's (51191, 51196, 51319, 51412, `/private/tmp/gbb-1801ce/…/coagent relay --listen 127.0.0.1:<port> --status-secs 0 --identity-stdin`): none mine. `pgrep -lf 'claude --model'`: empty (rc 1).

## C. Written (evidence folder `coagent/5_Project_History/2026-11-T-rehearsal-2/`, new; it did not exist, no STOP Q1)
- `29_T-session-sheet_REHEARSED_2026-11-30.md`: 28's parts 0, 3, 4 whole, each "You should see" from this rehearsal's captures; `BIN=/private/tmp/c2c-tbuild2/target/debug` in every block; L1-L15 re-read at 945087d, L4 and L10 rewritten, new L16; the tag table against 28 at its end.
- Copies: `r.log`, `h.log`, `g.log`, `activity_view_screen.txt` (w4's last screen as text), `checksums_before.txt`, `checksums_after.txt`, `model_runs.txt`, `process_record_ps.txt`, `screens/` (window captures, the two prompts as pasted, the stand-in's answers, the control read, the counts).
- Not copied: `relay.id`, `h/identity.key`, `g/identity.key`, the stick folder's three line files (left in `/private/tmp/c2c-treh2`).
- No WO-T command list (brief 4.C). FOUND-SHEET for 28a's names: the PC steps of 29 name `C:\c2c\woT\start-T.txt`, `C:\c2c\tT\debug\coagentd.exe`, `C:\wdcT\prof\g`, `C:\wdcT\g.log`, `C:\c2c\woT\join.cmd`, `C:\c2c\woT\run-agent.cmd`: each matches 28a (rows 9a, 9c, 9d). No mismatch found.


## FINAL

**(a)** Commit rehearsed **945087df630682d89bba4751ab79371842472471** (= `git ls-remote origin main` at 11:15:37). SHA-256 / bytes: coagentd e65ba48cd34777898e2938bde0413debad478dcb6998c20f127f66e530e9e687 / 24281312 · coagent 83fbac4003a9c2b06bb7e0d3d0faaa0a114eee93a26b413c1a31a1a4fbdf18d4 / 10217376 · coagent-mcp 8515a25531c71cfb15821ac865d7d45cd49a96742235ee59d421df1555143f94 / 3228896 · coagent-hook 7d30890fd02a3f9304da13f163c2197bd36e00dc9603ed173fd27fba98dcaeb3 / 2529712. `claude --version`: **2.1.332 (Claude Code)**: the same version as the gate's plugin-path measurement (`docs/DAEMON.md:869-876`). Model id **claude-haiku-5-5** (read at run time from models_latest.json into `/private/tmp/c2c-treh2/model.txt`). `model_runs.txt`: **1 line**: `2026-11-30 11:19:47 run 1 model claude-haiku-5-5 purpose: T-REHEARSAL-2 run 1, sheet steps 10, 11, 13, 14, 15 and 22 in one interactive session at 945087d`. Runs 2 and 3 not used. `CLAUDE_CONFIG_DIR`: set; last component `.claude`.

**(b)** The per-step table (section B): 25 rows, each tagged against the 2026-11-29 sheet. MAC steps (20): MATCH 14 (2, 3, 5, 8, 9, 11, 17, 18, 19, 20, 22, 23, 24, 25), DIFFERENT 5 (1, 10, 13, 14, 15), NOT REHEARSED 1 (6). PC steps (5): MATCH with a Mac stand-in 2 (4, 7), NOT REHEARSED 3 (12, 16, 21). All: **MATCH 16, DIFFERENT 5, NOT REHEARSED 4**.
Section 8's "can change" and "unknown" steps, what was seen:
- **13 (wait, two sends):** the read was RELEASED at 945087d on Claude Code 2.1.332 via the plugin path (h.log `handed out 1 message(s) to the agent …`; no `gate_missing`, no `gate: a Wait call … without a witnessed tool call`). Both sends went out. The question texts for wait and send are word for word those of 2026-11-29 (ids aside); one more question came first: `ToolSearch`.
- **14 (activity view):** numbering changed: `#1` is the ToolSearch decision; four entries after step 13. Entry texts otherwise as on 2026-11-29.
- **15 (second wait):** RELEASED (one question; h.log `handed out 1 message(s)`); activity `#5`.
- **22 (leave Claude):** two Ctrl-C ended the session (`Resume this session with: …`); `/exit` not needed.
- **10 (Claude start, "unknown" for Claude Code's screens):** no Chrome question, no auto-mode notice, an "Ultra plan … API credits" notice.
- L14, L15 ("unknown"): written from what step 10 showed (sheet L14, L15).

**(c)** Listeners before (section A) and after (section B "Listeners"): no listener of mine off 127.0.0.1 at any read; mine only `127.0.0.1:7443` while running; nothing on 7443 after step 25. Process record with each stop: section B. The three `pgrep` reads at the end (11:22:56): `coagentd` and `coagent relay`: only another lane's processes (`/private/tmp/gbb-1801ce/…`, listed in section B), none mine, none touched; `claude --model`: empty (rc 1).

**(d)** Checksum diff: **empty** (rc 0).

**(e)** Evidence folder listing: at the end of this file. Secret scan (`/private/tmp/c2c-tbuild2/scan/scan.py`, `python3 -I -B`, values never printed) of every file in the evidence folder (60 files) and of this STATUS file, with patterns from the three invitation line files (`c2c-line.txt`, `c2c-line-old.txt`, `c2c-line-old2.txt`), `h/identity.key`, `g/identity.key` and `relay.id`: for each line file the first 12 characters after the fixed words `coagent join ` and the first 12 characters whole; every 20+ character token of each file; every 16-byte window (with more than 4 distinct bytes) of each file: 1770 patterns, **0 hits**. Planted control in scratch copies (`/private/tmp/c2c-tbuild2/scan/ctl/`, never in the folder): 12 characters of a line's secret part appended to a copy of h.log → found (first-12 check); 20 characters from a line's middle appended to a copy of g.log → found (5 windows); 16 bytes of `h/identity.key` appended to a copy of r.log → found (1 window); an unaltered copy of h.log → 0. (Both planted line parts match all three line files: those parts are common to every line this relay made.) The scan was re-run after this section was written (result below the listing).

**(f)**
**FOUND** (product; for the coordinator to file):
- F1. In step 13 Claude Code 2.1.332 called `ToolSearch` before the coagent tools, and the gate ASKED about it (`coagent asks: ToolSearch (Other, T2)`; `known.rs:71` lists `ToolSearch` with lowest tier T2), adding a question and an activity entry the 2026-11-29 run did not have. Model behaviour decides whether it comes; the owner's question count is not fixed. Evidence `screens/screen_13_q1.txt`, `screen_14_w4.txt`. (The gate lane saw the same on 2026-11-30, STATUS_GATE_BIND.md:260.)
- F2. As on 2026-11-29 (28b F1): the product's own `wait` is "a tool the gate has not been taught: it asks every time, on a red card" (`known.rs:60-61` list share and send only; DAEMON.md:1104 records the ruling not to add `inbox_read`/`wait`). Step 13 Q2, step 15. Evidence `screen_13_q2.txt`, `screen_15_q1.txt`.
- F3. As on 2026-11-29 (28b F2): each gate question is offered by Claude Code with `2. Yes, and don't ask again for …` (also for `ToolSearch`). What choosing 2 does was not tried. Evidence `screen_13_q1.txt`-`q4`, `screen_15_q1.txt`.
- F4. As on 2026-11-29 (28b F4): the activity view and Claude Code's screen show outgoing text as typed, address included; only the audit log blanks it. Not a defect by the docs read. Evidence `screen_14_w4.txt`.
- No refusal of the agent's reads at 945087d (no STOP Q5).

**FOUND-SHEET** (errors in the 2026-11-29 sheet, corrected in 29):
- Step 1: the file's first line is `<number> relay listening on …`, not `coagent relay: HOSTING A RELAY …` (also so in 28b's own r.log).
- Step 10: the Chrome question and the auto-mode notice are not fixed parts of the start; the notice shown depends on the sign-in folder and the day.
- Step 13 / part 0 / part 4 item 3: "three questions", "No question named `ToolSearch`", "four questions": the count can differ by one (four in step 13 here).
- Step 13: the agent's wording ("A message arrived. Sending the reply to it now."; "CoAgent marked it as untrusted") is model output and changed; the sheet now quotes this run's words and says they vary.
- Step 14: "three entries" → four (with ToolSearch); step 15: `#4` → `#5`; `Type: chat.msg` → the agent wrote `Type: chat`.
- L4 (needed the call-binding sentence), L6 (`ipc.rs:32-46` → `:34-48`), L5 (`DAEMON.md:854-862` → `:878-886`), L8 (`:985-988` → `:1009-1012`), L9 (`:863-866` → `:887-888`), L10 (stale: `audit-email-4` wording; "glued to a web link: not tried" is now a coded case, read not seen), L14 (four → five questions; the notice), L15 (Chrome question not shown this time).
- `BIN=/private/tmp/c2c-tbuild/…` → `/private/tmp/c2c-tbuild2/…` in every block (the build of this rehearsal).
- 28a names vs 29's PC steps: no mismatch.

**UNVERIFIED** (in 29, not seen in this rehearsal): every PC step and PC text (4's PC lines and helper "PC ready", 12, 16 "PC agent finished", 21 "Ctrl-C received; stopping"); step 6 (eject), the stick's volume name and a FAT stick's file modes; the home-network listen, its address, the relay's words off loopback and any macOS dialog; the failure branches of steps 2 (STOP), 3 (cannot connect), 7 (invite_refused), 8 (still False after a minute; `audit: unavailable`), 9 (`the gate is off`), 11 (not listed), 13 (daemon unreachable; 5-minute empty wait; a `gate_missing` refusal), 19 (`not sealed`); `"ended":true` of the `end` block; the Chrome and sign-in questions in the owner's sign-in folder and the owner's `/mcp` list; option 2 of any question; auto mode's effect on allowed calls; the Ctrl-O block after step 15; `/exit` after two Ctrl-C (another lane's record only); the 10-minute lifetime of the line; L1 and L2 refusals (read, not run); L9's `store.rs`, L11 and C-3/C-4 (census, not re-read); L10's colon, `.git` and glued-link forms (read, not tried); L16's "a program that learns a call's id can still read" (read, not tried) and any Claude Code version other than 2.1.332; the PC's timing.

**NOT DONE:** nothing in the closed list was skipped. Lapses, recorded: (1) my first shell command began with a no-op `cd` into the session's working folder (top of this file); (2) step 5-4's first paste used a copy of the block that my own `echo` had altered: redone exactly (section B SLIP). Every process I started was recorded from `ps` while it ran and stopped by its pid with its command line re-read in the same command (the watch window and `coagent-mcp` ended with their parents).

**STOPs:** none.

**Step 13: questions = 4; one named `ToolSearch` (the first).** **Step 22: the session ended on two Ctrl-C** (`Resume this session with:` + the `--resume` line); `/exit` was not needed.

NOT MINE, untouched: the PC and its helper; mail; the owner's session and `/private/tmp/c2c-t` (not made); `coagent/2_Project_Files` (only read verbs: `ls-remote`, and `git clone` FROM it into scratch) and every worktree (GATE-BIND-B not read or touched); another lane's processes under `/private/tmp/gbb-1801ce` (listed, not touched); the first rehearsal's `c2c-tbuild`/`c2c-treh` and evidence (not read beyond the 28/28b copies in the coordinator's folder); the gate lane's `c2c-gbm*`; `BACKLOG.md`; `CLARIFICATIONS.md`; `/Volumes/Laptop-DEV/FRIDAY/` (read only). Scratch left in place: `/private/tmp/c2c-tbuild2` (clone, target, helpers, scan, `model_runs.txt`), `/private/tmp/c2c-treh2` (root; holds the secret files). Nothing moved to quarantine (the one set-aside file, `c2c-line-old2.txt`, was renamed inside the scratch stick folder, as step 5's own branch does).

Evidence folder listing (2026-11-30 11:29:07):
```
total 136
drwxr-xr-x@  12 kamilkreiser  staff    384 30 Nov 11:26 .
drwxr-xr-x@ 127 kamilkreiser  staff   4064 30 Nov 11:29 ..
-rw-r--r--@   1 kamilkreiser  staff  34403 30 Nov 11:26 29_T-session-sheet_REHEARSED_2026-11-30.md
-rw-r--r--@   1 kamilkreiser  staff   3320 30 Nov 11:24 activity_view_screen.txt
-rw-r--r--@   1 kamilkreiser  staff    372 30 Nov 11:24 checksums_after.txt
-rw-r--r--@   1 kamilkreiser  staff    372 30 Nov 11:24 checksums_before.txt
-rw-r--r--@   1 kamilkreiser  staff    951 30 Nov 11:24 g.log
-rw-r--r--@   1 kamilkreiser  staff   1511 30 Nov 11:24 h.log
-rw-r--r--@   1 kamilkreiser  staff    155 30 Nov 11:24 model_runs.txt
-rw-r--r--@   1 kamilkreiser  staff   1500 30 Nov 11:24 process_record_ps.txt
-rw-r--r--@   1 kamilkreiser  staff   2910 30 Nov 11:24 r.log
drwx------@  53 kamilkreiser  staff   1696 30 Nov 11:24 screens

<evidence>/screens:
total 464
drwx------@ 53 kamilkreiser  staff  1696 30 Nov 11:24 .
drwxr-xr-x@ 12 kamilkreiser  staff   384 30 Nov 11:26 ..
-rw-r--r--@  1 kamilkreiser  staff   425 30 Nov 11:24 after_counts.txt
-rw-r--r--@  1 kamilkreiser  staff   126 30 Nov 11:24 control_inbox_read_gated.txt
-rw-r--r--@  1 kamilkreiser  staff   452 30 Nov 11:24 screen_01_w1.txt
-rw-r--r--@  1 kamilkreiser  staff   638 30 Nov 11:24 screen_02_w2.txt
-rw-r--r--@  1 kamilkreiser  staff   490 30 Nov 11:24 screen_03_w3.txt
-rw-r--r--@  1 kamilkreiser  staff   215 30 Nov 11:24 screen_04_wg.txt
-rw-r--r--@  1 kamilkreiser  staff   775 30 Nov 11:24 screen_05_0.txt
-rw-r--r--@  1 kamilkreiser  staff   767 30 Nov 11:24 screen_05_1.txt
-rw-r--r--@  1 kamilkreiser  staff   802 30 Nov 11:24 screen_05_2.txt
-rw-r--r--@  1 kamilkreiser  staff   792 30 Nov 11:24 screen_05_3.txt
-rw-r--r--@  1 kamilkreiser  staff   782 30 Nov 11:24 screen_05_4.txt
-rw-r--r--@  1 kamilkreiser  staff   767 30 Nov 11:24 screen_05_4b.txt
-rw-r--r--@  1 kamilkreiser  staff   292 30 Nov 11:24 screen_05_end.txt
-rw-r--r--@  1 kamilkreiser  staff   292 30 Nov 11:24 screen_05_end2.txt
-rw-r--r--@  1 kamilkreiser  staff   218 30 Nov 11:24 screen_07_join.txt
-rw-r--r--@  1 kamilkreiser  staff   493 30 Nov 11:24 screen_08_after5s.txt
-rw-r--r--@  1 kamilkreiser  staff   494 30 Nov 11:24 screen_08_at_once.txt
-rw-r--r--@  1 kamilkreiser  staff   503 30 Nov 11:24 screen_09_w4.txt
-rw-r--r--@  1 kamilkreiser  staff  1221 30 Nov 11:24 screen_10_start.txt
-rw-r--r--@  1 kamilkreiser  staff  1221 30 Nov 11:24 screen_10a_trust.txt
-rw-r--r--@  1 kamilkreiser  staff  1531 30 Nov 11:24 screen_10b_after_trust.txt
-rw-r--r--@  1 kamilkreiser  staff  1798 30 Nov 11:24 screen_11_mcp.txt
-rw-r--r--@  1 kamilkreiser  staff  5419 30 Nov 11:24 screen_13_end.txt
-rw-r--r--@  1 kamilkreiser  staff  6302 30 Nov 11:24 screen_13_expanded.txt
-rw-r--r--@  1 kamilkreiser  staff  4815 30 Nov 11:24 screen_13_q1_full.txt
-rw-r--r--@  1 kamilkreiser  staff  3697 30 Nov 11:24 screen_13_q1.txt
-rw-r--r--@  1 kamilkreiser  staff  3961 30 Nov 11:24 screen_13_q2.txt
-rw-r--r--@  1 kamilkreiser  staff  4583 30 Nov 11:24 screen_13_q3.txt
-rw-r--r--@  1 kamilkreiser  staff  4678 30 Nov 11:24 screen_13_q4.txt
-rw-r--r--@  1 kamilkreiser  staff  2691 30 Nov 11:24 screen_14_w4.txt
-rw-r--r--@  1 kamilkreiser  staff  6713 30 Nov 11:24 screen_15_end.txt
-rw-r--r--@  1 kamilkreiser  staff  5372 30 Nov 11:24 screen_15_q1.txt
-rw-r--r--@  1 kamilkreiser  staff  3227 30 Nov 11:24 screen_15_w4.txt
-rw-r--r--@  1 kamilkreiser  staff   487 30 Nov 11:24 screen_17.txt
-rw-r--r--@  1 kamilkreiser  staff  1191 30 Nov 11:24 screen_18_controls.txt
-rw-r--r--@  1 kamilkreiser  staff   323 30 Nov 11:24 screen_18.txt
-rw-r--r--@  1 kamilkreiser  staff   467 30 Nov 11:24 screen_19.txt
-rw-r--r--@  1 kamilkreiser  staff  1047 30 Nov 11:24 screen_20_controls.txt
-rw-r--r--@  1 kamilkreiser  staff   387 30 Nov 11:24 screen_20.txt
-rw-r--r--@  1 kamilkreiser  staff   445 30 Nov 11:24 screen_21_wg.txt
-rw-r--r--@  1 kamilkreiser  staff   510 30 Nov 11:24 screen_22_after_ctrlc.txt
-rw-r--r--@  1 kamilkreiser  staff   868 30 Nov 11:24 screen_23_w2.txt
-rw-r--r--@  1 kamilkreiser  staff  3320 30 Nov 11:24 screen_24_w4.txt
-rw-r--r--@  1 kamilkreiser  staff   683 30 Nov 11:24 screen_25_w1.txt
-rw-r--r--@  1 kamilkreiser  staff   510 30 Nov 11:24 screen_claude_final.txt
-rw-r--r--@  1 kamilkreiser  staff    49 30 Nov 11:24 standin_ack.txt
-rw-r--r--@  1 kamilkreiser  staff   736 30 Nov 11:24 standin_inbox_read.json
-rw-r--r--@  1 kamilkreiser  staff   101 30 Nov 11:24 standin_send_c2t1.txt
-rw-r--r--@  1 kamilkreiser  staff   101 30 Nov 11:24 standin_send_c2t4.txt
-rw-r--r--@  1 kamilkreiser  staff   364 30 Nov 11:24 step13_prompt_as_pasted.txt
-rw-r--r--@  1 kamilkreiser  staff    95 30 Nov 11:24 step15_prompt_as_pasted.txt
```

Secret scan re-run 2026-11-30 11:29:07 on the evidence folder (60 files) and this STATUS file, after everything above was written: `HIT /Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_T_REHEARSAL_2.md {'c2c-line.txt:first12-whole': 1, 'c2c-line-old.txt:first12-whole': 1, 'c2c-line-old2.txt:first12-whole': 1}
patterns 1770 targets 61 hits 3`.

The 3 hits are explained, not secrets: they are the "first 12 characters whole" pattern of each line file, which is exactly the fixed words `coagent join` (checked by program: `b[:12]==b"coagent join"` True for all three files), and they hit once, at line 128 of this file, in the sentence of (e) that names those fixed words. The patterns from the lines' secret parts, their tokens and every 16-byte window of every secret file: 0 hits. Evidence folder alone: 0 hits.

READY T-REHEARSAL-2

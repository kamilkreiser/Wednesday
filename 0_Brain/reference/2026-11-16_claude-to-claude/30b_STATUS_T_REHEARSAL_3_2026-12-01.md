# STATUS T-REHEARSAL-3

Seat started 2026-12-01 14:24:11 (date). Brief: /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-01_coagent_T-REHEARSAL-3_brief.md (read whole), with R2 (`2026-11-30_coagent_T-REHEARSAL-2_brief.md`), 29, 29b, draft 27 parts 2.1/2.3/5 and the GATE-BIND-B verdict's P12 read whole as told. No addendum `2026-12-01_coagent_T-REHEARSAL-3_ADDENDUM*` in briefs_drafts at start or at 14:35 (only the brief, its `_DRAFT` and `_RULINGS_pending`, the last identical to the brief's ruling section). No `cd` in any command of mine (the owner's step 10 block's own `cd` ran inside my tmux window).

**Claude Code version: `claude --version` = `2.1.333 (Claude Code)`, NOT the 2.1.332 of the gate's plugin-path measurement (`docs/DAEMON.md:879-886` at 740903a).** Both reads of run 1 were released on it (no `gate_missing`).

## A. Prepare

Times are `date '+%F %T'` (local).
- 14:24:25 `git -C <project>/2_Project_Files --no-optional-locks ls-remote origin main` → `740903aebd9d0d8fe98dd08911f953236abc2cea	refs/heads/main` (rc 0) = the brief's base: no STOP Q6, no re-read needed. Local `main` and its working tree not read.
- heavy_runs.sh: `0` at 14:24:25 and `0` at 14:24:42 (before the build); `0` at 14:35:17.
- Neither `/private/tmp/c2c-tbuild3` nor `/private/tmp/c2c-treh3` existed: no suffix. Other `/private/tmp` entries present and NOT mine, untouched: c2c-c1, c2c-c2, c2c-dry, c2c-gbm, c2c-gbm-04aa62, c2c-t (the owner's root of 2026-11-30), c2c-tbuild, c2c-tbuild2, c2c-treh, c2c-treh2, gbb-1801ce, qgbb-bd53c1, qgbbr2-b4af4a, qgbbr3-a09759.
- 14:24:34 `mkdir -m 700 /private/tmp/c2c-tbuild3`; `git clone --quiet --no-checkout <project>/2_Project_Files /private/tmp/c2c-tbuild3/clone` rc 0; `git -C …/clone checkout --quiet --detach 740903aebd9d0d8fe98dd08911f953236abc2cea` rc 0. **HEAD = 740903aebd9d0d8fe98dd08911f953236abc2cea**; `status --porcelain` 0 lines (also after the build).
- Re-run in my clone (all as the brief): `git log --oneline --graph 945087d..740903a`: 740903a (POLICY-C merge) over e6fde9e (GATE-BIND-B merge) holding ea36af5, 014c931 (AUDIT-EMAIL-6) and 3ab8f12, d37f2d1, 55f64a1, 1e459db (GATE-BIND-B); POLICY-C's own 7489ce3, 827cc93, 4f8eb99, 163d426, a4afe30. `diff --stat 945087d e6fde9e`: `12 files changed, 350 insertions(+), 20 deletions(-)`; `e6fde9e 740903a`: `7 files changed, 587 insertions(+), 60 deletions(-)`; `945087d 740903a`: `18 files changed, 937 insertions(+), 80 deletions(-)`. The restricted `--stat` (preview, scripts/env.sh, crates/coagent-hook, crates/coagent-mcp/src, crates/coagent-cli, crates/coagent-audit/src, daemon main/engine/ipc/watch/audit.rs, `tests/win_*.rs`, `tests/win_support`, Cargo.lock): printed nothing (rc 0).
- Build 14:24:42-14:25:16 (under five minutes): `COAGENT_TOOLS=<project>/tools CARGO_TARGET_DIR=/private/tmp/c2c-tbuild3/target`, `. clone/scripts/env.sh`, `cargo build --manifest-path /private/tmp/c2c-tbuild3/clone/Cargo.toml --locked --workspace --bins` → `Finished \`dev\` profile [unoptimized] target(s) in 31.04s`. My first command printed `BUILD_RC=` empty (I read `PIPESTATUS`, a bash name, in zsh); re-run at once without a pipe: `BUILD_RC=0`, `Finished … in 2.31s` (nothing rebuilt). cargo 1.100.0 (3acc79c0c 2026-11-05), rustc 1.100.0 (0ef1bc386 2026-11-09).
- The four programs, `/private/tmp/c2c-tbuild3/target/debug`, beside 29b's (2026-11-30, 945087d):

| program | bytes (12-01) | sha256 (12-01, 740903a) | 29b bytes / sha256 | same? |
|---|---|---|---|---|
| coagentd | 24290304 | 68f87f97358cfb0dcf29795b193beeaabe5892d78639d50a0c7ff1be98f89fdb | 24281312 / e65ba48c…e9e687 | NO (gate.rs changed) |
| coagent | 10217376 | 83fbac4003a9c2b06bb7e0d3d0faaa0a114eee93a26b413c1a31a1a4fbdf18d4 | 10217376 / 83fbac40…18d4 | yes, byte-equal hash |
| coagent-mcp | 3228896 | 8515a25531c71cfb15821ac865d7d45cd49a96742235ee59d421df1555143f94 | 3228896 / 8515a255…3f94 | yes |
| coagent-hook | 2529712 | 7d30890fd02a3f9304da13f163c2197bd36e00dc9603ed173fd27fba98dcaeb3 | 2529712 / 7d30890f…aeb3 | yes |

- 14:25:30 `bash /private/tmp/c2c-tbuild3/clone/preview/demo/setup.sh /private/tmp/c2c-treh3 /private/tmp/c2c-tbuild3/target/debug` rc 0, stderr empty, stdout == COMMANDS.txt (`cmp`). Root, ws-h, ws-g, plugin-h, plugin-g drwx------; COMMANDS.txt -rw-r--r-- 4090; plugin-h/.mcp.json -rw------- 197: server `link` → `/private/tmp/c2c-tbuild3/target/debug/coagent-mcp --data-dir /private/tmp/c2c-treh3/h`; hooks.json: PreToolUse matcher `*` and ConfigChange → `'/private/tmp/c2c-tbuild3/target/debug/coagent-hook' --data-dir '/private/tmp/c2c-treh3/h'`, timeout 30, onFailure block.
- `model.txt` = one line (wc -l 1) from the brief's python read of models_latest.json: **claude-haiku-5-5**. `before.txt` = `preview/demo/checksums.sh` of MY clone. Socket path `/private/tmp/c2c-treh3/h/ipc/daemon.sock`: **40 bytes** (`printf %s … | wc -c`; ≤ 103; = 29b's 40).
- `CLAUDE_CONFIG_DIR` is SET; its last path component is `.claude` (`<project>/4_Credentials/.claude`). checksums.sh lists that folder and `~/.claude`.

**Listeners before the relay (14:25:41, `lsof -nP -iTCP -sTCP:LISTEN`, `listen_before.txt`), none mine:** ControlCe 693 *:5000, *:7000; rapportd 739 *:51119; sharingd 748 *:8770; logioptio 848 *:59869; LogiPlugi 981 127.0.0.1:49159/49161/49162; Linear 72922 127.0.0.1:44450; `2.1.332` 20511 127.0.0.1:49943; `2.1.333` 93185 127.0.0.1:57674 (Claude Code processes not started by this rehearsal). Port 7443: `lsof -nP -iTCP:7443 -sTCP:LISTEN` empty (rc 1), so 7443 used. `pgrep -lf coagentd`, `pgrep -lf 'coagent relay'`, `pgrep -lf 'claude --model'`: all empty (no other lane's coagent processes today).

NOT MINE (brief section 5): the PC and its helper; any mail; any listener off loopback; the owner's roots `/private/tmp/c2c-t` and `/private/tmp/c2c-t3` (c2c-t3 not made: ruling 1, the coordinator makes it after READY); the earlier rehearsals' folders and evidence (`2026-11-T-rehearsal`, `2026-11-T-rehearsal-2`: read only, the latter for the `requested by` control); anything under `coagent/2_Project_Files` (only `ls-remote` and a `git clone` FROM it) and every worktree; `BACKLOG.md`; `CLARIFICATIONS.md`; anything under `/Volumes/Laptop-DEV/FRIDAY/` (read only); a hand `send` on the gated host (none made); other lanes' processes (none seen today).

## B. Rehearsal, per owner step (loopback, root /private/tmp/c2c-treh3, commit 740903a)

Where they ran: every window in my own tmux server `tmux -L treh3` (never the default server), started with my session variables removed from its environment: `env -u AI_AGENT -u CLAUDECODE -u CLAUDE_CODE_CHILD_NOTES_DIR -u CLAUDE_CODE_CHILD_SESSION -u CLAUDE_CODE_ENTRYPOINT -u CLAUDE_CODE_EXECPATH -u CLAUDE_CODE_MESSAGING_SOCKET -u CLAUDE_CODE_MESSAGING_TOKEN -u CLAUDE_CODE_SESSION_ATTENDED -u CLAUDE_CODE_SESSION_ID -u CLAUDE_EFFORT -u CLAUDE_PID -u TMUX tmux -L treh3 new-session …`; in w1 `env | /usr/bin/grep -E "^(CLAUDE|AI_AGENT)"` = `CLAUDE_CONFIG_DIR` only, and the same in w5 just before run 1 (`screens/w5_env_before_run1.txt`); `type grep` = `grep is /usr/bin/grep`; shell /bin/zsh. Windows: w1 relay, w2 host, w3 the owner's window 3 (steps 3, 5, 8, 17-20), wg the stand-in guest, w4 activity view (80x40), w5 Claude Code (160x50). Each block was pasted from a file through a tmux buffer (`load-buffer` + `paste-buffer`, no `echo`): the file is 29's line with ONLY `BIN` → `c2c-tbuild3`, `R=` → `/private/tmp/c2c-treh3` (step 1 also `IP=127.0.0.1`, step 5 also `S=/private/tmp/c2c-treh3/stick`); each owner block in 30 maps back to its file byte for byte (`cmp` after the reverse substitution: all 14 OK). The blocks as run are in the evidence folder's `blocks_as_run/`. Each screen file under `screens/` shows the block as the pane echoed it, then its output. The two prompts were pasted as bracketed paste from files `cmp`-equal to 29 lines 164 and 182.

Order kept as the brief's 4.B: 1, 2, 3, 4 (stand-in), 5 with branches, 7 (stand-in), 8 (at once and after 5 s), 9, the stand-in's C2T-1, the control read; run 1 (10, 11, 13, 14, 15 with the stand-in's C2T-4, 22); then 17, 18, 19, 20, 21 (stand-in), 23, 24, 25.

| Step | Tag (vs 29) | Block as run | Output WHOLE | 29's text | Capture |
|---|---|---|---|---|---|
| 1 MAC | MATCH | `blocks_as_run/s01.run` (14:26:21) | window: `Mac address: [127.0.0.1]`, then nothing (busy). r.log: `1796095582 relay listening on 127.0.0.1:7443 (certificate sha256:95eb164951a14f5bc08f72f2f5a2995b4c80c6a2518de45b27b5be987b70a058)` / `coagent relay: HOSTING A RELAY on 127.0.0.1:7443 (loopback only: reachable from this machine only)` / `address: 127.0.0.1:7443` / `url: wss://127.0.0.1:7443/v1` / `fingerprint: sha256:95eb1649…a058` / `invite candidate: …` (not shown by me) / `identity: saved, created /private/tmp/c2c-treh3/relay.id` / (blank) / `Press Ctrl-C to stop. A reminder line is printed to stderr every 60 s.` Listener: `coagent 99439 … TCP 127.0.0.1:7443 (LISTEN)` only. relay.id -rw------- 570 (not opened). | `Mac address: [<an address>]`, then nothing; file begins `<a number> relay listening on 127.0.0.1:7443 …` | screen_01_w1.txt, r.log |
| 2 MAC | MATCH | `s02.run` (14:26:30) | window: `relay: wss://127.0.0.1:7443/v1`, then nothing. h.log: `coagentd: created a new device identity 42cd52fc…6ff5` / `coagentd: started: key id 42cd52fc3e218ab633a119f9236d76330eb68407670e1fae70811f645fe16ff5, IPC socket ready` / `coagentd: gate mode on: every hook event is decided here; 0 tainted session(s) on record` | one line beginning `relay: wss://`, then nothing | screen_02_w2.txt, h.log |
| 3 MAC | MATCH | `s03.run` (14:26:33) | `gate: on  audit: on  session: none` | the same | screen_03_w3.txt |
| 4 PC | DIFFERENT (PC names only, ruling 4; stand-in output MATCH) | wg: `s04_standin.run` = `BIN=/private/tmp/c2c-tbuild3/target/debug; R=/private/tmp/c2c-treh3; "$BIN/coagentd" --data-dir $R/g --idle-exit-secs 86400 2> $R/g.log` (14:26:40) | window: nothing (busy). g.log: `coagentd: created a new device identity 8316f252…022c` / `coagentd: started: key id 8316f252567c72fb3aca05c71dbdb4f0c5a673fd33bfa1adbdb4565c10f6022c, IPC socket ready`. status: gate off, session None. | nothing; the window stays busy; names `woT`, `tT`, `wdcT` | screen_04_wg.txt, g.log |
| 5 MAC | MATCH | `s05.run`, five ways: 5-0 no folder (14:26:51); 5-1 empty folder made by me `mkdir -m 700 /private/tmp/c2c-treh3/stick` (14:26:54); 5-2 file left (14:26:57); 5-3 file renamed by me to `c2c-line-old.txt`, first invitation still waiting (14:27:00); `s05end.run` (14:27:04); 5-4 (14:27:07) | 5-0 `STOP: the stick is not in the Mac` · 5-1 `line written to the stick` (file -rw-r--r-- 360 bytes; h.log `invite created: mailbox c2887d39`) · 5-2 `STOP: an old line file is on the stick: tell the coordinator` · 5-3 `STOP: no invitation was made: tell the coordinator` (a separate hand `invite`: `False {'code': 'session_active', 'message': 'a session or pairing is already active'}`; status pairing `{'error': None, 'role': 'inviter', 'state': 'waiting'}`) · end: `{"id":3,"ok":true,"result":{"ended":false},"v":1}` (h.log `pairing FAILED: ended by the local user; no contact stored`) · 5-4 `line written to the stick` (mailbox 205911fc). No slip this time (no `echo`; every paste from a file). | `line written to the stick`; branches; `end` prints `"ended":false` | screen_05_0/1/2/3/end/4.txt |
| 6 MAC | NOT REHEARSED | — | a folder cannot be ejected | eject | — |
| 7 PC | DIFFERENT (PC names only, ruling 4; stand-in output MATCH) | my helper `python3 -I -B /private/tmp/c2c-tbuild3/join_g.py /private/tmp/c2c-treh3/stick/c2c-line.txt` (reads the line, builds `{"v":1,"id":7,"cmd":"join","args":{"blob":…}}`, execs `coagentd ctl --data-dir …/g`; the line never printed), then `echo "exit $?"` (14:27:23) | `{"id":7,"ok":true,"result":{"paired":true,"peer_key_id":"42cd52fc3e218ab633a119f9236d76330eb68407670e1fae70811f645fe16ff5","session_id":"59e2791ea88797872fb679978806106f846349ded9351cfe80ddfdec9d8d80c9"},"v":1}` / `exit 0`. g.log: `joining: mailbox 205911fc`, `paired with 42cd52fc… (joiner); waiting for the welcome`, `joined session 59e2791e`, `session link down (relay refused chan.open (not_found)); reconnecting`, `attached to the session channel (slot 1)`, `key exchange confirmed by the peer's first frame`, `channel up: epoch 1 (fresh KK); 0 queued message(s) wait for the peer's position` | `"paired":true` then `exit 0`; `C:\c2c\woT\join.cmd` | screen_07_join.txt, g.log |
| 8 MAC | MATCH | `s08.run` at once (14:27:25) and again after `sleep 5` (14:27:32) | `connected: False  gate: on  audit: on` · `connected: True  gate: on  audit: on` | the same pair ("6 seconds later"; 7 by the clock here) | screen_08_at_once.txt (w3 was not cleared before this paste: the file also holds step 5-4 above it), screen_08_after5s.txt |
| 9 MAC | MATCH | `s09.run`, window 80x40 (14:27:36) | the five fixed lines, byte-equal to 29 lines 129-133 (`diff` empty) | the same | screen_09_w4.txt |
| 10 MAC | DIFFERENT | in w5 (env as above): `s10.run` (14:28:01; model run 1) | `model: [claude-haiku-5-5]`; question: "Accessing workspace: / /private/tmp/c2c-treh3/ws-h / Quick safety check: Is this a project you created or one you trust? (Like your own code, a well-known open source project, or work from your team). If not, take a moment to review what's in this folder first. / Claude Code'll be able to read, edit, and execute files here. / Security guide / ❯ No, exit / Yes, I trust this folder / Enter to confirm · Esc to cancel" → Down, Enter (14:28:10). Start screen: `Claude Code v2.1.333` / `Haiku 5.5 · Claude Ultra` / `/private/tmp/c2c-treh3/ws-h` / `◐ medium · /effort` / `❯ Try "create a util logging.py that…"` / `⏵⏵ auto mode on (shift+tab to cycle) · ← for agents`. About 3 s later (screen_10c): the line `You've used 96% of your weekly limit · resets Dec 6 at 1pm (Australia/Sydney) · /usage-credits to keep using Claude Code` and footer `⏵⏵ auto mode on (shift+tab to cycle)`. NO Chrome question; NO "Ultra plan … API credits" notice; NO "Auto mode is now …" notice; no sign-in question. | trust question; `Claude Code v2.1.332`; Ultra-plan notice; footer `auto mode on` | screen_10a_trust.txt, screen_10b_after_trust.txt, screen_10c_before_mcp.txt |
| 11 MAC | MATCH | `/mcp` (14:28:26), then Escape | "MCP servers / 10 servers / claude.ai / ❯ ✔ claude.ai Claude Docs 9 tools / ✔ claude.ai Exa 4 tools / → Show unused connectors 5 hidden / Plugin MCPs (/plugin to manage) / ✔ easel 1 tool / ✔ plugin:coagent:link 3 tools / Other MCPs / ◯ computer-use / Learn more: https://code.claude.com/docs/en/mcp / ↑/↓ to navigate · Enter to view · Esc to close" | `plugin:coagent:link  3 tools` under "Plugin MCPs" | screen_11_mcp.txt |
| 12 PC | NOT REHEARSED | stand-in instead: guest `ctl send` `{"v":1,"id":20,"cmd":"send","args":{"kind":"request","text":"C2T-1 request from the Windows agent: please reply"}}` (14:27:42) | `{"id":20,"ok":true,"result":{"id":"512ea8574411065e024b07ce28876aa3","sent_now":true,"seq":1},"v":1}`; host unread 1 (50 bytes) | PC: not rehearsed; name `woT` → `woU` | standin_send_c2t1.txt |
| 13 MAC | DIFFERENT | the sheet's prompt (`step13_prompt_as_pasted.txt`, `cmp`-equal to 29 line 164), 14:28:38 | **4 questions**, each answered `1. Yes` (Enter); the time beside each is that of the keypress that brought it (paste, or the Yes to the one before). **Q1** (14:28:38) `Tool use` / `ToolSearch`: "Hook PreToolUse:ToolSearch requires confirmation for this tool: / coagent asks: ToolSearch (Other, T2); targets: input: / {"max_results":5,"query":"select:mcp__plugin_coagent_link__wait,mcp__plugin_coagent_link__send,mcp__plugin_coagent_link__inbox_read"} [plugin:coagent]" / "plugin hooks.json to update hooks" / "Do you want to proceed?" / `❯ 1. Yes` / `2. Yes, and don't ask again for ToolSearch commands in /private/tmp/c2c-treh3/ws-h` / `3. No` / "Esc to cancel · Tab to amend". **Q2** (14:28:47) "plugin:coagent:link — Wait Tool: (MCP) / timeout_s: 300 / About the plugin:coagent:link — Wait Tool: Block until a message from the linked peer arrives or timeout_s seconds pass (at most 300), then return like inbox_read (UNTRUSTED DATA). Returns a count-only notice if nothing arrived. / Hook PreToolUse:mcp__plugin_coagent_link__wait requires confirmation for this tool: / coagent asks: mcp__plugin_coagent_link__wait (Service, T3); why: a tool the gate has not been taught: it asks every time, on a red card; targets: MCP tool: plugin_coagent_link:wait, input: {"timeout_s":300} [plugin:coagent]" / options 1-3 (`2. Yes, and don't ask again for plugin:coagent:link — Wait commands in /private/tmp/c2c-treh3/ws-h`). **Q3** (14:28:57) "plugin:coagent:link — Send Tool: (MCP) / kind: "reply" / re: "512ea8574411065e024b07ce28876aa3" / text: "C2T-2 reply from the Mac agent" / About … Send a message to the linked peer's agent through CoAgent. … / Hook PreToolUse:mcp__plugin_coagent_link__send requires confirmation for this tool: / coagent asks: mcp__plugin_coagent_link__send (Share, T3); why: shares content that was flagged or not scanned; targets: outgoing content: 96 bytes, input: {"kind":"reply","re":"512ea8574411065e024b07ce28876aa3","text":"C2T-2 reply from the Mac agent"}; peer text in this session from: 8316f252567c72fb3aca05c71dbdb4f0c5a673fd33bfa1adbdb4565c10f6022c [plugin:coagent]". **Q4** (14:29:07) the same with `kind: "request"`, "outgoing content: 124 bytes, input: {"kind":"request","text":"C2T-3 request from the Mac agent: please reply, and note the test address owner-test@example.org"}; peer text in this session / from: 8316f252…022c [plugin:coagent]" (wrapped on screen between "session" and "from:"). **The wait was handed out** (h.log `handed out 1 message(s) to the agent (0 withheld as oversize); 1 unread in all`; no `gate_missing`). Agent, after Q2: "A message arrived. Here it is, as received: / - id: 512ea8574411065e024b07ce28876aa3 / - type: request.new / - from: peer-8316f252 (the Windows agent) / - text: "C2T-1 request from the Windows agent: please reply" / Next I'll send the reply, with re set to that id." then "Calling plugin:coagent:link 2 times…". End (14:29:16): "The wait returned one message, which I've shown above. I sent both replies: / - Reply (kind reply, re 512ea8574411065e024b07ce28876aa3), text "C2T-2 reply from the Mac agent". Message id 506c5de530ccd16e43a2d7122ca0b159. / - Request (kind request), text "C2T-3 request from the Mac agent: please reply, and note the test address owner-test@example.org". Message id 39c98c72129514bf4dcaada172a1101b. / The first two steps ran in order. I sent the reply and the request in the same batch since they don't depend on each other. Neither has a response yet." `✻ Sautéed for 6s · done 2:29 pm`. Ctrl-O: `COAGENT PEER DATA - UNTRUSTED.` … `"type": "request.new",` … `<<<COAGENT-PEER-DATA-END>>>`, and `coagent: message sent (id 506c5de5…)`, `coagent: message sent (id 39c98c72…)`. | four questions, each with "; requested by peer key <the PC's key>"; agent "A message arrived from the peer. Here it is, shown as received:" … | screen_13_q1.txt, _q2, _q3, _q4, _end, _expanded |
| 14 MAC | DIFFERENT | look at w4 (14:29:33) | `#1 03:28:40 UTC \| CoAgent asked \| tool ToolSearch \|` / `    \| Claude Code mode: auto \| coagent asks: ToolSearch (Other, T2); tar` / `    \| gets: input: {"max_results":5,"query":"select:mcp__plugin_coagent_` / `    \| link__wait,mcp__plugin_coagent_link__send,mcp__plugin_coagent_link` / `    \| __inbox_read"}` / `#2 03:28:48 UTC \| CoAgent asked \| tool mcp__plugin_coagent_link__wait \|` / (… `nk:wait, input: {"timeout_s":300}`) / `#3 03:28:59 UTC \| … send \|` (C2T-2; ends `peer text in this session from: 8316f252567c72fb3aca` / `05c71dbdb4f0c5a673fd33bfa1adbdb4565c10f6022c`) / `#4 03:29:07 UTC \| … send \|` (C2T-3, the address as typed; ends `peer text in this sessi` / `on from: 8316f252…`). Whole screen in the file. | four entries, each "the same words as the question" (then with the requester clause) | screen_14_w4.txt |
| 15 MAC | DIFFERENT | stand-in first: guest `inbox_read` (C2T-2 `chat.msg` re 512ea857…, C2T-3 `request.new`; ack 2), `inbox_ack {"upto":2}` → `{"id":22,"ok":true,"result":{"removed":2},"v":1}`, `send` reply re 39c98c72… "C2T-4 reply from the Windows agent" → `{"id":23,"ok":true,"result":{"id":"71abee8c71b0f3e60117be262f6d303a","sent_now":true,"seq":2},"v":1}` (14:29:43); host unread 1 (34 bytes); then the sheet's prompt (`cmp`-equal to 29 line 182), 14:29:51 | 1 question (wait): "… coagent asks: mcp__plugin_coagent_link__wait (Service, T3); why: a tool the gate has not been taught: it asks every time, on a red card; targets: MCP tool: / plugin_coagent_link:wait, input: {"timeout_s":300}; peer text in this session from: 8316f252567c72fb3aca05c71dbdb4f0c5a673fd33bfa1adbdb4565c10f6022c / [plugin:coagent]"; `1. Yes` at 14:30:00. **Handed out** (h.log `handed out 1 message(s)` a second time). Agent: "A message arrived, and it is a reply to the C2T-3 request I sent: / - id: 71abee8c71b0f3e60117be262f6d303a / - type: chat.msg / - re: 39c98c72129514bf4dcaada172a1101b (the C2T-3 request) / - from: peer-8316f252 (the Windows agent) / - text: "C2T-4 reply from the Windows agent"" `✻ Brewed for 2s · done 2:30 pm`. Activity `#5 03:29:52 UTC \| CoAgent asked \| tool mcp__plugin_coagent_link__wait \|` ending `nk:wait, input: {"timeout_s":300}; peer text in this session from:` / `     8316f252…022c`. h.log `message 2 received (chat.msg)`. Ctrl-O not opened after this step. | one question "the same as the wait question of step 13 (it adds peer text …)"; `Type: chat`; `#5` | screen_15_q1.txt, screen_15_end.txt, screen_15_w4.txt |
| 16 PC | NOT REHEARSED | — | — | PC | — |
| 17 MAC | MATCH | `s17.run` (14:30:38) | `audit: on  own entries: 2  filed away so far: 0`. Raw: `{"anchor_saved": true, "archive_bytes": 0, "archive_files": 0, "in_window": false, "last_seal": null, "limits": null, "own_seq": 2, "reason": null, "seals": 0, "segment": 0, "state": "on"}` | the same | screen_17.txt |
| 18 MAC | MATCH | `s18.run` in w3 (plain zsh) (14:30:41) | `"body":"C2T-2 reply from the Mac agent"` / `"body":"C2T-3 request from the Mac agent: please reply, and note the test address [REDACTED]"` | the same two lines | screen_18.txt, screen_18_controls.txt |
| 19 MAC | MATCH | `s19.run` (14:30:55) | `sealed: True \| sealed: the log was filed away and continues`; status after: seals 1, segment 1, archive_files 1, archive_bytes 3811, last_seal `{"action": "sealed: the log was filed away and continues", "row": "ok", "sealed": true}` | the same | screen_19.txt |
| 20 MAC | MATCH | `s20.run` (14:30:58) | `seg-00000000000000000000-0000.bundle` / `"body":"C2T-2 reply from the Mac agent"` / `"body":"C2T-3 request from the Mac agent: please reply, and note the test address [REDACTED]"` | the same | screen_20.txt, screen_20_controls.txt |
| 21 PC | NOT REHEARSED | stand-in: `ps -o pid=,lstart=,command= -p 99525 \| /usr/bin/grep -F '/private/tmp/c2c-tbuild3/target/debug/coagentd --data-dir /private/tmp/c2c-treh3/g --idle-exit-secs 86400' && tmux -L treh3 send-keys -t treh3:wg C-c` (14:31:09) | pane `^C%`, prompt; g.log ends `coagentd: SIGINT received; stopping` / `coagentd: link closed: daemon stopping` / `coagentd: stopped` (Unix text); pid gone (ps rc 1) | PC | screen_21_wg.txt |
| 22 MAC | DIFFERENT | `ps -o pid=,lstart=,command= -p 230 \| /usr/bin/grep -F 'claude --model claude-haiku-5-5 --plugin-dir /private/tmp/c2c-treh3/plugin-h' && { Ctrl-C; sleep 1; Ctrl-C; }` in w5 (14:30:14); then `/exit` + Enter (14:30:23) | after the two Ctrl-C (capture 4 s later): the Claude prompt `❯` and footer `⏵⏵ auto mode on (shift+tab to cycle)` STAYED; pid 230 still running (`ps -p 230` rc 0). After `/exit`: `Resume this session with:` / `claude --model claude-haiku-5-5 --plugin-dir /private/tmp/c2c-treh3/plugin-h --resume df5228c7-269b-41c6-953b-200c23f97264` / prompt `kamilkreiser@Kamils-MBP ws-h %`; pids 230 and 406 gone (ps rc 1). No `zsh: no such file` line, so `/exit` went to Claude Code, not to the shell. | `Resume this session with:` and a `--resume` line after two Ctrl-C (`/exit` only as fallback) | screen_22_after_ctrlc.txt, screen_22_after_exit.txt (= screen_claude_final.txt) |
| 23 MAC | MATCH | `ps -o pid=,lstart=,command= -p 99488 \| /usr/bin/grep -F '/private/tmp/c2c-tbuild3/target/debug/coagentd --data-dir /private/tmp/c2c-treh3/h --gate' && tmux -L treh3 send-keys -t treh3:w2 C-c` (14:31:11) | pane `^C%`, prompt; h.log ends `coagentd: SIGINT received; stopping` / `coagentd: link closed: daemon stopping` / `coagentd: stopped`; pid gone | the window comes back to its prompt | screen_23_w2.txt |
| 24 MAC | MATCH | look at w4 (14:31:15) | `coagentd watch: the daemon stopped; nothing more will be shown`, then the prompt; pid 99943 gone | the same | screen_24_w4.txt, activity_view_screen.txt |
| 25 MAC | MATCH | `ps -o pid=,lstart=,command= -p 99439 \| /usr/bin/grep -F '/private/tmp/c2c-tbuild3/target/debug/coagent relay --listen 127.0.0.1:7443' && tmux -L treh3 send-keys -t treh3:w1 C-c` (14:31:15) | pane `^C%`, prompt; r.log ends `coagent relay: interrupt received; stopping` / `1796095875 relay stopped` / `coagent relay: stopped`; `lsof -nP -iTCP:7443` empty (rc 1) | relay stops; nothing on 7443 | screen_25_w1.txt |

**The one control (not an owner step), 14:27:49, after the stand-in's C2T-1:** `coagentd ctl --data-dir /private/tmp/c2c-treh3/h '{"v":1,"id":30,"cmd":"inbox_read"}'` (no arguments) on the GATED host → `{"error":{"code":"gate_missing","message":"no witnessed tool call: the gate did not see this read"},"id":30,"ok":false,"v":1}` (rc 3). `unread` before 1 (50 bytes), after 1 (50 bytes). h.log: `coagentd: gate: a InboxRead call arrived without a witnessed tool call; nothing released`. As expected. (screens/control_inbox_read_gated.txt)

**Decisions (POLICY-C, ruling 4 of the open points):** five gate decisions, all `ask`, the same tools, kinds and tiers as on 2026-11-30 (ToolSearch Other T2; wait Service T3 twice; send Share T3 twice; h.log `gate: ask` 5, as 29b). No decision changed on these shapes.

### The new counts: the requester clause (`screens/requester_clause_counts.txt`, 14:31:45, `/usr/bin/grep -c -F`)

| capture | `requested by peer key` (exp. 0) | `coagent asks:` (positive) | `peer text in this session from:` raw rows | expected | whitespace-stripped count (wrap-proof) |
|---|---|---|---|---|---|
| step 13 Q1 ToolSearch `screen_13_q1.txt` | **0** | 1 | 0 | 0 | 0 |
| step 13 Q2 wait `screen_13_q2.txt` | **0** | 1 | 0 | 0 | 0 |
| step 13 Q3 send reply `screen_13_q3.txt` | **0** | 1 | 1 | ≥1 | 1 |
| step 13 Q4 send request `screen_13_q4.txt` | **0** | 1 | **0** | ≥1 | 1 |
| step 15 wait `screen_15_q1.txt` | **0** | 1 | 1 | ≥1 | 1 |
| activity after 13 `screen_14_w4.txt` | **0** | 4 | 1 | — | 2 |
| activity after 15 `screen_15_w4.txt` | **0** | 5 | 2 | — | 3 |
| activity final `screen_24_w4.txt` | **0** | 5 | 2 | — | (not run) |
| PLANTED: a scratch copy of `screen_13_q2.txt` with "; requested by peer key <the stand-in's key> [plugin:coagent]" appended (`/private/tmp/c2c-tbuild3/planted/screen_13_q2_planted.txt`) | **1** | 1 | 0 | 1 | requestedbypeerkey 1 |

- **DIFFERENT (count rule):** step 13 Q4's raw count of `peer text in this session from:` is 0, not ≥1. The capture holds the phrase wrapped by Claude Code across two screen rows: `… owner-test@example.org"}; peer text in this session     ` / ` │ from: 8316f252567c72fb3aca05c71dbdb4f0c5a673fd33bfa1adbdb4565c10f6022c [plugin:coagent]`. The count with whitespace and the `│`/`|` box characters removed (`/private/tmp/c2c-tbuild3/counts.py`, `python3 -I -B`) is 1. The same wrap splits the phrase in activity entry #4 (`peer text in this sessi` / `on from:`). The requester-clause count is 0 in every capture by both methods, so a wrapped "requested by peer key" is not hiding either.
- **Positive control that the pattern bites, over yesterday's evidence (read only, `2026-11-T-rehearsal-2/screens/`), `/usr/bin/grep -c -F 'requested by'`:** screen_13_q1 1, screen_13_q2 1, screen_13_q3 1, screen_13_q4 1, screen_15_q1 1, screen_14_w4 4, screen_15_w4 5.
- This is the first sight of the new texts in mode `auto` (the brief's finding 4): they match the verdict's P12 table (verdict:51-56) clause for clause: Q1 and Q2 end with the input, then the plugin tag; Q3, Q4 and the step 15 wait end "; peer text in this session from: <key>".

### Controls for steps 17-20 (`/usr/bin/grep`; screens/screen_18_controls.txt, screen_20_controls.txt)
- Before the seal, per audit file of session `59e2791e…`: positive `C2T-2 reply from the Mac agent`: E01 1, F00 0, N00 0; `\[REDACTED\]`: E01 0, F00 0, N00 1 (C2T-2 in E01…0001, C2T-3 in N00…0002). For files with no C2T body, positive control the session id's first 8 characters: F00 1, anchors/current 1; anchors/limits 0 but `"` 1; lock 0 bytes: no string exists in it, its count is "unproven".
- Negative: `owner-test@example.org` 0 in lock, anchors/limits, anchors/current, F00, E01, N00. `grep -a -r -l` for it over `h/`, `g/`, r.log, h.log, g.log: no file listed (rc 2 only from "Operation not supported on socket" for the two sockets).
- `ls -laR`: drwx------ anchors, archive (empty), store; -rw------- lock (0); store E01 738, F00 1389, N00 794, all -rw-------; anchors current 451, limits 57. `file`: every store file and both anchors `data`.
- After the seal: archive `seg-00000000000000000000-0000.bundle` 3811 -rw------- (`data`): `C2T-2 reply from the Mac agent` 1, `[REDACTED]` 1, address 0; store now F00 1389 and F07 561 (E01, N00 gone), `C2T-` 0 in store and anchors; anchors current 442.
- So steps 18 and 20 STAY (R2 ruling 3): both showed the two lines cleanly with both controls. Every figure equals 29b's.

**After** (`/usr/bin/grep`, 14:31:24, screens/after_counts.txt): r.log (37 lines) positive `relay listening on 127.0.0.1:7443` 1, `C2T-` 0, address 0 · h.log (25 lines) positive `coagentd: started: key id` 1, `C2T-` 0, address 0 · g.log (15 lines) positive 1, `C2T-` 0, address 0 · h.log positive `gate: ask` **5**; `without a witnessed tool call`: **1 in all = the control's `InboxRead` line; the `Wait` form: 0** (expected 0: met) · `handed out 1 message(s)` 2.

**Settings checksums**: before 14:25:30, after 14:31:24 (`checksums_before.txt`, `checksums_after.txt`). `diff before.txt after.txt`: **empty (rc 0)**. Both list `<project>/4_Credentials/.claude/settings.json` 5fcac445581bfe15… and `~/.claude/settings.json` 1a518679d2847092…. ws-h after the session held only `secret/` (no `.claude/` written).

**Listeners.** Before: section A. While running, mine: `coagent 99439 … TCP 127.0.0.1:7443 (LISTEN)` only. After step 25 (14:31:24, `listen_after.txt`): the same set as before (ControlCe, rapportd, sharingd, logioptio, LogiPlugi, Linear, `2.1.332` 20511, `2.1.333` 93185); port 7443: nothing. **No listener of mine on any address other than 127.0.0.1 at any read.**

**Process record and stops** (`ps -o pid,lstart,command` while running; `process_record_ps.txt`):

| pid | started | command | stopped |
|---|---|---|---|
| 99077 | 14:26:06 | `tmux -L treh3 new-session -d -s treh3 -x 200 -y 50 -n w1 -c /private/tmp` | 14:31:28, `ps -o pid=,lstart=,command= -p 99077 \| /usr/bin/grep -F 'tmux -L treh3 new-session' && tmux -L treh3 kill-server`; gone (ps rc 1; `pgrep -lf 'tmux -L treh3'` rc 1) |
| 99439 | 14:26:21 | `…/c2c-tbuild3/target/debug/coagent relay --listen 127.0.0.1:7443 --allow-non-loopback --status-secs 60 --identity-file /private/tmp/c2c-treh3/relay.id` | 14:31:15, ps read + Ctrl-C in the same command (step 25); gone |
| 99488 | 14:26:30 | `…/coagentd --data-dir /private/tmp/c2c-treh3/h --gate --workspace … --exclude <ws>/secret/** --gate-dir … --audit --idle-exit-secs 86400 --relay-url wss://127.0.0.1:7443/v1 --relay-pin sha256:95eb1649…` | 14:31:11, ps read + Ctrl-C (step 23); gone |
| 99525 | 14:26:40 | `…/coagentd --data-dir /private/tmp/c2c-treh3/g --idle-exit-secs 86400` (stand-in guest) | 14:31:09, ps read + Ctrl-C (step 21 stand-in); gone |
| 99943 | 14:27:36 | `…/coagentd watch --data-dir /private/tmp/c2c-treh3/h` | ended by itself at the host's stop (step 24); gone |
| 230 | 14:28:01 | `claude --model claude-haiku-5-5 --plugin-dir /private/tmp/c2c-treh3/plugin-h` (model run 1) | 14:30:14 ps read + two Ctrl-C (stayed), 14:30:23 `/exit` (step 22); gone |
| 406 | 14:28:10 (ppid 230) | `…/coagent-mcp --data-dir /private/tmp/c2c-treh3/h` | ended with 230; `pgrep -lf 'coagent-mcp\|coagent-hook'` empty (rc 1) |

(The `coagent-hook` processes are one-shot children of Claude Code, one per hook event; none was running at any read. `coagentd ctl` calls and `join_g.py` are one-shot clients.)

**End reads (14:31:24):** `pgrep -lf coagentd`: empty (rc 1). `pgrep -lf 'coagent relay'`: empty (rc 1). `pgrep -lf 'claude --model'`: empty (rc 1). No other lane's process was seen at any read today.

## C. Written (evidence folder `coagent/5_Project_History/2026-12-T-rehearsal-3/`, new; it did not exist, no STOP Q1)
- `30_T-session-sheet_REHEARSED_2026-12-01.md`: 29's parts 0, 3, 4 whole, each "You should see" from this rehearsal's captures; `BIN=/private/tmp/c2c-tbuild3/target/debug` and `R=/private/tmp/c2c-t3` in every block (`IP=$(ipconfig getifaddr en0)`, `S=/Volumes/Untitled` kept); the PC names of ruling 4; L1-L16 re-read at 740903a (L4 re-quoted from `DAEMON.md:819-821`, C-33; L5 `:888-896`, L8 `:1019-1022`, L9 `:897-898`, L16 `:874`, `:879-886`; `:1114`; L4's call-binding cite `:867-870`); part 0 and part 4 say the questions no longer name "requested by peer key" (C-34, `gate.rs:582-590`), as the captures show; the tag table against 29 at its end.
- Copies: `r.log`, `h.log`, `g.log`, `activity_view_screen.txt`, `checksums_before.txt`, `checksums_after.txt`, `model_runs.txt`, `process_record_ps.txt`, `listen_before.txt`, `listen_after.txt`, `blocks_as_run/` (the 15 block files as pasted), `screens/`.
- Not copied: `relay.id`, `h/identity.key`, `g/identity.key`, the stick folder's two line files (left in `/private/tmp/c2c-treh3`).

Re-read at 740903a for the limits (each printed with `sed -n` from my clone): `main.rs:118`, `:136`; `engine.rs:98`, `:1255`, `:1261`; `audit.rs:11-16`, `:55`; `DAEMON.md:670-672`, `:819-822`, `:860-871`, `:872-886`, `:888-898`, `:1019-1022`, `:1112-1116`; `M0-OUTCOMES.md:232`, `:250-251`, `:319`; `ipc.rs:34-48` (13 names); `audit-tests common/mod.rs:450`, `signing.rs:157`; `AUDIT-HOST.md:28`; `POLICY.md:29`; `watch.rs:50`; the `git grep` of L7 at 740903a (rc 1 over daemon/hook/mcp; 18 lines in coagent-policy/src); `redact.rs:24`, `:717-724`, `:968-972`; `gate.rs:24-30`, `:389-393` (equal at 945087d), `:582-590`; `setup.sh:27`. `redact.rs:973-998` and `store.rs` not re-read beyond those lines.

## FINAL

**(a)** Commit rehearsed **740903aebd9d0d8fe98dd08911f953236abc2cea** (= `git ls-remote origin main` at 14:24:25). SHA-256 / bytes: coagentd 68f87f97358cfb0dcf29795b193beeaabe5892d78639d50a0c7ff1be98f89fdb / 24290304 (29b: e65ba48c… / 24281312: changed) · coagent 83fbac4003a9c2b06bb7e0d3d0faaa0a114eee93a26b413c1a31a1a4fbdf18d4 / 10217376 · coagent-mcp 8515a25531c71cfb15821ac865d7d45cd49a96742235ee59d421df1555143f94 / 3228896 · coagent-hook 7d30890fd02a3f9304da13f163c2197bd36e00dc9603ed173fd27fba98dcaeb3 / 2529712 (these three equal 29b's). `claude --version`: **2.1.333 (Claude Code)**: NOT the 2.1.332 of the measurement (`docs/DAEMON.md:879-886`); both reads were released on it. Model id **claude-haiku-5-5** (read at run time from models_latest.json into `/private/tmp/c2c-treh3/model.txt`). `model_runs.txt`: **1 line**: `2026-12-01 14:28:01 run 1 model claude-haiku-5-5 purpose: T-REHEARSAL-3 run 1, sheet steps 10, 11, 13, 14, 15 and 22 in one interactive session at 740903a`. Runs 2 and 3 not used. `CLAUDE_CONFIG_DIR`: set; last component `.claude`.

**(b)** Per-step table (section B): 25 rows, tagged against 29. MAC steps (20): MATCH 14 (1, 2, 3, 5, 8, 9, 11, 17, 18, 19, 20, 23, 24, 25), DIFFERENT 5 (10, 13, 14, 15, 22), NOT REHEARSED 1 (6). PC steps (5): DIFFERENT 2 (4, 7: the PC names of ruling 4 only; the Mac stand-in's output MATCH), NOT REHEARSED 3 (12, 16, 21). All: **MATCH 14, DIFFERENT 7, NOT REHEARSED 4**. Section 8's "can change" and "unknown" steps, what was seen:
- **13 (four questions, "can change: text"):** changed exactly as P12 says: the requester clause is gone from all four; Q3 and Q4 keep "peer text in this session from: <key>"; four questions in the same order and kinds; both reads released.
- **14 (activity, "can change: text"):** four entries, the clause gone from each, the words equal to their questions'.
- **15 (second wait, "can change: text"):** ends `input: {"timeout_s":300}; peer text in this session from: <key> [plugin:coagent]`; released.
- **10 (Claude start, unknown):** v2.1.333; no Chrome question; no Ultra-plan notice; a weekly-limit notice ("You've used 96% of your weekly limit …").
- **22 (leave Claude, unknown):** two Ctrl-C did NOT end the session; `/exit` did.
- **18, 20 ("cannot change"):** unchanged, as expected.
- L4 re-quoted (ruling 5); L5, L8, L9, L16 citations moved as ruling 7 says (each re-read); L10 unchanged; L14, L15 written from step 10 (version 2.1.333; the notice).

**(c) The requester clause, in one line:** "requested by peer key" counted in **5 question captures and 3 activity captures: all 0** (raw rows and whitespace-stripped), with the positive control `coagent asks:` 1 in each question capture and 4/5/5 in the activity captures, the planted scratch copy counting **1**, and yesterday's same screens counting `requested by` 1, 1, 1, 1, 1, 4, 5.

**(d)** Listeners before (section A) and after (section B): no listener of mine off 127.0.0.1 at any read; mine only `127.0.0.1:7443` while running; nothing on 7443 after step 25. Process record with each stop: section B. The three `pgrep` reads at the end (14:31:24): all empty (rc 1).

**(e)** Checksum diff: **empty** (rc 0).

**(f)** Evidence folder listing: at the end of this file. Secret scan (`/private/tmp/c2c-tbuild3/scan/scan.py`, `python3 -I -B`, values never printed) of every file in the evidence folder and of this STATUS file, with patterns from the two invitation line files (`c2c-line.txt`, `c2c-line-old.txt`), `h/identity.key`, `g/identity.key` and `relay.id`: for each line file the first 12 characters after the fixed words `coagent join ` and the first 12 characters whole; every 20+ character token of each file; every 16-byte window (more than 4 distinct bytes) of each file: 1424 patterns. Run at 14:33 (before this file was written): 63 targets, **0 hits**. Planted controls in scratch copies (`/private/tmp/c2c-tbuild3/scan/ctl/`, never in the folder): 12 characters of the line's secret part appended to a copy of h.log → found (first12-after-join, both line files: that part is common to both lines this relay made); 20 characters from the line's middle appended to a copy of g.log → found (5 windows per line file); 16 bytes of `h/identity.key` appended to a copy of r.log → found (1 window); an unaltered copy of h.log → 0. The scan is re-run after this file is whole (result below the listing).

**(g)**
**FOUND** (for the coordinator to file; none is a refusal, no STOP Q5):
- F1. Step 22: on Claude Code 2.1.333 two Ctrl-C (1 s apart) did not end the interactive session; the prompt stayed, and `/exit` ended it (`Resume this session with: …`). Claude Code behaviour, not CoAgent's; the gate lane saw the same once on 2026-11-30 (STATUS_GATE_BIND.md:304, by the R2 brief), 29b did not. Evidence `screens/screen_22_after_ctrlc.txt`, `screen_22_after_exit.txt`.
- F2. Claude Code on this Mac is 2.1.333, not the measured 2.1.332 (`DAEMON.md:879-886`); the plugin path forwarded a call id the gate accepted on it: both waits released (h.log `handed out 1 message(s)` 2; no `gate: a Wait call … without a witnessed tool call`). One run on one Mac; it is not a measurement of 2.1.333 by the docs' standard. Evidence h.log, `screen_13_end.txt`, `screen_15_end.txt`.
- F3. Claude Code wraps the long question text on screen and the activity view cuts at 66 columns, so "peer text in this session from:" can split across rows (step 13 Q4; activity #4): an owner reading the question sees it split; a raw row search undercounts it. Evidence `screen_13_q4.txt`, `screen_14_w4.txt`.
- Carried, as on 2026-11-29 and 2026-11-30 (28b F1-F4, 29b F1-F4): `ToolSearch` asked first (`coagent asks: ToolSearch (Other, T2)`); the product's own `wait` is "a tool the gate has not been taught: it asks every time, on a red card"; every question offers `2. Yes, and don't ask again for …` (not tried); the activity view and Claude Code's screen show the address as typed, only the audit log blanks it.

**FOUND-SHEET** (errors in 29, corrected in 30):
- Step 13 Q1-Q4, step 14, step 15: the "; requested by peer key <the PC's key>" clause is gone at 740903a (C-34, `gate.rs:582-590`); texts replaced from the captures; part 0 and part 4 item 3 say so in one sentence each.
- Step 13 and 15: the agent's words (model output) changed; quoted from this run.
- Step 10: `v2.1.332` → `v2.1.333`; the Ultra-plan notice did not come; a weekly-limit notice came.
- Step 22: "two Ctrl-C end it" → the prompt stayed; `/exit` is now the step's second half, not a footnote.
- Step 8: "6 seconds later" → 7 (this run's clock).
- L4: the quote "every call of every Claude Code session that loads the plugin is decided, linked or not" (`DAEMON.md:815-817`) no longer exists → re-quoted `:819-821` (C-33); its call-binding cite `:857-861` → `:867-870`; `:1102` → `:1114`; `gate.rs:390-392` → `:391-393` (at both 945087d and 740903a line 390 is a comment line; the `allow`/`ask` test is 391, the witness 392-393).
- L5 `DAEMON.md:878-886` → `:888-896`; L8 `:1009-1012` → `:1019-1022`; L9 `:887-888` → `:897-898`; L16 `:862-865` → `:874`, `:869-876` → `:879-886`; every "at 945087d" in the limits → "at 740903a".
- L14 (version 2.1.333), L15 (the notice), L16 (SEEN: 2.1.333, not the measured version; both reads released).
- `BIN=/private/tmp/c2c-tbuild2/…` → `/private/tmp/c2c-tbuild3/…`; `R=/private/tmp/c2c-t` → `/private/tmp/c2c-t3` (ruling 1); the set-up line names `setup.sh /private/tmp/c2c-t3 /private/tmp/c2c-tbuild3/target/debug`.
- PC names `woT`, `tT`, `wdcT` → `woU`, `tU`, `wdcU` (ruling 4).

**UNVERIFIED** (in 30, not seen in this rehearsal): the PC names of ruling 4, each: `C:\c2c\woU\start-T.txt`, `mkdir C:\wdcU\prof`, `set USERPROFILE=C:\wdcU\prof`, `C:\c2c\tU\debug\coagentd.exe`, `--data-dir C:\wdcU\prof\g`, `C:\wdcU\g.log`, `C:\c2c\woU\join.cmd`, `C:\c2c\woU\run-agent.cmd` (and `C:\c2c\mU`, named in ruling 2 of the open points, not in the sheet); every PC step and PC text (4's PC lines and the helper's "PC ready", 12, 16 "PC agent finished", 21 "Ctrl-C received; stopping"); the PC's Claude Code 2.1.330 (the brief's finding 3, not stated in the sheet as a seen fact); step 6 (eject), the stick's volume name and a FAT stick's file modes; the home-network listen, its address, the relay's words off loopback and any macOS dialog; the failure branches of steps 2 (STOP), 3 (cannot connect), 7 (invite_refused), 8 (still False after a minute; `audit: unavailable`), 9 (`the gate is off`), 11 (not listed), 13 (daemon unreachable; 5-minute empty wait; a `gate_missing` refusal), 19 (`not sealed`); `"ended":true` of the `end` block; the Chrome and sign-in questions and the notices in the owner's sign-in folder, and the owner's `/mcp` list; option 2 of any question; auto mode's effect on allowed calls; the Ctrl-O block after step 15; the 10-minute lifetime of the line; L1 and L2 refusals (read, not run); L9's `store.rs`, L11 and C-3/C-4 (census, not re-read); L10's colon, `.git` and glued-link forms (read, not tried); L16's "a program that learns a call's id can still read" (read, not tried); Claude Code versions other than 2.1.333 on this Mac (and the owner's version on the day); the owner's new root `/private/tmp/c2c-t3` (not made, ruling 1: the sheet names it); the PC's timing.

**NOT DONE:** nothing in the closed list was skipped. Lapses, recorded: (1) my build command's exit code printed empty (`PIPESTATUS` is not a zsh name); re-run gave rc 0 with nothing rebuilt; (2) step 8's first capture holds the earlier step 5-4 lines above it (w3 not cleared first). No `cd`, no `echo`-altered block.

**STOPs:** none.

**Step 13: questions = 4; one named `ToolSearch` (the first).** **Step 22: two Ctrl-C did not end the session; `/exit` ended it** (`Resume this session with:` + the `--resume` line).

NOT MINE, untouched: listed in section A. Scratch left in place: `/private/tmp/c2c-tbuild3` (clone, target, blocks, helpers `paste.sh`, `cap.sh`, `join_g.py`, `counts.py`, `scan/`, `planted/`, `model_runs.txt`, `sheet30_template.md`), `/private/tmp/c2c-treh3` (root; holds the secret files). Nothing moved to quarantine (no `_quarantine_2026-12-01/` was needed; the renamed `c2c-line-old.txt` is step 5's own branch, inside the scratch stick folder).


Evidence folder listing (2026-12-01 14:38:06, `ls -laR`):
```
total 160
drwxr-xr-x@  15 kamilkreiser  staff    480  1 Dec 14:35 .
drwxr-xr-x@ 135 kamilkreiser  staff   4320  1 Dec 14:38 ..
-rw-r--r--@   1 kamilkreiser  staff  37738  1 Dec 14:34 30_T-session-sheet_REHEARSED_2026-12-01.md
-rw-r--r--@   1 kamilkreiser  staff   2640  1 Dec 14:34 activity_view_screen.txt
drwxr-xr-x@  17 kamilkreiser  staff    544  1 Dec 14:35 blocks_as_run
-rw-r--r--@   1 kamilkreiser  staff    372  1 Dec 14:34 checksums_after.txt
-rw-r--r--@   1 kamilkreiser  staff    372  1 Dec 14:34 checksums_before.txt
-rw-r--r--@   1 kamilkreiser  staff    951  1 Dec 14:34 g.log
-rw-r--r--@   1 kamilkreiser  staff   1399  1 Dec 14:34 h.log
-rw-r--r--@   1 kamilkreiser  staff   1396  1 Dec 14:34 listen_after.txt
-rw-r--r--@   1 kamilkreiser  staff   1396  1 Dec 14:34 listen_before.txt
-rw-r--r--@   1 kamilkreiser  staff    155  1 Dec 14:34 model_runs.txt
-rw-r--r--@   1 kamilkreiser  staff   1236  1 Dec 14:34 process_record_ps.txt
-rw-r--r--@   1 kamilkreiser  staff   2546  1 Dec 14:34 r.log
drwxr-xr-x@  53 kamilkreiser  staff   1696  1 Dec 14:34 screens

<evidence>/blocks_as_run:
total 120
drwxr-xr-x@ 17 kamilkreiser  staff  544  1 Dec 14:35 .
drwxr-xr-x@ 15 kamilkreiser  staff  480  1 Dec 14:35 ..
-rw-r--r--@  1 kamilkreiser  staff  350  1 Dec 14:35 s01.run
-rw-r--r--@  1 kamilkreiser  staff  529  1 Dec 14:35 s02.run
-rw-r--r--@  1 kamilkreiser  staff  347  1 Dec 14:35 s03.run
-rw-r--r--@  1 kamilkreiser  staff  136  1 Dec 14:35 s04_standin.run
-rw-r--r--@  1 kamilkreiser  staff  633  1 Dec 14:35 s05.run
-rw-r--r--@  1 kamilkreiser  staff  134  1 Dec 14:35 s05end.run
-rw-r--r--@  1 kamilkreiser  staff  348  1 Dec 14:35 s08.run
-rw-r--r--@  1 kamilkreiser  staff  107  1 Dec 14:35 s09.run
-rw-r--r--@  1 kamilkreiser  staff  228  1 Dec 14:35 s10.run
-rw-r--r--@  1 kamilkreiser  staff  365  1 Dec 14:35 s13.run
-rw-r--r--@  1 kamilkreiser  staff   96  1 Dec 14:35 s15.run
-rw-r--r--@  1 kamilkreiser  staff  331  1 Dec 14:35 s17.run
-rw-r--r--@  1 kamilkreiser  staff   82  1 Dec 14:35 s18.run
-rw-r--r--@  1 kamilkreiser  staff  299  1 Dec 14:35 s19.run
-rw-r--r--@  1 kamilkreiser  staff  110  1 Dec 14:35 s20.run

<evidence>/screens:
total 472
drwxr-xr-x@ 53 kamilkreiser  staff  1696  1 Dec 14:34 .
drwxr-xr-x@ 15 kamilkreiser  staff   480  1 Dec 14:35 ..
-rw-r--r--@  1 kamilkreiser  staff   454  1 Dec 14:34 after_counts.txt
-rw-r--r--@  1 kamilkreiser  staff   383  1 Dec 14:34 control_inbox_read_gated.txt
-rw-r--r--@  1 kamilkreiser  staff  1650  1 Dec 14:34 requester_clause_counts.txt
-rw-r--r--@  1 kamilkreiser  staff   406  1 Dec 14:34 screen_01_w1.txt
-rw-r--r--@  1 kamilkreiser  staff   592  1 Dec 14:34 screen_02_w2.txt
-rw-r--r--@  1 kamilkreiser  staff   444  1 Dec 14:34 screen_03_w3.txt
-rw-r--r--@  1 kamilkreiser  staff   166  1 Dec 14:34 screen_04_wg.txt
-rw-r--r--@  1 kamilkreiser  staff   731  1 Dec 14:34 screen_05_0.txt
-rw-r--r--@  1 kamilkreiser  staff   723  1 Dec 14:34 screen_05_1.txt
-rw-r--r--@  1 kamilkreiser  staff   758  1 Dec 14:34 screen_05_2.txt
-rw-r--r--@  1 kamilkreiser  staff   748  1 Dec 14:34 screen_05_3.txt
-rw-r--r--@  1 kamilkreiser  staff   723  1 Dec 14:34 screen_05_4.txt
-rw-r--r--@  1 kamilkreiser  staff   245  1 Dec 14:34 screen_05_end.txt
-rw-r--r--@  1 kamilkreiser  staff   218  1 Dec 14:34 screen_07_join.txt
-rw-r--r--@  1 kamilkreiser  staff   447  1 Dec 14:34 screen_08_after5s.txt
-rw-r--r--@  1 kamilkreiser  staff  1140  1 Dec 14:34 screen_08_at_once.txt
-rw-r--r--@  1 kamilkreiser  staff   470  1 Dec 14:34 screen_09_w4.txt
-rw-r--r--@  1 kamilkreiser  staff  1191  1 Dec 14:34 screen_10a_trust.txt
-rw-r--r--@  1 kamilkreiser  staff  1419  1 Dec 14:34 screen_10b_after_trust.txt
-rw-r--r--@  1 kamilkreiser  staff  1415  1 Dec 14:34 screen_10c_before_mcp.txt
-rw-r--r--@  1 kamilkreiser  staff  1669  1 Dec 14:34 screen_11_mcp.txt
-rw-r--r--@  1 kamilkreiser  staff  4109  1 Dec 14:34 screen_13_end.txt
-rw-r--r--@  1 kamilkreiser  staff  4644  1 Dec 14:34 screen_13_expanded.txt
-rw-r--r--@  1 kamilkreiser  staff  3480  1 Dec 14:34 screen_13_q1.txt
-rw-r--r--@  1 kamilkreiser  staff  3679  1 Dec 14:34 screen_13_q2.txt
-rw-r--r--@  1 kamilkreiser  staff  4208  1 Dec 14:34 screen_13_q3.txt
-rw-r--r--@  1 kamilkreiser  staff  4277  1 Dec 14:34 screen_13_q4.txt
-rw-r--r--@  1 kamilkreiser  staff  2109  1 Dec 14:34 screen_14_w4.txt
-rw-r--r--@  1 kamilkreiser  staff  5157  1 Dec 14:34 screen_15_end.txt
-rw-r--r--@  1 kamilkreiser  staff  5726  1 Dec 14:34 screen_15_q1.txt
-rw-r--r--@  1 kamilkreiser  staff  2546  1 Dec 14:34 screen_15_w4.txt
-rw-r--r--@  1 kamilkreiser  staff   441  1 Dec 14:34 screen_17.txt
-rw-r--r--@  1 kamilkreiser  staff  4301  1 Dec 14:34 screen_18_controls.txt
-rw-r--r--@  1 kamilkreiser  staff   277  1 Dec 14:34 screen_18.txt
-rw-r--r--@  1 kamilkreiser  staff   421  1 Dec 14:34 screen_19.txt
-rw-r--r--@  1 kamilkreiser  staff  2130  1 Dec 14:34 screen_20_controls.txt
-rw-r--r--@  1 kamilkreiser  staff   342  1 Dec 14:34 screen_20.txt
-rw-r--r--@  1 kamilkreiser  staff   398  1 Dec 14:34 screen_21_wg.txt
-rw-r--r--@  1 kamilkreiser  staff  5157  1 Dec 14:34 screen_22_after_ctrlc.txt
-rw-r--r--@  1 kamilkreiser  staff   467  1 Dec 14:34 screen_22_after_exit.txt
-rw-r--r--@  1 kamilkreiser  staff   824  1 Dec 14:34 screen_23_w2.txt
-rw-r--r--@  1 kamilkreiser  staff  2640  1 Dec 14:34 screen_24_w4.txt
-rw-r--r--@  1 kamilkreiser  staff   638  1 Dec 14:34 screen_25_w1.txt
-rw-r--r--@  1 kamilkreiser  staff   467  1 Dec 14:34 screen_claude_final.txt
-rw-r--r--@  1 kamilkreiser  staff    49  1 Dec 14:34 standin_ack.txt
-rw-r--r--@  1 kamilkreiser  staff   736  1 Dec 14:34 standin_inbox_read.json
-rw-r--r--@  1 kamilkreiser  staff   101  1 Dec 14:34 standin_send_c2t1.txt
-rw-r--r--@  1 kamilkreiser  staff   101  1 Dec 14:34 standin_send_c2t4.txt
-rw-r--r--@  1 kamilkreiser  staff   364  1 Dec 14:34 step13_prompt_as_pasted.txt
-rw-r--r--@  1 kamilkreiser  staff    95  1 Dec 14:34 step15_prompt_as_pasted.txt
-rw-r--r--@  1 kamilkreiser  staff   123  1 Dec 14:34 w5_env_before_run1.txt
```

Secret scan re-run 2026-12-01 14:38:15 on the evidence folder (77 files) and this STATUS file, after everything above was written: `HIT …/STATUS_T_REHEARSAL_3.md {'c2c-line.txt:first12-whole': 1, 'c2c-line-old.txt:first12-whole': 1}` / `patterns 1424 targets 78 hits 2`.

The 2 hits are explained, not secrets (as 29b:234): they are the "first 12 characters whole" pattern of each line file, which is exactly the fixed words `coagent join` (checked by program: `b[:12]==b"coagent join"` True for both files), and they hit once, at line 144 of this file, in the sentence of (f) that names those fixed words. The patterns from the lines' secret parts, their tokens and every 16-byte window of every secret file: 0 hits. Evidence folder alone: 0 hits.

READY T-REHEARSAL-3

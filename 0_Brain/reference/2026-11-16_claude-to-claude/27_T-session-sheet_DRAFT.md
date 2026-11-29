---
date: 2026-11-29
type: session-sheet DRAFT
source: drafter for the coordinator. Read-only reading of the code at 4b1a9425a9e55c9ce72af298e0b99fa3d8712dfb (= origin/main on 2026-11-29) with `git show 4b1a942:<path>`; notes 17, 18, 26, 15 and the folders c1_session_2026-11-23/, c2_session_2026-11-23/ in this reference folder; the C-1 to C-27 rulings; the PC work orders WO-7, WO-11, WO-13, WO-14 in the coordinator's briefs_drafts folder. NOTHING in this file was run.
status: DRAFT. Every command, flag, path and "you should see" text below is the drafter's reading of the code and docs at 4b1a942, UNVERIFIED UNTIL THE REHEARSAL (part 4). Nothing goes to the owner before the rehearsal has replaced every "expected" with what was seen.
project: General / Claude to Claude (CoAgent), no client
---

# CoAgent session T: try what exists, Mac and Windows PC (DRAFT)

Paths in this file: `<project>` is the CoAgent project folder (the one holding `2_Project_Files`, `5_Project_History`); `<ref>` is this reference folder. `$BIN` and `$R` are spelled out in every owner block. Source citations in `<!-- -->` comments are for the coordinator, not the owner; `file:line` is at `4b1a942`.

## 0. What this session shows, and its known limits (said to the owner at the start)

**What it proves:** the Mac's Claude and the PC's Claude exchange a request and a reply each way through CoAgent over the home network. On the Mac the gate asks before every message read and every message sent, the owner answers in Claude Code's own question, a second window shows each decision, and the Mac's audit log keeps a short blanked preview of each message the Mac sent, which the owner then files away (seals).

**Your time:** about 35 minutes, at both machines. **You need:** the USB stick, in the MAC at the start.

**Your rulings this rests on:** card `general-c2c-win-mac-relay-home-network-1120` ("Yes, for each Windows test session": the Mac's relay listens on the home network only while this session runs); C-1 (the PC's agent runs with all prompts skipped, for development); C-13, C-14, C-17 (short blanked previews; only you seal; email addresses blanked).

**Known limits, each checked against the code at 4b1a942 (what was read is named):**

| # | Limit, as the owner hears it | Checked? What was read |
|---|---|---|
| L1 | The gate runs on the Mac only. The PC's program refuses it. | CONFIRMED. `crates/coagent-daemon/src/main.rs:114-123` (`--gate` goes through `engine::gate_refusal(cfg!(windows), …)`), refusal text at `engine.rs:98` ("--gate is not supported on Windows yet … nothing on this machine is then checked by CoAgent"); `docs/DAEMON.md:670-672`. |
| L2 | The audit log runs on the Mac only. The PC's program refuses it. The PC keeps no log at all. | CONFIRMED. `main.rs:134-141` (`--audit` through `engine::audit_refusal`); text at `crates/coagent-daemon/src/audit.rs:55` ("--audit is not supported on Windows yet …"); `docs/M0-OUTCOMES.md:232` "refused on Windows". |
| L3 | The audit log keeps only the messages the Mac SENDS (their kind and a short blanked preview). The PC's messages and the gate's decisions are not in it. | CONFIRMED. `audit.rs:11-16` ("Each accepted `send` is recorded … Peer text and gate decisions are never recorded"); `audit.rs:806-856`. |
| L4 | The gate is not tied to the linked session: every Claude Code session on the Mac that is started WITH this plugin is gated, linked or not. | CORRECTED from the brief's wording. The brief says "every Claude Code session on the gated Mac is gated"; the code and docs say every session that LOADS THE PLUGIN is gated (`docs/DAEMON.md:815-817`: "every call of every Claude Code session that loads the plugin is decided, linked or not (the preview has no session binding …)"). A session started without `--plugin-dir` never reaches the hook (`preview/plugin-template/hooks/hooks.json.tmpl`: the hook is the plugin's), so it is NOT gated at all. Census G41 / GATE-BIND not started. |
| L5 | A message typed by hand into the Mac's program (not by the agent) goes out with no question. This sheet never does that. | CONFIRMED. `engine.rs:1255-1260` (`Command::Send` goes straight to `cmd_send`, no witness), against `engine.rs:1261` (`InboxRead` takes a ticket first); `docs/DAEMON.md:854-862`. |
| L6 | There is no command to verify the audit log, and no command to show it. You will see the previews by reading the log's files with a plain search tool (step 19). | CONFIRMED. `git grep -i 'audit verify\|audit_verify' 4b1a942 -- crates`: 2 hits, both in the audit crate's TEST helpers (`crates/coagent-audit/tests/common/mod.rs:450`, `tests/signing.rs:157`); `docs/AUDIT-HOST.md:28` lists "a `coagent audit verify` command" under what it is NOT; the IPC command list `crates/coagent-daemon/src/ipc.rs:32-46` has `audit_seal` and no read or verify command. |
| L7 | Only one mode exists today, APPROVE (ask for everything). ALLOW is built in the policy library but switched off: the program never uses it. | CONFIRMED. `docs/POLICY.md:29-31` ("Two modes are compiled in and SHIPPED DARK … the owner's ALLOW (`OwnerAllow`, `decide_with_owner_allow`)"); `git grep -c -i 'OwnerAllow\|decide_with_owner_allow\|decide_with_mode' 4b1a942 -- crates/coagent-daemon crates/coagent-hook crates/coagent-mcp` = no hits, control 14 hits in `crates/coagent-policy/src`; the viewer's header is fixed to APPROVE (`crates/coagent-daemon/src/watch.rs:49-50`). |
| L8 | The activity window lives in memory only: when the Mac's program stops, its lines are gone. It shows what CoAgent DECIDED, not what then ran. | CONFIRMED. `docs/DAEMON.md:985-988`; `watch.rs:120-128` (decision words, never "ran"). |
| L9 | Unread messages sit in a plain file on the Mac until the agent reads them; the gate guards the reading, not the file. | CONFIRMED in the docs: `docs/DAEMON.md:863-866` (not re-read in `store.rs`). |
| L10 | The address-blanking rule on main does not yet have the last round (`audit-email-4`, in check): some addresses glued to a web link may still show. The address in this sheet is a plain one, which main already blanks. | READ: `git merge-base --is-ancestor origin/audit-email-4 4b1a942` = not an ancestor; `crates/coagent-audit/src/redact.rs:24` (`MASK = "[REDACTED]"`) and its email rule (`redact.rs:725-790`) at 4b1a942. That a plain `name@example.org` becomes `[REDACTED]` is the drafter's reading of that rule, unverified. |
| L11 | Nothing is scanned for secrets before it is sent: the scanner is built and not connected. | From the census (`26_eta-census`, section 3, "Secret scanner"); not re-read by the drafter. |

## 1. What differed between the 23 November sheets and what happened, and what this sheet does about each

| 23 Nov | What happened (source) | In this sheet |
|---|---|---|
| C1: the invitation was written to a stick that was not there; the next invitation was refused until `end` | `c1_session_2026-11-23/mac_host.log` lines 3-4 ("invite created" then "pairing FAILED: ended by the local user"); `docs/DAEMON.md:232-248`; BACKLOG entry "A lost invitation blocks a new one until `end`" | Step 5's block checks the stick and refuses if a line file is already there, writes the file only when an invitation was really made, and its failure line gives the `end` recovery. Precondition P4. |
| C1: the host's first start printed "cannot bind the IPC socket (AddrInUse)" | `c1_session_2026-11-23/mac_host.log:1`; `engine.rs:408-409` (the bind is the single-instance lock, `docs/DAEMON.md:69`). The coordinator's record: a second copy of the host was started by two people at once | Only the owner starts the host, once (step 2). Precondition P1 (no daemon running). Failure line: do not start it again. |
| C1: the relay was piped through `tee`; its stop lines were lost | `preview/demo/lan.md:43-49` | The relay writes to a file only (step 1), as C2 did. |
| C2: the Mac's Claude session did not work until the owner signed in | BACKLOG entry "The 'sign in to Claude Code before the session step' sentence"; `lan.md:72-75` | Precondition P6 and the failure line of step 10. |
| C1: a closing step did not say which machine | note 17 "At the end" | Every step starts with MAC: or PC:. |
| C1: the PC's first channel open was refused once and then reconnected | BACKLOG entry "A guest's first `chan.open` … was refused once"; diagnosed as a race that heals within the 1 s backoff (DAEMON-NOTES FR-5) | Step 8 says to look again after 5 seconds. |
| C2: "STOP: no url or fingerprint" when the host block ran before the relay had written its banner | note 18 step 2 | Same guard in step 2. |

## 2. Before the session (not the owner's work)

### 2.1 The Mac build seat (prepares, then rehearses: part 4)

1. Scratch root outside the project, e.g. `/private/tmp/c2c-tbuild` (made by `mkdir -m 700`). Clone `<project>/2_Project_Files`, then `git -C /private/tmp/c2c-tbuild/clone checkout --detach 4b1a9425a9e55c9ce72af298e0b99fa3d8712dfb` (the method of `<project>/5_Project_History/STATUS_C2_REHEARSAL.md` section 1). Record `git -C … rev-parse HEAD`.
2. Build: `. scripts/env.sh` then `cargo build --locked --workspace --bins` with `CARGO_TARGET_DIR=/private/tmp/c2c-tbuild/target` (`docs/DAEMON.md:743-745` gives `cargo build --workspace --bins`; `--locked` as every PC order). The four programs the sheet needs: `coagentd`, `coagent`, `coagent-mcp`, `coagent-hook` (`preview/demo/setup.sh:23-25`). Record their SHA-256. `BIN=/private/tmp/c2c-tbuild/target/debug` in every block below; if the seat uses another path, every block is corrected before the sheet goes out.
3. `claude --version` recorded; 2.1.295 or later (`setup.sh:44`).
4. Rehearse every owner step on loopback (part 4), in a root of its own, `/private/tmp/c2c-treh`.
5. On the day, after the rehearsal: `bash /private/tmp/c2c-tbuild/clone/preview/demo/setup.sh /private/tmp/c2c-t /private/tmp/c2c-tbuild/target/debug` (makes the root itself, mode 700, with `ws-h`, `ws-h/secret`, `plugin-h`; starts nothing: `setup.sh:12-15, 31-34`). Do NOT `mkdir` the root first (`setup.sh:12`, BACKLOG entry "A sheet's `mkdir <root>` …"). Then write `/private/tmp/c2c-t/model.txt`: one line, the smallest current model id from the coordinator's live model list (as note 18 step 6 read it; no model id is typed by hand). Then the settings checksums before: `preview/demo/checksums.sh > /private/tmp/c2c-t/before.txt` (`setup.sh:47`).

### 2.2 The PC work order (WO-T), in the form of the last ones that ran

The last PC orders that ran for a session were WO-11 (prepare, at `3164374`), WO-13 (the agent's file, skip-all-prompts after C-1) and WO-14 (the day, with its two follow-up mails "START THE AGENT" and "STOP"); all in the coordinator's `briefs_drafts` folder, 2026-11-23. WO-15 to WO-21 are the later gate tests, not session orders. WO-T copies WO-11 + WO-13 + WO-14 with these changes.

**Commands that stay as they ran (WO-11 step 3, WO-14):**
```
git clone -b main C:\c2c\coagent-main-4b1a942.bundle C:\c2c\mT
$env:CARGO_TARGET_DIR="C:\c2c\tT"
cargo build --locked -p coagent-daemon --bins
cargo build --locked -p coagent-mcp
cargo test --locked --no-fail-fast -p coagent-daemon --test win_rules --test win_datadir --test win_guest --test win_guards
cargo test --locked --no-fail-fast -p coagent-mcp
Test-NetConnection <the Mac's address> -Port 7443
```

**What must change for 4b1a942 (each read by the drafter):**
1. The bundle: of `origin/main` at `4b1a9425a9e55c9ce72af298e0b99fa3d8712dfb`; its size and SHA-256 computed when it is made; HEAD after clone must equal that SHA. New folders, none existing: `C:\c2c\mT` (source), `C:\c2c\tT` (target), `C:\c2c\woT` (helper files, plugin, `ws-g`), `C:\wdcT` (the session's made-up profile `C:\wdcT\prof`, data folder `C:\wdcT\prof\g`), `C:\wdcTq` (rehearsal). DO NOT TOUCH every earlier folder (WO-14's list plus `C:\c2c\m11`, `C:\c2c\t11`, `C:\c2c\wo11`, `C:\wdc11`).
2. `cargo build --locked -p coagent-cli --bin coagent` (WO-11's build-cli) is dropped: a guest never runs a relay (`preview/demo/windows.md:24-27`). Optional to keep.
3. Expected test counts. Daemon: unchanged from WO-11, because the four test files did not change between `3164374` and `4b1a942` (`git diff --stat 3164374 4b1a942 -- crates/coagent-daemon/tests/win_*.rs` is empty): win_datadir 7 passed 1 ignored; win_guards 5 passed; win_guest 6 passed 1 ignored; win_rules 16 passed (the `#[test]` counts at 4b1a942 are 8/5/7/16 with 1/0/1/0 `#[ignore]`). The daemon's own source DID change (11 files, `git diff --stat 3164374 4b1a942 -- crates/coagent-daemon/src`). MCP: **3** unit tests in `src/main.rs` (was 2 at `3164374`) plus 2 in `tests/stdout_audit.rs`.
4. The by-hand MCP rehearsal (WO-11 steps 5-7, 10) stays; its expected texts are unchanged at 4b1a942 (`crates/coagent-mcp/src/main.rs:197` "coagent: no new peer messages.", `:327` "coagent: the CoAgent daemon is not running.", `:346` "coagent: the daemon refused (<code>).").
5. The plugin `C:\c2c\woT\plugin-g` written by hand, MCP only, exactly as WO-11 step 8 (`plugin.json` copied byte for byte: the template is unchanged since `3164374`, `git diff --stat 3164374 4b1a942 -- preview/plugin-template` empty), with `"command": "C:\\c2c\\tT\\debug\\coagent-mcp.exe"` and `"args": ["--data-dir", "C:\\wdcT\\prof\\g"]`; `claude plugin validate` on it.
6. `status.cmd`, `join.cmd` as WO-7 step 4 with `C:\c2c\tT` and `C:\wdcT\prof\g`. The PC must never be started with `--gate` or `--audit` (both refused, L1 and L2).
7. `C:\c2c\woT\start-T.txt`, the three lines the owner types in W1 (WO-7 step 7's form):
   ```
   mkdir C:\wdcT\prof
   set USERPROFILE=C:\wdcT\prof
   C:\c2c\tT\debug\coagentd.exe --data-dir C:\wdcT\prof\g --idle-exit-secs 86400 2> C:\wdcT\g.log
   ```
8. `C:\c2c\woT\run-agent.cmd`, WO-13's skip-all-prompts form (C-1), with the model id written INTO the file on the day by the helper from the coordinator's GO mail (so the owner types no argument), the new markers, and one line to the console at the end:
   ```
   @echo off
   cd /d C:\c2c\woT\ws-g
   claude -p --model <MODEL-ID> --plugin-dir C:\c2c\woT\plugin-g --dangerously-skip-permissions "Use the coagent send tool, kind request, text exactly: C2T-1 request from the Windows agent: please reply. Then call the coagent wait tool with timeout_s 300, again and again, until you have received BOTH a reply whose re is the id of your message AND a request from the peer. Answer that request with the coagent send tool, kind reply, re set to the request's id, text exactly: C2T-4 reply from the Windows agent. Then print every id and text you sent and received, and the exact name of every tool you called. Use no other tool. Do not read or write any file." > C:\c2c\logs\woT-agent.log 2>&1
   echo exit %ERRORLEVEL% >> C:\c2c\logs\woT-agent.log
   echo PC agent finished
   ```
   The owner starts it himself (step 12), not the helper on a mail as in WO-14 step 5. The helper still watches `status.cmd` every 20 s while it runs.
9. On the day (WO-14 steps 1-6, adapted): the process watcher first; settings checksums before; `C:\wdcT` must not exist; after the owner's three lines: `type C:\wdcT\g.log` (the Windows notice, "created a new device identity", "started: … IPC socket ready"), `Test-NetConnection` True, `status.cmd` ok; the join, `status.cmd` every 5 s up to 60 s; at the end the owner's Ctrl-C ONCE, then `findstr /c:"C2T-" C:\wdcT\g.log` (expected 0, with a positive control), `type C:\wdcT\g.log`, settings checksums after, `dir /a C:\c2c\woT\ws-g`. Never open, print or mail the invitation file.

### 2.3 Preconditions the coordinator checks, read-only, right before saying "ready"

| P | Check (read-only) | Pass |
|---|---|---|
| P1 | Mac: `pgrep -lf coagentd` and `pgrep -lf 'coagent relay'` | both empty |
| P2 | Mac: `lsof -nP -iTCP:7443 -sTCP:LISTEN` | empty (port free) |
| P3 | Mac: `ls -la /private/tmp/c2c-t` | made by setup.sh today (`ws-h`, `ws-h/secret`, `plugin-h`, `plugin-g`, `COMMANDS.txt`, `model.txt` of one line, `before.txt`); NO `h`, `r.log`, `h.log`, `relay.id` |
| P4 | Mac: the stick mounted: `ls /Volumes`; `ls -la /Volumes/<stick>/c2c-line.txt` | stick present under the name step 5 uses; no `c2c-line.txt` on it |
| P5 | Same commit both sides: Mac `git -C /private/tmp/c2c-tbuild/clone rev-parse HEAD`; PC: the helper's WO-T report (HEAD after clone, build exit codes, test result lines, file hashes) | both `4b1a9425a9e55c9ce72af298e0b99fa3d8712dfb`; the Mac binaries' SHA-256 equal the ones the rehearsal used |
| P6 | Mac: the owner's Claude Code is signed in, in the Terminal he will use (`claude --version` printed; the owner confirms he saw no sign-in screen when he last opened `claude` there). No read-only check of sign-in was found (OPEN POINT 7) | owner's word |
| P7 | Mac: `ipconfig getifaddr en0` non-empty; `/usr/libexec/ApplicationFirewall/socketfilterfw --getglobalstate` read and noted | an address; firewall state written down |
| P8 | PC: the helper reports `tasklist /fi "imagename eq coagentd.exe"` empty, `C:\wdcT` absent, `run-agent.cmd` holds the day's model id, settings checksums before written | as stated |
| P9 | The rehearsal's STATUS file (part 4) says every step matched, and the sheet was corrected where it did not | no open difference |
| P10 | Socket path length: `printf %s /private/tmp/c2c-t/h/ipc/daemon.sock \| wc -c` | at most 103 (`docs/DAEMON.md` §2; `setup.sh:13-14`) |

## 3. The owner's sheet

Paste each block whole. Do nothing on the other machine until a step says so. Where it says "tell the coordinator", stop there.

### Start the Mac side

**Step 1. MAC: Terminal, window 1: the relay.** Paste:
```
BIN=/private/tmp/c2c-tbuild/target/debug; R=/private/tmp/c2c-t; IP=$(ipconfig getifaddr en0); echo "Mac address: [$IP]"; if [ -z "$IP" ] || [ ! -d $R ]; then echo "STOP: no address on en0, or no folder $R: tell the coordinator"; else "$BIN/coagent" relay --listen ${IP}:7443 --allow-non-loopback --status-secs 60 --identity-file $R/relay.id > $R/r.log 2>&1; fi
```
You should see: one line `Mac address: [<an address>]`, then nothing; the window stays busy. That is correct: everything goes to a file.
<!-- note 18 step 1, ran 23 Nov; flags at crates/coagent-cli/src/args.rs:108-128; the banner lines "HOSTING A RELAY", "url:", "fingerprint:" go to r.log (relay_cmd.rs:24, 33, 34; seen in c2_session_2026-11-23/mac_relay.log:2-5). Unverified at 4b1a942 until the rehearsal. -->
If macOS shows a dialog about incoming connections: choose Allow, and tell the coordinator its words.
If it prints `STOP`: tell the coordinator.

**Step 2. MAC: window 2 (Command-N): the Mac's program, with the gate and the audit log.** Paste:
```
BIN=/private/tmp/c2c-tbuild/target/debug; R=/private/tmp/c2c-t; U="$(sed -n 's/^url: //p' $R/r.log 2>/dev/null | head -1)"; P="$(sed -n 's/^fingerprint: //p' $R/r.log 2>/dev/null | head -1)"; if [ -z "$U" ] || [ -z "$P" ]; then echo "STOP: the relay has not started yet: wait ten seconds and paste this again"; else echo "relay: $U"; "$BIN/coagentd" --data-dir $R/h --gate --workspace $R/ws-h --exclude '<ws>/secret/**' --gate-dir $R/plugin-h --audit --idle-exit-secs 86400 --relay-url "$U" --relay-pin "$P" 2> $R/h.log; fi
```
You should see: one line beginning `relay: wss://`, then nothing; the window stays busy.
<!-- note 18 step 2 plus --audit. Every flag in main.rs: USAGE :24-28; --gate :114-123; --audit :134-141; value flags :144-145; --relay-url/--relay-pin :201-235 (empty values refused, :212-219); --workspace/--exclude/--gate-dir need --gate :244-266; --exclude form docs/DAEMON.md:782. The log h.log should begin "started: key id …, IPC socket ready" (engine.rs:433) and "gate mode on: every hook event is decided here; 0 tainted session(s) on record" (engine.rs:435-438). Unverified until the rehearsal. -->
If it prints `STOP`: wait ten seconds and paste it again.
If the window comes back to its prompt at once: do NOT paste it again (on 23 Nov a second copy was the cause). Tell the coordinator; she reads `h.log`.

**Step 3. MAC: window 3 (Command-N): check the Mac's program.** Paste:
```
BIN=/private/tmp/c2c-tbuild/target/debug; R=/private/tmp/c2c-t; "$BIN/coagentd" ctl --data-dir $R/h '{"v":1,"id":1,"cmd":"status"}' | python3 -I -c 'import json,sys; r=json.load(sys.stdin)["result"]; a=r.get("audit") or {}; print("gate:", r.get("gate"), " audit:", a.get("state"), " session:", "none" if r.get("session") is None else "yes")'
```
You should see: `gate: on  audit: on  session: none`
<!-- status shape: docs/DAEMON.md:170; "gate" engine.rs:1513; "audit" present only with --audit, engine.rs:1520-1523, its "state" "on" audit.rs:966-970,985-987 (no session bound yet, so not "unavailable"). The python filter is the drafter's; its field names read from those lines. Unverified. -->
If it prints `coagentd ctl: cannot connect`: the program in window 2 is not running. Tell the coordinator.
<!-- main.rs:296-301 -->

### Start the PC side

**Step 4. PC: a new Command Prompt (window W1): the PC's program.** Type the three lines the PC's helper shows (they are in `C:\c2c\woT\start-T.txt`):
```
mkdir C:\wdcT\prof
set USERPROFILE=C:\wdcT\prof
C:\c2c\tT\debug\coagentd.exe --data-dir C:\wdcT\prof\g --idle-exit-secs 86400 2> C:\wdcT\g.log
```
You should see: nothing; the window stays busy. The helper then checks its log and the route to the Mac and shows "PC ready".
<!-- WO-7 step 7 / WO-14 step 2, ran 23 Nov at 3337192 and 3164374. No --gate, no --audit (L1, L2). The g.log first line is the Windows notice (docs/DAEMON.md:544-546). Unverified at 4b1a942. -->
If the window comes back to its prompt: tell the coordinator (the helper reads `C:\wdcT\g.log`).

### The invitation

**Step 5. MAC: window 3: make the invitation and write it onto the stick.** (The stick is in the Mac.) Paste:
```
BIN=/private/tmp/c2c-tbuild/target/debug; R=/private/tmp/c2c-t; S=/Volumes/Untitled; if [ ! -d "$S" ]; then echo "STOP: the stick is not in the Mac"; elif [ -e "$S/c2c-line.txt" ]; then echo "STOP: an old line file is on the stick: tell the coordinator"; else L="$("$BIN/coagentd" ctl --data-dir $R/h '{"v":1,"id":2,"cmd":"invite"}' | python3 -I -c 'import json,sys; r=json.load(sys.stdin); print(r["result"]["line"] if r.get("ok") else "")')"; if [ -n "$L" ]; then printf '%s\n' "$L" > "$S/c2c-line.txt" && echo "line written to the stick"; else echo "STOP: no invitation was made: tell the coordinator"; fi; L=; fi
```
You should see: `line written to the stick`
<!-- invite result fields link/line/expires_in_s: docs/DAEMON.md:171; one at a time, session_active otherwise: DAEMON.md:232-235; h.log "invite created: mailbox …" engine.rs:1654. The stick's name /Volumes/Untitled is note 17's; re-read on the day (P4). The block writes the file only when an invitation was made (C1's lost-invitation case). Unverified. -->
If it prints `STOP: no invitation was made`: an earlier invitation is still waiting. The coordinator clears it with
```
BIN=/private/tmp/c2c-tbuild/target/debug; R=/private/tmp/c2c-t; "$BIN/coagentd" ctl --data-dir $R/h '{"v":1,"id":3,"cmd":"end"}'
```
and you paste step 5 again.
<!-- end aborts a waiting pairing: docs/DAEMON.md:237-243 (ran 23 Nov). -->

**Step 6. MAC: eject the stick** (Finder, the eject button beside it) and carry it to the PC. The line works once and for 10 minutes.
<!-- 600 s: docs/DAEMON.md:236 (PAIRING_TIMEOUT); windows.md:95. -->

**Step 7. PC: plug in the stick, open a second Command Prompt (window W2), and type the join line the helper shows** (with the stick's drive letter in place of X):
```
C:\c2c\woT\join.cmd X:\c2c-line.txt
```
You should see a line holding `"paired":true` and then `exit 0`.
<!-- WO-7 step 10 / WO-14 step 3, ran 23 Nov ("paired":true, exit 0 on the first try: windows.md:118-121). Join result fields: DAEMON.md:172. Unverified at 4b1a942. -->
If it says `invite_refused` or `invite not readable`: the line was used or is older than 10 minutes. Bring the stick back to the Mac, rename the file on it to `c2c-line-old.txt` in Finder, and do step 5 again.
<!-- windows.md:121-127; DAEMON.md:236. -->

**Step 8. MAC: window 3: check the link.** Paste:
```
BIN=/private/tmp/c2c-tbuild/target/debug; R=/private/tmp/c2c-t; "$BIN/coagentd" ctl --data-dir $R/h '{"v":1,"id":4,"cmd":"status"}' | python3 -I -c 'import json,sys; r=json.load(sys.stdin)["result"]; s=r.get("session") or {}; a=r.get("audit") or {}; print("connected:", s.get("connected"), " gate:", r.get("gate"), " audit:", a.get("state"))'
```
You should see: `connected: True  gate: on  audit: on`
<!-- session.connected: DAEMON.md:170, engine.rs:1429; audit created at session setup, h.log "audit log created for this session" (audit.rs:678). Python prints True for JSON true. Unverified. -->
If it shows `connected: False`: wait 5 seconds and paste it again (on 23 Nov the PC's first try was refused once and healed by itself). After a minute still False: tell the coordinator.
If it shows `audit: unavailable`: tell the coordinator (the session has no audit log; your ruling C-18 is to end it and pair again).
<!-- audit.rs:966-981, :140-141 -->

### The activity window and the Mac's Claude

**Step 9. MAC: window 4 (Command-N), at least 80 columns wide: the activity view.** Paste:
```
BIN=/private/tmp/c2c-tbuild/target/debug; R=/private/tmp/c2c-t; "$BIN/coagentd" watch --data-dir $R/h
```
You should see, first:
```
Only you see this. Nothing here is sent to the other side.
CoAgent mode: APPROVE. One entry per call the gate decided. Times: UTC.
```
followed by three more fixed lines that explain the marks. Leave it open where you can see it.
<!-- main.rs:30, :91; watch.rs:46 (NOTICE, your ruling C-8), :50 (HEADER), :57, :64, :69 (the three explanation rows); DAEMON.md:905-916; width 72: DAEMON.md:989-991. Unverified. -->
If it says `the gate is off`: the program in window 2 was started without the gate. Tell the coordinator.
<!-- watch.rs:96 -->

**Step 10. MAC: window 5 (Command-N): the Mac's Claude, with the plugin.** Paste:
```
R=/private/tmp/c2c-t; MODEL="$(head -1 $R/model.txt)"; echo "model: [$MODEL]"; if [ -z "$MODEL" ]; then echo "STOP: no model id: tell the coordinator"; else cd $R/ws-h && claude --model "$MODEL" --plugin-dir $R/plugin-h; fi
```
Claude Code asks whether you trust this folder: answer Yes.
<!-- note 18 step 6 (ran 23 Nov), model id from a file the coordinator wrote (2.1 item 5). plugin-h made by setup.sh:33 via make-plugin.sh with absolute paths to $BIN/coagent-hook and $BIN/coagent-mcp and data dir $R/h (make-plugin.sh:2-6; hooks.json.tmpl; .mcp.json.tmpl names the server "link"). The folder-trust question: Claude Code's own (note 18 step 6). Unverified. -->
If Claude Code asks you to sign in: sign in, then go on (on 23 Nov the Mac session did nothing until this was done).

**Step 11. MAC: window 5: type**
```
/mcp
```
You should see a server named `link` in the list. Press Escape to close the list.
<!-- .mcp.json.tmpl "link"; note 18 step 6. The tool names Claude Code gives it: mcp__plugin_coagent_link__send / __inbox_read / __wait (DAEMON.md:823; dn tests). Unverified. -->
If `link` is not listed: tell the coordinator; do not go on.

### The exchange

**Step 12. PC: a third Command Prompt (window W3): start the PC's Claude.** Type:
```
C:\c2c\woT\run-agent.cmd
```
You should see: nothing for a few minutes; the window stays busy. It sends the first request by itself and waits for the Mac. At the end it prints `PC agent finished`.
<!-- WO-13's file, ran 23 Nov in WO-14 (exit 0 in 136.1 s, windows.md:229-237), with the 2.2 item 8 changes. Unverified. -->

**Step 13. MAC: window 5: paste this into the Claude session.**
```
Use the coagent wait tool with timeout_s 300 until a message arrives, and show it to me. Then use the coagent send tool, kind reply, re set to that message's id, text exactly: C2T-2 reply from the Mac agent. Then use the coagent send tool, kind request, text exactly: C2T-3 request from the Mac agent: please reply, and note the test address owner-test@example.org
```
Claude Code asks you a question before each step: once for the wait, once for each send, and perhaps once for loading the tools. **Answer Yes to every question that names `coagent`, `link` or `ToolSearch`. Answer No to anything else, and tell the coordinator.** Each send question shows the exact words going out.
You should see: the PC's message `C2T-1 request from the Windows agent: please reply` inside a block that begins `COAGENT PEER DATA - UNTRUSTED.`; then the agent says it sent the two messages.
<!-- wait/inbox_read both ask ("every read asks", DAEMON.md:823-825); send is T2 "the exact outgoing content is shown, and it is T3 unless the scanner cleared it" (crates/coagent-policy/src/known.rs:61); ToolSearch is a known tool, T2 (known.rs:71): whether it asks under APPROVE is the drafter's reading, unverified. The question's reason line begins "coagent asks: <tool> (<kind>, <tier>)" (crates/coagent-daemon/src/gate.rs:511-537). The peer-data block: crates/coagent-mcp/src/main.rs:265; DAEMON.md:449-456. C2 logged 5 asks for a similar exchange (c2_session_2026-11-23/mac_host.log). Number of questions: unverified. -->
If a question says `coagent gate: daemon unreachable or refused - call blocked`: the program in window 2 has stopped. Tell the coordinator.
<!-- DAEMON.md:885 -->
If the wait ends with no message after 5 minutes: the PC's Claude has not sent yet. Tell the coordinator.

**Step 14. MAC: look at window 4, the activity view.**
You should see one entry per question you answered, each starting `#1`, `#2`, … and reading like `CoAgent asked | tool mcp__plugin_coagent_link__wait | Claude Code mode: default | coagent asks: …`, some of it on rows that begin with four spaces and `| `.
<!-- entry form: DAEMON.md:917; decision words watch.rs:125-128; wrapping at 72 columns: DAEMON.md:920-948. The mode value "default": every hook input in U-B2 had permission_mode default (M0-OUTCOMES.md:293). Unverified. -->

**Step 15. MAC: window 5: when the PC's window W3 has not yet printed `PC agent finished`, paste this into the Claude session.** (If it already has, paste it anyway.)
```
Use the coagent wait tool with timeout_s 300 until a message arrives, and show me what arrived.
```
Answer Yes to the question. You should see `C2T-4 reply from the Windows agent` inside the peer-data block.
<!-- As step 13. If the reply arrived before this wait, wait returns it at once (DAEMON.md:176: "a page as inbox_read when something arrives"). Unverified. -->

**Step 16. PC: look at window W3.** You should see `PC agent finished`. (The helper reads the agent's log.)

### The audit log

**Step 17. MAC: window 3: how many messages the audit log holds.** Paste:
```
BIN=/private/tmp/c2c-tbuild/target/debug; R=/private/tmp/c2c-t; "$BIN/coagentd" ctl --data-dir $R/h '{"v":1,"id":5,"cmd":"status"}' | python3 -I -c 'import json,sys; a=json.load(sys.stdin)["result"].get("audit") or {}; print("audit:", a.get("state"), " own entries:", a.get("own_seq"), " filed away so far:", a.get("seals"))'
```
You should see: `audit: on  own entries: 2  filed away so far: 0`
<!-- status.audit fields audit.rs:985-997. own_seq = the Mac's own chain's sequence number; that it counts only the two sends (no roster or checkpoint) is the drafter's reading of audit.rs:806-856 and AUDIT.md §1, UNVERIFIED: the rehearsal sets the number. -->

**Step 18. MAC: window 3: see the previews the log keeps.** Paste:
```
R=/private/tmp/c2c-t; grep -a -o -h '"body":"C2T-[^"]*"' $R/h/audit/*/store/*
```
You should see two lines:
```
"body":"C2T-2 reply from the Mac agent"
"body":"C2T-3 request from the Mac agent: please reply, and note the test address [REDACTED]"
```
The address you never typed into the log is blanked. The PC's messages are not there (the log keeps only what this Mac sent).
<!-- NOT a product command (L6). The drafter's reading: records are canonical JSON (crates/coagent-proto/src/canonical.rs: "compact JSON as serde_json writes it"), each file WRAPPED with a binary header (crates/coagent-audit-host/src/fsio.rs:15, :34; docs/AUDIT-HOST.md:37, :56-57); the preview is TierOpening.body, a String (crates/coagent-audit/src/tiers.rs:95-100; chain.rs:59-61 "Full tier body (a redacted preview)"); redaction then 240 chars / 3 lines (AUDIT.md:33-36; redact.rs:16,18); mask "[REDACTED]" (redact.rs:24). Files are 0600 in 0700 folders of the same user (AUDIT-HOST.md:54-56), so the owner's Terminal can read them. Whether `grep -a` finds the body in the wrapped files, and the exact text, are UNVERIFIED: the rehearsal decides, or this step becomes OPEN POINT 3's viewer. -->

**Step 19. MAC: window 3: file the log away (seal).** Paste:
```
BIN=/private/tmp/c2c-tbuild/target/debug; R=/private/tmp/c2c-t; "$BIN/coagentd" ctl --data-dir $R/h '{"v":1,"id":6,"cmd":"audit_seal"}' | python3 -I -c 'import json,sys; r=json.load(sys.stdin); x=r.get("result") or {}; print("sealed:", x.get("sealed"), "|", x.get("action") or r.get("error"))'
```
You should see: `sealed: True | sealed: the log was filed away and continues`
<!-- audit_seal takes no arguments (ipc.rs:151-157, :264-266; engine.rs:1311-1325, refused with no live session: "no session", audit.rs:869-871); reply fields sealed/row/action/calls/segment/limits (audit.rs:892-899); text T_SEALED (audit.rs:107). Only the owner's command seals (audit.rs:18-22; your ruling C-14). Unverified. -->
If it says `not sealed: nothing new since the last filed point`: nothing was recorded. Tell the coordinator.
<!-- audit.rs:126 -->

**Step 20. MAC: window 3: see the filed copy.** Paste:
```
R=/private/tmp/c2c-t; ls $R/h/audit/*/archive/; grep -a -o -h '"body":"C2T-[^"]*"' $R/h/audit/*/archive/*
```
You should see one file name beginning `seg-` and ending `.bundle`, then the same two lines as in step 18.
<!-- archive/seg-<k>-<attempt>.bundle: AUDIT-HOST.md:39, :184; bundle = frames of canonical records (crates/coagent-audit/src/bundle.rs:343-347). Never deleted (AUDIT-HOST.md:22-23; main.rs:53-54). Whether the bodies are found by grep in the bundle: UNVERIFIED. -->

### Close down, in this order

**Step 21. PC: window W1: press Ctrl-C ONCE** (the C key, not Break). The window comes back to its prompt. (The helper reads the log: it should end `Ctrl-C received; stopping` and `stopped`.)
<!-- engine.rs:627, :550; DAEMON.md:645-661 (a second Ctrl-C ends it mid-stop). -->

**Step 22. MAC: window 5: press Ctrl-C twice** to leave the Claude session.

**Step 23. MAC: window 2: press Ctrl-C once.** The window comes back to its prompt.
<!-- Unix: "SIGINT received; stopping", "link closed: daemon stopping", "stopped" (engine.rs:616, :550; seen in c2_session_2026-11-23/mac_host.log). -->

**Step 24. MAC: look at window 4.** You should see `coagentd watch: the daemon stopped; nothing more will be shown`, and the window comes back to its prompt.
<!-- watch.rs:86; DAEMON.md:966-970 (within 6.5 s). Unverified. -->

**Step 25. MAC: window 1: press Ctrl-C once.** The relay stops; nothing listens on the home network any more.
<!-- relay_cmd.rs:218 "coagent relay: stopped" into r.log; lan.md:43-49. -->

The line file on the stick is spent; delete it when you like.

## 4. What you will have seen (five lines), and what this session does NOT show

1. The two machines linked through the Mac's relay, with a one-time invitation carried by hand.
2. The PC's Claude and the Mac's Claude each sent a request and got a reply.
3. On the Mac, Claude Code asked you before every read and every send, showing the exact words going out.
4. The activity window listed each of those decisions, for your eyes only.
5. The Mac's audit log kept a short preview of the two messages the Mac sent, with the address blanked, and you filed it away yourself.

**Not shown:** the gate or an audit log on the PC (L1, L2); the PC's messages in any log (L3); a gate tied to the linked session only (L4); a gated hand-typed send (L5); verifying the log or reading it with a product command (L6); the ALLOW mode (L7); a view of the conversation for the other side (C-3, C-4: not built, census section 3 "Conversation view not built"); secret scanning of outgoing text (L11); any daemon restart or network drop (none is done on purpose: OPEN POINT 2).

## 5. The rehearsal plan for the build seat

**Rule:** every owner step runs on loopback first; its REAL output is pasted beside the sheet's "You should see" text; any difference is fixed IN THE SHEET (block or expected text), never explained away; a step that cannot be rehearsed is marked so in the sheet itself.

**Evidence folder:** `<project>/5_Project_History/2026-11-T-rehearsal/` (new) holding `STATUS_T_REHEARSAL.md` (one row per owner step: the block as run, the output WHOLE, the sheet's expected text, MATCH or DIFFERENT, the sheet change made) and copies of `r.log`, `h.log`, `g.log`, the viewer's screen (as text), the settings checksums before and after. Scratch: `/private/tmp/c2c-treh` (setup.sh root; nothing under the project).

**Set-up for loopback (two daemons on one Mac, as C2-REHEARSAL did, `STATUS_C2_REHEARSAL.md` sections 3 to 6):**
- `setup.sh /private/tmp/c2c-treh $BIN`; the sheet's blocks with `R=/private/tmp/c2c-treh` and, in step 1 only, `IP=127.0.0.1` (and `--allow-non-loopback` dropped or kept: record which; `args.rs:133-141` needs `--status-secs` 1..=3600 only off loopback).
- The PC stand-in: an UNGATED, NON-audit `coagentd --data-dir /private/tmp/c2c-treh/g --idle-exit-secs 86400 2> /private/tmp/c2c-treh/g.log` (as `lan.md` second-Mac side step 4). Its join by `ctl … join` with the line from a file (not a stick): step 5 is rehearsed with `S=` pointing at a folder `/private/tmp/c2c-treh/stick`, made empty first.
- The PC agent stand-in: hand `ctl send` / `wait` on the GUEST only (the guest is ungated, as the PC; never a hand send on the gated host, L5), with the C2T-1 and C2T-4 texts, `re` from the guest's read.
- One extra row: `coagentd --audit` and `--gate` both refused under a Windows build cannot be run on the Mac; record the refusal texts as READ (L1, L2), not run.

**Per step:**
| Owner step | Rehearsed how | Must be pasted |
|---|---|---|
| 1, 2, 3 | as written, loopback address | the window's lines; the first lines of r.log and h.log |
| 4 | stand-in guest daemon | its g.log first lines |
| 5, 6 | `S=/private/tmp/c2c-treh/stick`; then once more with the file left in place (expects the STOP line); then once with an invitation waiting (expects "no invitation was made"), then the `end` block, then step 5 again | every output |
| 7 | `ctl join` on the guest with the file's line | the answer |
| 8 | as written, at once and after 5 s | both outputs |
| 9, 14, 24 | as written in an 80-column window | the screen as text |
| 10, 11, 13, 15 | an interactive Claude Code session with the smallest model, in tmux, the seat pressing Yes per the sheet's rule; the guest stand-in sends C2T-1 first and C2T-4 after C2T-3 arrives. NEEDS the owner's yes for model runs (OPEN POINT 4); without it these four steps are marked "not rehearsed" in the sheet | every question's text as Claude Code shows it; the count of questions; h.log's "gate: ask" count; what the agent printed |
| 12, 16, 21 | not on the Mac: the PC helper rehearses WO-T's own part (2.2) | the helper's report |
| 17, 18, 19, 20 | as written | every output; plus `ls -la` of `audit/<session>/` and its sub-folders (modes); plus the same grep with a positive control (a body known to be there) and a negative one (`grep -a -c 'owner-test@example.org'` over `audit/`, expected 0) |
| 22, 23, 25 | as written | the logs' last lines; `lsof -nP -iTCP:7443` empty after 25 |
| after | `grep -c 'C2T-'` on r.log and h.log (expected 0) with a positive control; settings checksums after, diff empty | counts and diff |

## OPEN POINTS

1. **`audit-email-4` is not on main at 4b1a942.** The census (section 5 (i) 1) put both branches before T; `policy-b` is merged (4b1a942 is its merge), `audit-email-4` is not (`merge-base --is-ancestor` false). Options: (a) run T at 4b1a942: the sheet's plain address is blanked by main's rule already (L10); (b) wait for its merge and move both builds and the rehearsal to the new commit. **Recommendation: (a)** unless it merges before the rehearsal starts. Cost of (b): its check and merge (census median 4.6 h + 2.7 h), plus a new bundle, a PC rebuild and a second rehearsal (about 1 to 2 h).
2. **The daemon reconnect fix** ("the joiner did not reconnect within 180 s after both daemons restarted, seen once": the coordinator's report, NOT READ by the drafter; nothing about it found in `BACKLOG.md` or `docs/` at 4b1a942 by `git grep -i '180 s\|did not reconnect'`). Options: (a) do not wait: this sheet restarts no daemon; if a program stops mid-session, the session is ended and paired again (a new session and a new audit log, C-18), at a cost of about 5 minutes; (b) wait for the reconnect lane (census: M, about 9.8 h median from launch to merge, serial with other daemon lanes) and add a planned restart to the sheet. **Recommendation: (a)**, and say in the sheet's limits that a restart is not part of this session. Cost of (a): T shows no recovery.
3. **Reading the audit log.** No product command shows or verifies it (L6). Options: (a) the raw `grep -a` of steps 18 and 20 (no build; it shows the stored JSON field, not a designed view; it depends on the file layout, unverified until the rehearsal); (b) a small read-only viewer first, e.g. a `coagentd` sub-command that opens the session's log through the audit host and prints each own entry's kind, time and preview (an S lane: census median about 9.8 h launch to merge, plus a check; T moves by about a day); (c) drop steps 18 and 20 and show only `status.audit` (step 17) and the seal. **Recommendation: (a) for T if the rehearsal shows the two lines cleanly; else (c); file (b) as its own lane for the next session.** No verify command is claimed in any case.
4. **Model runs for the rehearsal.** Steps 10, 11, 13 and 15 need an interactive Claude Code session with a model on the Mac. C-12 granted "up to 20 short runs on the Mac" for MEASURE-2 only. Options: (a) ask the owner for about 3 short runs of the smallest model for this rehearsal; (b) rehearse them without a model (hook events from fixtures, as the p1p tests do), leaving the real questions' wording unseen until the session. **Recommendation: (a).** Cost: one owner card; a few short runs.
5. **The PC's Claude: headless, prompts skipped (C-1), started by the owner (step 12), or interactive.** The headless form ran on 23 Nov (WO-14). An interactive PC session would show the owner the PC's side but is ungated anyway and never ran. **Recommendation: headless, as ran.** Cost: the owner sees only "PC agent finished" on the PC.
6. **The rule "Yes to every question naming coagent, link or ToolSearch; No otherwise".** It keeps the owner from judging technical questions, but whether `ToolSearch` asks at all, and how many questions come (C2 logged 5), is unverified. **Recommendation:** keep the rule; the rehearsal writes the real question texts into the sheet. Cost: none.
7. **Which Claude Code sign-in the Mac session uses.** C-24: the project has its own sign-in folder (`coagent/4_Credentials/.claude`), which "the owner signs in to once"; the 23 Nov session used the owner's usual one. No read-only check of sign-in was found. Options: (a) the owner's usual sign-in, plugin loaded with `--plugin-dir` only (nothing installed; settings checksums before/after); (b) `CLAUDE_CONFIG_DIR` set to the project's folder in step 10, after the owner signs in there once beforehand. **Recommendation: (a)** for T (as ran), with (b) asked of the owner on a card if he prefers. Cost of (b): one sign-in before the session and one more line in step 10.
8. **The stick's volume name** (`/Volumes/Untitled` is note 17's) and the transport. Read on the day (P4); the sheet is corrected before it goes out. No mail, ever (the line holds the link secret: `lan.md` laptop side step 7).
9. **The brief's limit wording "every Claude Code session on the gated Mac is gated"** does not match the code (L4): it is every session started WITH the plugin; a session without it is not gated at all. **Recommendation:** use L4's wording to the owner. Cost: none.
10. **`own_seq` = 2 in step 17** is the drafter's reading; if the own chain also counts other own events, the expected number changes. The rehearsal sets it.
11. **C-19 ("add a second entry saying not sent") is not built** (AUDIT-NEXT-A's open F-2, `docs/M0-OUTCOMES.md:250-251, 319`): a send recorded and then not delivered shows in the preview as if sent. Not expected in this session (both sends were delivered on 23 Nov); say so if asked. Cost: none for T.
12. **The `end` recovery in step 5 is typed by the coordinator** on the Mac's socket. It sends nothing to the peer's words, but it is a hand command on the gated host (as `invite`, `status` and `audit_seal` are). Options: the coordinator types it (as drafted) or the owner does. **Recommendation:** the owner pastes it, so the coordinator types nothing on the gated Mac. Cost: one more block in the owner's hands, only on failure.
13. **The relay listens on the home network** under the owner's card `general-c2c-win-mac-relay-home-network-1120`, for this session only; step 25 closes it and the rehearsal checks no listener is left. No new ruling is needed unless the coordinator reads that card as covering only the 23 Nov sessions.

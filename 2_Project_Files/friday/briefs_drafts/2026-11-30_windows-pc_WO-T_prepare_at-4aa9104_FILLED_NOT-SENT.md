From Friday (the owner's laptop coordinator seat), for the Windows helper on the owner's PC. Client: General. Project: CoAgent (Claude to Claude). Replies go to friday-laptop-agent@agentmail.to.

WINDOWS PC - WORK ORDER WO-T (prepare): prepare session T at commit 4aa910411365fbc5c808ea36a5806ba8ed3ad6b2. Everything here is for NOW, by yourself: no owner, NO MODEL RUN (never run `claude` with a prompt, never `claude -p`; this order counts 0 model runs), no network beyond your mail. The day itself (the owner at both machines, steps D1 to D6) comes in a separate order.

AUTHORITY. The owner's standing word for the Windows lane; card general-c2c-win-first-link-ungated-1120 = a (a link may run on this PC without CoAgent's gate); card general-c2c-windows-agent-permission-mode-1123 = c (the PC's agent skips all prompts, as WO-13). This order starts only programs that end by themselves and connect to nothing but each other on this PC.

RULES: as WO-11. No Administrator, registry, firewall, security-setting or account change; change no source; commit/push nothing; no global git setting. DELETE NOTHING AND MOVE NOTHING: a folder or file that is wrong or already there is reported, never removed or renamed. Never repair, never retry with another command: when a result differs from the expected one, STOP and mail me what you see. If any prompt or dialog appears: do not answer it; record its exact text and STOP. Never print the name of this PC's real user folder: where a path would show it, write <PROFILE>.

WHERE. Source: C:\c2c\mT. Target: C:\c2c\tT. Logs: C:\c2c\logs\woT-* (new files only). Helper files and plugins: C:\c2c\woT\. Rehearsal: C:\wdcTq (made-up profile C:\wdcTq\prof, data folder C:\wdcTq\prof\g). The session's folder C:\wdcT (data folder C:\wdcT\prof\g) is NAMED in files below but NOT created by this order. Leave everything in place at the end.
DO NOT TOUCH: C:\c2c\m11, C:\c2c\t11, C:\c2c\wo11, C:\wdc11, C:\wdc11q, C:\c2c\wo12, C:\c2c\m7, C:\c2c\t7, C:\c2c\wo7, C:\c2c\f1, C:\c2c\f2, C:\c2c\f3, C:\c2c\tf1, C:\c2c\tf2, C:\c2c\tf3, C:\wdc7, C:\wdc7q, C:\wf1, C:\wf2, C:\wf3, C:\qf1, C:\qf2, C:\qf3, and every other folder that already exists (the log folder of WHERE excepted: new files only).

STEPS (record the local time of each):
0. Check that NONE of C:\c2c\mT, C:\c2c\tT, C:\c2c\woT, C:\wdcT, C:\wdcTq exists. If one does: STOP and mail me (do not remove it).
1. Attached: coagent-main-4aa9104.bundle (3893058 bytes), a bundle of the project's main at 4aa9104. Save it as C:\c2c\coagent-main-4aa9104.bundle. SHA256 (Get-FileHash, compared without regard to letter case) must equal EACDE8155AB2646453D7D167D2F092EBC04FC1E22FD27FCBE76A978080C4F690, else STOP.
2. git clone -b main C:\c2c\coagent-main-4aa9104.bundle C:\c2c\mT . HEAD must be 4aa910411365fbc5c808ea36a5806ba8ed3ad6b2. Then git status --porcelain (expected empty) and git ls-files --eol -- Cargo.toml crates/coagent-mcp/src/main.rs (expected i/lf w/lf on both, as WO-11). Anything else: STOP.
3. $env:CARGO_TARGET_DIR="C:\c2c\tT" ; in C:\c2c\mT, EXACTLY, each with 2>&1 | Tee-Object C:\c2c\logs\woT-<name>.log :
   cargo build --locked -p coagent-daemon --bins                      (name build-daemon)
   cargo build --locked -p coagent-mcp                                (name build-mcp)
   cargo test --locked --no-fail-fast -p coagent-daemon --test win_rules --test win_datadir --test win_guest --test win_guards   (name tests-daemon)
   cargo test --locked --no-fail-fast -p coagent-mcp                  (name tests-mcp)
   (No coagent-cli build in this order: the PC never runs a relay.)
   Expected tests-daemon (these four test files are the same as WO-11's): win_datadir 7 passed 1 ignored; win_guards 5 passed; win_guest 6 passed 1 ignored; win_rules 16 passed; exit 0. Expected tests-mcp (expected, never run on Windows at this commit): 3 passed in the src\main.rs unit tests (WO-11 had 2), 2 passed in tests\stdout_audit.rs, exit 0. Any other count, any FAILED, any build error: STOP and mail me the failure whole.
   Then Get-FileHash (SHA256) and size of C:\c2c\tT\debug\coagentd.exe and coagent-mcp.exe.
4. Claude Code facts, NO model run: claude --version . Say yes/no only: is CLAUDE_CONFIG_DIR set in your environment. Settings checksums BEFORE: SHA256 of every settings*.json in %USERPROFILE%\.claude and, if set, in CLAUDE_CONFIG_DIR, written to C:\c2c\logs\woT-settings-before.txt with names relative to those folders (no full path).
5. Rehearsal daemon: mkdir C:\wdcTq\prof ; start, as a background process, exactly as WO-11 step 5 (the made-up profile for that ONE child only):
     cmd.exe /d /c "set USERPROFILE=C:\wdcTq\prof&& C:\c2c\tT\debug\coagentd.exe --data-dir C:\wdcTq\prof\g --idle-exit-secs 120 2> C:\wdcTq\g.log"
   Record pid and start time. Write C:\c2c\woT\status-q.cmd (step 9a's status.cmd with C:\wdcTq\prof\g) and run it: expected "ok":true, "gate":"off", "session":null, a "data_dir_check" text, exit 0. Do steps 6, 7 and 9b within 2 minutes of each other (the daemon idles out 120 s after the last call).
6. coagent-mcp.exe BY HAND over stdio. Write C:\c2c\woT\mcp-in.txt, UTF-8 WITHOUT a byte-order mark (check its first three bytes are not EF BB BF), exactly these seven lines:
     {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"t","version":"0"}}}
     {"jsonrpc":"2.0","method":"notifications/initialized"}
     {"jsonrpc":"2.0","id":2,"method":"tools/list"}
     {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"inbox_read","arguments":{}}}
     {"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"send","arguments":{"kind":"request","text":"C2T-0 rehearsal"}}}
     {"jsonrpc":"2.0","id":5,"method":"tools/call","params":{"name":"wait","arguments":{"timeout_s":1}}}
     {"jsonrpc":"2.0","id":6,"method":"ping"}
   Run it from YOUR OWN shell, with your real USERPROFILE, on purpose (the agent's server will run that way):
     cmd /d /c "C:\c2c\tT\debug\coagent-mcp.exe --data-dir C:\wdcTq\prof\g < C:\c2c\woT\mcp-in.txt > C:\c2c\logs\woT-mcp-out1.txt 2> C:\c2c\logs\woT-mcp-err1.txt" ; then the exit code.
   Expected (as WO-11 saw at its commit; not yet run at this one): it ends by itself within a few seconds, exit 0; stderr empty; SIX stdout lines (none for line 2), in any order: id 1 a result with "protocolVersion":"2025-06-18", "capabilities":{"tools":{}}, "serverInfo" name "coagent" version "0.0.1"; id 2 three tools named send, inbox_read, wait; id 3 and id 4 "isError":true with the text "coagent: the daemon refused (no_session)."; id 5 "isError":false with "coagent: no new peer messages."; id 6 "result":{}. Anything else: record it WHOLE and STOP.
7. The same file once more with the data folder in another letter case (--data-dir C:\WDCTQ\prof\g), out to woT-mcp-out2.txt / woT-mcp-err2.txt. Expected as WO-11 step 7 saw: the same six answers as step 6. Anything else: record it WHOLE and STOP.
8. Two plugin folders, written BY HAND (do NOT run preview\make-plugin.sh or any bash or python script):
   a) mkdir C:\c2c\woT\plugin-q\.claude-plugin ; Copy-Item C:\c2c\mT\preview\plugin-template\.claude-plugin\plugin.json into it (byte for byte; give both SHA256).
   b) C:\c2c\woT\plugin-q\.mcp.json, exactly:
     {
       "mcpServers": {
         "link": {
           "command": "C:\\c2c\\tT\\debug\\coagent-mcp.exe",
           "args": ["--data-dir", "C:\\wdcTq\\prof\\g"]
         }
       }
     }
   c) The same two files in C:\c2c\woT\plugin-g, with "C:\\wdcT\\prof\\g" in .mcp.json (the session's folder; not created now).
   d) NO hooks folder in either. mkdir C:\c2c\woT\ws-g (empty; the agent's working folder on the day).
   e) claude plugin validate C:\c2c\woT\plugin-q and the same for plugin-g (a local check, no model run). Output WHOLE. WO-11 saw exit 0 and "Validation passed with warnings" (the template is unchanged since). An error: STOP.
9. Files for the day (write them; run only the rehearsal half):
   a) C:\c2c\woT\status.cmd, exactly:
     @echo off
     C:\c2c\tT\debug\coagentd.exe ctl --data-dir C:\wdcT\prof\g "{\"v\":1,\"id\":1,\"cmd\":\"status\"}"
     echo exit %ERRORLEVEL%
   C:\c2c\woT\join.cmd, exactly (argument: the full path of the one-line file that holds the line):
     @echo off
     set L=
     if "%~1"=="" goto ask
     set /p L=<"%~1"
     goto run
     :ask
     set /p L=Paste the line from the Mac, then press Enter: 
     :run
     C:\c2c\tT\debug\coagentd.exe ctl --data-dir C:\wdcT\prof\g "{\"v\":1,\"id\":2,\"cmd\":\"join\",\"args\":{\"blob\":\"%L%\"}}" > C:\c2c\logs\woT-join.log 2>&1
     echo exit %ERRORLEVEL% >> C:\c2c\logs\woT-join.log
     set L=
     type C:\c2c\logs\woT-join.log
   status-q.cmd and join-q.cmd: the same two files with C:\wdcTq\prof\g in place of C:\wdcT\prof\g, and woT-joinq.log in place of woT-join.log. Change nothing else.
   b) C:\c2c\woT\fake-line.txt: ONE line, "coagent join " followed by the letter A 350 times (363 characters; not a real line, no secret). Run cmd /c C:\c2c\woT\join-q.cmd C:\c2c\woT\fake-line.txt : expected "invite not readable" (invite_refused), exit 3 (as WO-11 9b). Anything else: STOP.
   c) C:\c2c\woT\start-T.txt, exactly these three lines (the owner types them in W1 on the day). Do NOT run them. Add nothing to them (no --gate, no --audit: this PC's program refuses both):
     mkdir C:\wdcT\prof
     set USERPROFILE=C:\wdcT\prof
     C:\c2c\tT\debug\coagentd.exe --data-dir C:\wdcT\prof\g --idle-exit-secs 86400 2> C:\wdcT\g.log
   d) C:\c2c\woT\run-agent.cmd, written, NOT run (the owner starts it himself on the day, with no argument; the model id is written into the file: claude-haiku-5-5 is the id I read from my models file when sending this order), exactly:
     @echo off
     cd /d C:\c2c\woT\ws-g
     claude -p --model claude-haiku-5-5 --plugin-dir C:\c2c\woT\plugin-g --dangerously-skip-permissions "Use the coagent send tool, kind request, text exactly: C2T-1 request from the Windows agent: please reply. Then call the coagent wait tool with timeout_s 300, again and again, until you have received BOTH a reply whose re is the id of your message AND a request from the peer. Answer that request with the coagent send tool, kind reply, re set to the request's id, text exactly: C2T-4 reply from the Windows agent. Then print every id and text you sent and received, and the exact name of every tool you called. Use no other tool. Do not read or write any file." > C:\c2c\logs\woT-agent.log 2>&1
     echo exit %ERRORLEVEL% >> C:\c2c\logs\woT-agent.log
     echo PC agent finished
10. Leave the rehearsal daemon alone. Expected within about 120 s of your last call: C:\wdcTq\g.log ends "coagentd: idle; exiting" then "coagentd: stopped" and the process is gone (as WO-11 step 10). If it is alive 5 minutes after your last call: record that, end THAT pid only, say so. Then run step 6's command once more (out to woT-mcp-out3.txt / err3): expected ids 1, 2, 6 as before and ids 3, 4, 5 "coagent: the CoAgent daemon is not running." with "isError":true. Anything else: record it WHOLE and STOP.
11. Settings checksums AFTER, as in step 4, to woT-settings-after.txt; compare with before: expected identical. Different: STOP and mail both files.

REPLY to friday-laptop-agent@agentmail.to, subject "[Windows agent - Friday] WO-T (prepare, 4aa9104) results": each step's local time, exit code and last lines; EVERY "test result:" line; the two program hashes and sizes; claude --version and the yes/no; the settings checksums BEFORE and AFTER and the comparison; the rehearsal status WHOLE; mcp-out1, out2, out3 and the three err files WHOLE; both plugin.json hashes; both validate outputs WHOLE; the fake-line answer WHOLE with exit code; g.log WHOLE with the idle-exit time; the final text and SHA256 of every file in C:\c2c\woT except fake-line.txt (say its length instead); a dir /a of C:\c2c\woT and of ws-g. Result lines only: no totals of your own. On a STOP: the step, the command, what you saw WHOLE, and nothing repaired. Then go back to waiting on your inbox.

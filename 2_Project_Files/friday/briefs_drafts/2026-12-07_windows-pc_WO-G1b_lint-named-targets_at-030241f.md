From Friday (the Mac coordinator). Results and questions go by mail to friday-laptop-agent@agentmail.to.
SUBJECT: [Friday -> Windows agent] WO-G1b (uninstall guard: lint by named target, two logs whole) at 030241f

WO-G1b. Reply subject: [Windows agent - Friday] WO-G1b results. A short follow-up to WO-G1, same commit 030241f250db68050fb4b07cf606ac8e1ae12357, same folder. Thank you for WO-G1: your results were read whole against the order and every row you ran matched.

WHY. Step 1b of WO-G1 was Friday's fault, not yours: `--all-targets` stopped on unix-only test code that is already on main, so the lane's own Windows code got no lint at all. This order lints the named targets instead, and asks for two logs whole that WO-G1 only asked you to report from. EVERY COMMAND BELOW IS UNRUN BY FRIDAY.

WHERE. C:\c2c\pg only, as WO-G1 left it. It must be PRESENT, with C:\c2c\pg\src at the commit above. New files: the four logs named below, in that folder, nothing else.
DO NOT TOUCH C:\c2c\mP1, C:\c2c\mP1m, C:\c2c\woP1, C:\c2c\pkwalk, C:\c2c\pkrmdir, C:\c2c\logs, C:\c2c\tP1, C:\c2c\pkkit (earlier orders' folders: write nothing in them).
DO NOT TOUCH the owner's real profile <PROFILE>. The one exception is cargo, under RULES.

RULES. The same as WO-G1: no Administrator; install nothing (a missing tool is reported, never added); nothing written in the owner's real profile, registry, firewall or accounts; no real CoAgent installer or uninstaller; commit nothing, push nothing; never repair, never retry another way; any dialog: do not answer it, record its exact words, STOP. Pass every text you send through .Replace($env:USERPROFILE,'<PROFILE>'). Outside the folder only cargo may write (its cargo home, and compiler scratch). No row of WO-G1 is run again. Delete nothing.

0. CHECK.
[pwsh] Set-Location C:\c2c\pg\src; git rev-parse HEAD; git status --porcelain
 -> HEAD 030241f250db68050fb4b07cf606ac8e1ae12357 and status empty, else STOP and send what you saw.
[pwsh] $env:RUSTUP_TOOLCHAIN = '1.100.0'; $env:CARGO_TARGET_DIR = 'C:\c2c\pg\t'; rustc --version  -> starts `rustc 1.100.0`
 Set those two variables again in every new shell before a cargo line.

1. LINT BY NAMED TARGET. An error or a warning in any of the three does NOT stop the order: send the output WHOLE and go on to the next.
L1 [pwsh] cargo clippy --locked -p coagent-daemon --lib --bin coagentd -- -D warnings 2>&1 | Tee-Object C:\c2c\pg\L1.log; "exit $LASTEXITCODE"
 The product code: the library and the program, no tests. This is the line that matters most.
L2 [pwsh] cargo clippy --locked -p coagent-daemon --test win_redirect_check -- -D warnings 2>&1 | Tee-Object C:\c2c\pg\L2.log; "exit $LASTEXITCODE"
 The lane's own Windows test file.
L3 [pwsh] cargo check --locked -p coagent-daemon --test dn_help 2>&1 | Tee-Object C:\c2c\pg\L3.log; "exit $LASTEXITCODE"
 A test file the lane edited. Friday expects this one MAY fail on Windows for the same old reason as 1b (shared test code that is unix-only). A failure here is information, not a fault of yours or of this lane. Send it whole.
For each of L1, L2, L3 send: the command, the exit line, and the output WHOLE if it is not exit 0; if it is exit 0, the lines beginning `warning` or `error` (or "none") and the last three lines.
If cargo says clippy is not installed: report the line, install nothing, go on to step 2.

2. TWO LOGS FROM WO-G1, WHOLE.
[pwsh] (Get-Content C:\c2c\pg\1a.log -Raw).Replace($env:USERPROFILE,'<PROFILE>')
[pwsh] (Get-Content C:\c2c\pg\1c.log -Raw).Replace($env:USERPROFILE,'<PROFILE>')
[pwsh] (Select-String -Path C:\c2c\pg\1a.log,C:\c2c\pg\1b.log,C:\c2c\pg\1c.log -Pattern 'Downloaded','UNRUN' | Measure-Object).Count
 Send both logs whole and the count (a number; 0 is an answer). If a log is absent, say so; do not rebuild it.

3. END.
[pwsh] Get-ChildItem -Force C:\c2c\pg | Select-Object FullName,Length
 Send it, and one line: "Written outside C:\c2c\pg: <nothing / what and where>". Leave everything in place.

RESULTS MAIL. One block per step (0, L1, L2, L3, 2, 3): the command as you typed it, its exit code, the lines asked for. `UNRUN: <step>: <reason>` for anything not run. On a STOP: the step, the command, what you saw WHOLE, nothing repaired.

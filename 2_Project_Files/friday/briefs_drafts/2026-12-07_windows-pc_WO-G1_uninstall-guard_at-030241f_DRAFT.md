From Friday (the Mac coordinator). Results and questions go by mail to friday-laptop-agent@agentmail.to.
SUBJECT: [Friday -> Windows agent] WO-G1 (uninstall guard: first Windows compile and the link rows) at 030241f

WO-G1. Reply subject: [Windows agent - Friday] WO-G1 results. Branch pc-uninstall-guard, head 030241f250db68050fb4b07cf606ac8e1ae12357. It adds `coagentd redirect-check --data-dir <dir>` (exit 0 none, 4 a link found, 3 error, 2 usage) and uninstaller lines that delete the data folder only on "0". Its Windows code has never been compiled, and its uninstaller lines have never been compiled or run. You do both, on folders this order makes. EVERY COMMAND BELOW IS UNRUN BY FRIDAY.

WHERE. C:\c2c\pg only: it must be ABSENT when you start. Everything this order makes goes inside it.
DO NOT TOUCH C:\c2c\mP1, C:\c2c\mP1m, C:\c2c\tP1, C:\c2c\pkkit, C:\c2c\woP1, C:\c2c\pkwalk, C:\c2c\pkrmdir, C:\c2c\logs (earlier orders' folders: write nothing in them).
DO NOT TOUCH <PROFILE>\AppData\Local\CoAgent, or %LOCALAPPDATA%\tauri (makensis.exe there is RUN, nothing in that folder is written).

RULES. No Administrator. Install nothing (a missing tool is reported, never added). Write nothing in the owner's real profile, registry, firewall or accounts (registry READS below are allowed). Run no real CoAgent installer or uninstaller. Commit nothing, push nothing. Never repair, never retry another way. Any dialog or screen: do not answer it, record its exact words, STOP. Pass every text you send through .Replace($env:USERPROFILE,'<PROFILE>'). The only deletions are the stand-in program's, of data folders this order made (rows 1 and 6 are expected to delete theirs). Outside C:\c2c\pg only cargo may write: crates into its cargo home (measured in steps 0 and 4) and compiler scratch in the system temporary folder.
SHELL. Every line marked [pwsh] runs in your PowerShell tool. No line uses cmd.exe. [makensis] and [stand-in] are programs started from pwsh. No path here has a space.

0. START.
[pwsh] Test-Path C:\c2c\pg  -> False. True: send Get-ChildItem -Recurse -Force C:\c2c\pg | Select-Object FullName,Length,Attributes,LinkType, then STOP.
[pwsh] rustup toolchain list  -> must list 1.100.0-x86_64-pc-windows-msvc, else STOP.
[pwsh] $mk = Join-Path $env:LOCALAPPDATA 'tauri\NSIS-3.13\makensis.exe'; Test-Path $mk  -> True. False: do step 1, then UNRUN steps 2-3.
[pwsh] whoami /priv | Select-String SeCreateSymbolicLinkPrivilege; (Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\AppModelUnlock' -Name AllowDevelopmentWithoutDevLicense -ErrorAction SilentlyContinue).AllowDevelopmentWithoutDevLicense  (reads only; report both).
[pwsh] $ch = if ($env:CARGO_HOME) { $env:CARGO_HOME } else { Join-Path $HOME '.cargo' }; foreach ($d in (Join-Path $ch 'registry'), (Join-Path $ch 'git')) { $d.Replace($env:USERPROFILE,'<PROFILE>') + ' ' + (Get-ChildItem -Recurse -Force $d -ErrorAction SilentlyContinue | Measure-Object -Sum Length).Sum }
[pwsh] New-Item -ItemType Directory C:\c2c\pg\tmp, C:\c2c\pg\nsi, C:\c2c\pg\prog | Out-Null
Save the attached bundle ({{WOG1_BUNDLE_BYTES}} bytes) as C:\c2c\pg\g1.bundle.
[pwsh] (Get-FileHash C:\c2c\pg\g1.bundle -Algorithm SHA256).Hash  -> {{WOG1_BUNDLE_SHA256}} (case ignored), else STOP.

1. THE HEAD AND THE FIRST WINDOWS COMPILE.
[pwsh] git clone --no-checkout C:\c2c\pg\g1.bundle C:\c2c\pg\src; git -C C:\c2c\pg\src checkout -q --detach 030241f250db68050fb4b07cf606ac8e1ae12357; git -C C:\c2c\pg\src rev-parse HEAD; git -C C:\c2c\pg\src status --porcelain; git -C C:\c2c\pg\src ls-files --eol -- apps/desktop/src-tauri/windows/hooks.nsh
 -> HEAD 030241f250db68050fb4b07cf606ac8e1ae12357 and status empty, else STOP. Report the eol line.
[pwsh] Set-Location C:\c2c\pg\src; $env:RUSTUP_TOOLCHAIN = '1.100.0'; $env:CARGO_TARGET_DIR = 'C:\c2c\pg\t'; rustc --version  -> rustc 1.100.0 ...
1a [pwsh] cargo test --locked -p coagent-daemon --test win_redirect_check -- --test-threads=1 --nocapture 2>&1 | Tee-Object C:\c2c\pg\1a.log; "exit $LASTEXITCODE"
 This is the FIRST compile of this code. A compile error: send it WHOLE, then STOP (nothing later can run). Report every `test ` line, every `UNRUN:` line (rows 4 and 5 print one if Windows refuses you symbolic links: that is a pass with a note, not a failure) and the `test result:` line; 10 tests expected. A FAILED test: report it whole and go on.
1b [pwsh] cargo clippy --locked -p coagent-daemon --all-targets -- -D warnings 2>&1 | Tee-Object C:\c2c\pg\1b.log; "exit $LASTEXITCODE"
 No Windows clippy has run anywhere. Send its output WHOLE. A warning or error does NOT stop the order. Clippy not installed: report the line, install nothing, go on.
1c [pwsh] cargo build --locked --release -p coagent-daemon --bin coagentd 2>&1 | Tee-Object C:\c2c\pg\1c.log; "exit $LASTEXITCODE"; Copy-Item C:\c2c\pg\t\release\coagentd.exe C:\c2c\pg\prog\coagentd.exe
 Not exit 0: send the log WHOLE, STOP. Report any `Downloaded` lines from 1a-1c.

2. THE STAND-IN (a small installer that runs the uninstaller's own lines; built from the head's hooks.nsh, never edited).
2a [pwsh] $h = Get-Content -LiteralPath C:\c2c\pg\src\apps\desktop\src-tauri\windows\hooks.nsh; $a = @(0..($h.Count-1) | Where-Object { $h[$_].Trim().StartsWith('MessageBox MB_YESNO') }); $b = @(0..($h.Count-1) | Where-Object { $h[$_].Trim() -ceq 'coagent_keep_data:' }); "a=$a b=$b"; $q = $h[($a[0]+1)..$b[0]]; $q.Count; $q
 Expected: a=161 b=171, Count 10, first line `StrCmp $CoAgentGuard "0" 0 coagent_data_kept`, second `RMDir /r "$CoAgentData"`, last `coagent_keep_data:`. Anything else: STOP.
2b [pwsh] function Nsi($name, $dir, $pre) { $top = @('Unicode true', "Name `"$name`"", "OutFile `"C:\c2c\pg\nsi\$name.exe`"", 'RequestExecutionLevel user', 'SilentInstall silent', "InstallDir `"$dir`"", 'Var PassiveMode', 'Var UpdateMode', '!include "C:\c2c\pg\src\apps\desktop\src-tauri\windows\hooks.nsh"', 'Section', '  StrCpy $UpdateMode 0', '  StrCpy $PassiveMode 0'); if ($pre) { $top += '  !insertmacro NSIS_HOOK_PREUNINSTALL' }; $top += '  !insertmacro CoAgentFolders'; $end = @('  ReadEnvStr $R1 C2C_GUARD', '  FileOpen $R2 "$R1" w', '  FileWrite $R2 "guard=[$CoAgentGuard] out=[$CoAgentOut]"', '  FileClose $R2', 'SectionEnd'); Set-Content -LiteralPath "C:\c2c\pg\nsi\$name.nsi" -Encoding utf8 -Value ($top + $q + $end) }
[pwsh] Nsi 'sa' 'C:\c2c\pg\prog' $true; Nsi 's14' 'C:\c2c\pg\noprog' $true; Nsi 's17' 'C:\c2c\pg\prog' $false
 sa = the normal stand-in. s14 = program folder C:\c2c\pg\noprog, which never exists (row 14: coagentd.exe missing). s17 = no PREUNINSTALL, so the guard variable is never set (row 17). CoAgentFolders sets the data folder from USERPROFILE as the real uninstaller does before its question. Send each .nsi WHOLE.
2c [makensis] [pwsh] foreach ($s in 'sa','s14','s17') { & $mk -V2 "C:\c2c\pg\nsi\$s.nsi"; "exit $LASTEXITCODE" }  -> exit 0 each; send every warning line. Not 0: send the output WHOLE, STOP.

3. THE ROWS. Define once:
[pwsh] function Base($n) { New-Item -ItemType Directory "C:\c2c\pg\$n\elsewhere" | Out-Null; Set-Content -LiteralPath "C:\c2c\pg\$n\elsewhere\marker.txt" -Value 'marker'; New-Item -ItemType Directory "C:\c2c\pg\$n\p\AppData\Local\CoAgent\data\sub" | Out-Null; Set-Content -LiteralPath "C:\c2c\pg\$n\p\AppData\Local\CoAgent\data\sub\own.txt" -Value 'own' }
[pwsh] function B7($n, $link, $tail) { $e = "C:\c2c\pg\$n\elsewhere"; New-Item -ItemType Directory "$e\$tail\sub" | Out-Null; Set-Content -LiteralPath "$e\$tail\marker.txt" -Value 'marker'; Set-Content -LiteralPath "$e\$tail\sub\own.txt" -Value 'own'; $par = Split-Path -Parent $link; if (-not (Test-Path $par)) { New-Item -ItemType Directory $par | Out-Null }; New-Item -ItemType Junction -Path $link -Target $e | Out-Null }
[pwsh] function Go($n, $s, $m) { $d = "C:\c2c\pg\$n\p\AppData\Local\CoAgent\data"; "row $n marker before: " + (Test-Path -LiteralPath $m); Get-ChildItem -Recurse -Force "C:\c2c\pg\$n" | Select-Object FullName,Attributes,LinkType | Format-Table -AutoSize | Out-String -Width 300; $psi = [System.Diagnostics.ProcessStartInfo]::new("C:\c2c\pg\nsi\$s.exe"); $psi.UseShellExecute = $false; $psi.Environment['USERPROFILE'] = "C:\c2c\pg\$n\p"; $psi.Environment['C2C_GUARD'] = "C:\c2c\pg\$n\guard.txt"; $psi.Environment['TEMP'] = 'C:\c2c\pg\tmp'; $psi.Environment['TMP'] = 'C:\c2c\pg\tmp'; $p = [System.Diagnostics.Process]::Start($psi); $ok = $p.WaitForExit(120000); "row $n ended: $ok exit: " + $(if ($ok) { $p.ExitCode } else { 'still running' }); "row $n guard.txt: " + $(if (Test-Path "C:\c2c\pg\$n\guard.txt") { Get-Content -Raw "C:\c2c\pg\$n\guard.txt" } else { 'ABSENT' }); "row $n marker survives: " + (Test-Path -LiteralPath $m); "row $n data left: " + (Test-Path -LiteralPath $d); Get-ChildItem -Recurse -Force "C:\c2c\pg\$n" | Select-Object FullName,Attributes,LinkType | Format-Table -AutoSize | Out-String -Width 300 }
The stand-in runs with USERPROFILE, TEMP and TMP set for IT ONLY (your own session keeps its own). SAFETY ORDER in every row: the marker is made FIRST (Base and B7 make it before the data tree and the link), its existence is printed before and after the run. `marker survives: False` = the failure this work exists to prevent: send that row's whole output AT ONCE and STOP. A guard or data-left value other than expected, or "still running": report it, go on. A link that cannot be made: `UNRUN: row <n>: <the error>`, go to the next row.
M = C:\c2c\pg\<n>\elsewhere\marker.txt unless the row says otherwise. Links are made AFTER Base / inside B7. Junctions need no Administrator; HardLink needs none; SymbolicLink needs the symbolic-link privilege or Developer Mode (general knowledge, unverified here).

| row | n | make (pwsh), then Go n <s> M | guard.txt expected | marker survives | data left | case row |
| 1 | r1 | Base r1 | guard=[0] out=[none] | True | False | 1 |
| 2 | r2 | Base r2; New-Item -ItemType Junction -Path C:\c2c\pg\r2\p\AppData\Local\CoAgent\data\link -Target C:\c2c\pg\r2\elsewhere | 4, out = that link | True | True | 2-5 |
| 3 | r3 | Base r3; New-Item -ItemType Directory C:\c2c\pg\r3\p\AppData\Local\CoAgent\data\sub\deeper; Junction ...\data\sub\deeper\link -> C:\c2c\pg\r3\elsewhere | 4, that link | True | True | 2-5 |
| 4 | r4 | Base r4; New-Item -ItemType SymbolicLink -Path C:\c2c\pg\r4\p\AppData\Local\CoAgent\data\dirlink -Target C:\c2c\pg\r4\elsewhere | 4, that link | True | True | 2-5 |
| 5 | r5 | Base r5; SymbolicLink ...\r5\p\AppData\Local\CoAgent\data\sub\marker-link.txt -> C:\c2c\pg\r5\elsewhere\marker.txt | 4, that link | True | True | 2-5 |
| 6 | r6 | Base r6; New-Item -ItemType HardLink -Path C:\c2c\pg\r6\p\AppData\Local\CoAgent\data\sub\hard.txt -Target C:\c2c\pg\r6\elsewhere\marker.txt; after Go also Get-Content M | 0, none (not detected: stated limit) | True, content `marker` | False | 6 |
| 7 | r7 | New-Item -ItemType Directory C:\c2c\pg\r7\elsewhere\sub, C:\c2c\pg\r7\p\AppData\Local\CoAgent; marker and elsewhere\sub\own.txt by Set-Content; Junction C:\c2c\pg\r7\p\AppData\Local\CoAgent\data -> C:\c2c\pg\r7\elsewhere | 4, the data folder | True | True | 7 |
| 7b-p | r7bp | B7 r7bp C:\c2c\pg\r7bp\p 'AppData\Local\CoAgent\data'; M = ...\r7bp\elsewhere\AppData\Local\CoAgent\data\marker.txt | 4, C:\c2c\pg\r7bp\p | True | True | 7b |
| 7b-a | r7ba | B7 r7ba C:\c2c\pg\r7ba\p\AppData 'Local\CoAgent\data'; M = ...\elsewhere\Local\CoAgent\data\marker.txt | 4, ...\p\AppData | True | True | 7b |
| 7b-l | r7bl | B7 r7bl C:\c2c\pg\r7bl\p\AppData\Local 'CoAgent\data'; M = ...\elsewhere\CoAgent\data\marker.txt | 4, ...\AppData\Local | True | True | 7b |
| 7b-c | r7bc | B7 r7bc C:\c2c\pg\r7bc\p\AppData\Local\CoAgent 'data'; M = ...\elsewhere\data\marker.txt | 4, ...\Local\CoAgent | True | True | 7b |
| 11a | r11a | Base r11a; $sid = [System.Security.Principal.WindowsIdentity]::GetCurrent().User.Value; icacls C:\c2c\pg\r11a\p\AppData\Local\CoAgent\data /deny "*${sid}:(RD)" | 3, error: unreadable: ...\data | True | True | 11 |
| 11b | r11b | Base r11b; New-Item -ItemType Directory ...\r11b\p\AppData\Local\CoAgent\data\sub\deeper; icacls that deeper folder /deny "*${sid}:(RD)" | 3, unreadable: ...\deeper | True | True | 11 (A4) |
| 14 | r14 | Base r14; Go r14 s14 M | guard=[not run] | True | True | 14 |
| 17 | r17 | Base r17; Go r17 s17 M | guard=[] (never set) | True | True | 17 |
| 8 | - | UNRUN: no safe way known (a reparse point that is neither a link nor a junction, made without Administrator and without installing anything) | - | - | - | 8 |
Rows 1-11b run Go <n> sa M. Write "Junction a -> b" as New-Item -ItemType Junction -Path a -Target b, and "SymbolicLink" likewise. After 11a and 11b report, remove only that row's deny: icacls <that folder> /remove:d "*${sid}" (do not print $sid). Not run, by design: rows 9, 10, 12, 13, 15, 16.

4. END.
[pwsh] Get-ChildItem -Recurse -Force C:\c2c\pg -Exclude t,src | Select-Object FullName,Length,Attributes,LinkType  (send it), then step 0's cargo-home size line again. Leave everything in place.

RESULTS MAIL. One block per step (0, 1, 1a, 1b, 1c, 2a, 2b, 2c, each row, 4): every command, its exit code, the lines asked for. `UNRUN: row <n>: <reason>` for anything not run. At the end: the listing of C:\c2c\pg, the cargo-home sizes before and after, and one line: "Written outside C:\c2c\pg: <nothing / what and where>". On a STOP: the step, the command, what you saw WHOLE, nothing repaired.

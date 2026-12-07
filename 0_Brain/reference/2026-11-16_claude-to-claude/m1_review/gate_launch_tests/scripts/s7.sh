Q=/private/tmp/ql2-68cd610; G="git -C $Q/gho"; H=68cd610ac1a5d54547917e7d088d26eca4047061; A=apps/desktop; S=$A/src-tauri/src
echo "== std::process|Command::new over src (files by folder)"; $G grep -n -E 'std::process|Command::new' $H -- $S | sed "s/^$H://" | awk -F: '{print $1}' | sort | uniq -c
echo "== control restricted to launch/:"; $G grep -c -E 'std::process|Command::new' $H -- $S/launch | sed "s/^$H://"
echo "== interpreter words over src + ui (must be 0 lines):"; $G grep -n -E 'osascript|do script|cmd\.exe|powershell|pwsh|wt\.exe|env_remove|sh -c|/bin/sh -c' $H -- $S $A/ui | sed "s/^$H://"; echo "grep exit ${PIPESTATUS[0]}"
echo "== control (same regex must fire on a planted line):"; printf 'x osascript y\n' | grep -c -E 'osascript|do script|cmd\.exe|powershell|pwsh|wt\.exe|env_remove|sh -c|/bin/sh -c'
echo "== the launch file's own #!/bin/sh (data):"; $G grep -n '#!/bin/sh' $H -- $S | sed "s/^$H://"
echo "== skip/permission words in launch/**, commands.rs, tray.rs, ui/** (must be 0):"; $G grep -n -E 'pc_skip_permissions|dangerously-skip-permissions|permission-mode' $H -- $S/launch $S/commands.rs $S/tray.rs $A/ui | sed "s/^$H://"; echo "grep exit ${PIPESTATUS[0]}"
echo "== control: the same words over the whole src:"; $G grep -c -E 'pc_skip_permissions|dangerously-skip-permissions|permission-mode' $H -- $S | sed "s/^$H://"
echo "== LaunchOptions uses:"; $G grep -n 'LaunchOptions' $H -- $S/launch $S/commands.rs $S/tray.rs | sed "s/^$H://"
echo "== opener constant and args:"; $G grep -n -E 'MAC_OPENER|TERMINAL_ID|"-b"' $H -- $S/launch | sed "s/^$H://"
echo "== fake-open / fake_open outside tests/ (must be 0):"; $G grep -n -i -E 'fake.?open' $H -- $A ":!$A/src-tauri/tests" | sed "s/^$H://"; echo "grep exit ${PIPESTATUS[0]}"
echo "== control: fake.?open under tests/:"; $G grep -c -i -E 'fake.?open' $H -- $A/src-tauri/tests | sed "s/^$H://" | head -5
echo "== every remove in launch/ (any spelling):"; $G grep -n -i -E 'remove|unlink|rmdir|delete|trash' $H -- $S/launch | sed "s/^$H://"
echo "== claude.js forbidden words (each must be 0):"; for w in disabled querySelector getElementsBy 'function(' 'eval(' '"input' "'input" 'file:' 'data:' http; do printf '%-16s %s\n' "$w" "$($G show $H:$A/ui/claude.js | grep -c -F -- "$w")"; done
echo "== control: claude.js holds getElementById:"; $G show $H:$A/ui/claude.js | grep -c getElementById
echo "== claude.js invoke calls:"; $G show $H:$A/ui/claude.js | grep -n 'invoke'
echo "== index.html <script tags:"; $G show $H:$A/ui/index.html | grep -n '<script'

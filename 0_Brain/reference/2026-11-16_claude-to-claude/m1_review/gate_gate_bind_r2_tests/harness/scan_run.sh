#!/bin/bash
# R2 item (9) byte scan: words taken at run time and passed on the command line only.
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qgb2/cbc897"; SST="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_GATE_BIND.md"
IDS=(); while IFS= read -r x; do IDS+=("$x"); done < <(/usr/bin/grep -oE 'toolu_[A-Za-z0-9]{8,}|\b[0-9a-f]{32}\b|\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b' "$SST" | sort -u)
FA=(); while IFS= read -r x; do FA+=("$x"); done < <(ls "/Volumes/Laptop-DEV/!CODING/")
echo "ids extracted from the seat's STATUS: ${#IDS[@]}; folders under !CODING: ${#FA[@]}"
python3 -I -B "$W/harness/scan.py" "$W/gho" 32d42e0 86c79db 86c79db "$W/scanctl/gb_planted.rs" "$W/scanctl/planted.bin" -- Kam Kamil Kreiser kamilkreiser "$(id -un)" "$(hostname -s)" "$(hostname)" "$HOME" Laptop-DEV '!CODING' 'Claude to Claude' FRIDAY Friday Wednesday Tuesday kreiser.org me.com "${FA[@]}" "${IDS[@]}"

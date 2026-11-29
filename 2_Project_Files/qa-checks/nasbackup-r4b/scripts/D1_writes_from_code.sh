#!/bin/bash
# D1 — re-deriving the seat's table "every place the tool creates or opens something at the destination": every
# line of the 4b engine that opens for writing, makes a folder, renames, replaces, or builds the engine's argument
# list, with the line number. The classification (drive or share) is the checker's, in verdict.md.
# Then one more row of the table, tested: a HARD link at a FILE inside a set's destination (the engine's write).
. "$(dirname "$0")/lib4.sh"; date
F="$LANE/nb_core.py"; echo "engine $(shasum -a 256 < "$F" | cut -c1-16)"
/usr/bin/grep -n -E 'open\(.*"(w|wb|a|ab)"[,)]|os\.(mkdir|makedirs|rename|replace|symlink|link|unlink|remove|rmdir|truncate|utime|chmod)\(|shutil\.|"--backup-dir=|"--temp-dir=|dest_dir\.rstrip' "$F" | sed -E 's/^([0-9]+):[[:space:]]*/\1: /' | cut -c1-200
echo "count of lines above: $(/usr/bin/grep -c -E 'open\(.*"(w|wb|a|ab)"[,)]|os\.(mkdir|makedirs|rename|replace|symlink|link|unlink|remove|rmdir|truncate|utime|chmod)\(|shutil\.|"--backup-dir=|"--temp-dir=|dest_dir\.rstrip' "$F") ; control, lines with 'import ': $(/usr/bin/grep -c -E '^import ' "$F") ; os.unlink/os.remove/shutil lines: $(/usr/bin/grep -c -E 'os\.(unlink|remove|rmdir)\(|shutil\.' "$F")"
say "== a HARD link at a file INSIDE current/<set> to an outside file; the source file then changes"
fixture hl_inside; RC=$(run "$(at 0 1 0)" n0); mv "$(CURG)/WEDNESDAY/a.txt" "$T/held/"; ln "$T/nas/Datasec/x/victim.txt" "$(CURG)/WEDNESDAY/a.txt"; echo "a changed, longer" > "$T/vol/WEDNESDAY/a.txt"; O0="$(snapdir "$T/nas/Datasec/x")"
RC=$(run "$(at 1 1 0)" r); say "    rc=$RC GOOD=$(good r) | victim.txt: '$(cat "$T/nas/Datasec/x/victim.txt")' | outside folder: $([ "$(snapdir "$T/nas/Datasec/x")" = "$O0" ] && echo UNCHANGED || echo "CHANGED (link count of victim.txt now $(stat -f '%l' "$T/nas/Datasec/x/victim.txt"); its content and time: $(stat -f '%z bytes' "$T/nas/Datasec/x/victim.txt"))") | destination a.txt: '$(cat "$(CURG)/WEDNESDAY/a.txt")'"
date

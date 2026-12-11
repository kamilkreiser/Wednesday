#!/bin/bash
# waitall.sh : up to 600 s; exits when any STATUS file's last line begins READY or STOP and differs from the snapshot, else prints every last line.
H='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History'
snap(){ for f in "$@"; do [ -f "$H/STATUS_$f.md" ] && printf '%s|%s\n' "$f" "$(tail -1 "$H/STATUS_$f.md" | cut -c1-160)"; done; }
S0="$(snap "$@")"; i=0
while [ $i -lt 30 ]; do /bin/sleep 20; S1="$(snap "$@")"
  HIT="$(printf '%s\n' "$S1" | /usr/bin/grep -E '\|(READY|STOP|MERGED|DONE|VERDICT)' | /usr/bin/grep -v -x -F -f <(printf '%s\n' "$S0") )"
  [ -n "$HIT" ] && { echo "HIT:"; printf '%s\n' "$HIT"; date +%H:%M:%S; exit 0; }
  i=$((i+1)); done
echo "no READY or STOP in 600 s; last lines and file ages (s):"; for f in "$@"; do [ -f "$H/STATUS_$f.md" ] && echo "$f | $(( $(date +%s) - $(stat -f %m "$H/STATUS_$f.md") )) | $(tail -1 "$H/STATUS_$f.md" | cut -c1-120)"; done; date +%H:%M:%S

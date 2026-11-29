#!/bin/bash
# disk_guard.sh — reads free space on / every 20 s; below 55 GiB it stops every process of this checker under
# /private/tmp/qa4nb (the floor of the commission is 50). Logs one line a minute to the scratch.
LOG=/private/tmp/qa4nb/o/disk_guard.log; n=0
while :; do
  free=$(df -g / | awk 'NR==2{print $4}')
  n=$((n+1)); [ $((n % 3)) -eq 1 ] && echo "$(date '+%F %T') free_gib=$free load=$(uptime | sed 's/.*averages: //')" >> "$LOG"
  if [ "$free" -lt 55 ]; then echo "$(date '+%F %T') BELOW 55 GiB ($free): stopping the checker's runs" >> "$LOG"; pkill -TERM -f 'qa4nb/(run|mut|fx|m)' ; exit 9; fi
  [ -f /private/tmp/qa4nb/o/guard.stop ] && exit 0
  /opt/homebrew/bin/python3 -c 'import time; time.sleep(20)'
done

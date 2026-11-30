#!/bin/bash
# waiter.sh <pid> <log> <label>: one STATUS line every 15 min while <pid> lives (QA-GATE-BIND-B bd53c1)
S='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_GATE_BIND_B.md'
while kill -0 "$1" 2>/dev/null; do
  sleep 900
  kill -0 "$1" 2>/dev/null || break
  h=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>/dev/null || echo FULL)
  echo "IN PROGRESS $(date '+%F %T') $3; heavy count $h; last log line: $(tail -1 "$2" | cut -c1-200)" >> "$S"
done

#!/bin/bash
# STATUS ticker (the first brief's section 5 NEW rule): every 15 min, while a process matching $1 runs, append one IN PROGRESS line.
ST="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_GATE_BIND_R2.md"
pat="$1"; log="$2"; what="$3"
while pgrep -f "$pat" >/dev/null; do
  for i in $(seq 1 90); do sleep 10; pgrep -f "$pat" >/dev/null || exit 0; done
  n=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>/dev/null || echo FULL)
  last=$(tail -1 "$log" 2>/dev/null | tr -d '\000-\037' | cut -c1-150)
  echo "IN PROGRESS: $(date '+%F %T') $what; heavy count (others) $n; last log line: $last" >> "$ST"
done

#!/bin/bash
# STATUS ticker (QA): while my named run is going, append one IN PROGRESS line every 15 minutes; stops when it ends.
S="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_AUDIT_EMAIL_5.md"; PAT="$1"; LOG="$2"
sleep 60
while pgrep -f "$PAT" > /dev/null; do
  echo "IN PROGRESS: tick $(date +%T) heavy=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>/dev/null || echo FULL) run '$PAT' last log line: $(tail -1 "$LOG" | cut -c1-160)" >> "$S"
  sleep 900
done

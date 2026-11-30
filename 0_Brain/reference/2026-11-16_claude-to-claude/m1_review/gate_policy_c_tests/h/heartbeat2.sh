#!/bin/bash
# QA-POLICY-C: every 15 minutes append one IN PROGRESS line to STATUS while the given log has no "CHAIN DONE"; usage: heartbeat.sh <log> <what>
S="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_POLICY_C.md"
while ! grep -q "CHAIN DONE after\|^DISK LOW" "$1"; do
  sleep 900
  grep -q "CHAIN DONE after\|^DISK LOW" "$1" && break
  last=$(grep -v '^$' "$1" | tail -1 | cut -c1-160)
  echo "IN PROGRESS: $2 — $(date '+%T') heavy=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>/dev/null) last: $last" >> "$S"
done

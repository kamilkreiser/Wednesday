#!/bin/bash
# The whole red script at the head, once, in my own folders; a STATUS line every 15 minutes while it runs.
P="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent"; S="$P/tools/tmp/qae6/fd2100"; T="$P/tools/target/qae6-fd2100"
ST="$P/5_Project_History/STATUS_QA_AUDIT_EMAIL_6.md"; HB=/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh
while :; do
  n=$(bash "$HB" 2>/dev/null)
  case "$n" in 0|1|2) break;; esac
  echo "IN PROGRESS $(date +%T) waiting for a heavy-run slot: heavy count '${n:-none (= FULL)}'" >> "$ST"; sleep 300
done
free=$(df -g /Volumes/Laptop-DEV | awk 'NR==2{print $4}')
df -h /Volumes/Laptop-DEV | tail -1
if [ "$free" -lt 8 ]; then echo "DISK UNDER FLOOR: $free GiB"; exit 90; fi
echo "IN PROGRESS $(date +%T) red script starting at head; heavy count $n before start; $free GiB free" >> "$ST"
export COAGENT_AUDIT_RED_TARGET="$T/red" COAGENT_AUDIT_RED_LOGS="$T/red_logs" TMPDIR="$S/tmp"
date '+start %F %T'
python3 -B -I "$S/h/in_dir.py" "$T/head" bash scripts/red-controls-audit.sh > "$S/logs/red_full.log" 2>&1 &
pid=$!
last=$(date +%s)
while kill -0 $pid 2>/dev/null; do
  sleep 20
  now=$(date +%s)
  if [ $((now-last)) -ge 900 ]; then
    last=$now
    echo "IN PROGRESS $(date +%T) red script running; heavy count $(bash "$HB" 2>/dev/null); last log line: $(tail -1 "$S/logs/red_full.log" | cut -c1-160)" >> "$ST"
  fi
done
wait $pid; rc=$?
date '+end %F %T'; echo "exit $rc"
echo "IN PROGRESS $(date +%T) red script ended, exit $rc; $(tail -1 "$S/logs/red_full.log" | cut -c1-160)" >> "$ST"

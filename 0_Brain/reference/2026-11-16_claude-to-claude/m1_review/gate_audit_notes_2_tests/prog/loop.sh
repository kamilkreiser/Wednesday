#!/bin/bash
# one STATUS line every 15 minutes until STATUS ends in VERDICT WRITTEN or Q/stop_loop exists
S='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_AUDIT_NOTES_2.md'
while :; do
  sleep 900
  [ -e /private/tmp/qn2/stop_loop ] && exit 0
  tail -1 "$S" | grep -q '^VERDICT WRITTEN' && exit 0
  f=$(ls -t /private/tmp/qn2/*.log | head -1)
  echo "IN PROGRESS: $(date +%T) load $(sysctl -n vm.loadavg); newest log ${f##*/}: $(grep -E '^test |STEP|RED|Running|result' "$f" | tail -1 | cut -c1-110)" >> "$S"
done

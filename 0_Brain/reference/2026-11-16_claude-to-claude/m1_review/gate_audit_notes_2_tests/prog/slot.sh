#!/bin/bash
# slot rule and floors: prints reads into STATUS; waits 5 min while a load is 8 or above. usage: slot.sh <what>
S='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_AUDIT_NOTES_2.md'
while :; do
  D=$(df -g /private/tmp /Volumes/Laptop-DEV | awk 'NR>1{printf "%s ",$4}'); set -- "$1" $D
  if [ "$2" -lt 8 ] || [ "$3" -lt 6 ]; then echo "df -g available: $D" >> "$S"; echo "STOP Q-DISK" >> "$S"; exit 9; fi
  a=$(sysctl -n vm.loadavg | awk '{print $2}'); sleep 20; b=$(sysctl -n vm.loadavg | awk '{print $2}')
  if awk "BEGIN{exit !($a<8 && $b<8)}"; then echo "- $(date +%T) slot before $1: loads $a, $b; df $D GiB: start" | tee -a "$S"; exit 0; fi
  echo "- $(date +%T) slot before $1: loads $a, $b: wait 5 minutes" >> "$S"; sleep 280
done

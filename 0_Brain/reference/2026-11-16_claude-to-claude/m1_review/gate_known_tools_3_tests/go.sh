#!/bin/bash
# slot rule + floors, then one heavy run by run.sh, then the leftover read. usage: go.sh RUN TREE TARGET 'CMD' [RED_LOG]
Q=/private/tmp/qk3n
S='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_KNOWN_TOOLS_3.md'
L=$Q/logs/slots.txt
ld(){ uptime | sed -E 's/.*load averages?: ([0-9.]+).*/\1/'; }
while true; do
 d1=$(date '+%H:%M:%S'); a=$(ld); sleep 21; d2=$(date '+%H:%M:%S'); b=$(ld)
 f=$(df -g /private/tmp /Volumes/Laptop-DEV | awk 'NR>1{printf "%s ",$4}'); set -- "$@"
 read -r f1 f2 <<< "$f"
 if [ "$f1" -lt 8 ] || [ "$f2" -lt 6 ]; then echo "$1 FLOOR $f $d2" | tee -a $L >> "$S"; exit 9; fi
 if [ "$(echo "$a < 8.00 && $b < 8.00" | bc)" = 1 ]; then echo "- slot $1: $d1 $a / $d2 $b; free $f1 / $f2 GiB: OK" | tee -a $L >> "$S"; break; fi
 echo "- slot $1: $d1 $a / $d2 $b; WAIT" | tee -a $L >> "$S"; sleep 279
done
s=$(date '+%H:%M:%S'); t0=$(date +%s)
bash $Q/bin/run.sh "$@"
e=$(date '+%H:%M:%S'); t1=$(date +%s)
p=$(pgrep -fl '/private/tmp/qk3[n]/' | /usr/bin/grep -v -e 'bin/go.sh' -e 'bin/chain' -e 'bin/tick')
echo "- ran $1: $s to $e ($((t1-t0)) s), $(/usr/bin/grep '^exit=' $Q/logs/$1.log | tail -1); leftovers: ${p:-none}" | tee -a $L >> "$S"

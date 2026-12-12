#!/bin/bash
# usage: hv.sh <heavy|light> <name> <command string run by bash -c>
Q=/private/tmp/qdl2-58ef160; S='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_DAEMON_LEFTOVERS_2.md'
kind=$1; name=$2; cmd=$3
st() { /usr/bin/python3 -B $Q/work/st.py "$S" -; }
ld() { sysctl -n vm.loadavg | awk '{print $2}'; }
fl() { df -g "$1" | awk 'NR==2{print $4}'; }
a=$(fl /private/tmp); b=$(fl /Volumes/Laptop-DEV)
if [ "$a" -lt 8 ] || [ "$b" -lt 6 ]; then echo "FLOOR: /private/tmp $a GiB, Laptop-DEV $b GiB; run $name not started" | st; exit 97; fi
waits=""
if [ "$kind" = heavy ]; then
  while :; do
    l1=$(ld); t1=$(date +%H:%M:%S); sleep 20; l2=$(ld); t2=$(date +%H:%M:%S)
    if awk -v x=$l1 -v y=$l2 'BEGIN{exit !(x<8&&y<8)}'; then break; fi
    waits="$waits wait($t1 $l1, $t2 $l2)"; echo "WAIT $name: load $l1 at $t1, $l2 at $t2" | st; sleep 280
  done
  hr=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>&1 | tail -3 | tr '\n' '|')
else l1=$(ld); t1=$(date +%H:%M:%S); l2=-; t2=-; hr=-; fi
s=$(date +%s); sd=$(date +%H:%M:%S)
echo "RUN START $name ($kind) $sd; load reads $l1 at $t1, $l2 at $t2;$waits free GiB tmp $a, Laptop-DEV $b; heavy_runs: $hr" | st
bash -c "$cmd"; rc=$?
e=$(date +%s); ed=$(date +%H:%M:%S)
lo=$(LC_ALL=C pgrep -fl '/private/tmp/qdl2-58ef16[0]' | grep -v '/work/' | grep -v 'zsh -c' )
echo "RUN END $name $ed, $((e-s)) s, exit $rc; leftovers by pgrep: ${lo:-none}" | st
for l in $(echo "$lo" | awk '$2 ~ "^/private/tmp/qdl2-58ef160/t" {print $1}'); do case "$(ps -o command= -p $l)" in /private/tmp/qdl2-58ef160/t*) ;; *) continue;; esac; /bin/kill -CONT $l; /bin/kill -TERM $l; n=0; while /bin/kill -0 $l 2>/dev/null && [ $n -lt 15 ]; do sleep 1; n=$((n+1)); done; /bin/kill -0 $l 2>/dev/null && /bin/kill -KILL $l; echo "LEFTOVER of $name stopped by pid $l" | st; done
echo "$name|$kind|$sd|$ed|$((e-s))|$rc|$l1|$l2" >> $Q/work/runs.tsv
exit $rc

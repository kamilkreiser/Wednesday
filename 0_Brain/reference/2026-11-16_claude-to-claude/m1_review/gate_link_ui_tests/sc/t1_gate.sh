#!/bin/bash
# (T1) under ADDENDUM-1's slot rule: two load reads 20 s apart, both below 8; floors; RULED 6 record; the block.
Q=/private/tmp/qlk-113217d
r1="$(date +%T) $(sysctl -n vm.loadavg)"; sleep 20; r2="$(date +%T) $(sysctl -n vm.loadavg)"
echo "LOAD READ 1: $r1"; echo "LOAD READ 2: $r2"
l1=$(echo "$r1" | awk '{print $3}'); l2=$(echo "$r2" | awk '{print $3}')
if ! awk -v a="$l1" -v b="$l2" 'BEGIN{exit !(a<8 && b<8)}'; then echo "LOAD GATE: WAIT"; exit 3; fi
df -g /private/tmp /Volumes/Laptop-DEV
ft=$(df -g /private/tmp | awk 'NR==2{print $4}'); fv=$(df -g /Volumes/Laptop-DEV | awk 'NR==2{print $4}')
if [ "$ft" -lt 8 ] || [ "$fv" -lt 2 ]; then echo "STOP Q-DISK"; exit 4; fi
/bin/test -d "$HOME/Library/Application Support/CoAgent"; e=$?; echo "exists $e" > $Q/real_before_exists.txt
[ $e -eq 0 ] && /usr/bin/find "$HOME/Library/Application Support/CoAgent" -maxdepth 1 -exec /usr/bin/stat -f '%i %m %z %N' {} + > $Q/real_before.txt
{ echo "pgrep coagentd:"; pgrep -fl coagentd; echo "pgrep coagent-app:"; pgrep -fl coagent-app; } > $Q/real_before_procs.txt 2>&1
mkdir $Q/troot $Q/th $Q/it || { echo "targets exist"; exit 5; }
echo "start $(date '+%F %T')" > $Q/t1_times.txt
bash $Q/t1_this.txt
echo "end $(date '+%F %T')" >> $Q/t1_times.txt
/bin/test -d "$HOME/Library/Application Support/CoAgent"; e=$?; echo "exists $e" > $Q/real_after_exists.txt
[ $e -eq 0 ] && /usr/bin/find "$HOME/Library/Application Support/CoAgent" -maxdepth 1 -exec /usr/bin/stat -f '%i %m %z %N' {} + > $Q/real_after.txt
{ echo "pgrep coagentd:"; pgrep -fl coagentd; echo "pgrep coagent-app:"; pgrep -fl coagent-app; } > $Q/real_after_procs.txt 2>&1
echo "pgrep Q:"; pgrep -fl '/private/tmp/qlk-113217d'
echo T1 DONE

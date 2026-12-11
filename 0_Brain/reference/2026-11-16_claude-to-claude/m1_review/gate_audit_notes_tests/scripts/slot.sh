#!/bin/bash
# two load reads 20 s apart; prints them; exit 0 if both < 8
a=$(date '+%T'); l1=$(sysctl -n vm.loadavg)
/usr/bin/python3 -B -c 'import time; time.sleep(20)'
b=$(date '+%T'); l2=$(sysctl -n vm.loadavg)
echo "load read1 $a $l1 ; read2 $b $l2"
x1=$(echo "$l1" | awk '{print $2}'); x2=$(echo "$l2" | awk '{print $2}')
echo "heavy_runs.sh: $(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>&1 | tr '\n' ' ')"
df -g /private/tmp /Volumes/Laptop-DEV | awk 'NR>1{print "df", $1, $4 " GiB avail"}'
awk -v a="$x1" -v b="$x2" 'BEGIN{exit !(a<8 && b<8)}' && echo SLOT-OK || { echo SLOT-WAIT; exit 1; }

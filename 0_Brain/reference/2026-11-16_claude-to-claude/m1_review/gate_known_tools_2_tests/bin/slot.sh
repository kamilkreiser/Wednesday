#!/bin/bash
# two load reads 20 s apart, the floors, and heavy_runs.sh (for the record)
a=$(date '+%H:%M:%S'); l1=$(sysctl -n vm.loadavg)
/usr/bin/python3 -B -c 'import time; time.sleep(20)'
b=$(date '+%H:%M:%S'); l2=$(sysctl -n vm.loadavg)
hr=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>&1 | tr '\n' ' ')
fl=$(df -g /private/tmp /Volumes/Laptop-DEV | awk 'NR>1{print $4}' | tr '\n' ' ')
f1=$(echo $l1 | awk '{print $2}'); f2=$(echo $l2 | awk '{print $2}')
ok=$(/usr/bin/python3 -B -c "print('SLOT-OK' if $f1<8 and $f2<8 else 'SLOT-WAIT')")
set -- $fl; fok=$( [ "$1" -ge 8 ] && [ "$2" -ge 6 ] && echo FLOORS-OK || echo FLOORS-FAIL )
echo "load $a $l1 / $b $l2 -> $ok; heavy_runs.sh: $hr; free GiB tmp/Laptop-DEV: $fl-> $fok"

#!/bin/bash
Q=/private/tmp/qwz2-82617ae; E=/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_wizard_r2_tests
waitslot() { while :; do n=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh); echo "$(date '+%H:%M:%S') heavy=$n before $1" >> $Q/heavy_wait.log; [ "$n" -lt 2 ] && break; sleep 300; done
  a=$(df -g /private/tmp | awk 'NR==2{print $4}'); b=$(df -g /Volumes/Laptop-DEV | awk 'NR==2{print $4}'); echo "$(date '+%H:%M:%S') df tmp=$a dev=$b before $1" >> $Q/heavy_wait.log
  if [ "$a" -lt 8 ] || [ "$b" -lt 2 ]; then echo "STOP Q-DISK before $1" >> $Q/heavy_wait.log; exit 3; fi; }
waitslot t2; bash $Q/scripts/t2.sh "$1"; cp $Q/t2.log $E/t/
for n in m5 x1 x2 x3 x4 x5 x5b x8a x8b; do waitslot $n; bash $Q/scripts/mut.sh $n; cp $Q/$n.log $E/m/; done
waitslot x7; bash $Q/scripts/mut.sh x7 --test wz_words --test wz_start; cp $Q/x7.log $E/m/
waitslot x6; bash $Q/scripts/x6.sh "$1" 200; cp $Q/x6_build.log $Q/x6_runs.log $Q/x6_ctl.log $E/m/
echo "CHAIN DONE $(date '+%H:%M:%S')" >> $Q/heavy_wait.log

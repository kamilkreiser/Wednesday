#!/bin/bash
# corrected chain (chain.sh's waitslot overwrote the loop variable n): the nine mutants only
Q=/private/tmp/qwz2-82617ae; E=/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_wizard_r2_tests
waitslot() { local h a b; while :; do h=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh); echo "$(date '+%H:%M:%S') heavy=$h before $1" >> $Q/heavy_wait.log; [ "$h" -lt 2 ] && break; sleep 300; done
  a=$(df -g /private/tmp | awk 'NR==2{print $4}'); b=$(df -g /Volumes/Laptop-DEV | awk 'NR==2{print $4}'); echo "$(date '+%H:%M:%S') df tmp=$a dev=$b before $1" >> $Q/heavy_wait.log
  if [ "$a" -lt 8 ] || [ "$b" -lt 2 ]; then echo "STOP Q-DISK before $1" >> $Q/heavy_wait.log; exit 3; fi; }
for mt in m5 x1 x2 x3 x4 x5 x5b x8a x8b; do waitslot $mt; bash $Q/scripts/mut.sh $mt; cp $Q/$mt.log $E/m/; done
echo "CHAIN2 DONE $(date '+%H:%M:%S')" >> $Q/heavy_wait.log

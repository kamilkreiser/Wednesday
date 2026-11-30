#!/bin/bash
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qpc/81eead"; B=/private/tmp/qpc-81eead; TR=$B/rows/mine/rows_time_qpc.jsonl
for k in 1 2 3; do
 for p in "mm2 $B/tm/release/build/coagent-policy/a0caba7da0bad7dc/out/zz_qpc-a0caba7da0bad7dc $B/tp2/release/build/coagent-policy/a0caba7da0bad7dc/out/zz_qpc-a0caba7da0bad7dc" "hh3 $B/th/release/build/coagent-policy/a0caba7da0bad7dc/out/zz_qpc-a0caba7da0bad7dc $B/tp3/release/build/coagent-policy/a0caba7da0bad7dc/out/zz_qpc-a0caba7da0bad7dc" "mh $B/tm/release/build/coagent-policy/a0caba7da0bad7dc/out/zz_qpc-a0caba7da0bad7dc $B/th/release/build/coagent-policy/a0caba7da0bad7dc/out/zz_qpc-a0caba7da0bad7dc"; do set -- $p
  echo "start $1_$k heavy $(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh) $(date '+%T')"
  python3 -B "$W/h/time_drive.py" $2 $3 $TR $B/time/x_$1_$k.tsv def,env,long x_$1_$k
 done
done
echo CHAIN DONE time2 $(date '+%F %T')

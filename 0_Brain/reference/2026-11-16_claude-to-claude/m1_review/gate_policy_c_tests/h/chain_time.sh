#!/bin/bash
# QA-POLICY-C (T): timing runs, release, interleaved X Y X Y, smallest of five per process, lists def,env,long.
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qpc/81eead"; B=/private/tmp/qpc-81eead
E5=$B/t5/release/build/coagent-policy/a0caba7da0bad7dc/out/zz_qpc-a0caba7da0bad7dc
EM=$B/tm/release/build/coagent-policy/a0caba7da0bad7dc/out/zz_qpc-a0caba7da0bad7dc
EH=$B/th/release/build/coagent-policy/a0caba7da0bad7dc/out/zz_qpc-a0caba7da0bad7dc
TR=$B/rows/mine/rows_time_qpc.jsonl; OR=$B/rows/mine/rows_ord_qpc.jsonl
mkdir -p $B/time
T() { echo "start $1 heavy $(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh) $(date '+%T')"; python3 -B "$W/h/time_drive.py" "$2" "$3" "$4" $B/time/$1.tsv def,env,long $1; }
T b5_main $E5 $EM $TR
T main_head $EM $EH $TR
T b5_head $E5 $EH $TR
for k in 1 2 3 4 5; do T aa_head_$k $EH $EH $TR; done
QPC_SPIN_Y=5 T spin_head $EH $EH $TR
T ord_b5_head $E5 $EH $OR
T ord_b5_main $E5 $EM $OR
echo CHAIN DONE time $(date '+%F %T')

#!/bin/bash
# QA-POLICY-B-R2 task B (iv): release, interleaved base/head, smallest of five per process, smaller of two kept; A/A control
W=/private/tmp/claude-501/qpb2
XB=$(find $W/tt_base/release -name 'zz_qpb-*' -type f -perm -u+x | head -1)
XH=$(find $W/tt_head/release -name 'zz_qpb-*' -type f -perm -u+x | head -1)
echo "base exe $XB"; echo "head exe $XH"; echo "heavy $(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh) start $(date +%T)"
python3 -B $W/h/time_drive.py $XB $XH $W/rows/rows_time_r2.jsonl $W/out/time_bh.tsv def,env,long bh
python3 -B $W/h/time_drive.py $XB $XB $W/rows/rows_time_r2.jsonl $W/out/time_aa.tsv def,env,long aa
python3 -B $W/h/time_drive.py $XB $XH $W/rows/rows_time_r2.jsonl $W/out/time_bh2.tsv def,env,long bh2
echo "end $(date +%T)"

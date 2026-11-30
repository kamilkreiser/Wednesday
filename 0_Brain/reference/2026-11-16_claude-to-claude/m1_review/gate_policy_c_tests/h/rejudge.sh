#!/bin/bash
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qpc/81eead"; B=/private/tmp/qpc-81eead
for s in s1 s2; do python3 -B -I "$W/h/cmp_qpc.py" $B/out/${s}_b5.jsonl $B/out/${s}_main.jsonl $B/out/${s}_head.jsonl $B/fixroot/qpcfix > $B/logs/cmp_${s}_R1c.txt 2>&1; echo "$s rc $?"; done
for P in PL1 PL2 PL3 PL4 M2 M6 DF1 M3; do python3 -B -I "$W/h/cmp_qpc.py" $B/out/s1_b5.jsonl $B/out/s1_main.jsonl $B/out/s1_$P.jsonl $B/fixroot/qpcfix > $B/logs/cmp_s1_${P}_R1c.txt 2>&1; echo "$P rc $?"; done
echo REJUDGE DONE

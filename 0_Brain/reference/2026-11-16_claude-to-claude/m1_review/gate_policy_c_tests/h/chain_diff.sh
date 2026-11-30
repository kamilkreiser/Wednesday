#!/bin/bash
# QA-POLICY-C: the full differential, one tree at a time; waits while other seats' heavy count >= 3. usage: chain_diff.sh <seed> <label> <tree:target>...
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qpc/81eead"; B=/private/tmp/qpc-81eead
SEED=$1; LAB=$2; shift 2
ROWS=$B/rows/mine/rows_qpc.jsonl; for f in $B/rows/qpb2/*.jsonl $B/rows/qpb1/rows_c1.jsonl $B/rows/qpb1/rows_items.jsonl; do ROWS="$ROWS,$f"; done
for tt in "$@"; do
  T=${tt%%:*}; TG=${tt#*:}
  while :; do h=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>/dev/null); [[ "$h" =~ ^[0-9]+$ ]] && [ "$h" -lt 3 ] && break; echo "wait heavy=$h $(date '+%T')"; sleep 180; done
  a=$(df -g /private/tmp | awk 'NR==2{print $4}'); [ "$a" -lt 8 ] && { echo "DISK LOW /private/tmp ${a}G"; exit 7; }
  bash "$W/h/run_diff.sh" $T $TG "$ROWS" $B/out/${LAB}_$T.jsonl $SEED 2000 3000 3000 1
  ls -la $B/out/${LAB}_$T.jsonl; shasum -a 256 $B/out/${LAB}_$T.jsonl
done
echo CHAIN DONE $LAB $(date '+%F %T')

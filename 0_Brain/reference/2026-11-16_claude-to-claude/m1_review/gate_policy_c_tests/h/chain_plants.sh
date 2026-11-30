#!/bin/bash
# QA-POLICY-C: planted loosenings and different faults, one tree at a time, target B/tp reused, seed 1 full size.
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qpc/81eead"; B=/private/tmp/qpc-81eead
ROWS=$B/rows/mine/rows_qpc.jsonl; for f in $B/rows/qpb2/*.jsonl $B/rows/qpb1/rows_c1.jsonl $B/rows/qpb1/rows_items.jsonl; do ROWS="$ROWS,$f"; done
for P in "$@"; do
  while :; do h=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>/dev/null); [[ "$h" =~ ^[0-9]+$ ]] && [ "$h" -lt 3 ] && break; echo "wait heavy=$h $(date '+%T')"; sleep 180; done
  find $B/trees/$P -name '*.rs' -exec touch {} +
  FEAT=""; [ "$P" = DF1 ] && FEAT=red_fetch_brackets_refused
  QPC_FEAT=$FEAT bash "$W/h/run_diff.sh" $P $B/tp "$ROWS" $B/out/s1_$P.jsonl 0x475e1e9409 2000 3000 3000 1
  shasum -a 256 $B/out/s1_$P.jsonl
  python3 -B -I "$W/h/cmp_qpc.py" $B/out/s1_b5.jsonl $B/out/s1_main.jsonl $B/out/s1_$P.jsonl $B/fixroot/qpcfix > $B/logs/cmp_s1_$P.txt 2>&1; echo "cmp $P rc $?"
done
echo CHAIN DONE plants $(date '+%F %T')

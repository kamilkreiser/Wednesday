#!/bin/bash
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qpc/81eead"; B=/private/tmp/qpc-81eead
for tt in b5:$B/t5 main:$B/tm head:$B/th M6:$B/tp M1:$B/tp; do
  T=${tt%%:*}; TG=${tt#*:}
  [ "$TG" = "$B/tp" ] && find $B/trees/$T -name '*.rs' -exec touch {} +
  bash "$W/h/run_diff.sh" $T $TG $B/rows/mine/rows_m16.jsonl $B/out/m16_$T.jsonl 0x1 0 0 0 1
done
echo CHAIN DONE m16 $(date '+%F %T')

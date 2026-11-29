#!/bin/bash
# QA-POLICY-B-R2: plant comparison rows P (targeted rows, no generated part), 9 states, at base, c7, head and the 4 plants.
W=/private/tmp/claude-501/qpb2
export QPB_BP=1 QPB_XST='[["**/x",["**/x"]],["**/ab",["**/ab"]],["long+ab",["**/ab"]]]' QPB_ONLYST='nothing,default,**/.env*,**/.env,<ws>/secret/**,long,**/x,**/ab,long+ab'
P=/private/tmp/claude-501/qpb2/h/orig/rows/rows_items.jsonl,$W/rows/rows_A.jsonl,$W/rows/rows_A4.jsonl,$W/rows/rows_w5a.jsonl,$W/rows/rows_C.jsonl,$W/rows/rows_B.jsonl
for t in pl_PLa pl_PLb pl_PLc pl_PLd; do bash $W/h/build.sh $t release zz_qpb; done
for t in base c7 head pl_PLa pl_PLb pl_PLc pl_PLd; do bash $W/h/run_diff.sh $t $P $W/out/P_$t.jsonl 0x1 0 0 1; done

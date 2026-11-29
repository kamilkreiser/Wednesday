#!/bin/bash
W=/private/tmp/claude-501/qpb2
export QPB_BP=1 QPB_XST='[["**/x",["**/x"]],["**/?",["**/?"]],["**/ab",["**/ab"]],["long+ab",["**/ab"]],["~/.ssh/**",["~/.ssh/**"]],["<home>/.ssh/**",["<home>/.ssh/**"]],["/etc/**",["/etc/**"]]]'
ROWS=/private/tmp/claude-501/qpb2/h/orig/rows/rows_c1.jsonl,/private/tmp/claude-501/qpb2/h/orig/rows/rows_items.jsonl,/private/tmp/claude-501/qpb2/h/orig/rows/rows_items2.jsonl,/private/tmp/claude-501/qpb2/rows/rows_A.jsonl,/private/tmp/claude-501/qpb2/rows/rows_A4.jsonl,/private/tmp/claude-501/qpb2/rows/rows_B.jsonl,/private/tmp/claude-501/qpb2/rows/rows_C.jsonl
for t in base c7 head; do bash $W/h/run_diff.sh $t $ROWS $W/out/main_$t.jsonl 0x9b17c4ec0001 2000 3000 5; done

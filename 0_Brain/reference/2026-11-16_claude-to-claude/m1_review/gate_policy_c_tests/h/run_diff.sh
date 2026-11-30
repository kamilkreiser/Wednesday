#!/bin/bash
# QA-POLICY-C: one tree's differential run. usage: run_diff.sh <tree> <target dir> <rows csv> <out.jsonl> <seed hex> <n2> <n3> <n4> <frac>
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qpc/81eead"; B=/private/tmp/qpc-81eead
T=$1; TG=$2
[ -n "$QPC_FEAT" ] && echo "features: $QPC_FEAT"
cmp "$W/h/zz_qpc.rs" $B/trees/$T/crates/coagent-policy/tests/zz_qpc.rs || { echo "HARNESS DIFFERS in $T"; exit 9; }
export QPB_MODE=diff QPB_ROWS=$3 QPB_OUT=$4 QPB_SEED=$5 QPB_N2=$6 QPB_N3=$7 QPB_N4=$8 QPB_FRAC=$9 QPB_FIX=$B/fixroot/qpcfix
export QPB_XST='[["**/x",["**/x"]]]'
mkdir -p $B/fixroot
echo "run $T heavy $(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh) start $(date '+%F %T') out $4"
df -h /private/tmp /Volumes/Laptop-DEV | tail -2
python3 -B "$W/h/run.py" $B/trees/$T $TG $B/tt/$T $B/logs/redlog_$T.log cargo test -p coagent-policy --locked --offline --release ${QPC_FEAT:+--features $QPC_FEAT} --test zz_qpc -- --nocapture qpb 2>&1 | grep -E "RUN |Compiling coagent-policy|QPB|panicked|test result|^error" | head -20
echo "rc ${PIPESTATUS[0]} end $(date '+%F %T')"

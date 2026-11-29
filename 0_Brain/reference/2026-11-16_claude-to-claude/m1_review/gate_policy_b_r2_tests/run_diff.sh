#!/bin/bash
# QA-POLICY-B-R2: one tree's differential run. usage: run_diff.sh <tree> <rows csv> <out.jsonl> <seed hex> <n2> <n3> <frac>
# env passed through: QPB_XST, QPB_ONLYST, QPB_BP, QPB_TWIN
W=/private/tmp/claude-501/qpb2; T=$1
. $W/h/envx.sh
export CARGO_TARGET_DIR=$W/tt_$T/release COAGENT_TEST_TMP=$W/tt_$T/testtmp RED_CONTROLS_LOG=$W/tt_$T/red-normal.log
mkdir -p $COAGENT_TEST_TMP
export QPB_MODE=diff QPB_ROWS=$2 QPB_OUT=$3 QPB_SEED=$4 QPB_N2=$5 QPB_N3=$6 QPB_FRAC=$7 QPB_FIX=$W/fixroot/qpbfix
mkdir -p $W/fixroot
cmp $W/h/zz_qpb.rs $W/$T/crates/coagent-policy/tests/zz_qpb.rs || { echo "HARNESS DIFFERS in $T"; exit 9; }
echo "run $T head $(git -C $W/$T rev-parse HEAD) heavy $(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh) start $(date '+%T') out $3 CARGO_TARGET_DIR=$CARGO_TARGET_DIR COAGENT_TEST_TMP=$COAGENT_TEST_TMP RED_CONTROLS_LOG=$RED_CONTROLS_LOG"
python3 -B $W/h/inroot.py $W/$T cargo test -p coagent-policy --locked --offline --release --test zz_qpb -- --nocapture 2>&1 | grep -E "Compiling|QPB|panicked|test result|error" | head -20
echo "rc ${PIPESTATUS[0]} end $(date '+%T')"

#!/bin/bash
W=/private/tmp/claude-501/qpb2
bash $W/h/chain_time.sh
# the debug timing assert that went red in the M7 tree under load: the unmutated head, idle, twice
. $W/h/envx.sh; export CARGO_TARGET_DIR=$W/tt_head/debug COAGENT_TEST_TMP=$W/tt_head/testtmp RED_CONTROLS_LOG=$W/tt_head/red-normal.log
for k in 1 2; do echo "== head debug ordinary_text_is_admitted_checked_and_fast run $k heavy $(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh) $(date +%T)"
python3 -B $W/h/inroot.py $W/head cargo test -p coagent-policy --locked --offline --test t29_free_text ordinary_text_is_admitted_checked_and_fast -- --exact --nocapture 2>&1 | grep -E 'Compiling coagent|panicked|test result|bullets: deep paths' | head -12; done
# sliding real corpus at the head, scan B figures only
EXE=$(find $W/tt_head/release -name 'zz_qpb-*' -type f -perm -u+x | head -1)
echo "== sliding start $(date +%T) heavy $(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh)"
env QPB_MODE=scanb QPB_ROWS=$W/rows/rows_sliding.jsonl QPB_OUT=$W/out/sliding_head.jsonl QPB_FIX=$W/fixroot/qpbfix COAGENT_TEST_TMP=$W/tt_head/testtmp $EXE qpb --exact --nocapture --test-threads 1 2>&1 | grep -E 'QPB|panicked|test result'
echo "end $(date +%T)"

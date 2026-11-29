#!/bin/bash
# QA-POLICY-B-R2: one mutant tree: debug build (own empty target dir), then the unit tests `shell::tests` and the target
# `t29_free_text` (optionally only the tests named in $FILTER), each with its first panic lines. usage: mut_run.sh <tree>
W=/private/tmp/claude-501/qpb2; T=$1; . $W/h/envx.sh
export CARGO_TARGET_DIR=$W/tt_$T/debug COAGENT_TEST_TMP=$W/tt_$T/testtmp RED_CONTROLS_LOG=$W/tt_$T/red-normal.log
mkdir -p $COAGENT_TEST_TMP
L=$W/logs/mut_$T.txt
{ echo "== $T head $(git -C $W/$T rev-parse HEAD) heavy $(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh) start $(date '+%T') CARGO_TARGET_DIR=$CARGO_TARGET_DIR COAGENT_TEST_TMP=$COAGENT_TEST_TMP RED_CONTROLS_LOG=$RED_CONTROLS_LOG"
  git -C $W/$T diff
  echo "-- unit shell::tests"
  python3 -B $W/h/inroot.py $W/$T cargo test -p coagent-policy --locked --offline --lib shell::tests 2>&1 | grep -E "Compiling coagent-policy|panicked|^test .*FAILED|test result|left:|right:|error" | head -20
  echo "-- t29_free_text ${FILTER:-}"
  python3 -B $W/h/inroot.py $W/$T cargo test -p coagent-policy --locked --offline --test t29_free_text ${FILTER:-} 2>&1 | grep -E "Compiling coagent-policy|panicked|^test .*FAILED|test result|T29-|left:|right:|error" | head -40
  echo "end $(date '+%T')"; } > $L 2>&1
grep -E '^==|Compiling|panicked|FAILED|test result|^end' $L | cut -c1-260

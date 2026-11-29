#!/bin/bash
# QA-POLICY-B-R2: every test name of the crate at a tree (release, the tree's own target dir). usage: list_tests.sh <tree>
W=/private/tmp/claude-501/qpb2; T=$1; . $W/h/envx.sh
export CARGO_TARGET_DIR=$W/tt_$T/release COAGENT_TEST_TMP=$W/tt_$T/testtmp RED_CONTROLS_LOG=$W/tt_$T/red-normal.log
python3 -B $W/h/inroot.py $W/$T cargo test -p coagent-policy --locked --offline --release -- --list 2>/dev/null | grep ': test$' | sort > $W/logs/list_$T.txt
echo "$T $(wc -l < $W/logs/list_$T.txt) (incl. the harness's own qpb: $(grep -c '^qpb: test' $W/logs/list_$T.txt))"

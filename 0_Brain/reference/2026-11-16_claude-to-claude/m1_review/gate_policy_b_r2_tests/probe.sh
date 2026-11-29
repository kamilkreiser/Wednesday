#!/bin/bash
# QA-POLICY-B-R2: a short probe of one row file through a tree's ALREADY BUILT harness executable (no cargo, so no
# target-dir lock), on its own fixture root of the same length as the main one. usage: probe.sh <tree> <rows> <out>
W=/private/tmp/claude-501/qpb2; T=$1
EXE=$(find $W/tt_$T/release -name 'zz_qpb-*' -type f -perm -u+x | head -1)
cmp $W/h/zz_qpb.rs $W/$T/crates/coagent-policy/tests/zz_qpb.rs || { echo "HARNESS DIFFERS in $T"; exit 9; }
mkdir -p $W/fixroo2
env QPB_MODE=diff QPB_ROWS=$2 QPB_OUT=$3 QPB_SEED=0x1 QPB_N2=0 QPB_N3=0 QPB_FRAC=1 QPB_FIX=$W/fixroo2/qpbfix QPB_BP=1 \
  QPB_ONLYST="${QPB_ONLYST:-default,**/.env*,**/.env,nothing}" COAGENT_TEST_TMP=$W/tt_$T/testtmp \
  $EXE qpb --exact --nocapture --test-threads 1 2>&1 | grep -E 'QPB|panicked|test result'

#!/bin/bash
# QA-POLICY-B-R2: build (no run) test targets in a tree with its own target dir. usage: build.sh <tree> <release|debug> <targets...>
W=/private/tmp/claude-501/qpb2; T=$1; PROF=$2; shift 2
. $W/h/envx.sh
export CARGO_TARGET_DIR=$W/tt_$T/$PROF COAGENT_TEST_TMP=$W/tt_$T/testtmp RED_CONTROLS_LOG=$W/tt_$T/red-normal.log
mkdir -p $COAGENT_TEST_TMP
R=""; [ "$PROF" = release ] && R="--release"
SEL=""; for TG in "$@"; do if [ "$TG" = lib ]; then SEL="$SEL --lib"; else SEL="$SEL --test $TG"; fi; done
echo "build tree $T head $(git -C $W/$T rev-parse HEAD) heavy $(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh) start $(date '+%T') CARGO_TARGET_DIR=$CARGO_TARGET_DIR COAGENT_TEST_TMP=$COAGENT_TEST_TMP RED_CONTROLS_LOG=$RED_CONTROLS_LOG"
python3 -B $W/h/inroot.py $W/$T cargo test -p coagent-policy --locked --offline $R $SEL --no-run 2>&1 | grep -E "Compiling coagent-policy|Executable|error|warning" | head -30
echo "rc ${PIPESTATUS[0]} end $(date '+%T')"

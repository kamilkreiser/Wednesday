#!/bin/bash
# the brief's start form. usage: run.sh RUN TREE TARGET 'THE COMMAND' [RED_LOG]
RUN=$1; TREE=$2; TARGET=$3; CMD=$4
mkdir -p /private/tmp/qk3n/tt/$RUN
export RUSTUP_TOOLCHAIN=1.100.0 CARGO_NET_OFFLINE=true COAGENT_TOOLS=/private/tmp/qk3n/t HOME=/private/tmp/qk3n/home TMPDIR=/private/tmp/qk3n/tmpd CARGO_TARGET_DIR=$TARGET COAGENT_TEST_TMP=/private/tmp/qk3n/tt/$RUN
if [ -n "$5" ]; then export RED_CONTROLS_LOG=$5; fi
bash -c '. "'$TREE'/scripts/env.sh"; command -v cargo; rustc -Vv; date; '"$CMD"'; echo "exit=$?"; date' > /private/tmp/qk3n/logs/$RUN.log 2>&1

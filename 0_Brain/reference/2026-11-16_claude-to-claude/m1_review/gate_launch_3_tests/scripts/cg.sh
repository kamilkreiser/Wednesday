#!/bin/bash
# usage: cg.sh <tree> <target> <log> <cargo args...>   (cwd = tree, by absolute path; never cd by caller)
T="$1"; TG="$2"; LOG="$3"; shift 3
exec env -i PATH=/usr/bin:/bin HOME=/private/tmp/ql3-2f27833/tools/home TMPDIR=/private/tmp/ql3-2f27833/tools/tmp \
  COAGENT_TOOLS=/private/tmp/ql3-2f27833/tools RUSTUP_TOOLCHAIN=1.100.0 CARGO_TARGET_DIR="$TG" \
  ${COAGENT_TEST_BIN_DIR:+COAGENT_TEST_BIN_DIR=$COAGENT_TEST_BIN_DIR} ${COAGENT_TEST_SCRATCH:+COAGENT_TEST_SCRATCH=$COAGENT_TEST_SCRATCH} ${COAGENT_TEST_MAKE_PLUGIN:+COAGENT_TEST_MAKE_PLUGIN=$COAGENT_TEST_MAKE_PLUGIN} \
  /bin/bash -c 'cd "$0" && . scripts/env.sh && export CARGO_TARGET_DIR="'"$TG"'" && s=$(date +%s); echo "START $(date) cwd=$(pwd) target=$CARGO_TARGET_DIR args: $*"; cargo "$@"; rc=$?; echo "EXIT $rc in $(( $(date +%s)-s )) s"; exit $rc' "$T" "$@" > "$LOG" 2>&1

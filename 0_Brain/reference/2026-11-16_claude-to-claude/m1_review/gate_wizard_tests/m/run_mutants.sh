#!/bin/bash
# QA-WIZARD mutant runner: one at a time, each its own tree, target and scratch.
Q=/private/tmp/qwz-00e5f63
export COAGENT_TOOLS="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools" CARGO_NET_OFFLINE=true
export HOME=$Q/hx-home USERPROFILE=$Q/hx-home CLAUDE_CONFIG_DIR=$Q/hx-home/cfg
unset COAGENT_APP_DATA_DIR
for spec in "1 wz_dialog_unreachable" "2 wz_dialog_unreachable" "3 wz_folders" "4 wz_start" "5 wz_start" "6 wz_page"; do
  set -- $spec; n=$1; t=$2
  {
    date
    df -g /private/tmp /Volumes/Laptop-DEV | tail -2
    echo "heavy_runs: $(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh)"
    . $Q/m$n/scripts/env.sh; export RUSTUP_TOOLCHAIN=1.100.0; command -v cargo; rustc --version
    CARGO_TARGET_DIR=$Q/tm$n COAGENT_TEST_SCRATCH=$Q/i$n cargo test --manifest-path $Q/m$n/apps/desktop/Cargo.toml --locked --offline --test $t -- --test-threads=1 --nocapture
    echo "STEP mw$n exit $?"
    date
  } > $Q/mw$n.log 2>&1
done

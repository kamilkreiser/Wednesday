#!/bin/bash
# One mutant: $1 = name (m5, x1 ...), $2.. = cargo test selectors (default: --test wz_start). Home rule applied.
Q=/private/tmp/qwz2-82617ae; n=$1; shift; sel=("$@"); [ ${#sel[@]} -eq 0 ] && sel=(--test wz_start)
mkdir -p $Q/hm/$n/cfg $Q/t$n $Q/i$n
{
  echo "== $n start $(date '+%Y-%m-%d %H:%M:%S')"; df -g /private/tmp /Volumes/Laptop-DEV | tail -2
  echo "heavy_runs: $(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh)"
  export COAGENT_TOOLS="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools" CARGO_NET_OFFLINE=true
  export HOME=$Q/hm/$n USERPROFILE=$Q/hm/$n CLAUDE_CONFIG_DIR=$Q/hm/$n/cfg
  unset COAGENT_APP_DATA_DIR
  echo "env: HOME=$HOME USERPROFILE=$USERPROFILE CLAUDE_CONFIG_DIR=$CLAUDE_CONFIG_DIR COAGENT_APP_DATA_DIR=${COAGENT_APP_DATA_DIR-<unset>}"
  . $Q/$n/scripts/env.sh; export RUSTUP_TOOLCHAIN=1.100.0; command -v cargo; rustc --version
  s=$(date +%s)
  CARGO_TARGET_DIR=$Q/t$n COAGENT_TEST_SCRATCH=$Q/i$n cargo test --manifest-path $Q/$n/apps/desktop/Cargo.toml --locked --offline "${sel[@]}" -- --test-threads=1 --nocapture
  echo "STEP $n exit $?"
  echo "seconds $(( $(date +%s) - s ))"; echo "== $n end $(date '+%Y-%m-%d %H:%M:%S')"
} > $Q/$n.log 2>&1

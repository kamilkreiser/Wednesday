#!/bin/bash
# X-6: build Q/x6's wz_start (--no-run), run it 200x no thread flag; control: $1 (Q/th's wz_start binary) 200x. Home rule.
Q=/private/tmp/qwz2-82617ae; CTL="$1"; N=${2:-200}
mkdir -p $Q/hm/x6/cfg $Q/tx6 $Q/ix6
export COAGENT_TOOLS="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools" CARGO_NET_OFFLINE=true
export HOME=$Q/hm/x6 USERPROFILE=$Q/hm/x6 CLAUDE_CONFIG_DIR=$Q/hm/x6/cfg; unset COAGENT_APP_DATA_DIR
{ echo "== X-6 start $(date '+%H:%M:%S') HOME=$HOME APP_DATA=${COAGENT_APP_DATA_DIR-<unset>} ncpu=$(sysctl -n hw.ncpu)"
  echo "heavy_runs: $(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh)"; df -g /private/tmp /Volumes/Laptop-DEV | tail -2
  . $Q/x6/scripts/env.sh; export RUSTUP_TOOLCHAIN=1.100.0; command -v cargo; rustc --version
  s=$(date +%s); CARGO_TARGET_DIR=$Q/tx6 COAGENT_TEST_SCRATCH=$Q/ix6 cargo test --manifest-path $Q/x6/apps/desktop/Cargo.toml --locked --offline --test wz_start --no-run; echo "STEP x6 build exit $? seconds $(( $(date +%s) - s ))"
} > $Q/x6_build.log 2>&1
BIN=$(grep -o 'Executable tests/wz_start.rs ([^)]*)' $Q/x6_build.log | sed 's/.*(\(.*\))/\1/')
{ echo "binary: $BIN"; s=$(date +%s)
  for i in $(seq 1 $N); do out=$(COAGENT_TEST_SCRATCH=$Q/ix6 "$BIN" 2>&1); echo "run $i exit $? :: $(echo "$out" | grep 'test result:')"; [ $? ] && echo "$out" | grep -A3 'panicked at' | grep -v 'wz_start: the step panics\|red control: the uncaught' | head -6; done
  echo "seconds $(( $(date +%s) - s ))"; } > $Q/x6_runs.log 2>&1
{ echo "control binary: $CTL"; s=$(date +%s)
  for i in $(seq 1 $N); do out=$(COAGENT_TEST_SCRATCH=$Q/it "$CTL" 2>&1); echo "run $i exit $? :: $(echo "$out" | grep 'test result:')"; done
  echo "seconds $(( $(date +%s) - s ))"; } > $Q/x6_ctl.log 2>&1

#!/bin/bash
# (T2): cargo test --test wz_start in Q/th (no thread flag), then the binary $1 20x. Home rule.
Q=/private/tmp/qwz2-82617ae; BIN="$1"
mkdir -p $Q/hm/t2/cfg
export COAGENT_TOOLS="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools" CARGO_NET_OFFLINE=true
export HOME=$Q/hm/t2 USERPROFILE=$Q/hm/t2 CLAUDE_CONFIG_DIR=$Q/hm/t2/cfg; unset COAGENT_APP_DATA_DIR
{ echo "== T2 start $(date '+%H:%M:%S') HOME=$HOME CLAUDE_CONFIG_DIR=$CLAUDE_CONFIG_DIR APP_DATA=${COAGENT_APP_DATA_DIR-<unset>}"
  . $Q/h/scripts/env.sh; export RUSTUP_TOOLCHAIN=1.100.0; command -v cargo; rustc --version
  s=$(date +%s); CARGO_TARGET_DIR=$Q/th COAGENT_TEST_SCRATCH=$Q/it cargo test --manifest-path $Q/h/apps/desktop/Cargo.toml --locked --offline --test wz_start; echo "STEP t2 cargo exit $? seconds $(( $(date +%s) - s ))"
  echo "binary: $BIN"; s=$(date +%s)
  for i in $(seq 1 20); do out=$(COAGENT_TEST_SCRATCH=$Q/it "$BIN" 2>&1); echo "run $i exit $? :: $(echo "$out" | grep 'test result:')"; done
  echo "seconds $(( $(date +%s) - s ))"; echo "== T2 end $(date '+%H:%M:%S')"; } > $Q/t2.log 2>&1

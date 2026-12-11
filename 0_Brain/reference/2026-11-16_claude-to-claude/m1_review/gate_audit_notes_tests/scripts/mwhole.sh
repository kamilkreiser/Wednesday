#!/bin/bash
# whole coagent-audit suite once per surviving mutant (Q/x<n>, its own target Q/tx<n>)
Q=/private/tmp/qan-190b740
export COAGENT_TOOLS=$Q/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=$Q/home TMPDIR=$Q/tmpd; . $Q/h/scripts/env.sh
for x in "$@"; do
  echo "=== WHOLE $x $(date '+%T')"
  CARGO_TARGET_DIR=$Q/t$x cargo test --manifest-path $Q/$x/Cargo.toml -p coagent-audit --locked --offline --no-fail-fast 2>&1
  echo "=== EXIT whole $x $? $(date '+%T')"
done

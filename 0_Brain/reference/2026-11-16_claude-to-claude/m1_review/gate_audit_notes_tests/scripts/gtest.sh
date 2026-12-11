#!/bin/bash
Q=/private/tmp/qan-190b740; T=$Q/mgp
export COAGENT_TOOLS=$Q/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=$Q/home TMPDIR=$Q/tmpd; . $T/scripts/env.sh; command -v cargo; rustc -Vv | head -1
export CARGO_TARGET_DIR=$Q/tmgp
echo "target entries before: $(ls $CARGO_TARGET_DIR 2>/dev/null | wc -l)"
echo "=== BINS $(date +%T)"; cargo build --manifest-path $T/Cargo.toml --locked --offline --bins 2>&1; echo "=== EXIT bins $?"
echo "=== TEST $(date +%T)"; cargo test --manifest-path $T/Cargo.toml -p coagent-audit -p coagent-audit-host --locked --offline --no-fail-fast 2>&1; echo "=== EXIT test $? $(date +%T)"

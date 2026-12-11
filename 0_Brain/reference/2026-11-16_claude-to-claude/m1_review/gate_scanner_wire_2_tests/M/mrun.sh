#!/bin/bash
# usage: mrun.sh <copy name>   (one mutant: bins build, then --test sw_scan --lib)
n="$1"; T=/private/tmp/qsw2-a02ebe7
export COAGENT_TOOLS=$T/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=$T/home TMPDIR=$T/tmpd
. $T/$n/scripts/env.sh
command -v cargo; rustc --version
export CARGO_TARGET_DIR=$T/t$n
echo "START $(date '+%F %T')"
cargo build --manifest-path $T/$n/Cargo.toml --workspace --bins --locked --offline; echo "STEP bins exit $?"
cargo test --manifest-path $T/$n/Cargo.toml -p coagent-daemon --locked --offline --test sw_scan --lib; echo "STEP test exit $?"
echo "END $(date '+%F %T')"

#!/bin/bash
# lanet.sh TREE TEST...   runs the named lane test targets in Q/<TREE> with the same target dir as rd.sh/sd.sh (Q/t<TREE>)
Q=/private/tmp/qan-190b740; T=$1; shift
export COAGENT_TOOLS=$Q/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=$Q/home TMPDIR=$Q/tmpd; . $Q/$T/scripts/env.sh
export CARGO_TARGET_DIR=$Q/t$T; a=(); for t in "$@"; do a+=(--test "$t"); done
echo "=== LANE $T $(date '+%T') $*"
cargo test --manifest-path $Q/$T/Cargo.toml -p coagent-audit --locked --offline --no-fail-fast "${a[@]}" 2>&1
echo "=== EXIT lane $T $?"

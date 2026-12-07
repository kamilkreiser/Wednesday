#!/bin/bash
# usage: run_tree.sh <tree> <logname> [test filter args...]
Q=/private/tmp/qa-r2-8ed0c6; T=$1; L=$2; shift 2
export RUSTUP_HOME=$Q/tools/rustup CARGO_HOME=$Q/tools/cargo PATH=$Q/tools/cargo/bin:$PATH COAGENT_TOOLS=$Q/tools TMPDIR=$Q/tools/tmp CARGO_TARGET_DIR=$Q/targets/$T CARGO_NET_OFFLINE=true
{ echo "== $(date) build $T"; cargo build --workspace --bins --locked --offline --manifest-path $Q/$T/Cargo.toml 2>&1; echo "build exit $?";
  echo "== $(date) test $T $*"; cargo test --locked --offline --manifest-path $Q/$T/Cargo.toml -p coagent-daemon "$@" 2>&1; echo "test exit $?"; echo "== $(date) end"; } > $Q/logs/$L.log 2>&1

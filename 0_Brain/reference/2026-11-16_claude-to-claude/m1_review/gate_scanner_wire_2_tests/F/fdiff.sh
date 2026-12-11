#!/bin/bash
# usage: fdiff.sh <tree fh|fb> ; release build + one seed, target Q/t<tree>
n="$1"; T=/private/tmp/qsw2-a02ebe7
export COAGENT_TOOLS=$T/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=$T/home TMPDIR=$T/tmpd
. $T/$n/scripts/env.sh
command -v cargo; rustc --version
export CARGO_TARGET_DIR=$T/t$n
cmp $T/harness/zz_sw_diff.rs $T/$n/crates/coagent-daemon/tests/zz_sw_diff.rs && echo "harness cmp silent"
echo "START $(date '+%F %T')"
cargo build --manifest-path $T/$n/Cargo.toml --release --workspace --bins --locked --offline; echo "STEP bins exit $?"
echo "DIFF START $(date '+%F %T')"
SW_DIFF_SEED=20261212 SW_DIFF_OUT=$T/F/out_$n.jsonl cargo test --manifest-path $T/$n/Cargo.toml --release --locked --offline -p coagent-daemon --test zz_sw_diff -- --nocapture; echo "STEP diff exit $?"
echo "END $(date '+%F %T')"

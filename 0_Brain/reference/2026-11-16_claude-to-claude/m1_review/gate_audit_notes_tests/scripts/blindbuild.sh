#!/bin/bash
# usage: blindbuild.sh <tree> <target> <log>
T=$1; TG=$2; LOG=$3
{
export COAGENT_TOOLS=/private/tmp/qan-190b740/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=/private/tmp/qan-190b740/home TMPDIR=/private/tmp/qan-190b740/tmpd
. $T/scripts/env.sh; command -v cargo; rustc -Vv
export CARGO_TARGET_DIR=$TG
echo "START $(date '+%F %T')"
cargo build --manifest-path $T/Cargo.toml --workspace --bins --locked --offline; echo "STEP bins exit $?"
echo "MID $(date '+%F %T')"
cargo test --manifest-path $T/Cargo.toml -p coagent-audit -p coagent-audit-host --locked --offline --no-run; echo "STEP no-run exit $?"
echo "END $(date '+%F %T')"
} > $LOG 2>&1

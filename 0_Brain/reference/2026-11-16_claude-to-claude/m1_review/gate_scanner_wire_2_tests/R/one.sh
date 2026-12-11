#!/bin/bash
# usage: one.sh <tree> <sample-tag>   one run of the whole rr_refused binary in Q/<tree>, target Q/t<tree>
n="$1"; tag="$2"; T=/private/tmp/qsw2-a02ebe7
export COAGENT_TOOLS=$T/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=$T/home TMPDIR=$T/tmpd
. $T/$n/scripts/env.sh
command -v cargo; rustc --version
export CARGO_TARGET_DIR=$T/t$n
echo "PIDNOW-before $(/bin/sh -c 'echo $$') $(date '+%T')"
echo "START $(date '+%F %T')"
cargo test --manifest-path $T/$n/Cargo.toml -p coagent-daemon --locked --offline --test rr_refused; echo "STEP rr exit $?"
echo "END $(date '+%F %T')"; uptime
echo "PIDNOW-after $(/bin/sh -c 'echo $$') $(date '+%T')"

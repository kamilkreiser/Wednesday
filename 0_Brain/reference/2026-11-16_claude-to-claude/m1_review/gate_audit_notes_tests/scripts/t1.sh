#!/bin/bash
# usage: t1.sh <h|b>  -> tree Q/<x>, target Q/t<x>, log Q/suite[_b].log, list Q/list_<x>.txt
X=$1; Q=/private/tmp/qan-190b740; TR=$Q/$X; TG=$Q/t$X
if [ "$X" = h ]; then LOG=$Q/suite.log; else LOG=$Q/suite_b.log; fi
echo "$X START $(date '+%F %T')" >> $Q/t1_times.txt
bash -c 'export COAGENT_TOOLS=/private/tmp/qan-190b740/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=/private/tmp/qan-190b740/home TMPDIR=/private/tmp/qan-190b740/tmpd; . '$TR'/scripts/env.sh; command -v cargo; rustc -Vv
export CARGO_TARGET_DIR='$TG'
M='$TR'/Cargo.toml
cargo fmt --manifest-path $M --all --check; echo "STEP fmt exit $?"
cargo clippy --manifest-path $M -p coagent-audit --all-targets --locked --offline -- -D warnings; echo "STEP clippy-audit exit $?"
cargo check --manifest-path $M --workspace --all-targets --locked --offline; echo "STEP check-workspace exit $?"
cargo clippy --manifest-path $M --workspace --all-targets --locked --offline -- -D warnings; echo "STEP clippy-workspace exit $?"
cargo build --manifest-path $M --workspace --bins --locked --offline; echo "STEP bins exit $?"
cargo test --manifest-path $M -p coagent-audit --locked --offline --no-fail-fast; echo "STEP audit exit $?"
cargo test --manifest-path $M -p coagent-audit-host --locked --offline --no-fail-fast; echo "STEP audit-host exit $?"
cargo test --manifest-path $M -p coagent-daemon --locked --offline --no-fail-fast $(for f in '$TR'/crates/coagent-daemon/tests/aw_*.rs '$TR'/crates/coagent-daemon/tests/an_*.rs; do b=${f##*/}; printf -- "--test %s " "${b%.rs}"; done); echo "STEP daemon-aw-an exit $?"
cargo test --manifest-path $M -p coagent-audit -p coagent-audit-host --locked --offline -- --list > /private/tmp/qan-190b740/list_'$X'.txt; echo "STEP list exit $?"' > $LOG 2>&1
echo "$X END $(date '+%F %T')" >> $Q/t1_times.txt

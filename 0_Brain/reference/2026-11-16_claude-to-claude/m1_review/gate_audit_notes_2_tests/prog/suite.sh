#!/bin/bash
# cell (S), the brief's command
. /private/tmp/qn2/prog/env.sh /private/tmp/qn2/n /private/tmp/qn2/tn
Mf=/private/tmp/qn2/n/Cargo.toml
cargo fmt --manifest-path $Mf --all --check; echo "STEP fmt exit $?"; date
cargo clippy --manifest-path $Mf -p coagent-audit --all-targets --locked --offline -- -D warnings; echo "STEP clippy-audit exit $?"; date
cargo clippy --manifest-path $Mf --workspace --all-targets --locked --offline -- -D warnings; echo "STEP clippy-workspace exit $?"; date
cargo check --manifest-path $Mf --workspace --all-targets --locked --offline; echo "STEP check-workspace exit $?"; date
cargo build --manifest-path $Mf --workspace --bins --locked --offline; echo "STEP bins exit $?"; date
cargo test --manifest-path $Mf -p coagent-audit --locked --offline --no-fail-fast; echo "STEP audit exit $?"; date
cargo test --manifest-path $Mf -p coagent-audit-host --locked --offline --no-fail-fast; echo "STEP audit-host exit $?"; date
cargo test --manifest-path $Mf -p coagent-daemon --locked --offline --no-fail-fast $(for f in /private/tmp/qn2/n/crates/coagent-daemon/tests/aw_*.rs /private/tmp/qn2/n/crates/coagent-daemon/tests/an_*.rs; do b=${f##*/}; printf -- "--test %s " "${b%.rs}"; done); echo "STEP daemon-aw-an exit $?"; date
cargo test --manifest-path $Mf -p coagent-crypto -p coagent-proto --locked --offline --no-fail-fast; echo "STEP crypto-proto exit $?"; date
cargo test --manifest-path $Mf -p coagent-relay -p coagent-cli --locked --offline --no-fail-fast; echo "STEP relay-cli exit $?"; date
cargo test --manifest-path $Mf -p coagent-audit -p coagent-audit-host --locked --offline -- --list > /private/tmp/qn2/list_n.txt; echo "STEP list exit $?"; date

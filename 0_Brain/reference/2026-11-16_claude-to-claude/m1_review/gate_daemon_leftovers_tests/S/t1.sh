#!/bin/bash
Q=/private/tmp/qdl-cf0e2be
$Q/bin/slot.sh T1
echo "T1 start $(date '+%F %T')" > $Q/t1_times.txt
bash -c 'export COAGENT_TOOLS=/private/tmp/qdl-cf0e2be/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=/private/tmp/qdl-cf0e2be/home TMPDIR=/private/tmp/qdl-cf0e2be/tmpd; . /private/tmp/qdl-cf0e2be/h/scripts/env.sh; command -v cargo; rustc -Vv
export CARGO_TARGET_DIR=/private/tmp/qdl-cf0e2be/th
cargo fmt --manifest-path /private/tmp/qdl-cf0e2be/h/Cargo.toml --all --check; echo "STEP fmt exit $?"
cargo clippy --manifest-path /private/tmp/qdl-cf0e2be/h/Cargo.toml -p coagent-daemon --all-targets --locked --offline -- -D warnings; echo "STEP clippy exit $?"
cargo build --manifest-path /private/tmp/qdl-cf0e2be/h/Cargo.toml --workspace --bins --locked --offline; echo "STEP bins exit $?"
cargo test --manifest-path /private/tmp/qdl-cf0e2be/h/Cargo.toml -p coagent-daemon --locked --offline --no-fail-fast; echo "STEP daemon exit $?"
cargo test --manifest-path /private/tmp/qdl-cf0e2be/h/Cargo.toml -p coagent-daemon --locked --offline -- --list > /private/tmp/qdl-cf0e2be/list_h.txt; echo "STEP list exit $?"' > /private/tmp/qdl-cf0e2be/suite.log 2>&1
echo "T1 end $(date '+%F %T')" >> $Q/t1_times.txt
echo "T1 done $(date '+%T')" >> $Q/slot.log

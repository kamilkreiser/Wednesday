#!/bin/bash
Q=/private/tmp/qdl-cf0e2be
$Q/bin/slot.sh G || exit 3
echo "G start $(date '+%F %T')" > $Q/g_times.txt
[ -e $Q/tmg ] && { echo "tmg exists: refuse (targets never reused)"; exit 4; }
bash -c 'export COAGENT_TOOLS=/private/tmp/qdl-cf0e2be/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=/private/tmp/qdl-cf0e2be/home TMPDIR=/private/tmp/qdl-cf0e2be/tmpd; . /private/tmp/qdl-cf0e2be/mg/scripts/env.sh; rustc -V
export CARGO_TARGET_DIR=/private/tmp/qdl-cf0e2be/tmg
cargo build --manifest-path /private/tmp/qdl-cf0e2be/mg/Cargo.toml --workspace --bins --locked --offline; echo "STEP bins exit $?"
cargo test --manifest-path /private/tmp/qdl-cf0e2be/mg/Cargo.toml -p coagent-daemon --locked --offline --no-fail-fast; echo "STEP daemon exit $?"' > $Q/g_suite.log 2>&1
echo "G end $(date '+%F %T')" >> $Q/g_times.txt
echo "G done $(date '+%T')" >> $Q/slot.log

#!/bin/bash
Q=/private/tmp/qan-190b740
export COAGENT_TOOLS=$Q/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=$Q/home TMPDIR=$Q/tmpd; . $Q/bn/scripts/env.sh; command -v cargo; rustc -Vv | head -1
export CARGO_TARGET_DIR=$Q/tbn
echo "START $(date '+%T')"
for t in aun_redact_table aun_flag_wrappers aun_chain aun_fork aun_defaults_grid aun_roster_bound aun_seal_props; do
  echo "=== TARGET $t $(date '+%T')"
  cargo test --manifest-path $Q/bn/Cargo.toml -p coagent-audit --locked --offline --no-fail-fast --test $t -- --nocapture
  echo "=== EXIT $t $?"
done
echo "END $(date '+%T')"

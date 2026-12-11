#!/bin/bash
# sdbuild.sh TREE...  builds qan_sd in Q/<TREE> (empty target Q/t<TREE>) and prints its executable path
Q=/private/tmp/qan-190b740
export COAGENT_TOOLS=$Q/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=$Q/home TMPDIR=$Q/tmpd; . $Q/h/scripts/env.sh
for T in "$@"; do
  echo "=== BUILD $T $(date '+%T') target entries before: $(ls $Q/t$T 2>/dev/null | wc -l)"
  CARGO_TARGET_DIR=$Q/t$T cargo test --manifest-path $Q/$T/Cargo.toml -p coagent-audit --locked --offline --test qan_sd --no-run 2>&1 | grep -E 'Compiling coagent-audit|Finished|Executable|error|warning: unused' 
  echo "=== EXIT $T ${PIPESTATUS[0]}"
done

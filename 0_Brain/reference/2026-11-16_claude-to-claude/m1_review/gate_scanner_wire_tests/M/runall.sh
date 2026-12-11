#!/bin/bash
Q=/private/tmp/qsw-d6ffb56
for n in 1 2 3 4 5 6 7 8 9; do
  T=$Q/x$n
  $Q/heavy.sh M-X-$n $T $Q/tx$n $Q/mut/X-$n.log tools "cargo build --manifest-path $T/Cargo.toml --workspace --bins --locked --offline; echo \"STEP bins exit \$?\"; cargo test --manifest-path $T/Cargo.toml -p coagent-daemon --locked --offline --no-fail-fast --test sw_scan --lib -- --test-threads=1; echo \"STEP test exit \$?\""
  echo "X-$n pgrep: $(pgrep -fl '/private/tmp/qsw-d6ffb5[6]' | grep -v runall.sh | grep -v heavy.sh)" >> $Q/mut/pgrep.log
done

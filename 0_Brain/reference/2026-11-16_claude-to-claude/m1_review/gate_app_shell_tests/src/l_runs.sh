#!/bin/bash
Q=/private/tmp/qa-as-b4011c
for t in aarch64-apple-darwin x86_64-apple-darwin x86_64-pc-windows-msvc aarch64-pc-windows-msvc; do
  python3 -B $Q/src/run.py --cwd $Q/h --log $Q/logs/L1_deny_$t.log --env CARGO_TARGET_DIR=$Q/th -- "cargo deny --manifest-path apps/desktop/Cargo.toml -t $t check licenses"
done
python3 -B $Q/src/run.py --cwd $Q/h --log $Q/logs/L2_deny_noT.log --env CARGO_TARGET_DIR=$Q/th -- "cargo deny --manifest-path apps/desktop/Cargo.toml check licenses"

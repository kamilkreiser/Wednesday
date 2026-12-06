#!/bin/bash
Q=/private/tmp/qa-as-b4011c
for c in 'cargo fmt --all --check' 'cargo clippy --workspace --all-targets --locked -- -D warnings' 'cargo deny check licenses'; do
  n=$(echo "$c" | awk '{print $2}')
  python3 -B $Q/src/run.py --cwd $Q/h --log $Q/logs/H3_root_$n.log --env CARGO_TARGET_DIR=$Q/trc -- "$c"
done

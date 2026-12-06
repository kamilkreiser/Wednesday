#!/bin/bash
Q=/private/tmp/qa-as-b4011c
for t in aarch64-apple-darwin x86_64-apple-darwin x86_64-pc-windows-msvc aarch64-pc-windows-msvc; do
 for c in option-ext cssparser cssparser-macros dtoa-short selectors; do
  python3 -B $Q/src/run.py --cwd $Q/h --log $Q/logs/L6_tree_${t}_$c.log -- "cargo tree --manifest-path apps/desktop/Cargo.toml --locked --target $t -e normal,no-proc-macro -i $c" >/dev/null
  body=$(grep -v '^#' $Q/logs/L6_tree_${t}_$c.log | grep -v '^\s*$')
  first=$(echo "$body" | head -1)
  echo "$t $c exit=$(grep '^# exit' $Q/logs/L6_tree_${t}_$c.log | cut -d' ' -f3) lines=$(echo "$body" | grep -c .) first='$first'"
 done
done

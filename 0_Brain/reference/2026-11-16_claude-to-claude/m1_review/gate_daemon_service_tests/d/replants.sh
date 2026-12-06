#!/bin/bash
# Repeat (one repeat on a procedure failure) of PL-2 and PL-3: their first builds were not rebuilt (stale fingerprint).
Q=/private/tmp/qa-ds-44f38e
S=$(cat $Q/d/seed.txt)
for p in pl2 pl3; do
  find $Q/$p/crates/coagent-daemon/src -name '*.rs' -exec touch {} +
  s=$(date +%s); python3 -B $Q/run.py $Q/$p $Q/trp $Q/logs/build_${p}_r2.log -- cargo build --release --workspace --bins --locked; e=$(date +%s)
  echo "$p build secs $((e-s)); Compiling coagent-daemon from: $(grep 'Compiling coagent-daemon' $Q/logs/build_${p}_r2.log | tail -1)"
  d=$Q/d/${p}r2; mkdir -p "$d"; cp "$Q/d/dsdiff.py" "$d/dsdiff.py"; cmp "$Q/d/dsdiff.py" "$d/dsdiff.py" && echo "${p}r2: harness cmp-silent"
  s=$(date +%s); python3 -I -B "$d/dsdiff.py" --bin $Q/trp/release --root "$d/r" --seed "$S" --out "$Q/d/${p}r2.json" > "$Q/d/${p}r2.log" 2>&1; rc=$?; e=$(date +%s)
  echo "${p}r2: harness rc=$rc secs=$((e-s))"
  python3 -I -B "$Q/d/dscmp.py" $Q/d/base.json $Q/d/${p}r2.json > $Q/d/cmp_${p}r2.txt 2>&1; echo "cmp rc=$?"; head -4 $Q/d/cmp_${p}r2.txt
done
echo REPLANTS-DONE

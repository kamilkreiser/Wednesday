#!/bin/bash
# QA-DAEMON-SERVICE (D): the lane's differential re-run once with MY seed; plants built one after another in Q/trp.
Q=/private/tmp/qa-ds-44f38e
S=700217382
run_side() { n=$1; bin=$2
  d=$Q/d/$n; mkdir -p "$d"; cp "$Q/d/dsdiff.py" "$d/dsdiff.py"
  cmp "$Q/d/dsdiff.py" "$d/dsdiff.py" && echo "$n: harness cmp-silent"
  s=$(date +%s); python3 -I -B "$d/dsdiff.py" --bin "$bin" --root "$d/r" --seed "$S" --out "$Q/d/$n.json" > "$Q/d/$n.log" 2>&1; rc=$?; e=$(date +%s)
  echo "$n: harness rc=$rc secs=$((e-s))"; tail -2 "$Q/d/$n.log"
}
run_side base $Q/trb/release
run_side basecal $Q/trb/release
run_side head $Q/trh/release
for p in pl1 pl2 pl3; do
  s=$(date +%s); python3 -B $Q/run.py $Q/$p $Q/trp $Q/logs/build_$p.log -- cargo build --release --workspace --bins --locked; e=$(date +%s)
  echo "$p build secs $((e-s)); Compiling coagent-daemon from: $(grep 'Compiling coagent-daemon' $Q/logs/build_$p.log | tail -1)"
  run_side $p $Q/trp/release
done
for n in basecal head pl1 pl2 pl3; do
  echo "=== base vs $n"
  python3 -I -B "$Q/d/dscmp.py" $Q/d/base.json $Q/d/$n.json $([ $n = head ] && echo --controls) > $Q/d/cmp_$n.txt 2>&1
  echo "rc=$?"; head -4 $Q/d/cmp_$n.txt
done
echo MYDIFF-DONE

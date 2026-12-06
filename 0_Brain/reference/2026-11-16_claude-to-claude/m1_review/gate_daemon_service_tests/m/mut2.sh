#!/bin/bash
# Repeat of (M): the first runs had no workspace bins (precondition panic in tests/common/mod.rs:48), so none counted.
Q=/private/tmp/qa-ds-44f38e
for m in m1 m2 m3 m4 m5 m6; do
  find $Q/$m/crates -name "*.rs" -path '*/src/*' -exec touch {} +
  s=$(date +%s)
  python3 -B $Q/run.py $Q/$m $Q/tp $Q/logs/mut2_$m.log -- cargo build --workspace --bins --locked
  python3 -B $Q/run.py $Q/$m $Q/tp $Q/logs/mut2_$m.log -- cargo test --locked -p coagent-daemon --test ds_service
  e=$(date +%s)
  echo "$m secs $((e-s)); compiled from: $(grep 'Compiling coagent-daemon' $Q/logs/mut2_$m.log | tail -1); $(grep 'test result' $Q/logs/mut2_$m.log | tail -1)"
  if [ $m = m3 ]; then
    s=$(date +%s); python3 -B $Q/run.py $Q/$m $Q/tp $Q/logs/mut2_m3_awpeer.log -- cargo test --locked -p coagent-daemon --test aw_peer -- --exact only_the_owners_command_seals_in_the_source; e=$(date +%s)
    echo "m3 aw_peer secs $((e-s)); $(grep 'test result' $Q/logs/mut2_m3_awpeer.log | tail -1)"
  fi
done
echo MUT2-DONE

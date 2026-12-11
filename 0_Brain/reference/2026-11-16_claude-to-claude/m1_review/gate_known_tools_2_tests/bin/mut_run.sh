#!/bin/bash
# for each mutant copy: slot (wait in 5 min steps at >=8), heavy --no-run build, one load read, light run, pgrep
Q=/private/tmp/qkt2-88fd7ba; L=$Q/mut_runs.txt
TESTS="--test t30_own_inbox_tools --test t21_bypass_refusals --test t22_bypass_allows --test t25_owner_allow"
for m in "$@"; do
  while :; do s=$(bash $Q/bin/slot.sh); echo "$m SLOT $s" >> $L
    case "$s" in *FLOORS-FAIL*) echo "$m STOP Q-DISK $s" >> $L; exit 3;; *SLOT-OK*) break;; esac
    echo "$m WAIT $(date +%T)" >> $L; /usr/bin/python3 -B -c 'import time; time.sleep(280)'; done
  $Q/bin/ct.sh $Q/$m $Q/t$m tt-$m $Q/mut_${m}_build.log test --manifest-path $Q/$m/Cargo.toml -p coagent-policy --locked --offline --no-fail-fast $TESTS --no-run
  echo "$m BUILD $(grep -E '^(START|END|STEP)' $Q/mut_${m}_build.log | tr '\n' ' ') compiling: $(grep -c "Compiling coagent-policy v0.0.1 ($Q/$m/crates/coagent-policy)" $Q/mut_${m}_build.log)" >> $L
  echo "$m LIGHT load-before $(date +%T) $(sysctl -n vm.loadavg)" >> $L
  $Q/bin/ct.sh $Q/$m $Q/t$m tt-$m $Q/mut_${m}.log test --manifest-path $Q/$m/Cargo.toml -p coagent-policy --locked --offline --no-fail-fast $TESTS
  echo "$m RUN $(grep -E '^(START|END|STEP)' $Q/mut_${m}.log | tr '\n' ' ') compiling-lines: $(grep -c Compiling $Q/mut_${m}.log)" >> $L
  echo "$m pgrep: $(pgrep -fl '/private/tmp/qkt2-88fd7b[a]' | grep -v mut_run | tr '\n' ';')" >> $L
done
echo "ALL DONE $(date +%T)" >> $L

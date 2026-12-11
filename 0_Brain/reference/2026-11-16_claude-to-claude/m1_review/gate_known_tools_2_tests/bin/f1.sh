#!/bin/bash
Q=/private/tmp/qkt2-88fd7ba; L=$Q/f1_runs.txt
for spec in "$@"; do tree=${spec%%:*}; tgt=${spec#*:}
  while :; do s=$(bash $Q/bin/slot.sh); echo "$tree SLOT $s" >> $L; case "$s" in *FLOORS-FAIL*) echo "$tree STOP Q-DISK" >> $L; exit 3;; *SLOT-OK*) break;; esac; echo "$tree WAIT $(date +%T)" >> $L; /usr/bin/python3 -B -c 'import time; time.sleep(280)'; done
  [ -e $Q/fxroot ] && mv $Q/fxroot $Q/fxold/fx-$tree-$(date +%s); mkdir $Q/fxroot; [ -z "$(ls -A $Q/fxroot)" ] && echo "$tree fxroot new and empty" >> $L
  KT_SEED=20261212 KT_OUT=$Q/fout/$tree.txt KT_FXROOT=$Q/fxroot $Q/bin/ct.sh $Q/$tree $Q/$tgt tt-$tree $Q/fout/$tree.log test --manifest-path $Q/$tree/Cargo.toml -p coagent-policy --locked --offline --release --test kt_diff -- --nocapture
  echo "$tree $(grep -E '^(START|END|STEP)' $Q/fout/$tree.log | tr '\n' ' ') $(grep 'KT-DIFF' $Q/fout/$tree.log) compiling: $(grep -c "Compiling coagent-policy v0.0.1 ($Q/$tree/crates/coagent-policy)" $Q/fout/$tree.log) $(grep 'test result' $Q/fout/$tree.log)" >> $L
  echo "$tree pgrep: $(pgrep -fl '/private/tmp/qkt2-88fd7b[a]' | grep -v f1.sh | tr '\n' ';')" >> $L
done; echo "F1 DONE $(date +%T)" >> $L

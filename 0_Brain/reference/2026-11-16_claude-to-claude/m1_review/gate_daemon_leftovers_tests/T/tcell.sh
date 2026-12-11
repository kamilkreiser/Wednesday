#!/bin/bash
# (T) dl_reconnect alternately at H (Q/th, T1's target) and D-with-tests (Q/tdb, (B)'s target): H D H D H D
Q=/private/tmp/qdl-cf0e2be; OUT=$Q/tcell.tsv
for i in 1 2 3; do for side in H D; do
  [ $side = H ] && { tree=$Q/h; tgt=$Q/th; } || { tree=$Q/db; tgt=$Q/tdb; }
  $Q/bin/slot.sh "T $i $side" || exit 3; st=$(date '+%T'); load=$(sysctl -n vm.loadavg)
  log=$Q/tcell_${i}_$side.log
  ( . $Q/bin/tc.sh $tree $tgt; cargo test --manifest-path $tree/Cargo.toml -p coagent-daemon --locked --offline --no-fail-fast --test dl_reconnect -- --nocapture 2>&1 ) > $log 2>&1
  printf '%s\t%s\t%s\t%s\t%s\t%s\n' $i $side "$st" "$load" "$(grep -E '^test result' $log | tail -1)" "$(grep -E 'reconnect|linked|attempts|panicked' $log | tr '\n' ' ' | cut -c1-400)" >> $OUT
done; done
echo "T done $(date '+%T')" >> $Q/slot.log

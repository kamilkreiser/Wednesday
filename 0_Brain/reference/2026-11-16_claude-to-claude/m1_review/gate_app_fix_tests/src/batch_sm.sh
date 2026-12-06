#!/bin/bash
Q=/private/tmp/qa-af-4ae4e3
for n in g1 g2 g3 g4 g5; do
  df -h /private/tmp | tail -1 >> $Q/logs/batch_sm.log
  $Q/src/run.sh $Q/$n $Q/t$n $Q/logs/S_${n}.log cargo test --manifest-path apps/desktop/Cargo.toml --locked --test as_short_code_is_inert -- --nocapture >> $Q/logs/batch_sm.log
done
for i in 1 2 3 4 5 6 7; do
  df -h /private/tmp | tail -1 >> $Q/logs/batch_sm.log
  COAGENT_TEST_BIN_DIR=$Q/tr/debug COAGENT_TEST_SCRATCH=$Q/itm$i $Q/src/run.sh $Q/m$i $Q/tm$i $Q/logs/M_m${i}.log cargo test --manifest-path apps/desktop/Cargo.toml --locked --test as_activity_follows_watch -- --test-threads=1 --nocapture >> $Q/logs/batch_sm.log
done
echo BATCH DONE >> $Q/logs/batch_sm.log

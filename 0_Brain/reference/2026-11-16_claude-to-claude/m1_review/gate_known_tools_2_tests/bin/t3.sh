#!/bin/bash
Q=/private/tmp/qkt2-88fd7ba
echo "T3 START $(date)" > $Q/t3_times.txt
$Q/bin/ct.sh $Q/h $Q/thd tt-h $Q/daemon_h_bins.log build --manifest-path $Q/h/Cargo.toml --workspace --bins --locked --offline
echo "bins $(grep STEP $Q/daemon_h_bins.log) $(date +%T)" >> $Q/t3_times.txt
$Q/bin/ct.sh $Q/h $Q/thd tt-h $Q/daemon_h.log test --manifest-path $Q/h/Cargo.toml -p coagent-daemon --locked --offline --no-fail-fast
echo "daemon $(grep STEP $Q/daemon_h.log)" >> $Q/t3_times.txt
echo "T3 END $(date)" >> $Q/t3_times.txt

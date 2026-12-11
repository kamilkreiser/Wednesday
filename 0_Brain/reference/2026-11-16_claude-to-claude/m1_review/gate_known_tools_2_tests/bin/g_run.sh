#!/bin/bash
Q=/private/tmp/qkt2-88fd7ba
echo "G START $(date)" > $Q/g_times.txt
$Q/bin/ct.sh $Q/ga $Q/tga tt-ga $Q/daemon_ga_bins.log build --manifest-path $Q/ga/Cargo.toml --workspace --bins --locked --offline
echo "bins $(grep STEP $Q/daemon_ga_bins.log) $(date +%T)" >> $Q/g_times.txt
$Q/bin/ct.sh $Q/ga $Q/tga tt-ga $Q/daemon_ga.log test --manifest-path $Q/ga/Cargo.toml -p coagent-daemon --locked --offline --no-fail-fast
echo "daemon $(grep STEP $Q/daemon_ga.log)" >> $Q/g_times.txt
echo "G END $(date)" >> $Q/g_times.txt

#!/bin/bash
# runs each mutant in order; heavy gate + disk floors before each build
Q=/private/tmp/qa-sv-4d3cea
tname() { case $1 in 1|2) echo sv_daemon_args;; 3|4|7) echo sv_lifecycle_against_real_daemons;; 5|6|11) echo sv_session_order_against_real_daemons;; 8) echo sv_relay_reaped;; 10) echo sv_login_item;; esac; }
for n in 1 2 3 4 5 6 7 8 10 11; do
  while true; do h=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>/dev/null); [[ "$h" =~ ^[0-9]+$ ]] && [ "$h" -le 2 ] && break; echo "M-$n heavy=$h waiting" >> $Q/logs/mutants_progress.txt; sleep 120; done
  ft=$(df -g /private/tmp | awk 'NR==2{print $4}'); fv=$(df -g /Volumes/Laptop-DEV | awk 'NR==2{print $4}')
  if [ "$ft" -lt 8 ] || [ "$fv" -lt 2 ]; then echo "M-$n STOP Q-DISK tmp=${ft}G vol=${fv}G" >> $Q/logs/mutants_progress.txt; exit 3; fi
  echo "M-$n start $(date +%H:%M:%S) heavy=$h tmp=${ft}G vol=${fv}G" >> $Q/logs/mutants_progress.txt
  python3 -B $Q/w/runin.py $Q/m$n $Q/logs/M$n.log "export CARGO_TARGET_DIR=$Q/tm$n COAGENT_TEST_BIN_DIR=$Q/tr/debug COAGENT_TEST_SCRATCH=$Q/i$n; cargo test --manifest-path apps/desktop/Cargo.toml --locked --test $(tname $n) -- --test-threads=1 --nocapture 2>&1" >> $Q/logs/mutants_progress.txt
done
echo ALL-DONE >> $Q/logs/mutants_progress.txt

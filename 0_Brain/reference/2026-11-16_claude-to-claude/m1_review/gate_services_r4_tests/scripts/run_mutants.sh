#!/bin/bash
# runs each mutant in order; heavy gate + disk floors before each build
Q=/private/tmp/qa-s4-2bd51c
tname() { case $1 in 4) echo 'sv_lifecycle_against_real_daemons --test sv_session_order_against_real_daemons --test sv_adopt_only_protected --test sv_one_stop_request';; 12) echo sv_adopt_only_protected;; 13) echo sv_no_write_through_links;; 14) echo sv_seal_mark_per_session;; 5|11) echo sv_session_order_against_real_daemons;; 8) echo sv_relay_reaped;; esac; }
targs() { if [ "$1" = 4b ] || [ "$1" = 4c ]; then echo; else echo --test $(tname $1); fi; }
for n in ${MUTANTS:-4 12 13 14 5 8 11}; do
  while true; do h=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>/dev/null); [[ "$h" =~ ^[0-9]+$ ]] && [ "$h" -le 2 ] && break; echo "M-$n heavy=$h waiting" >> $Q/logs/mutants_progress.txt; sleep 120; done
  ft=$(df -g /private/tmp | awk 'NR==2{print $4}'); fv=$(df -g /Volumes/Laptop-DEV | awk 'NR==2{print $4}')
  if [ "$ft" -lt 8 ] || [ "$fv" -lt 2 ]; then echo "M-$n STOP Q-DISK tmp=${ft}G vol=${fv}G" >> $Q/logs/mutants_progress.txt; exit 3; fi
  sc=$Q/i$n; [ "$n" = 4b ] && sc=$Q/ib
  echo "M-$n start $(date +%H:%M:%S) heavy=$h tmp=${ft}G vol=${fv}G" >> $Q/logs/mutants_progress.txt
  python3 -B $Q/w/runin.py $Q/m$n $Q/logs/M$n.log "export CARGO_TARGET_DIR=$Q/tm$n COAGENT_TEST_BIN_DIR=$Q/tr/debug COAGENT_TEST_SCRATCH=$sc; cargo test --manifest-path apps/desktop/Cargo.toml --locked $(targs $n) -- --test-threads=1 --nocapture 2>&1" >> $Q/logs/mutants_progress.txt
done
echo ALL-DONE >> $Q/logs/mutants_progress.txt

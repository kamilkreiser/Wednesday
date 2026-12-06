#!/bin/bash
Q=/private/tmp/qa-sv-4d3cea
for n in 1 2 3 4 5 6 7 8; do
  while true; do h=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>/dev/null); [[ "$h" =~ ^[0-9]+$ ]] && [ "$h" -le 2 ] && break; echo "P-$n heavy=$h waiting" >> $Q/logs/plants_progress.txt; sleep 120; done
  ft=$(df -g /private/tmp | awk 'NR==2{print $4}'); fv=$(df -g /Volumes/Laptop-DEV | awk 'NR==2{print $4}')
  if [ "$ft" -lt 8 ] || [ "$fv" -lt 2 ]; then echo "P-$n STOP Q-DISK tmp=${ft}G vol=${fv}G" >> $Q/logs/plants_progress.txt; exit 3; fi
  python3 -I $Q/w/plants.py $n >> $Q/logs/plants_progress.txt
  echo "P-$n start $(date +%H:%M:%S) heavy=$h tmp=${ft}G vol=${fv}G" >> $Q/logs/plants_progress.txt
  python3 -B $Q/w/runin.py $Q/p$n $Q/logs/P$n.log "export CARGO_TARGET_DIR=$Q/tp$n; cargo test --manifest-path $Q/p$n/apps/desktop/Cargo.toml --locked --test as_client_has_six_commands -- --nocapture 2>&1" >> $Q/logs/plants_progress.txt
done
echo ALL-DONE >> $Q/logs/plants_progress.txt

#!/bin/bash
# one mutant at a time; disk + heavy_runs before each; leftovers SIGTERM then pgrep empty
Q=/private/tmp/qa-s6-71d272
run() { m=$1; bin=$2; sc=$3
  freet=$(df -g /private/tmp | awk 'NR==2{print $4}'); freev=$(df -g /Volumes/Laptop-DEV | awk 'NR==2{print $4}')
  hr=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh)
  echo "=== $m $(date) free_tmp=${freet}G free_vol=${freev}G heavy=$hr" >> $Q/logs/mchain.log
  if [ "$freet" -lt 8 ] || [ "$freev" -lt 2 ]; then echo "STOP Q-DISK before $m" >> $Q/logs/mchain.log; exit 3; fi
  if [ "$hr" -gt 2 ]; then echo "heavy_runs $hr > 2 before $m: waiting 60s" >> $Q/logs/mchain.log; sleep 60; fi
  [ -e $Q/t$m ] && { echo "target $Q/t$m exists: refusing" >> $Q/logs/mchain.log; exit 4; }
  [ -e $sc ] && { echo "scratch $sc exists: refusing" >> $Q/logs/mchain.log; exit 4; }
  mkdir -p $sc
  python3 -B $Q/w/runin.py $Q/$m $Q/logs/$m.log "CARGO_TARGET_DIR=$Q/t$m COAGENT_TEST_BIN_DIR=$Q/tr/debug COAGENT_TEST_SCRATCH=$sc cargo test --manifest-path apps/desktop/Cargo.toml --locked --test $bin -- --test-threads=1 --nocapture" >> $Q/logs/mchain.log 2>&1
  left=$(pgrep -f "$sc/" | tr '\n' ' '); echo "$m leftovers: [$left]" >> $Q/logs/mchain.log
  [ -n "$left" ] && { kill -TERM $left; sleep 3; echo "$m after SIGTERM pgrep: [$(pgrep -f "$sc/" | tr '\n' ' ')]" >> $Q/logs/mchain.log; }
}
run m6r sv_stranger_never_running $Q/ir
run m6s sv_one_stop_request $Q/is
run m6e sv_stranger_never_running $Q/ie
run m6pc sv_stranger_never_running $Q/ip
run m6el sv_stranger_never_running $Q/il
run m6d sv_stranger_never_running $Q/id
run m6a sv_relay_reaped $Q/ia
echo "=== chain done $(date)" >> $Q/logs/mchain.log

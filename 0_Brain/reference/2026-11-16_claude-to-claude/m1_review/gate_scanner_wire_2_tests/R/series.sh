#!/bin/bash
T=/private/tmp/qsw2-a02ebe7; S='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_SCANNER_WIRE_2.md'
st(){ printf '%s\n' "$@" >> "$S"; }
slot(){ while :; do a=$(sysctl -n vm.loadavg|awk '{print $2}'); ta=$(date '+%T'); sleep 20; b=$(sysctl -n vm.loadavg|awk '{print $2}'); tb=$(date '+%T')
  if awk -v a=$a -v b=$b 'BEGIN{exit !(a<8 && b<8)}'; then SLOT="$ta $a, $tb $b"; return; fi; st "- WAIT slot ($1): $ta $a, $tb $b (≥ 8); re-read in 5 min"; sleep 280; done; }
floors(){ p=$(df -g /private/tmp|tail -1|awk '{print $4}'); l=$(df -g /Volumes/Laptop-DEV|tail -1|awk '{print $4}'); if [ $p -lt 8 ] || [ $l -lt 6 ]; then st "STOP Q-DISK: /private/tmp $p GiB, Laptop-DEV $l GiB"; exit 3; fi; DF="$p/$l"; }
clean(){ ps=$(pgrep -f '/private/tmp/qsw2-a02ebe[7]' | /usr/bin/grep -v -E "^($$|$PPID)$"); pl=$(pgrep -fl '/private/tmp/qsw2-a02ebe[7]' | /usr/bin/grep -v -E "series.sh|hb.sh"); [ -n "$pl" ] && st "- pgrep after $1: $pl" || st "- pgrep after $1: nothing (own driver/heartbeat only)"; }
[ -e /Users/kamilkreiser/.coagent-red ] && { st "STOP Q6"; exit 6; }
for n in m h0 h; do floors; slot "bins $n"; hr=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>&1|tr '\n' ' ')
  st "- (R) bins $n: load $SLOT; heavy_runs.sh: $hr; df $DF GiB; start $(date '+%T')"
  bash $T/R/bins.sh $n > $T/R/bins_$n.log 2>&1; st "  bins $n end $(date '+%T'); $(grep -E 'STEP' $T/R/bins_$n.log|tr '\n' ' '); compiling: $(grep -c "Compiling coagent-daemon v0.0.1 ($T/$n/crates/coagent-daemon)" $T/R/bins_$n.log)"; clean "bins $n"; done
k=0; for n in h h0 m h h0 m h h0 m; do k=$((k+1)); floors; slot "run $k $n"; hr=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>&1|tr '\n' ' ')
  st "- (R) run $k tree $n: load before $SLOT; heavy_runs.sh: $hr; df $DF GiB; start $(date '+%T')"
  bash $T/R/one.sh $n $k > $T/R/run_${k}_$n.log 2>&1
  la=$(sysctl -n vm.loadavg|awk '{print $2}')
  res=$(grep -E '^test result' $T/R/run_${k}_$n.log | tr '\n' ' '); fails=$(grep -E '^test .* FAILED$' $T/R/run_${k}_$n.log | tr '\n' ' ')
  st "  run $k $n end $(date '+%T'), load after $la; $(grep STEP $T/R/run_${k}_$n.log); $res; failed: ${fails:-none}"; clean "run $k $n"; done
[ -e /Users/kamilkreiser/.coagent-red ] && st "STOP Q6"
echo done > $T/R/series_done.txt

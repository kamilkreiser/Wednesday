#!/bin/bash
T=/private/tmp/qsw2-a02ebe7; S='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_SCANNER_WIRE_2.md'
st(){ printf '%s\n' "$@" >> "$S"; }
slot(){ while :; do a=$(sysctl -n vm.loadavg|awk '{print $2}'); ta=$(date '+%T'); sleep 20; b=$(sysctl -n vm.loadavg|awk '{print $2}'); tb=$(date '+%T')
  if awk -v a=$a -v b=$b 'BEGIN{exit !(a<8 && b<8)}'; then SLOT="$ta $a, $tb $b"; return; fi; st "- WAIT slot ($1): $ta $a, $tb $b (≥ 8); re-read in 5 min"; sleep 280; done; }
floors(){ p=$(df -g /private/tmp|tail -1|awk '{print $4}'); l=$(df -g /Volumes/Laptop-DEV|tail -1|awk '{print $4}'); if [ $p -lt 8 ] || [ $l -lt 6 ]; then st "STOP Q-DISK: /private/tmp $p GiB, Laptop-DEV $l GiB"; exit 3; fi; DF="$p/$l"; }
for n in fb fh; do floors; slot "F1 $n"; hr=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>&1|tr '\n' ' ')
  st "- (F1) $n: load $SLOT; heavy_runs.sh: $hr; df $DF GiB; start $(date '+%T')"
  bash $T/F/fdiff.sh $n > $T/F/f_$n.log 2>&1
  st "  (F1) $n end $(date '+%T'); $(grep -E 'STEP|harness cmp|DIFF START' $T/F/f_$n.log|tr '\n' ' '); compiling: $(grep -c "Compiling coagent-daemon v0.0.1 ($T/$n/crates/coagent-daemon)" $T/F/f_$n.log); $(grep -E 'zz_sw_diff: seed|^test result' $T/F/f_$n.log|tr '\n' ' ')"
  pl=$(pgrep -fl '/private/tmp/qsw2-a02ebe[7]' | /usr/bin/grep -v -E 'fseries.sh|hb.sh|zsh -c'); st "  pgrep after $n: ${pl:-nothing (driver/shell only)}"; done
floors; slot "scanhelp"; st "- (F1) scanhelp build: load $SLOT; start $(date '+%T')"
( export COAGENT_TOOLS=$T/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=$T/home TMPDIR=$T/tmpd; . $T/h/scripts/env.sh; command -v cargo; rustc --version; CARGO_TARGET_DIR=$T/tsh cargo build --release --offline --manifest-path $T/scanhelp/Cargo.toml; echo "STEP scanhelp exit $?" ) > $T/F/scanhelp.log 2>&1
st "  scanhelp end $(date '+%T'); $(grep STEP $T/F/scanhelp.log)"
echo done > $T/F/fseries_done.txt

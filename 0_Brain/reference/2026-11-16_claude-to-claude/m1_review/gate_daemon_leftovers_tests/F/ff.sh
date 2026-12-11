#!/bin/bash
# F-F series per the BLIND LIST item 8 rule. Order fixed: B1=[H D D H], B2=[D H H D], B1 B2 x5; tffh2 (H2) after positions 8,16,24,32,40.
Q=/private/tmp/qdl-cf0e2be; OUT=$Q/ff/series.tsv
SEQ="${FFSEQ:-H D D H D H H D H D D H D H H D H D D H D H H D H D D H D H H D H D D H D H H D}"
H2AT="${FFH2AT:-8 16 24 32 40}"
SER="${FFSER:-1}"
run_one() { # $1 label H|D|H2  $2 position
  case $1 in H) tree=$Q/h; tgt=$Q/tffh;; D) tree=$Q/d; tgt=$Q/tffd;; H2) tree=$Q/h; tgt=$Q/tffh2;; esac
  [ -d $tgt ] || mkdir $tgt
  $Q/bin/slot.sh "FF s$SER p$2 $1" || exit 3
  load=$(sysctl -n vm.loadavg); start=$(date '+%T')
  log=$Q/ff/s${SER}_p$(printf %02d $2)_$1.log
  ( . $Q/bin/tc.sh $tree $tgt; export COAGENT_RED_DAEMON=seal_without_place
    echo "== build"; cargo build --manifest-path $tree/Cargo.toml --workspace --bins --locked --offline 2>&1
    echo "== test"; cargo test --manifest-path $tree/Cargo.toml --locked --offline -p coagent-daemon --test recovery_repro -- --exact ff_a_stalled_link_queue_loses_no_frame_the_daemon_sealed 2>&1 ) > $log 2>&1
  if grep -q 'test result: FAILED' $log && grep -qF 'test ff_a_stalled_link_queue_loses_no_frame_the_daemon_sealed ... FAILED' $log; then res=RED
  elif grep -q 'test result: ok. 1 passed' $log; then res=green; else res=VOID; fi
  fin=$(grep -o 'finished in [0-9.]*s' $log | tail -1)
  first=$(grep -m1 -A1 'panicked at' $log | tr '\n' ' ' | cut -c1-220)
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$SER" "$2" "$1" "$tgt" "$start" "$load" "$res" "$fin | $first" >> $OUT
}
pos=0
for t in $SEQ; do pos=$((pos+1)); run_one $t $pos
  for x in $H2AT; do [ $x = $pos ] && run_one H2 $pos; done
done
echo "FF series $SER done $(date '+%T')" >> $Q/slot.log

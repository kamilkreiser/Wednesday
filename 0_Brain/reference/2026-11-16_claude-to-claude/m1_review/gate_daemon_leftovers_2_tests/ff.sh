#!/bin/bash
Q=/private/tmp/qdl2-58ef160; S='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_DAEMON_LEFTOVERS_2.md'
st() { /usr/bin/python3 -B $Q/work/st.py "$S" -; }; ld() { sysctl -n vm.loadavg | awk '{print $2}'; }
mkdir -p $Q/ff; n=0; seenH=; seenD=
slot() { while :; do l1=$(ld); t1=$(date +%T); sleep 20; l2=$(ld); if awk -v x=$l1 -v y=$l2 'BEGIN{exit !(x<8&&y<8)}'; then echo "F-F run $n $t: slot reads $l1 at $t1, $l2 at $(date +%T)" | st; return; fi; echo "WAIT F-F run $n: $l1, $l2 at $(date +%T)" | st; sleep 280; done; }
for t in H D D H D H H D H D D H D H H D H D D H; do
  n=$((n+1)); if [ $t = H ]; then tr=$Q/h; tg=$Q/tffh; else tr=$Q/d; tg=$Q/tffd; fi
  v=seen$t; l=$(ld); if [ -z "${!v}" ] || awk -v x=$l 'BEGIN{exit !(x>=8)}'; then slot; fi; eval "$v=1"
  for try in 1 2; do
    log=$Q/ff/run_${n}_$t$([ $try = 2 ] && echo _again).log; l=$(ld); s=$(date +%T)
    COAGENT_RED_DAEMON=seal_without_place RUSTUP_TOOLCHAIN=1.100.0 bash $Q/work/tc.sh $tr $tg $log 'cargo build --manifest-path $T --workspace --bins --locked --offline; echo "STEP bins exit $?"; cargo test --manifest-path $T --locked --offline -p coagent-daemon --test recovery_repro -- --exact ff_a_stalled_link_queue_loses_no_frame_the_daemon_sealed; echo "STEP test exit $?"'
    if grep -q '^test result:' $log && { grep -q 'RED CONTROL BUILD: coagent_red="seal_without_place"' $log || grep -qs 'RED CONTROL BUILD: coagent_red="seal_without_place"' $Q/ff/run_*_$t.log; }; then break; fi
    echo "F-F run $n $t VOID (try $try)" | st
  done
  if grep -q 'V12/R4: an honest pair with a stalled socket lost a frame it had sealed' $log && grep -q 'test result: FAILED' $log; then r=RED; else r=notRED; fi
  echo "$n|$t|$s|$l|$r|$(grep -o 'finished in [0-9.]*s' $log | tail -1)|$(grep -o 'panicked at [^ ]*' $log | head -1)" | tee -a $Q/ff/series.tsv | sed 's/^/F-F run /' | st
  for p in $(LC_ALL=C pgrep -f '^/private/tmp/qdl2-58ef160/tff[hd]/'); do echo "LEFTOVER F-F run $n pid $p" | st; /bin/kill -CONT $p; /bin/kill -TERM $p; sleep 15; /bin/kill -KILL $p 2>/dev/null; done
done

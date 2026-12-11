#!/bin/bash
# usage: drive.sh <jobsfile>; each line: name copy relpath(under apps/desktop) mufile tests...
Q=/private/tmp/ql2-179f738; D=$Q/f/drive.log; n=$(cat $Q/f/n 2>/dev/null || echo 0)
while read -r name copy rel mufile tests; do
  [ -z "$name" ] && continue
  n=$((n+1)); echo $n > $Q/f/n
  while true; do
    a=$(sysctl -n vm.loadavg); ta=$(date +%H:%M:%S); sleep 20; b=$(sysctl -n vm.loadavg); tb=$(date +%H:%M:%S)
    la=$(echo $a | awk '{print $2}'); lb=$(echo $b | awk '{print $2}')
    echo "$name GATE $ta $a | $tb $b" >> $D
    if awk "BEGIN{exit !($la<8 && $lb<8)}"; then break; fi
    echo "$name GATE WAIT $(date +%H:%M:%S) (5 min)" >> $D; sleep 300
  done
  echo "$name heavy_runs=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>&1 | tr '\n' ' ')" >> $D
  df -g /private/tmp /Volumes/Laptop-DEV | tail -2 | awk '{print "'$name' df "$6" avail "$4}' >> $D
  cp "$Q/mu/$mufile" "$Q/$copy/apps/desktop/$rel"; cmp "$Q/mu/$mufile" "$Q/$copy/apps/desktop/$rel"; echo "$name cmp-in $?" >> $D
  diff -r -x gen $Q/h $Q/$copy > $Q/f/$name.hunk 2>/dev/null; echo "$name diff-in exit $? lines $(wc -l < $Q/f/$name.hunk)" >> $D
  sc=$Q/ix$n; hm=$Q/hm/x$n; mkdir -p $sc $hm
  s=$(date +%s); echo "$name START $(date '+%H:%M:%S') n=$n scratch=$sc" >> $D
  bash -c 'export COAGENT_TOOLS="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools" CARGO_NET_OFFLINE=true HOME="$1" USERPROFILE="$1" CLAUDE_CONFIG_DIR="$1/.claude" TMPDIR=/private/tmp/ql2-179f738/tmpd; unset COAGENT_APP_DATA_DIR; . /private/tmp/ql2-179f738/h/scripts/env.sh; export RUSTUP_TOOLCHAIN=1.100.0; command -v cargo; rustc --version; command -v node; node --version
  flags=(); for t in $4; do flags+=(--test "$t"); done
  CARGO_TARGET_DIR=/private/tmp/ql2-179f738/t$2 COAGENT_TEST_BIN_DIR=/private/tmp/ql2-179f738/troot/debug COAGENT_TEST_SCRATCH="$3" cargo test --manifest-path /private/tmp/ql2-179f738/$2/apps/desktop/Cargo.toml --locked --offline --no-fail-fast "${flags[@]}" -- --test-threads=1 --nocapture; echo "STEP test exit $?"' _ "$hm" "$copy" "$sc" "$tests" > $Q/f/$name.log 2>&1
  e=$(date +%s); echo "$name END $(date '+%H:%M:%S') secs=$((e-s)) $(grep 'STEP test exit' $Q/f/$name.log)" >> $D
  cp "$Q/h/apps/desktop/$rel" "$Q/$copy/apps/desktop/$rel"; cmp "$Q/h/apps/desktop/$rel" "$Q/$copy/apps/desktop/$rel"; echo "$name cmp-back $?" >> $D
  diff -r -x gen $Q/h $Q/$copy > $Q/f/$name.after 2>/dev/null; echo "$name diff-after exit $? lines $(wc -l < $Q/f/$name.after)" >> $D
  echo "$name pgrep: $(pgrep -fl '/private/tmp/ql2-179f73[8]' | grep -v 'hb.sh\|drive.sh\|bash -c\|sleep' | tr '\n' ';')" >> $D
done < "$1"
echo "DRIVE DONE $(date +%H:%M:%S)" >> $D

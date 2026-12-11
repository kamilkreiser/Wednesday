#!/bin/bash
Q=/private/tmp/qkt2-88fd7ba; L=$Q/crow_runs.txt
ENVS="HOME=$Q/home TMPDIR=$Q/tmpd COAGENT_TOOLS=$Q/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 CARGO_TARGET_DIR=$Q/tc COAGENT_TEST_TMP=$Q/tt-c CARGO_HOME=$Q/tools/cargo RUSTUP_HOME=$Q/tools/rustup"
while [ $# -ge 2 ]; do f=$1 flt=$2; shift 2
  while :; do s=$(bash $Q/bin/slot.sh); echo "$f SLOT $s" >> $L; case "$s" in *FLOORS-FAIL*) echo "$f STOP Q-DISK" >> $L; exit 3;; *SLOT-OK*) break;; esac; echo "$f WAIT $(date +%T)" >> $L; /usr/bin/python3 -B -c 'import time; time.sleep(280)'; done
  ( cd $Q/c && env $ENVS PATH="$Q/tools/cargo/bin:$PATH" bash -c "echo START \$(date); command -v cargo; rustc --version; cargo test -p coagent-policy --offline --features $f --test t30_own_inbox_tools --no-run; echo STEP exit \$?; echo END \$(date)" ) > $Q/crow_${f}_build.log 2>&1
  echo "$f BUILD $(grep -E '^(START|END|STEP)' $Q/crow_${f}_build.log | tr '\n' ' ') compiling-lines: $(grep -c Compiling $Q/crow_${f}_build.log)" >> $L
  echo "$f LIGHT load-before $(date +%T) $(sysctl -n vm.loadavg)" >> $L
  ( cd $Q/c && env $ENVS PATH="$Q/tools/cargo/bin:$PATH" bash -c "echo START \$(date); cargo test -p coagent-policy --offline --features $f --test t30_own_inbox_tools -- $flt; echo STEP exit \$?; echo END \$(date)" ) > $Q/crow_${f}.log 2>&1
  echo "$f RUN $(grep -E '^(START|END|STEP)' $Q/crow_${f}.log | tr '\n' ' ') compiling-lines: $(grep -c Compiling $Q/crow_${f}.log)" >> $L
  echo "$f pgrep: $(pgrep -fl '/private/tmp/qkt2-88fd7b[a]' | grep -v crow.sh | tr '\n' ';')" >> $L
done

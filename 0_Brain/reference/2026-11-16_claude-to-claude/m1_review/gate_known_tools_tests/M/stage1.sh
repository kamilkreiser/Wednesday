#!/bin/bash
# QA-KNOWN-TOOLS (M) stage 1: one mutant at a time, slot rule before each. Usage: stage1.sh <n>...
Q=/private/tmp/qkt-75805f2
for n in "$@"; do
  while :; do
    s=$(bash $Q/bin/slot.sh); echo "x$n $s" >> $Q/logs/slots.txt
    case "$s" in *SLOT-OK*FLOORS-OK*) break;; *FLOORS-FAIL*) echo "x$n FLOORS-FAIL $s" >> $Q/mut/stage1.txt; exit 3;; esac
    echo "x$n WAIT $(date +%T) $s" >> $Q/mut/stage1.txt; sleep 280
  done
  extra=""; [ "$n" = 9 ] && extra="--lib"
  st=$(date +%s); echo "x$n START $(date +%T) slot: $s" >> $Q/mut/stage1.txt
  ( . $Q/bin/qenv.sh $Q/x$n $Q/tx$n tt-x$n
    cargo test --manifest-path $Q/x$n/Cargo.toml -p coagent-policy --locked --offline --no-fail-fast $extra --test t30_own_inbox_tools --test t21_bypass_refusals --test t22_bypass_allows --test t25_owner_allow
    echo "STEP stage1 exit $?" ) > $Q/mut/x$n.s1.log 2>&1
  echo "x$n END $(date +%T) secs $(( $(date +%s)-st )) $(grep 'STEP stage1' $Q/mut/x$n.s1.log)" >> $Q/mut/stage1.txt
  echo "x$n pgrep: $(pgrep -fl '/private/tmp/qkt-75805f[2]/tx' | tr '\n' ';')" >> $Q/mut/stage1.txt
done
echo "ALL DONE $(date +%T)" >> $Q/mut/stage1.txt

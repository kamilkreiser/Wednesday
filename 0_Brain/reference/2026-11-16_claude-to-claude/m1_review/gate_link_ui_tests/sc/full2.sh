#!/bin/bash
Q=/private/tmp/qlk-113217d
until grep -q 't2b done' $Q/mdrive.log 2>/dev/null; do sleep 30; done
for n in x2b x3b; do
  while true; do
    bash $Q/sc/heavy.sh full_$n $Q/$n $Q/t$n $Q/i$n $n -- --test-threads=1 --nocapture > $Q/full_$n.log 2>&1; rc=$?
    [ $rc -eq 3 ] && { echo "full_$n load wait $(date +%T)" >> $Q/m_waits.txt; sleep 300; continue; }; break
  done
  echo "full_$n done rc=$rc $(date +%T): $(grep -c 'test result: ok' $Q/full_$n.log) ok, $(grep 'test result:' $Q/full_$n.log | grep -v -c 'test result: ok') not ok" >> $Q/mdrive.log
done

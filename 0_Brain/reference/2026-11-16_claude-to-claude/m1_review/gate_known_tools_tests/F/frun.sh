#!/bin/bash
# QA-KNOWN-TOOLS (F): runs "<tree> <target> <label> <seed>" quadruples one at a time, slot rule before each.
Q=/private/tmp/qkt-75805f2; L=$Q/fout/frun.txt
while [ $# -ge 4 ]; do
  tree=$1 tgt=$2 lab=$3 seed=$4; shift 4
  while :; do s=$(bash $Q/bin/slot.sh); echo "$lab $s" >> $Q/logs/slots.txt
    case "$s" in *SLOT-OK*FLOORS-OK*) break;; *FLOORS-FAIL*) echo "$lab FLOORS-FAIL" >> $L; exit 3;; esac
    echo "$lab WAIT $(date +%T) $s" >> $L; sleep 280; done
  if [ -e $Q/fxroot ]; then mv $Q/fxroot $Q/fxold/fx-$lab-$(date +%s); fi; mkdir -p $Q/fxroot
  st=$(date +%s); echo "$lab START $(date +%T) tree=$tree seed=$seed slot: $s" >> $L
  ( . $Q/bin/qenv.sh $Q/$tree $Q/$tgt tt-f$lab
    KT_SEED=$seed KT_OUT=$Q/fout/$lab.txt KT_FXROOT=$Q/fxroot cargo test --manifest-path $Q/$tree/Cargo.toml -p coagent-policy --locked --offline --release --test kt_diff -- --nocapture
    echo "STEP kt_diff exit $?" ) > $Q/fout/$lab.log 2>&1
  echo "$lab END $(date +%T) secs $(( $(date +%s)-st )) $(grep -E 'STEP|KT-DIFF' $Q/fout/$lab.log | tr '\n' ' ')" >> $L
  echo "$lab pgrep: $(pgrep -fl '/private/tmp/qkt-75805f[2]/t' | tr '\n' ';')" >> $L
done
echo "ALL DONE $(date +%T)" >> $L

#!/bin/bash
# B: each mutant tree against the tests (untouched): 7 targets, own new target dir; first panic line per target
# usage: mutants.sh <out tsv> <name:tree> ...
Q=/private/tmp/claude-501/qae4r2; OUT=$1; shift; L=$Q/logs/mut; mkdir -p $L
for nt in "$@"; do
  n=${nt%%:*}; D=${nt#*:}; k=$(basename $(dirname $D)); T=$Q/tm_${k}_$n
  echo "== $n $(date +%T) tree $D redact.rs $(shasum -a 256 $Q/$D/crates/coagent-audit/src/redact.rs | cut -c1-64) target new: $([ -e $T ] && echo no || echo yes)" >> $L/index.txt
  for tg in ae4_email ae3_email ae2_email ae_email redaction gate gate_r2; do
    log=$L/${k}_${n}__$tg.log
    if [ ! -e $Q/$D/crates/coagent-audit/tests/$tg.rs ]; then printf '%s\t%s\t%s\tABSENT\t\t\t\t\n' $k $n $tg >> $OUT; continue; fi
    env -u COAGENT_AUDIT_RED bash $Q/r.sh $Q/$D $T cargo test --locked -p coagent-audit --test $tg > $log 2>&1; code=$?
    res=$(grep -m1 '^test result' $log | sed 's/test result: //; s/; finished.*//')
    first=$(grep -A3 -m1 'panicked at' $log | sed -n '2p' | cut -c1-240)
    failed=$(grep -E '^test .* FAILED$' $log | sed 's/^test //; s/ \.\.\. FAILED//' | tr '\n' ',')
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$k" "$n" "$tg" "exit=$code" "$res" "$(grep -c 'Compiling coagent-audit' $log)" "$failed" "$first" >> $OUT
  done
done
echo "DONE $(date +%T)" >> $L/index.txt

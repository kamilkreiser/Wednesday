#!/bin/bash
# (f) each mutant tree against the builder's tests: 7 targets, own new target dir; first panic line per target
# usage: mutants.sh <out tsv> <name:tree> ...
Q=/private/tmp/claude-501/qae4; OUT=$1; shift; L=$Q/logs/mut2; mkdir -p $L
for nt in "$@"; do
  n=${nt%%:*}; D=${nt#*:}; T=$Q/tf2_$n
  echo "== $n $(date +%T) tree $D redact.rs $(shasum -a 256 $Q/$D/crates/coagent-audit/src/redact.rs | cut -c1-64) target new: $([ -e $T ] && echo no || echo yes)" >> $L/index.txt
  for tg in ae4_email ae3_email ae2_email ae_email redaction gate gate_r2; do
    log=$L/${n}__$tg.log
    if [ ! -e $Q/$D/crates/coagent-audit/tests/$tg.rs ]; then printf '%s\t%s\tABSENT\t\t\t\n' $n $tg >> $OUT; continue; fi
    env -u COAGENT_AUDIT_RED bash $Q/r.sh $Q/$D $T cargo test --locked -p coagent-audit --test $tg > $log 2>&1; code=$?
    res=$(grep -m1 '^test result' $log | sed 's/test result: //; s/; finished.*//')
    first=$(grep -A3 'panicked at' $log | grep -m1 -vE 'panicked at|^--$|note: run with' | sed 's/^ *//' | cut -c1-220)
    failed=$(grep -E '^test .* FAILED$' $log | sed 's/^test //; s/ \.\.\. FAILED//' | tr '\n' ',')
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$n" "$tg" "exit=$code" "$res" "$(grep -c 'Compiling coagent-audit' $log)" "$failed" "$first" >> $OUT
  done
done
echo "DONE $(date +%T)" >> $L/index.txt

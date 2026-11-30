#!/bin/bash
# QA-POLICY-C (F): one mutant copy (or the head, as control): t29_free_text, the crate's unit tests, t28_at_names, debug, own testtmp; target B/tp_dbg reused.
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qpc/81eead"; B=/private/tmp/qpc-81eead
for M in "$@"; do
  while :; do h=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>/dev/null); [[ "$h" =~ ^[0-9]+$ ]] && [ "$h" -lt 3 ] && break; echo "wait heavy=$h"; sleep 180; done
  find $B/trees/$M -name '*.rs' -exec touch {} +
  L=$B/logs/mut_$M.log
  echo "mut $M heavy $(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh) start $(date '+%F %T')" > $L
  python3 -B "$W/h/run.py" $B/trees/$M $B/tp_dbg $B/tt/mut_$M $B/logs/redlog_mut_$M.log cargo test -p coagent-policy --locked --offline --no-fail-fast --lib --test t29_free_text --test t28_at_names -- --nocapture >> $L 2>&1
  echo "rc $? end $(date '+%F %T')" >> $L
  echo "== $M: $(grep -c 'Compiling coagent-policy.*trees/'$M'/' $L) compile line(s) from its own path; $(grep -E '^test result' $L | tr '\n' ' ')"
  grep -E "^test .* FAILED$" $L | sort -u | head -12
  grep -E "panicked at|assertion|T29-|T28-" $L | grep -v '^T29-[A-Z]* .*: B work [0-9]* pieces' | head -6
done
echo CHAIN DONE mut $(date '+%F %T')

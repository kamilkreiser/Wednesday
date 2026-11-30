#!/bin/bash
# QA-POLICY-C: t29_free_text in one copy (debug, B/tp_dbg reused), optional feature. usage: mf_run.sh <tree> <label> [feature]
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qpc/81eead"; B=/private/tmp/qpc-81eead
T=$1; LAB=$2; F=$3; L=$B/logs/mf_$LAB.log
find $B/trees/$T -name '*.rs' -exec touch {} +
echo "mf $LAB tree $T feature '$F' heavy $(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh) $(date '+%T')" > $L
python3 -B "$W/h/run.py" $B/trees/$T $B/tp_dbg $B/tt/mf_$LAB $B/logs/redlog_mf_$LAB.log cargo test -p coagent-policy --locked --offline --no-fail-fast ${F:+--features $F} --test t29_free_text -- --nocapture >> $L 2>&1
echo "rc $? $(date '+%T')" >> $L
echo "== $LAB: $(grep -c "Compiling coagent-policy.*trees/$T/" $L) own compile; $(grep -E '^test result' $L)"
grep -E '^test .* \.\.\. (FAILED|ok)$' $L | sort | sed 's/^/   /'
grep -E 'panicked at' -A1 $L | grep -v '^--$' | cut -c1-220 | head -10

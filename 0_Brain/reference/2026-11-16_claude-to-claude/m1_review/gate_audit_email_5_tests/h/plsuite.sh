#!/bin/bash
# usage: plsuite.sh <name> <rev> <plant|cfg:NAME|none> <tests: comma list or -> <probe corpora: space list in quotes or ->
# copy B/pl/<name>_<rev7> = git archive <rev> + probe (+ ONE plant), built in the ONE reused target B/tp; logs under B/logs/pl/
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qae5/a9ce68"; B=/private/tmp/qae5-a9ce68
N=$1; R=$2; K=$3; TS=$4; CS=$5; D=pl/${N}_${R:0:7}; LG=$B/logs/pl/${N}_${R:0:7}; mkdir -p $B/pl $B/logs/pl
avail=$(df -k /private/tmp | awk 'NR==2{print int($4/1048576)}'); [ "$avail" -lt 8 ] && { echo "DISK under 8 GiB: $avail"; exit 9; }
[ -e $B/$D ] || bash "$W/h/mkcopy.sh" $D $R probe > $LG.copy.txt || exit 2
RED=""
[ "$N" = M-15rfc ] && RED=email_userinfo_no_rfc_end
case "$K" in
  cfg:*) RED=${K#cfg:}; for f in $(find $B/$D -name '*.rs'); do touch "$f"; done ;;
  none) for f in $(find $B/$D -name '*.rs'); do touch "$f"; done ;;
  *) [ "$N" = M-15rfc ] && RED=email_userinfo_no_rfc_end; [ -e $LG.diff ] || { python3 -B -I "$W/h/qae5_plant.py" $B/$D $K >> $LG.copy.txt || exit 3; git -C $B/gho show $R:crates/coagent-audit/src/redact.rs | diff - $B/$D/crates/coagent-audit/src/redact.rs > $LG.diff; } ; for f in $(find $B/$D -name '*.rs'); do touch "$f"; done ;;
esac
echo "$N rev $R kind $K redact.rs sha256 $(shasum -a 256 $B/$D/crates/coagent-audit/src/redact.rs | cut -c1-64) red=${RED:-none} $(date +%T)" | tee $LG.head.txt
if [ "$TS" != "-" ]; then
  args=""; for t in ${TS//,/ }; do [ -e $B/$D/crates/coagent-audit/tests/$t.rs ] && args="$args --test $t"; done
  if [ -n "$RED" ]; then export COAGENT_AUDIT_RED=$RED; else unset COAGENT_AUDIT_RED; fi
  bash "$W/r.sh" $B/$D $B/tp cargo test --locked -p coagent-audit $args --no-fail-fast > $LG.tests.log 2>&1; echo "tests exit=$? $(date +%T)" | tee -a $LG.head.txt
  grep -c "Compiling coagent-audit v0.0.1 ($B/$D/crates/coagent-audit)" $LG.tests.log | sed 's/^/compiled-own-path: /' | tee -a $LG.head.txt
fi
if [ "$CS" != "-" ]; then
  for c in $CS; do
    if [ -n "$RED" ]; then export COAGENT_AUDIT_RED=$RED; else unset COAGENT_AUDIT_RED; fi
    for f in $(find $B/$D -name '*.rs'); do touch "$f"; done
    bash "$W/h/probe.sh" $D tp $c ${N}_${R:0:7} > $LG.probe_$c.log 2>&1; echo "probe $c $(grep -E 'QAE probe|^exit=' $LG.probe_$c.log | tr '\n' ' ') own-path $(grep -c "Compiling coagent-audit v0.0.1 ($B/$D/" $LG.probe_$c.log)" | tee -a $LG.head.txt
  done
fi

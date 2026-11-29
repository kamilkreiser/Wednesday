#!/bin/bash
# C: each of the seven lane cfg controls (own new target dir), each of the seven row tests + the new kept test, alone (--exact),
# in tree <tree> (default sh = git archive 34c543b). Count = the runner's form: grep -A12 'panicked at' | grep -cF evidence.
# usage: [CTRLS='a b'] c_rows.sh <out tsv> [tree] [target prefix]
Q=/private/tmp/claude-501/qae4r2; OUT=$1; D=${2:-sh}; P=${3:-tc}; L=$Q/logs/crow_$P; mkdir -p $L
ROWS=$(sed -n '/^  # The coordinator.s ruling: the email rule.s unguarded/,/^)/p' $Q/$D/scripts/red-controls-audit.sh | grep '^  "' | sed 's/^  "//; s/"$//; s/\\"/"/g')
TESTS=$(echo "$ROWS" | cut -d'|' -f3; echo ae4_dotless_host_joins_are_still_kept)
CTRLS=${CTRLS:-$(echo "$ROWS" | cut -d'|' -f1)}
for ctl in $CTRLS; do
  citem=$(echo "$ROWS" | awk -F'|' -v c=$ctl '$1==c{print $4}'); citem=${citem:-neighbour}
  T=$Q/${P}_$ctl
  echo "== $ctl ($citem) $(date +%T) tree $D redact.rs $(shasum -a 256 $Q/$D/crates/coagent-audit/src/redact.rs | cut -c1-16) target $T new: $([ -e $T ] && echo no || echo yes)"
  for test in $TESTS; do
    line=$(echo "$ROWS" | awk -F'|' -v t=$test '$3==t')
    item=$(echo "$line" | cut -d'|' -f4); ev=$(echo "$line" | cut -d'|' -f5-); [ -z "$item" ] && { item=AE4-8k; ev='AE4-8k:'; }
    log=$L/${ctl}__$item.log
    { echo "control $ctl tree $D"; COAGENT_AUDIT_RED=$ctl bash $Q/r.sh $Q/$D $T cargo test --locked -p coagent-audit --test ae4_email -- --exact $test 2>&1; echo "exit=$?"; } > $log
    cnt=$(grep -A12 'panicked at' $log | grep -cF -- "$ev")
    first=$(grep -A3 -m1 'panicked at' $log | sed -n '2p' | cut -c1-260)
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$ctl" "$citem" "$item" "$cnt" "$(grep -o 'exit=[0-9]*' $log)" "$(grep -c 'RED CONTROL BUILD' $log)" "$(grep -c 'Compiling coagent-audit' $log)" "$first" >> $OUT
  done
done
echo "DONE $(date +%T)"

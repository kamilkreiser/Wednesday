#!/bin/bash
# series: for each label: one load read, one light run of the gb_call_bound binary, uptime, results, pgrep
Q=/private/tmp/qkt2-88fd7ba; L=$Q/o_series.txt
for spec in "$@"; do tree=${spec%%:*}; rest=${spec#*:}; tgt=${rest%%:*}; k=${rest#*:}
  f=$Q/o_${tree}_$k.log
  echo "$tree#$k LOAD $(date +%T) $(sysctl -n vm.loadavg)" >> $L
  $Q/bin/ct.sh $Q/$tree $Q/$tgt tt-$tree $f test --manifest-path $Q/$tree/Cargo.toml -p coagent-daemon --locked --offline --test gb_call_bound
  echo "$tree#$k $(grep -E '^(START|END|STEP)' $f | tr '\n' ' ') $(grep 'test result' $f) compiling: $(grep -c Compiling $f) uptime: $(uptime | sed 's/.*load averages: //')" >> $L
  grep -E '^test gb_c_' $f | sed "s/^/$tree#$k   /" >> $L
  echo "$tree#$k pgrep: $(pgrep -fl '/private/tmp/qkt2-88fd7b[a]' | grep -v o_series | tr '\n' ';')" >> $L
done
echo "SERIES PART DONE $(date +%T)" >> $L

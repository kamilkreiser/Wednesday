#!/bin/bash
# P9 controls on COPIES of the red log (QA-GATE-BIND-B bd53c1)
. '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qgbb/bd53c1/env.sh'
L="$QW/logs/red_whole.log"; C="$QW/logs/p9ctl"; mkdir -p "$C"
python3 -B -I "$QW/p9count.py" log "$L"
python3 -B -I - "$L" "$C" <<'PY'
import sys
L, C = sys.argv[1], sys.argv[2]
s = open(L, errors='replace').read()
i = s.index('RED (as required)'); open(C + '/one_not_red.log', 'w').write(s[:i] + 'STILL GREEN - the guard missed the break' + s[i + len('RED (as required)'):])
open(C + '/final_failed.log', 'w').write(s.replace('final clean run: green', 'FINAL RUN NOT GREEN (see log):\ntest planted ... FAILED\nfinal clean run: grexn'))
PY
echo "-- control one row turned NOT-RED:"; python3 -B -I "$QW/p9count.py" log "$C/one_not_red.log"
echo "-- control planted final failure:"; python3 -B -I "$QW/p9count.py" log "$C/final_failed.log"
D=/private/tmp/qgbb-bd53c1/tools/tmp/m1-daemon-red
for n in witness_id_unbounded__gbb_gate__GBB-1__gbb_over_bound_event_keeps_the_live_witness card_names_requester__gbb_gate__GBB-3__gbb_card_names_no_requester; do echo "== $n"; grep -E '^test .*FAILED$|test result' "$D/$n.log"; grep -m1 -A1 'panicked at' "$D/$n.log" | cut -c1-300; done
grep -E 'test result' "$D/final_green.log" | awk '{print $4, $6, $8}' | sort | uniq -c | head; grep -cE '^test .* ignored, RULING' "$D/final_green.log"

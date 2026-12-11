#!/bin/bash
# heartbeat: one line in STATUS every 15 min while the named log's run is going (stops when its END line appears)
Q=/private/tmp/qkt2-88fd7ba; . $Q/vars.sh; done_file=$1; log=$2
while ! grep -q 'END' "$done_file" 2>/dev/null; do
  /usr/bin/python3 -B -c 'import time; time.sleep(900)'
  grep -q 'END' "$done_file" 2>/dev/null && break
  /usr/bin/python3 -B $Q/st.py "$S" "HEARTBEAT $(date '+%H:%M:%S') load $(sysctl -n vm.loadavg); last log line: $(tail -1 "$log" | cut -c1-160)"
done

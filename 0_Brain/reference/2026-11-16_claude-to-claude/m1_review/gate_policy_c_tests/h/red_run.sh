#!/bin/bash
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qpc/81eead"; B=/private/tmp/qpc-81eead
echo "red start $(date '+%F %T') heavy $(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh) head $(git -C $B/c rev-parse HEAD)"
python3 -B "$W/h/run.py" $B/c $B/tred $B/tt/red $B/logs/red-normal.log bash crates/coagent-policy/red-controls.sh
echo "red rc $? end $(date '+%F %T')"
echo "CHAIN DONE red"

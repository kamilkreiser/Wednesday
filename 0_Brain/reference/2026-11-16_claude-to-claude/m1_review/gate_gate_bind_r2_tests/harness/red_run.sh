#!/bin/bash
# R2 item (8): after the mutant chain, the red script on the 7 selected rows + its final clean run, from the clone's root.
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qgb2/cbc897"; S=/private/tmp/qgb2-cbc897
while pgrep -f "qgb2/cbc897/(chain2|diff_run).sh" >/dev/null; do sleep 20; done
while :; do n=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>/dev/null); echo "$(date +%T) heavy count (others): ${n:-FULL}"; [ -n "$n" ] && [ "$n" -le 2 ] && break; sleep 180; done
echo "red start $(date +%T); S free $(df -g /private/tmp | awk 'NR==2{print $4}') GiB"
python3 -B "$W/run.py" "$W/c" $S/targets/red "$W/logs/red7.log" 'RED_ONLY=^(witness_any_call|mcp_drops_call_id|witness_id_unbounded|refused_read_taints|witness_prefix_match|witness_not_required|taint_failure_ignored)$' -- bash scripts/red-controls-daemon.sh
echo "red done $(date +%T) rc=$(cat "$W/logs/red7.log.rc")"

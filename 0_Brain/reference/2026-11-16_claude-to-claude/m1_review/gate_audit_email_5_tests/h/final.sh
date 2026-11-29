#!/bin/bash
# the final heavy runs, one after another (counter read before each): evidence matrix, the WHOLE red script at the head,
# the crate suite, fmt, clippy, the release linear test. Every target and log under B.
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qae5/a9ce68"; B=/private/tmp/qae5-a9ce68
hv() { n=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>/dev/null || echo FULL); while [ "$n" = FULL ] || [ "$n" -ge 3 ]; do echo "heavy=$n wait $(date +%T)"; sleep 180; n=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>/dev/null || echo FULL); done; echo "heavy=$n $(df -h /private/tmp /Volumes/Laptop-DEV | awk 'NR>1{print $4}' | tr '\n' ' ')"; }
echo "== evid $(date +%T) $(hv)"; bash "$W/h/evid.sh" > $B/logs/evid.txt 2>&1; tail -1 $B/logs/evid.txt
echo "== red script $(date +%T) $(hv) head $(git -C $B/c rev-parse HEAD)"
COAGENT_AUDIT_RED_TARGET=$B/red-t COAGENT_AUDIT_RED_LOGS=$B/red-logs bash "$W/r.sh" $B/c $B/red-unused bash scripts/red-controls-audit.sh > $B/logs/red_head.log 2>&1; echo "red exit=$? $(date +%T)"; tail -3 $B/logs/red_head.log
echo "== crate suite $(date +%T) $(hv)"
bash "$W/r.sh" $B/c $B/ts cargo test -p coagent-audit -p coagent-audit-host --locked --no-fail-fast > $B/logs/suite_head.log 2>&1; echo "suite exit=$? $(date +%T)"
echo "== fmt $(date +%T)"; bash "$W/r.sh" $B/c $B/ts cargo fmt --all --check > $B/logs/fmt_head.log 2>&1; echo "fmt exit=$?"
echo "== clippy $(date +%T) $(hv)"; bash "$W/r.sh" $B/c $B/ts cargo clippy -p coagent-audit --all-targets --locked -- -D warnings > $B/logs/clippy_head.log 2>&1; echo "clippy exit=$? $(date +%T)"
echo "== linear $(date +%T) $(hv) load: $(uptime | sed 's/.*load averages*: //')"; bash "$W/r.sh" $B/c $B/tr cargo test --release -p coagent-audit --test ae3_email -- --ignored --exact ae3_email_time_scales_linearly --nocapture > $B/logs/linear_head.log 2>&1; echo "linear exit=$? $(date +%T) load after: $(uptime | sed 's/.*load averages*: //')"
echo "FINAL DONE $(date +%T)"

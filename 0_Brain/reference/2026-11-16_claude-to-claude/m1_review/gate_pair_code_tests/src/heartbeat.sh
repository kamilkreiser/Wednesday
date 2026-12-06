S='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_PAIR_CODE.md'
while true; do sleep 900; [ -e /private/tmp/qa-pc-6eef74/heartbeat.stop ] && exit 0
echo "IN PROGRESS: $(date +%H:%M) heartbeat — background runs: $(tail -1 /private/tmp/qa-pc-6eef74/logs/mutants.out 2>/dev/null)" >> "$S"; done

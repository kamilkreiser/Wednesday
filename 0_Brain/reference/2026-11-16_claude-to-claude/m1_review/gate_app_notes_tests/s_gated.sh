# gated.sh: waits for two load reads below 8, at least 21 s apart (a high second read begins again), prints them with the time; then ends
while :; do
  a=$(sysctl -n vm.loadavg | awk '{print $2}')
  if awk "BEGIN{exit !($a<8)}"; then
    ta=$(date +%H:%M:%S); /bin/sleep 21
    b=$(sysctl -n vm.loadavg | awk '{print $2}')
    if awk "BEGIN{exit !($b<8)}"; then echo "READS $a at $ta, $b at $(date +%H:%M:%S)"; exit 0; fi
  fi
  /bin/sleep 5
done

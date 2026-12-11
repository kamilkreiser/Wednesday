# slot rule: two reads of 1-min load below 8, 20 s apart; else wait 5 min. Logs to $Q/slot.log
slot() { local tag="$1"
  while :; do a=$(sysctl -n vm.loadavg | awk '{print $2}'); sleep 20; b=$(sysctl -n vm.loadavg | awk '{print $2}')
    if awk -v a=$a -v b=$b 'BEGIN{exit !(a<8 && b<8)}'; then echo "$(date '+%H:%M:%S') SLOT $tag load $a / $b -> start; heavy_runs.sh=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>&1|tail -1); df: $(df -g /private/tmp | tail -1 | awk '{print $4}')G tmp, $(df -g /Volumes/Laptop-DEV | tail -1 | awk '{print $4}')G dev" >> /private/tmp/qrn-82c0fc5/slot.log; return; fi
    echo "$(date '+%H:%M:%S') WAIT $tag load $a / $b" >> /private/tmp/qrn-82c0fc5/slot.log; sleep 280; done; }
leftovers() { echo "$(date '+%H:%M:%S') after $1: pgrep: [$(pgrep -fl '/private/tmp/qrn-82c0fc[5]' | grep -v -E 'pbatch|slot|bash -c' | tr '\n' ';')]" >> /private/tmp/qrn-82c0fc5/slot.log; }

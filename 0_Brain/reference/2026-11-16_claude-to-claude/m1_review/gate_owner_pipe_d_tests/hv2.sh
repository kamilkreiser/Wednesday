#!/bin/bash
# hv.sh <heavy|light> <label> <log> <inner script> [VAR=value ...]
# Slot rule + floors, start/end by date in STATUS, then the inner script in the brief's start form.
S='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_OWNER_PIPE_D.md'
kind="$1"; label="$2"; log="$3"; inner="$4"; shift 4
say() { printf '%s\n' "$*" >> "$S"; }
floors() {
  local a b
  a=$(df -g /private/tmp | tail -1 | awk '{print $4}'); b=$(df -g /Volumes/Laptop-DEV | tail -1 | awk '{print $4}')
  echo "df avail GiB: /private/tmp $a, /Volumes/Laptop-DEV $b"
  [ "$a" -ge 8 ] && [ "$b" -ge 6 ]
}
load1() { sysctl -n vm.loadavg | awk '{print $2}'; }
f=$(floors) || { say "STOP Q-DISK: $f"; exit 97; }
if [ "$kind" = heavy ]; then
  while :; do
    l1=$(load1); sleep 20; l2=$(load1)
    if awk -v a="$l1" -v b="$l2" 'BEGIN{exit !(a<8 && b<8)}'; then break; fi
    say "IN PROGRESS: waiting for the slot for [$label], loads $l1 / $l2 at $(date +%H:%M:%S)"
    sleep 280
  done
  hr=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>&1 | tr '\n' ' ' | cut -c1-200)
  say "IN PROGRESS: HEAVY [$label] start $(date '+%H:%M:%S'); loads $l1 / $l2; heavy_runs.sh: ${hr:-<nothing>}; $f"
else
  say "IN PROGRESS: LIGHT [$label] start $(date '+%H:%M:%S'); load $(load1); $f"
fi
t0=$(date +%s); bash /private/tmp/qop/bin/tick.sh $$ "$label" "$log" & tp=$!
export COAGENT_TOOLS=/private/tmp/qop/tl CARGO_NET_OFFLINE=true HOME=/private/tmp/qop/home TMPDIR=/private/tmp/qop/tmpd
env "$@" RUSTUP_TOOLCHAIN=1.100.0 bash "$inner" > "$log" 2>&1
rc=$?
t1=$(date +%s); /bin/kill -TERM $tp 2>/dev/null
say "IN PROGRESS: [$label] end $(date '+%H:%M:%S'), $((t1-t0)) s, rc $rc, log $log"
echo "leftovers after [$label]:"; pgrep -fl '/private/tmp/qo[p]/' | grep -v -e 'bin/tick.sh' -e 'bin/hv' | cut -c1-200
echo "rc $rc; $((t1-t0)) s"
exit $rc

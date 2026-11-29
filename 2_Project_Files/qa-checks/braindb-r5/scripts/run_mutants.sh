#!/bin/bash
# run_mutants.sh <scratch> <raw dir>: ALL of the seat's mutants on round 5b's code (my byte copy), in batches of 8
# (mutants.sh itself runs 4 at a time). After each batch: verdict lines kept, each suite.log kept (gzip) in raw/seatmut/,
# then that batch's heavy run directories are deleted FROM MY SCRATCH ONLY. df read before and after every batch; stop under 50 GiB.
SP="$1"; RAW="$2"; T="$SP/lane/WEDNESDAY/2_Project_Files/brain-db"
case "$SP" in /private/tmp/claude-501/*/scratchpad) ;; *) echo "refusing: not my scratchpad"; exit 2 ;; esac
M="$SP/mut"; mkdir -p "$M" "$RAW/seatmut"; LOG="$RAW/mutants_seat_all.log"
python3 - "$T/tests/mutants.sh" > "$M/names.txt" <<'PY'
import re,sys
s=open(sys.argv[1]).read()
names=re.findall(r'^ "([A-Za-z0-9_]+)": ', s, re.M)
print(" ".join(names))
PY
NAMES="$(cat "$M/names.txt")"; set -- $NAMES
echo "mutant names: $# (control 'none' included); started $(date '+%Y-%m-%d %H:%M:%S %Z'); $(uptime)" > "$LOG"
while [ "$#" -gt 0 ]; do
  batch=""; i=0; while [ "$#" -gt 0 ] && [ "$i" -lt 8 ]; do batch="$batch $1"; shift; i=$((i+1)); done
  free="$(df -g / | tail -1 | awk '{print $4}')"; echo "-- batch:$batch ; free ${free} GiB ; $(date '+%H:%M:%S') ; $(uptime | sed 's/.*load/load/')" >> "$LOG"
  if [ "$free" -lt 50 ]; then echo "STOP: under 50 GiB free" >> "$LOG"; exit 3; fi
  bash "$T/tests/mutants.sh" "$M" $batch >> "$LOG" 2>&1
  for d in "$M"/mutants-*/*/; do n="$(basename "$d")"; [ -f "$d/suite.log" ] && gzip -c "$d/suite.log" > "$RAW/seatmut/$n.suite.log.gz"; done
  for d in "$M"/mutants-*; do case "$d" in "$SP"/mut/mutants-*) rm -rf "$d" ;; esac; done
done
echo "finished $(date '+%Y-%m-%d %H:%M:%S %Z'); free $(df -g / | tail -1 | awk '{print $4}') GiB" >> "$LOG"

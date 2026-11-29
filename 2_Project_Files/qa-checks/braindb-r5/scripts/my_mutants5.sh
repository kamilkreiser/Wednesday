#!/bin/bash
# my_mutants5.sh <scratch> <raw dir> [names...]: each of MY mutants through the scratch copy's own suite, 3 at a time
# (adapted from the third checker's my_mutants.sh: my paths; suite logs kept gzipped in raw/mymut/; run dirs deleted from MY scratch after).
SP="$1"; RAW="$2"; shift; shift
case "$SP" in /private/tmp/claude-501/*/scratchpad) ;; *) echo "refusing: not my scratchpad"; exit 2 ;; esac
Q="$(dirname "$RAW")"; PFC="$SP/lane/WEDNESDAY/2_Project_Files"
OUT="$SP/mymut-$(date +%H%M%S)"; mkdir -p "$OUT" "$RAW/mymut"
NAMES="${*:-$(python3 "$Q/scripts/my_mutate5.py" --list)}"
echo "start $(date '+%Y-%m-%d %H:%M:%S %Z') ; $(uptime) ; free $(df -g / | tail -1 | awk '{print $4}') GiB"
one() { local n="$1" d="$OUT/$1"; mkdir -p "$d/scr"
  if ! python3 "$Q/scripts/my_mutate5.py" "$n" "$PFC/brain-db" "$PFC" "$d" > "$d/mutate.out" 2>&1; then echo "SETUP-ERROR $(tail -1 "$d/mutate.out")" > "$d/verdict"; return 0; fi
  /bin/bash "$d/WEDNESDAY/2_Project_Files/brain-db/tests/run.sh" "$d/scr" > "$d/suite.log" 2>&1; local rc=$?
  local nf np; nf="$(/usr/bin/grep -i -F -c '  FAIL  ' "$d/suite.log")"; np="$(/usr/bin/grep -i -F -c '  PASS  ' "$d/suite.log")"
  if [ "$nf" = "0" ] && [ "$rc" -eq 0 ]; then echo "SURVIVED ($np passed, 0 failed, rc 0)" > "$d/verdict"
  else echo "CAUGHT $nf FAIL line(s), $np passed, rc $rc: $(/usr/bin/grep -i -F '  FAIL  ' "$d/suite.log" | head -1 | cut -c9-170)" > "$d/verdict"; fi
  gzip -c "$d/suite.log" > "$RAW/mymut/$n.suite.log.gz"
}
r=0
for n in $NAMES; do one "$n" & r=$((r+1)); if [ "$r" -ge 3 ]; then wait; r=0; fi; done; wait
for n in $NAMES; do printf '%-48s predicted %-8s %s\n    broke: %s\n' "$n" "$(python3 "$Q/scripts/my_mutate5.py" --expect "$n")" "$(cat "$OUT/$n/verdict")" "$(python3 "$Q/scripts/my_mutate5.py" --what "$n")"; done
snap="$(ps -axww -o pid=,command=)"; echo "server processes left under $OUT: $(printf '%s\n' "$snap" | /usr/bin/grep -F -c -- "-D $OUT")"
echo "end $(date '+%Y-%m-%d %H:%M:%S %Z') ; $(uptime) ; free $(df -g / | tail -1 | awk '{print $4}') GiB"
case "$OUT" in "$SP"/mymut-*) rm -rf "$OUT" ;; esac

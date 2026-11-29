#!/bin/bash
# E1 — for the conditions: a COPY of the lane's real state file (held runs of 27 Nov, an old first_attempt_at) in a
# fixture with NO hold file: what does the first check say four days and nine days after the last held run?
. "$(dirname "$0")/lib4.sh"; date
fixture realstate; mkdir -p "$T/lane/state"; cp "$S/snap/nas-backup/state/wednesday.json" "$T/lane/state/wednesday.json"
say "  before: first_attempt_at=$(state first_attempt_at) held_seen=$(state held_seen) last_attempt=$(state last_attempt.status) clock_floor=$(state clock_floor)"
watch --check --now "$(at 0 9 0)" > "$T/o/w1.txt" 2>&1; say "  first check with the hold lifted (1 Dec 09:00, four days after the last held run): rc=$? | $(cut -c1-200 "$T/o/w1.txt" | tr '\n' '|')"
say "  after: first_attempt_at=$(state first_attempt_at) clock_floor=$(state clock_floor) held_seen=$(state held_seen)"
watch --check --now "$(at 2 9 0)" > "$T/o/w2.txt" 2>&1; say "  two days later, no backup yet: rc=$? | $(cut -c1-120 "$T/o/w2.txt" | tr '\n' '|')"
watch --check --now "$(at 3 9 30)" > "$T/o/w3.txt" 2>&1; say "  three days and a half hour later: rc=$? | $(head -1 "$T/o/w3.txt" | cut -c1-120)"
date

#!/bin/bash
# C1 — red first: the 4b suite file (tests/run.sh as it is now) run against ROUND 4's engine and against ROUND 3's
# engine, from scratch lane copies that differ from the checker's run copy in nb_core.py only.
S=/private/tmp/qa4nb
for e in r4 r3; do L=$S/$e/WEDNESDAY/2_Project_Files/nas-backup
  { date; uptime; df -h / | tail -1; echo "engine: $(shasum -a 256 < $L/nb_core.py | cut -c1-64) ; suite file: $(shasum -a 256 < $L/tests/run.sh | cut -c1-64)"; } > $S/o/C1_red_first_4b_suite_on_${e}_engine.txt 2>&1
  bash $L/tests/run.sh /private/tmp/qa4nb/red_$e >> $S/o/C1_red_first_4b_suite_on_${e}_engine.txt 2>&1; echo "suite exit: $?" >> $S/o/C1_red_first_4b_suite_on_${e}_engine.txt
  { date; uptime; df -h / | tail -1; } >> $S/o/C1_red_first_4b_suite_on_${e}_engine.txt 2>&1
done

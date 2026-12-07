#!/bin/bash
# rall.sh — QA-PACKAGING-2B: every row in its own world, head and BASE, target 'tar get'; then the three mutant worlds
Q=/private/tmp/qa-2b-3a0440; mkdir -p "$Q/w"
run() { # <copy> <world name> <scenario>
  /bin/bash "$Q/sa/l2world.sh" "$Q/w/$2" "$3" "tar get"
  /bin/bash "$Q/sa/l2run.sh" "$1" "$Q/w/$2"
  echo "-- after.log lines: $(cat "$Q/w/$2/after.log" 2>/dev/null | wc -l | tr -d ' '); info calls total: $(grep -c '^hdiutil info' "$Q/w/$2/calls.log")"
  echo
}
for r in e g g0 f h k n s a b c; do
  run "$Q/c_h" "${r}_h" "$r"
  run "$Q/c_b" "${r}_b" "$r"
done
run "$Q/c_k1" k1_e e
run "$Q/c_k5" k5_a a
run "$Q/c_k6" k6_g g

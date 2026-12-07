#!/bin/bash
Q=/private/tmp/qa-2a-d02748; E='/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_packaging_2a_tests'
for k in r0 k4 k5 k6 k7 k8 k9; do
  "$Q/bin/trun.sh" "$Q/$k" "$Q/t_$k" pk > "$Q/T_$k.log" 2>&1; echo "$k trun exit $?"
  cp "$Q/T_$k.log" "$E/T_$k.log"
  grep -q '^STOP Q-DISK' "$Q/T_$k.log" && { echo "STOP Q-DISK at $k"; break; }
done

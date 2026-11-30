#!/bin/bash
S="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qae6/fd2100"
T5="--test ae_email --test ae2_email --test ae3_email --test ae4_email --test ae5_email"
for tree in base head; do
  echo "== list $tree start $(date +%T)"; df -h /Volumes/Laptop-DEV | tail -1
  bash "$S/h/cargo.sh" $tree test --locked -p coagent-audit $T5 -- --list >"$S/logs/${tree}_list.out" 2>"$S/logs/${tree}_list.err"; echo "list $tree rc $? $(date +%T)"
  echo "== run $tree start $(date +%T)"
  bash "$S/h/cargo.sh" $tree test --locked -p coagent-audit $T5 >"$S/logs/${tree}_run.out" 2>"$S/logs/${tree}_run.err"; echo "run $tree rc $? $(date +%T)"
done

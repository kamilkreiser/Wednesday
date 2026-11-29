#!/bin/bash
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qae5/a9ce68"; B=/private/tmp/qae5-a9ce68
for x in "base tb" "itema ta" "head t"; do set -- $x
  df -h /private/tmp /Volumes/Laptop-DEV | tail -2
  bash "$W/h/probe.sh" $1 $2 smoke $1 > $B/logs/build_$1.log 2>&1
  tail -1 $B/logs/build_$1.log
done
echo BUILD3 DONE $(date +%T)

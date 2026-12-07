#!/bin/bash
# usage: run_world.sh <n> <label> <bin> <data-dir> [HOME|-unset-]   ; logs to Q/logs/worlds/w<n>_<label>.txt
Q=/private/tmp/qg-c8c078; n=$1; label=$2; bin=$3; dd=$4; home=${5:-$Q/w$n/p}
o=$Q/logs/worlds/w${n}_$label.txt; mkdir -p $Q/logs/worlds
ls -laR $Q/w$n > $Q/logs/worlds/w${n}_$label.before 2>&1
{ echo "world w$n ($label)"; echo "HOME=$home"; echo "--data-dir=$dd"; date
  if [ "$home" = "-unset-" ]; then env -i "$bin" redirect-check --data-dir "$dd"; else env -i HOME="$home" "$bin" redirect-check --data-dir "$dd"; fi
  echo "exit=$?"; } > $o 2>&1
ls -laR $Q/w$n > $Q/logs/worlds/w${n}_$label.after 2>&1
if diff $Q/logs/worlds/w${n}_$label.before $Q/logs/worlds/w${n}_$label.after > /dev/null; then echo "tree: unchanged" >> $o; else echo "tree: CHANGED" >> $o; diff $Q/logs/worlds/w${n}_$label.before $Q/logs/worlds/w${n}_$label.after >> $o; fi
cat $o

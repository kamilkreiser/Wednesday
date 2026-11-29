#!/bin/bash
# usage: run_seeds.sh <tree> <target> <side> <outdir> <seed>...
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qgb/5145c1"
tree="$1"; tgt="$2"; side="$3"; od="$4"; shift 4
mkdir -p "$od"
for s in "$@"; do
  mkdir -p "$od/$s"
  python3 -B "$W/run.py" "$tree" "$tgt" "$od/$s/run.log" QGB_SEED=$s QGB_SIDE=$side QGB_OUT="$od/$s/out" QGB_LOGS="$od/$s" -- cargo test --release --locked -p coagent-daemon --test qgb_harness -- --nocapture
  echo "$side $s rc=$(cat "$od/$s/run.log.rc") $(grep -h 'qgb: seed' "$od/$s/run.log")"
done

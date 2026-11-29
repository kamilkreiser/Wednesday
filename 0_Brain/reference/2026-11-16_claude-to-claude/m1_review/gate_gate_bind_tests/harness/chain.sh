#!/bin/bash
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qgb/5145c1"; Q=/private/tmp/qgb-5145c1
dfok() { a=$(df -g /Volumes/Laptop-DEV | awk 'NR==2{print $4}'); echo "df: ${a} GiB available $(date +%T)"; [ "$a" -ge 8 ]; }
for n in pl1 pl2 pl3; do dfok || { echo "DISK LOW before $n"; exit 3; }; "$W/mut_run.sh" $n harness; done
for n in x1 x2 x3 x4 x5 x6 x7 x8 x9 x10; do dfok || { echo "DISK LOW before $n"; exit 3; }; "$W/mut_run.sh" $n both; done
# by-hand reds (C-1): each red built in the head tree's copy, whole gb_call_bound + p1p_liveness + p1p_taint_persists
for red in witness_any_call mcp_drops_call_id witness_id_unbounded refused_read_taints; do
  dfok || { echo "DISK LOW before $red"; exit 3; }
  mkdir -p "$W/out/redhand"
  python3 -B "$W/run.py" "$W/trees/head" $Q/targets/redhand_$red "$W/out/redhand/$red.log" COAGENT_RED_DAEMON=$red -- bash -c 'cargo build --workspace --bins --locked && cargo test --locked --no-fail-fast -p coagent-daemon --test gb_call_bound --test p1p_liveness --test p1p_taint_persists'
  echo "redhand $red: $(grep -c 'Compiling coagent-daemon v0.0.1 (.*trees/head' "$W/out/redhand/$red.log") own compiles"; grep -E '^test .* (ok|FAILED)$' "$W/out/redhand/$red.log" | sort
done
echo CHAIN DONE

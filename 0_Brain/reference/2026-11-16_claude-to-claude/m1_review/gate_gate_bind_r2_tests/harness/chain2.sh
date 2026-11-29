#!/bin/bash
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qgb2/cbc897"; S=/private/tmp/qgb2-cbc897
while pgrep -f "qgb2/cbc897/diff_run.sh" >/dev/null; do sleep 15; done
python3 -I -B "$W/harness/qgb_compare.py" "$W/out/base/985559099134/out" "$W/out/base2/985559099134/out" --learn-noise "$W/out/noise.json" > "$W/out/noise_control.txt"; echo "noise control exit $?: $(grep -E '^noise control|^differences' "$W/out/noise_control.txt")"
echo "chain start $(date +%T); heavy count (others) $(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>/dev/null || echo FULL)"
"$W/mut_run2.sh" head0 tests
for n in x4 x7 x8 y1 y2 y3 x5 x2 x6 x1 x9 x3 x10; do echo "== $n $(date +%T) S free $(df -g /private/tmp | awk 'NR==2{print $4}') GiB"; "$W/mut_run2.sh" $n both; done
mkdir -p "$W/out/redhand"
for red in witness_prefix_match witness_any_call; do
  find "$W/trees/head" -name '*.rs' -exec touch {} +
  python3 -B "$W/run.py" "$W/trees/head" $S/targets/redhand "$W/out/redhand/$red.log" COAGENT_RED_DAEMON=$red -- bash -c 'cargo build --workspace --bins --locked && cargo test --locked --no-fail-fast -p coagent-daemon --test gb_call_bound --test p1p_liveness --test p1p_taint_persists'
  echo "redhand $red: $(grep -c 'Compiling coagent-daemon v0.0.1 (.*trees/head)' "$W/out/redhand/$red.log") own compiles; RED CONTROL BUILD lines: $(grep -c 'RED CONTROL BUILD' "$W/out/redhand/$red.log")"; grep -E '^test .* (ok|FAILED)$' "$W/out/redhand/$red.log" | sort
done
echo CHAIN DONE $(date +%T)

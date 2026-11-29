#!/bin/bash
# usage: mut_run.sh <name> [tests|harness|both]   (tree W/trees/m_<name>, own empty targets)
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qgb/5145c1"; Q=/private/tmp/qgb-5145c1
n="$1"; what="${2:-both}"; T="$W/trees/m_$n"; L="$W/out/mut/$n"; mkdir -p "$L"
S1=985559099134
if [ "$what" != harness ]; then
  python3 -B "$W/run.py" "$T" $Q/targets/m_${n}_d "$L/tests.log" -- bash -c 'cargo build --workspace --bins --locked && cargo test --locked --no-fail-fast -p coagent-daemon --test gb_call_bound --test p1p_liveness --test p1p_taint_persists --test la_every_decision --test p1p_m1_unchanged; cargo test --locked -p coagent-daemon --lib ipc; cargo test --locked -p coagent-mcp'
  echo "$n tests: $(grep -c 'Compiling coagent-daemon v0.0.1 (.*trees/m_'$n "$L/tests.log") own-tree compiles; results:"; grep -E '^test .* FAILED$|^test result' "$L/tests.log" | sort | uniq -c
fi
if [ "$what" != tests ]; then
  python3 -B "$W/run.py" "$T" $Q/targets/m_${n}_r "$L/harness.log" QGB_SEED=$S1 QGB_SIDE=head QGB_OUT="$L/out" QGB_LOGS="$L" -- bash -c 'cargo build --release --workspace --bins --locked && cargo test --release --locked -p coagent-daemon --test qgb_harness -- --nocapture'
  echo "$n harness rc=$(cat "$L/harness.log.rc") $(grep -h 'qgb: seed' "$L/harness.log") own-tree compiles: $(grep -c 'Compiling coagent-daemon v0.0.1 (.*trees/m_'$n "$L/harness.log")"
  python3 -I -B "$W/harness/qgb_compare.py" "$W/out/base/$S1/out" "$L/out" --noise "$W/out/noise.json" > "$L/compare.txt"; echo "$n compare exit $?: $(grep -E '^differences' "$L/compare.txt")"
fi

#!/bin/bash
# usage: mut_run2.sh <name> [tests|harness|both]   (tree W/trees/m_<name>, or W/trees/head for name=head0)
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qgb2/cbc897"; S=/private/tmp/qgb2-cbc897
n="$1"; what="${2:-both}"; T="$W/trees/m_$n"; [ "$n" = head0 ] && T="$W/trees/head"; L="$W/out/mut/$n"; mkdir -p "$L"
S1=985559099134
tp=$(basename "$T")
if [ "$what" != harness ]; then
  find "$T" -name '*.rs' -exec touch {} +
  python3 -B "$W/run.py" "$T" $S/targets/md "$L/tests.log" -- bash -c 'cargo build --workspace --bins --locked && cargo test --locked --no-fail-fast -p coagent-daemon --test gb_call_bound --test p1p_liveness --test p1p_taint_persists --test la_every_decision --test p1p_m1_unchanged; cargo test --locked -p coagent-daemon --lib ipc; cargo test --locked -p coagent-mcp'
  echo "$n tests: $(grep -c "Compiling coagent-daemon v0.0.1 (.*trees/$tp)" "$L/tests.log") daemon / $(grep -c "Compiling coagent-mcp v0.0.1 (.*trees/$tp)" "$L/tests.log") mcp own-tree compiles; results:"; grep -E '^test .* FAILED$|^test result' "$L/tests.log" | sort | uniq -c
  grep -m3 -E "^thread '.*' panicked|^assertion|panicked at" -A2 "$L/tests.log" | head -12
fi
if [ "$what" != tests ]; then
  find "$T" -name '*.rs' -exec touch {} +
  python3 -B "$W/run.py" "$T" $S/targets/mr "$L/harness.log" QGB_SEED=$S1 QGB_SIDE=head QGB_OUT="$L/out" QGB_LOGS="$L" -- bash -c 'cargo build --release --workspace --bins --locked && cargo test --release --locked -p coagent-daemon --test qgb_harness -- --nocapture'
  echo "$n harness rc=$(cat "$L/harness.log.rc") $(grep -h 'qgb: seed' "$L/harness.log") own-tree compiles: $(grep -c "Compiling coagent-daemon v0.0.1 (.*trees/$tp)" "$L/harness.log")"
  python3 -I -B "$W/harness/qgb_compare.py" "$W/out/base/$S1/out" "$L/out" --noise "$W/out/noise.json" > "$L/compare.txt"; echo "$n compare exit $?: $(grep -E '^differences' "$L/compare.txt")"
fi

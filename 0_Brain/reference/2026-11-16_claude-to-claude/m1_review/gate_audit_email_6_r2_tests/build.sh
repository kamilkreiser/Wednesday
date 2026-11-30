#!/bin/bash
# R4 and the probe build: one pass, one target directory per tree, everything under my two folders.
set -u
C="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent"
S="$C/tools/tmp/qae6r2/71ef73"; T="$C/tools/target/qae6r2-71ef73"
source "$C/2_Project_Files/spikes/lib/rustenv.sh"
export TMPDIR="$S/tmpdir"
L="$S/logs"
say() { echo "$(date '+%F %T') $*"; }
disk() { say "df: $(df -h /Volumes/Laptop-DEV | tail -1)"; }
TARGETS=(--test ae_email --test ae2_email --test ae3_email --test ae4_email --test ae5_email)

say "heavy_runs: $(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh)"
say "cargo: $(cd "$T/head" && cargo --version)"
for tree in base head; do
  disk
  (cd "$T/$tree" && CARGO_TARGET_DIR="$T/target-$tree" cargo fetch --locked) >"$L/fetch_$tree.log" 2>&1
  say "fetch $tree rc $?"
  (cd "$T/$tree" && CARGO_TARGET_DIR="$T/target-$tree" cargo test --locked --offline -p coagent-audit "${TARGETS[@]}" -- --list) \
    >"$L/list_$tree.out" 2>"$L/list_$tree.err"
  say "list $tree rc $?"
done
disk
(cd "$T/head" && CARGO_TARGET_DIR="$T/target-head" cargo test --locked --offline -p coagent-audit "${TARGETS[@]}") \
  >"$L/test_head.out" 2>"$L/test_head.err"
say "test head rc $?"
disk
say "redact.rs in probe tree: $(shasum -a 256 "$T/probe/crates/coagent-audit/src/redact.rs" | cut -d' ' -f1)"
say "probe source: $(shasum -a 256 "$T/probe/crates/coagent-audit/examples/qae6r2_probe.rs" | cut -d' ' -f1)"
(cd "$T/probe" && CARGO_TARGET_DIR="$T/target-probe" cargo build --locked --offline -p coagent-audit --example qae6r2_probe) \
  >"$L/probe_build.log" 2>&1
say "probe build rc $?"
disk

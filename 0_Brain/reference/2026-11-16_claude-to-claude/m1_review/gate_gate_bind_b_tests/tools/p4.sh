#!/bin/bash
# P4 + P14 lists (QA-GATE-BIND-B bd53c1). Never cd: run.py sets cwd.
. '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qgbb/bd53c1/env.sh'
R() { python3 -B "$QW/run.py" "$@"; }
L="$QW/logs"
export CARGO_TARGET_DIR="$QB/t-head"
R "$QB/head" "$L/p4_fmt.log" cargo fmt --all --check; echo "fmt rc=$?"
R "$QB/head" "$L/p4_build.log" cargo build --workspace --bins --locked; echo "build rc=$?"
R "$QB/head" "$L/p4_clippy.log" cargo clippy -p coagent-daemon -p coagent-mcp --all-targets --locked -- -D warnings; echo "clippy rc=$?"
R "$QB/head" "$L/p4_gbb_head.log" cargo test --locked -p coagent-daemon --test gbb_gate; echo "gbb head rc=$?"
R "$QB/head" "$L/p4_hook_head.log" cargo test --locked -p coagent-hook; echo "hook rc=$?"
for p in coagent-daemon coagent-mcp coagent-hook; do R "$QB/head" "$L/p14_list_head_$p.log" cargo test --locked -p $p -- --list --format terse; echo "list head $p rc=$?"; done
export CARGO_TARGET_DIR="$QB/t-base"
R "$QB/basegbb" "$L/p4_build_basegbb.log" cargo build --workspace --bins --locked; echo "build basegbb rc=$?"
R "$QB/basegbb" "$L/p4_gbb_basegbb.log" cargo test --locked -p coagent-daemon --test gbb_gate -- --no-capture; echo "gbb basegbb rc=$?"
for p in coagent-daemon coagent-mcp coagent-hook; do R "$QB/base" "$L/p14_list_base_$p.log" cargo test --locked -p $p -- --list --format terse; echo "list base $p rc=$?"; done
echo DONE

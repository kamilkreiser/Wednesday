#!/bin/bash
# usage: diff-run.sh <tree> <label> <seed>
K="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/kt/4b5453"
T="$1"; L="$2"; SEED="$3"
source "$T/spikes/lib/rustenv.sh"
mkdir -p "$K/dt/$L/target"
export CARGO_TARGET_DIR="$K/dt/$L/target" COAGENT_TEST_TMP="$K/dt/$L/testtmp" RED_CONTROLS_LOG="$K/dt/$L/red-normal.log"
FX="$K/fxroot"
if [ -e "$FX" ]; then mkdir -p "$K/_quarantine_2026-12-11/fxroots"; mv "$FX" "$K/_quarantine_2026-12-11/fxroots/fx-$(date +%s)-$RANDOM"; fi
mkdir -p "$FX"
echo "$(date +%T) $L seed=$SEED tree=$T"
KT_SEED="$SEED" KT_OUT="$K/dt/$L/out-$SEED.txt" KT_FXROOT="$FX" cargo test --manifest-path "$T/Cargo.toml" -p coagent-policy --locked --release --test kt_diff -- --nocapture 2>&1 | grep -E "KT-DIFF|test result|error|panicked|warning: unused" 
echo "$(date +%T) done $L"

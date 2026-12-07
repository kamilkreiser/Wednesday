#!/bin/bash
# The suite (README order), no cd: bash suite.sh <checkout root> <target folder> <test scratch>
# COAGENT_TOOLS must be set by the caller.
set -uo pipefail
root="$1"; out="$2"; scratch="$3"
. "$root/scripts/env.sh"
export RUSTUP_TOOLCHAIN=1.100.0
step() { echo "=== $(date +%T) $*"; "$@"; local c=$?; echo "=== exit $c"; return $c; }
fail=0
echo "checkout: $root; binaries folder: $(ls -A "$root/apps/desktop/src-tauri/binaries" 2>&1 | wc -l | tr -d ' ') entries"
echo "COAGENT_TAURI_CLI_SRC=${COAGENT_TAURI_CLI_SRC-<unset>}; CARGO_HOME=$CARGO_HOME; scratch $scratch (${#scratch} bytes)"
rustc --version
M="$root/apps/desktop/Cargo.toml"
export CARGO_TARGET_DIR="$out/app"
step cargo build --manifest-path "$M" --locked || fail=1
step cargo fmt --manifest-path "$M" --all --check || fail=1
step cargo clippy --manifest-path "$M" --all-targets --locked -- -D warnings || fail=1
CARGO_TARGET_DIR="$out/root" step cargo build --manifest-path "$root/Cargo.toml" --locked -p coagent-daemon -p coagent-cli --bins || fail=1
COAGENT_TEST_BIN_DIR="$out/root/debug" COAGENT_TEST_SCRATCH="$scratch" step cargo test --manifest-path "$M" --locked -- --test-threads=1 --nocapture || fail=1
echo "SUITE fail=$fail"
exit $fail

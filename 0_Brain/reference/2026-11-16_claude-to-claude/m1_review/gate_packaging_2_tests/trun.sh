#!/bin/bash
# usage: trun.sh <copy dir> <target dir> <mode: full|red> [tests...]
set -u
Q=/private/tmp/qa-g2-f8533b
. "$Q/bin/qenv.sh"
c="$1"; t="$2"; mode="$3"; shift 3
[ -e "$t" ] && { echo "target $t exists: refusing"; exit 9; }
mkdir "$t"; export CARGO_TARGET_DIR="$t"
echo "== $(date '+%H:%M:%S') copy=$c target=$t mode=$mode"; rustc --version
echo "COAGENT_RED vars: $(env | grep -c ^COAGENT_RED)"
m="$c/apps/desktop/Cargo.toml"
if [ "$mode" = full ]; then
  export COAGENT_TAURI_CLI_SRC='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/cargo/registry/src/index.crates.io-1949cf8c6b5b557f/tauri-cli-2.13.0'
  echo "== fmt"; cargo fmt --all --check --manifest-path "$m"; echo "=== exit $?"
  echo "== clippy"; cargo clippy --manifest-path "$m" --all-targets --locked -- -D warnings; echo "=== exit $?"
  echo "== test"; cargo test --manifest-path "$m" --locked --test pk_identifier_one_place --test pk_nsis_hooks --test pk_scripts --test pk_expected_lists --test pk_bundler_pin --test pk_no_auto_merged_config --test as_web_view_rules -- --test-threads=1 --nocapture; echo "=== exit $?"
else
  args=(); for x in "$@"; do args+=(--test "$x"); done
  echo "== test (no-fail-fast) $*"; cargo test --manifest-path "$m" --locked --no-fail-fast "${args[@]}" -- --test-threads=1 --nocapture; echo "=== exit $?"
fi
echo "== $(date '+%H:%M:%S') done"; du -sh "$t"

#!/bin/bash
# trun.sh <copy dir> <target dir> <mode: full|pk>  — runs the brief's section T commands on one copy
C="$1"; T="$2"; M="$3"; Q=/private/tmp/qa-2a-d02748
echo "== $(date '+%F %T') copy $C target $T mode $M"
df -g /private/tmp /Volumes/Laptop-DEV | sed 's/^/df: /'
avail=$(df -g /private/tmp | awk 'NR==2{print $4}'); [ "$avail" -ge 8 ] || { echo "STOP Q-DISK: /private/tmp ${avail} GiB < 8"; exit 90; }
echo "heavy_runs: $(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh)"
[ -e "$T" ] && { echo "target $T exists: not empty-new; abort"; exit 91; }
mkdir "$T"
exec env -i HOME="$Q/home" PATH=/usr/bin:/bin COAGENT_TOOLS="$Q/tools" RUSTUP_TOOLCHAIN=1.100.0 TMPDIR="$Q/tools/tmp" \
  CARGO_TARGET_DIR="$T" COAGENT_TEST_SCRATCH="$Q/it" C="$C" M="$M" $([ "$M" = pk ] && echo CARGO_PROFILE_DEV_DEBUG=0 CARGO_INCREMENTAL=0) /bin/bash -c '
set -u
. "$C/scripts/env.sh"
echo "env: DEBUG=${CARGO_PROFILE_DEV_DEBUG:-default} INCR=${CARGO_INCREMENTAL:-default} CARGO_HOME=$CARGO_HOME RUSTUP_HOME=$RUSTUP_HOME CARGO_TARGET_DIR=$CARGO_TARGET_DIR"
command -v cargo; rustc --version; cargo --version
MP="$C/apps/desktop/Cargo.toml"
if [ "$M" = full ]; then
  echo "+ cargo fetch --locked (manifest $MP)"; cargo fetch --locked --manifest-path "$MP"; echo "=== fetch exit $?"
  echo "+ cargo fmt --all --check"; cargo fmt --all --check --manifest-path "$MP"; echo "=== fmt exit $?"
  echo "+ cargo clippy --all-targets --locked -- -D warnings"; cargo clippy --manifest-path "$MP" --all-targets --locked -- -D warnings; echo "=== clippy exit $?"
  echo "+ cargo test (seven tests)"
  cargo test --manifest-path "$MP" --locked --test pk_scripts --test pk_identifier_one_place --test pk_nsis_hooks --test pk_expected_lists --test pk_bundler_pin --test pk_no_auto_merged_config --test as_web_view_rules -- --test-threads=1 --nocapture
  echo "=== test exit $?"
else
  echo "+ cargo test --offline (pk_scripts + unaffected pk tests)"
  cargo test --offline --manifest-path "$MP" --locked --test pk_scripts --test pk_identifier_one_place --test pk_nsis_hooks --test pk_bundler_pin -- --test-threads=1 --nocapture
  echo "=== test exit $?"
fi
du -sh "$CARGO_TARGET_DIR"
'

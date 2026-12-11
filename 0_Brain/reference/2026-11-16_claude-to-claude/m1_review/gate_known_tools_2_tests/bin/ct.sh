#!/bin/bash
# usage: ct.sh <tree> <target> <tt-name> <log> <cargo args...>   (runs ONE cargo command in the check's environment)
tree=$1 tgt=$2 tt=$3 log=$4; shift 4
{
export COAGENT_TOOLS=/private/tmp/qkt2-88fd7ba/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=/private/tmp/qkt2-88fd7ba/home TMPDIR=/private/tmp/qkt2-88fd7ba/tmpd COAGENT_TEST_TMP=/private/tmp/qkt2-88fd7ba/$tt
. $tree/scripts/env.sh
command -v cargo; rustc --version
export CARGO_TARGET_DIR=$tgt
echo "START $(date)"; echo "CMD cargo $* (manifest $tree/Cargo.toml)"
cargo "$@" ; echo "STEP cargo exit $?"
echo "END $(date)"
} > "$log" 2>&1

#!/bin/bash
# usage: cg.sh <cwd> <target-dir> <log> [VAR=val ...] -- cargo args...
set -u
cwd="$1"; tgt="$2"; log="$3"; shift 3
envs=()
while [ "$1" != "--" ]; do envs+=("$1"); shift; done; shift
cd "$cwd" || exit 99
export COAGENT_TOOLS=/private/tmp/qa-pr-f84b5f/tools RUSTUP_TOOLCHAIN=1.100.0 TMPDIR=/private/tmp/qa-pr-f84b5f/tools/tmp
. "$cwd/scripts/env.sh"
export CARGO_TARGET_DIR="$tgt"
umask 022
[ ${#envs[@]} -gt 0 ] && export "${envs[@]}"
s=$(date +%s)
{ echo "# cwd=$cwd target=$tgt umask=$(umask) env: ${envs[*]:-}"; echo "# cargo $*"; } > "$log"
cargo "$@" >> "$log" 2>&1; rc=$?
e=$(date +%s); echo "# exit=$rc seconds=$((e-s))" >> "$log"; tail -1 "$log"; exit $rc

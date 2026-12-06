#!/bin/bash
# run.sh <cwd> <target-dir|-> <log> <cmd...>: env for cargo under Q, child cwd set here, time + exit logged.
Q=/private/tmp/qa-af-4ae4e3
cwd="$1"; tgt="$2"; log="$3"; shift 3
export COAGENT_TOOLS=$Q/tools RUSTUP_TOOLCHAIN=1.100.0 TMPDIR=$Q/tools/tmp
. "$cwd/scripts/env.sh" 2>/dev/null || . $Q/h/scripts/env.sh
if [ "$tgt" != "-" ]; then export CARGO_TARGET_DIR="$tgt"; else unset CARGO_TARGET_DIR; fi
{
  echo "### cwd=$cwd CARGO_TARGET_DIR=${CARGO_TARGET_DIR:-unset} $(date)"
  echo "### cmd: $*"
  s=$(python3 -B -c 'import time;print(time.time())')
  ( cd "$cwd" && "$@" ) 2>&1
  rc=$?
  e=$(python3 -B -c 'import time;print(time.time())')
  echo "### exit=$rc seconds=$(python3 -B -c "print(round($e-$s,2))")"
} >> "$log"
tail -1 "$log"

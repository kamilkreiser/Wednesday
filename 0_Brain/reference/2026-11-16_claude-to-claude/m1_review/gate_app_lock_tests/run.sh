#!/bin/bash
# run.sh <log name> <tree> <target> [VAR=value ...] -- <cargo arguments>
# The brief's start form, one run, one log. STDOUT_TO=<file> sends cargo's stdout to that file.
Q=/private/tmp/qal-c2fcc7
name="$1"; tree="$2"; target="$3"; shift 3
log="$Q/logs/$name.log"
[ -e "$log" ] && { echo "log exists: $log"; exit 3; }
vars=()
while [ "$1" != "--" ]; do vars+=("$1"); shift; done
shift
export T_TREE="$tree" OUT="${STDOUT_TO:-}"
{
  date '+%F %T %Z'
  echo "tree=$tree target=$target vars=${vars[*]} cargo $*"
  env "${vars[@]}" RUSTUP_TOOLCHAIN=1.100.0 COAGENT_TOOLS=$Q/tools CARGO_NET_OFFLINE=true HOME=$Q/home TMPDIR=$Q/tmpd CARGO_TARGET_DIR="$target" \
    bash -c '. "$T_TREE/scripts/env.sh" && command -v cargo && rustc --version && if [ -n "$OUT" ]; then cargo "$@" > "$OUT"; else cargo "$@"; fi' start-form "$@"
  echo "exit=$?"
  date '+%F %T %Z'
} > "$log" 2>&1

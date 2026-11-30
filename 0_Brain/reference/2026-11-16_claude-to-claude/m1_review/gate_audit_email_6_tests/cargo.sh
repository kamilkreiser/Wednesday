#!/bin/bash
# usage: cargo.sh <tree: base|head|probe> <cargo args...>   (own target dir per tree, drive-local toolchain)
P="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent"; T="$P/tools/target/qae6-fd2100"; S="$P/tools/tmp/qae6/fd2100"
tree="$1"; shift
export RUSTUP_HOME="$P/tools/rustup" CARGO_HOME="$P/tools/cargo" TMPDIR="$S/tmp"
export PATH="$CARGO_HOME/bin:$PATH"
df -h /Volumes/Laptop-DEV | tail -1 >&2
CARGO_TARGET_DIR="$T/t-$tree" exec python3 -B -I "$S/h/in_dir.py" "$T/$tree" cargo "$@"

#!/bin/bash
# rd.sh TREE OUTTAG INPUT...   builds Q/<TREE> in empty Q/t<TREE>, runs qan_rd_run on each input -> Q/rd/out_<OUTTAG>_<input-base>.tsv
Q=/private/tmp/qan-190b740; T=$1; G=$2; shift 2
export COAGENT_TOOLS=$Q/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=$Q/home TMPDIR=$Q/tmpd; . $Q/$T/scripts/env.sh; command -v cargo; rustc -Vv | head -1
export CARGO_TARGET_DIR=$Q/t$T
[ -e "$CARGO_TARGET_DIR" ] && echo "TARGET EXISTS (counts only if empty): $(ls $CARGO_TARGET_DIR | wc -l)"
for i in "$@"; do b=$(basename $i .hex)
  echo "=== RUN $T $b $(date '+%T')"
  QAN_RD_IN=$i QAN_RD_OUT=$Q/rd/out_${G}_$b.tsv cargo test --manifest-path $Q/$T/Cargo.toml -p coagent-audit --locked --offline --test qan_rd -- --exact qan_rd_run --nocapture 2>&1 
  echo "=== EXIT $T $b ${PIPESTATUS[0]} lines $(wc -l < $Q/rd/out_${G}_$b.tsv 2>/dev/null)"
done

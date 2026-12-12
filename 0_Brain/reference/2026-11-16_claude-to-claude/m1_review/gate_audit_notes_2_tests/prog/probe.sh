#!/bin/bash
# probe.sh <copy> <debug|release> : no-run build, then qan_rd_run on every input file
m=$1; . /private/tmp/qn2/prog/env.sh /private/tmp/qn2/$m /private/tmp/qn2/t$m
r=; [ "$2" = release ] && r=--release
M="--manifest-path /private/tmp/qn2/$m/Cargo.toml -p coagent-audit --locked --offline $r --test qan_rd"
cargo test $M --no-run; echo "STEP $m norun exit $?"; date
for f in items grid lits in_101; do
  QAN_RD_IN=/private/tmp/qn2/rd/$f.hex QAN_RD_OUT=/private/tmp/qn2/rd/out_${m}_$f.tsv cargo test $M -- --exact qan_rd_run --nocapture; echo "STEP $m $f exit $? load $(sysctl -n vm.loadavg)"; date
done

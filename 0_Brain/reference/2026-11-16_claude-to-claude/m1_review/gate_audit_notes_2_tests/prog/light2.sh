#!/bin/bash
# light: the same command with --no-run ran in this tree and target (rd_<m>.log)
m=$1; . /private/tmp/qn2/prog/env.sh /private/tmp/qn2/$m /private/tmp/qn2/t$m
QAN_RD_IN=/private/tmp/qn2/rd/items2.hex QAN_RD_OUT=/private/tmp/qn2/rd/out_${m}_items2.tsv cargo test --manifest-path /private/tmp/qn2/$m/Cargo.toml -p coagent-audit --locked --offline --release --test qan_rd -- --exact qan_rd_run --nocapture
echo "STEP $m items2 exit $?"; date

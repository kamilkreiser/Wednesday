#!/bin/bash
# QA-POLICY-B-R2: put the harness (zz_qpb.rs + the tree's adapter) into a tree. usage: prep.sh <tree> <adapter base|c7|head>
W=/private/tmp/claude-501/qpb2; N=$1; AD=$2
cp $W/h/zz_qpb.rs $W/$N/crates/coagent-policy/tests/zz_qpb.rs
mkdir -p $W/$N/crates/coagent-policy/tests/qpb_adapter
cp $W/h/adapter_$AD/mod.rs $W/$N/crates/coagent-policy/tests/qpb_adapter/mod.rs
cmp $W/h/zz_qpb.rs $W/$N/crates/coagent-policy/tests/zz_qpb.rs && echo "harness cmp-silent in $N"
git -C $W/$N status --short

#!/bin/bash
# QA-POLICY-C: place the harness and the tree's adapter in a tree (never in a tree whose whole suite runs). usage: place.sh <tree dir> <adapter name>
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qpc/81eead"; T=$1/crates/coagent-policy/tests
mkdir -p "$T/qpb_adapter"; cp "$W/h/zz_qpc.rs" "$T/zz_qpc.rs"; cp "$W/h/adapters/$2.rs" "$T/qpb_adapter/mod.rs"
cmp "$W/h/zz_qpc.rs" "$T/zz_qpc.rs" && cmp "$W/h/adapters/$2.rs" "$T/qpb_adapter/mod.rs" && echo "placed $2 in $1 (cmp silent)"

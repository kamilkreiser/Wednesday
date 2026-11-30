#!/bin/bash
# QA-GATE-BIND-B bd53c1: release harness runs (P6/P11/P12) then the mutants (P7/P8). Never cd.
. '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qgbb/bd53c1/env.sh'
R() { python3 -B "$QW/run.py" "$@"; }
L="$QW/logs"; O="$QW/out"; RUNS=/private/tmp/qgbb-bd53c1/runs
S1=708914680; S2=53030491
df -h /Volumes/Laptop-DEV /private/tmp | tail -2
rel() { # tree tag seeds...
  local t=$1 tag=$2; shift 2
  export CARGO_TARGET_DIR="$QB/t-rel-$tag"
  [ "$tag" = base ] && export CARGO_TARGET_DIR="$QB/t-rel"
  R "$QB/$t" "$L/rel_build_$tag.log" cargo build --workspace --bins --release --locked; echo "rel build $tag rc=$?"
  for s in "$@"; do R "$QB/$t" "$L/harness_$tag-$s.log" python3 -B -I "$QW/qgbbh.py" "$CARGO_TARGET_DIR/release" "$O/$tag-$s.json" $s $RUNS; echo "harness $tag $s rc=$?"; done
}
rel head head $S1 $S2
rel pla pla $S1
rel plb plb $S1
rel m7 m7 $S1
rel m9 m9 $S1
mut() { # tree tests...
  local t=$1; shift
  export CARGO_TARGET_DIR="$QB/t-mut-$t"
  df -h /Volumes/Laptop-DEV /private/tmp | tail -2
  R "$QB/$t" "$L/mut_build_$t.log" cargo build --workspace --bins --locked; echo "mut build $t rc=$?"
  for x in "$@"; do R "$QB/$t" "$L/mut_${t}_$x.log" cargo test --locked -p coagent-daemon --no-fail-fast --test $x; echo "mut $t $x rc=$?"; done
}
mut p7h qgbb_p7
mut m5 qgbb_p7 gbb_gate gb_call_bound
mut m1 gbb_gate
mut m2 gbb_gate
mut m3 gbb_gate
mut m4 gbb_gate gb_call_bound
mut m6 gbb_gate
mut m7 gbb_gate gb_call_bound
mut m8 p1p_taint_persists la_every_decision
mut m9 p1p_taint_persists la_every_decision
echo CHAIN3 DONE

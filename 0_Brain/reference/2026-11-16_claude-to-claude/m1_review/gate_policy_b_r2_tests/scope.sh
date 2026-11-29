#!/bin/bash
W=/private/tmp/claude-501/qpb2; R="git -C $W/repo"; B=5cab5e42df6cb3db05f3d38c7ba973beafd044b2; C=cd7b6fdd1a4b2de5937795b052a68d793146eb6d; H=8051c844fdd9c2df5838b3da83dda1e783d93410
echo "== names c7..head"; $R diff --name-only $C $H; echo "== control: base..c7 names count"; $R diff --name-only $B $C | wc -l
echo "== src blobs differing c7 vs head"; diff <($R ls-tree -r $C crates/coagent-policy/src) <($R ls-tree -r $H crates/coagent-policy/src); echo "entries at c7: $($R ls-tree -r $C crates/coagent-policy/src | wc -l)"
echo "== blob ids base c7 head"; for f in crates/coagent-policy/src/engine.rs Cargo.toml Cargo.lock rust-toolchain.toml; do echo "$f $($R rev-parse $B:$f) $($R rev-parse $C:$f) $($R rev-parse $H:$f)"; done
echo "== BACKLOG prefix"; $R show $C:BACKLOG.md > $W/logs/bl_c7; $R show $H:BACKLOG.md > $W/logs/bl_h; n=$(wc -c < $W/logs/bl_c7); cmp -n $n $W/logs/bl_c7 $W/logs/bl_h && echo "prefix ok ($n bytes of $(wc -c < $W/logs/bl_h))"
echo "== POLICY.md hunks"; $R diff --unified=0 $C $H -- docs/POLICY.md | grep '^@@'
echo "== bounds"; for s in $C $H; do $R show $s:crates/coagent-policy/src/action.rs | grep -n 'pub const MAX_FREE_PIECES\|pub const MAX_FREE_WORK'; done
echo "== Cargo.toml / red-controls changed lines"; $R diff $C $H -- crates/coagent-policy/Cargo.toml crates/coagent-policy/red-controls.sh | grep '^[+-][^+-]'
echo "== commits"; $R log --format='%H %P' $C..$H

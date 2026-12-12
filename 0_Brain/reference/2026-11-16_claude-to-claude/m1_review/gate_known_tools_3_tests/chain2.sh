#!/bin/bash
Q=/private/tmp/qk3n; G="bash $Q/bin/go.sh"
while kill -0 $(cat $Q/chain1.pid) 2>/dev/null; do sleep 10; done
for m in y2 z1 z2 z3; do
 i=in_fb; [ $m = z3 ] && i=in_lim
 c="cargo test --manifest-path $Q/${m}p/Cargo.toml --locked --offline -p coagent-policy --test qk3_probe"
 $G pr_${m}_build $Q/${m}p $Q/t${m}p "$c --no-run"
 bash $Q/bin/runp.sh $Q/o/$i.jsonl $Q/o/pr_$m.tsv pr_${m}_run $Q/${m}p $Q/t${m}p "$c -- --nocapture"
done
$G m_z3_t29t15 $Q/z3 $Q/tz3 "cargo test --manifest-path $Q/z3/Cargo.toml --locked --offline -p coagent-policy --no-fail-fast --test t29_free_text --test t15_addendum3"
mkdir $Q/c && git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files' archive 1fb59430a3971eb89b3d11d5f7149a6f7dd6201f | tar -x -C $Q/c
$G t2_red $Q/c $Q/tc "bash $Q/c/crates/coagent-policy/red-controls.sh" $Q/red-normal.log
$G t3_bins $Q/n $Q/tnd "cargo build --manifest-path $Q/n/Cargo.toml --locked --offline --workspace --bins"
$G t3_suite $Q/n $Q/tnd "cargo test --manifest-path $Q/n/Cargo.toml --locked --offline -p coagent-daemon --no-fail-fast"

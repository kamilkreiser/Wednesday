#!/bin/bash
Q=/private/tmp/qa-pr-f84b5f
run() { # name testargs...
  n=$1; shift
  while :; do c=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh 2>/dev/null); [[ "$c" =~ ^[0-9]+$ ]] && [ "$c" -lt 3 ] && break; echo "heavy=$c waiting" >> $Q/logs/pm_wait.log; sleep 120; done
  avail=$(df -g /private/tmp | awk 'NR==2{print $4}'); [ "$avail" -lt 8 ] && { echo "STOP Q-DISK $avail" >> $Q/logs/pm_wait.log; exit 9; }
  mkdir -p $Q/it$n
  $Q/w/cg.sh $Q/$n $Q/t$n $Q/logs/PM_$n.log CARGO_NET_OFFLINE=true COAGENT_TEST_SCRATCH=$Q/it$n COAGENT_TEST_MAKE_PLUGIN=1 -- test --manifest-path $Q/$n/apps/desktop/Cargo.toml --locked "$@" -- --test-threads=1 --nocapture
}
for p in p1 p2 p3 p4 p5; do run $p --test as_client_has_six_commands; done
run m1 --test pr_mac_equals_make_plugin
run m2 --test pr_mac_equals_make_plugin
run m3 --test pr_writes_confined
run m4 --test pr_refusals
run m5 --test pr_pc_mcp_only
run m6 --test pr_gate_dir_accepted
run m7 --lib
run m8 --test pr_launch_args
run m3x --test qa_pr_render --no-run
echo ALLDONE

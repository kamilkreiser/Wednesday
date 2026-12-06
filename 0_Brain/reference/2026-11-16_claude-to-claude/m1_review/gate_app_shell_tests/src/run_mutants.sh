#!/bin/bash
Q=/private/tmp/qa-as-b4011c
run() { n=$1; t=$2
  df -h /private/tmp /Volumes/Laptop-DEV | tail -2 | awk '{print "df", $4, $9}'
  python3 -B $Q/src/run.py --cwd $Q/m$n --log $Q/logs/M${n}_$t.log --env CARGO_TARGET_DIR=$Q/tm$n --env COAGENT_TEST_BIN_DIR=$Q/tr/debug --env COAGENT_TEST_SCRATCH=$Q/itm$n -- "cargo test --manifest-path apps/desktop/Cargo.toml --locked --test $t -- --test-threads=1 --nocapture"
}
run 1 as_client_has_six_commands; run 1 as_ipc_against_a_real_daemon
run 2 as_web_view_rules
run 3 as_web_view_rules
run 4 as_ipc_against_a_real_daemon
run 5 as_handler_list_is_closed
run 6 as_daemon_names_used; run 6 as_ipc_against_a_real_daemon
run 7 as_short_code_is_inert
run 8 as_short_code_is_inert

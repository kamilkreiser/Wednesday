#!/bin/bash
Q=/private/tmp/qkt-75805f2; L=$Q/rows/rows.txt
run() { # label feature target filter
  while :; do s=$(bash $Q/bin/slot.sh); echo "$1 $s" >> $Q/logs/slots.txt
    case "$s" in *SLOT-OK*FLOORS-OK*) break;; *FLOORS-FAIL*) echo FLOORS-FAIL >> $L; exit 3;; esac
    echo "$1 WAIT $(date +%T) $s" >> $L; sleep 280; done
  st=$(date +%s); echo "$1 START $(date +%T) slot: $s" >> $L
  ( cd /private/tmp/qkt-75805f2/c && HOME=$Q/home TMPDIR=$Q/tmpd COAGENT_TOOLS=$Q/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 CARGO_TARGET_DIR=$Q/tc COAGENT_TEST_TMP=$Q/tt-c CARGO_HOME=$Q/tools/cargo RUSTUP_HOME=$Q/tools/rustup PATH="$Q/tools/cargo/bin:$PATH" \
    bash -c 'if [ -n "$0" ]; then cargo test -p coagent-policy --offline --features "$0" --test "$1" -- $2; else cargo test -p coagent-policy --offline --test "$1" -- $2 --nocapture; fi; echo "STEP rc $?"' "$2" "$3" "$4" ) > $Q/rows/$1.log 2>&1
  echo "$1 END $(date +%T) secs $(( $(date +%s)-st )) $(grep -E 'STEP|^test result' $Q/rows/$1.log | tr '\n' ' ')" >> $L
}
run row_untaught red_own_peer_read_untaught t30_own_inbox_tools own_peer_reads_are_allowed_in_both_mode_views_for_a_bound_session
run row_below_t3 red_own_peer_read_below_t3 t30_own_inbox_tools own_peer_reads_ask_every_time_with_no_view
run row_strict_cmd red_own_peer_read_strict_on_command t30_own_inbox_tools a_command_field_makes_either_call_a_terminal_command
run row_glob red_grep_glob_unchecked t30_own_inbox_tools a_grep_glob_naming_a_credential_file_asks_on_the_red_card
for i in 1 2 3; do run ztiming_$i "" q01_gate_attacks z_timing; done
for i in 1 2 3; do run row_slow_$i red_decide_slow q01_gate_attacks z_timing; done
echo "ALL DONE $(date +%T)" >> $L

#!/bin/bash
Q=/private/tmp/qkt-75805f2; L=$Q/r3_times.txt
while :; do s=$(bash $Q/bin/slot.sh); echo "R11_r3 $s" >> $Q/logs/slots.txt
  case "$s" in *SLOT-OK*FLOORS-OK*) break;; *FLOORS-FAIL*) echo FLOORS-FAIL >> $L; exit 3;; esac
  echo "WAIT $(date +%T) $s" >> $L; sleep 280; done
echo "R11_r3 START $(date +%T) slot: $s" >> $L; st=$(date +%s)
( export COAGENT_TOOLS=$Q/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=$Q/home TMPDIR=$Q/tmpd COAGENT_TEST_TMP=$Q/tt-r3; . $Q/r3/scripts/env.sh; export CARGO_TARGET_DIR=$Q/tr3; command -v cargo; rustc -Vv
  cargo test --manifest-path $Q/r3/Cargo.toml -p coagent-policy --locked --offline --features red_own_peer_read_strict_on_command --test t30_own_inbox_tools -- a_command_field_makes_either_call_a_terminal_command; echo "STEP r3 exit $?" ) > $Q/r3.log 2>&1
echo "R11_r3 END $(date +%T) secs $(( $(date +%s)-st )) $(grep -E 'STEP|^test result' $Q/r3.log | tr '\n' ' ')" >> $L
while :; do s=$(bash $Q/bin/slot.sh); case "$s" in *SLOT-OK*FLOORS-OK*) break;; esac; echo "WAIT $(date +%T) $s" >> $L; sleep 280; done
echo "REPRO START $(date +%T) slot: $s" >> $L; st=$(date +%s)
bash -c '. /private/tmp/qkt-75805f2/bin/qenv.sh /private/tmp/qkt-75805f2/p1 /private/tmp/qkt-75805f2/tp1 tt-p1 >/dev/null; QKT_OUT=/private/tmp/qkt-75805f2/repro.tsv cargo test --manifest-path /private/tmp/qkt-75805f2/p1/Cargo.toml -p coagent-policy --locked --offline --test qkt_probe -q; grep -F "\"/.env\":p0:closed:noexcl:Console:none" /private/tmp/qkt-75805f2/repro.tsv' > $Q/repro.log 2>&1
echo "REPRO END $(date +%T) secs $(( $(date +%s)-st )) rc $?" >> $L; echo "R3 ALL DONE" >> $L

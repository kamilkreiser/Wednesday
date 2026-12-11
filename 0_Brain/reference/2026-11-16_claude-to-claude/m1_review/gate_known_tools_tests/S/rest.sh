#!/bin/bash
Q=/private/tmp/qkt-75805f2; L=$Q/rest_times.txt
until grep -q 'ALL DONE' $Q/rows/rows.txt 2>/dev/null; do sleep 30; done
slot() { while :; do s=$(bash $Q/bin/slot.sh); echo "$1 $s" >> $Q/logs/slots.txt
    case "$s" in *SLOT-OK*FLOORS-OK*) break;; *FLOORS-FAIL*) echo "FLOORS-FAIL $1" >> $L; exit 3;; esac
    echo "$1 WAIT $(date +%T) $s" >> $L; sleep 280; done; echo "$1 START $(date +%T) slot: $s" >> $L; }
envs() { export COAGENT_TOOLS=$Q/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=$Q/home TMPDIR=$Q/tmpd COAGENT_TEST_TMP=$Q/$2; . $Q/$1/scripts/env.sh; export CARGO_TARGET_DIR=$Q/$3; command -v cargo; rustc -Vv; }
daemon() { # tree target tt log
  slot "daemon_$1"; st=$(date +%s)
  ( envs $1 $3 $2
    cargo build --manifest-path $Q/$1/Cargo.toml --workspace --bins --locked --offline; echo "STEP bins exit $?"
    cargo test --manifest-path $Q/$1/Cargo.toml -p coagent-daemon --locked --offline --no-fail-fast; echo "STEP daemon exit $?" ) > $Q/$4 2>&1
  echo "daemon_$1 END $(date +%T) secs $(( $(date +%s)-st )) $(grep STEP $Q/$4 | tr '\n' ' ')" >> $L
  find $Q/tools/tmp -name '*.sock' 2>/dev/null | awk '{ if (length($0)>m) {m=length($0); p=$0} } END {print "longest sock", m, p}' >> $L
  echo "pgrep after daemon_$1: $(pgrep -fl '/private/tmp/qkt-75805f[2]/t[hd]' | grep -v t2_times | tr '\n' ';')" >> $L; }
daemon h thd tt-hd daemon_h.log
daemon d tdd tt-dd daemon_d.log
slot T1_h; st=$(date +%s)
( envs h tt-h th
  cargo fmt --manifest-path $Q/h/Cargo.toml --all --check; echo "STEP fmt exit $?"
  cargo clippy --manifest-path $Q/h/Cargo.toml -p coagent-policy --all-targets --locked --offline -- -D warnings; echo "STEP clippy exit $?"
  cargo test --manifest-path $Q/h/Cargo.toml -p coagent-policy --locked --offline -- --list > $Q/list_h.txt; echo "STEP list exit $?" ) > $Q/suite.log 2>&1
echo "T1_h END $(date +%T) secs $(( $(date +%s)-st )) $(grep STEP $Q/suite.log | tr '\n' ' ')" >> $L
slot T1_d; st=$(date +%s)
( envs d tt-d td
  cargo test --manifest-path $Q/d/Cargo.toml -p coagent-policy --locked --offline -- --list > $Q/list_d.txt; echo "STEP list exit $?" ) > $Q/suite_d.log 2>&1
echo "T1_d END $(date +%T) secs $(( $(date +%s)-st )) $(grep STEP $Q/suite_d.log | tr '\n' ' ')" >> $L
for r in "r1 tr1 red_own_peer_read_below_t3 own_peer_reads_ask_every_time_with_no_view" "r2 tr2 red_own_peer_read_strict_on_command a_command_field_makes_either_call_a_terminal_command"; do
  set -- $r; slot "R11_$1"; st=$(date +%s)
  ( envs $1 tt-$1 $2
    cargo test --manifest-path $Q/$1/Cargo.toml -p coagent-policy --locked --offline --features "$3" --test t30_own_inbox_tools -- $4; echo "STEP $1 exit $?" ) > $Q/$1.log 2>&1
  echo "R11_$1 END $(date +%T) secs $(( $(date +%s)-st )) $(grep -E 'STEP|^test result' $Q/$1.log | tr '\n' ' ')" >> $L
done
echo "REST ALL DONE $(date +%T)" >> $L

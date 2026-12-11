#!/bin/bash
Q=/private/tmp/qkt2-88fd7ba; L=$Q/o_runs.txt
slot(){ while :; do s=$(bash $Q/bin/slot.sh); echo "$1 SLOT $s" >> $L; case "$s" in *FLOORS-FAIL*) echo "$1 STOP Q-DISK" >> $L; exit 3;; *SLOT-OK*) return;; esac; echo "$1 WAIT $(date +%T)" >> $L; /usr/bin/python3 -B -c 'import time; time.sleep(280)'; done; }
b(){ slot "$1"; $Q/bin/ct.sh $Q/$1 $Q/$2 tt-$1 $Q/o_$1_bins.log build --manifest-path $Q/$1/Cargo.toml --workspace --bins --locked --offline; echo "$1 BINS $(grep -E '^(START|END|STEP)' $Q/o_$1_bins.log | tr '\n' ' ') daemon-compiling: $(grep -c "Compiling coagent-daemon v0.0.1 ($Q/$1/crates/coagent-daemon)" $Q/o_$1_bins.log)" >> $L; }
n(){ slot "$1"; $Q/bin/ct.sh $Q/$1 $Q/$2 tt-$1 $Q/o_$1_norun.log test --manifest-path $Q/$1/Cargo.toml -p coagent-daemon --locked --offline --test gb_call_bound --no-run; echo "$1 NORUN $(grep -E '^(START|END|STEP)' $Q/o_$1_norun.log | tr '\n' ' ') daemon-compiling: $(grep -c "Compiling coagent-daemon v0.0.1 ($Q/$1/crates/coagent-daemon)" $Q/o_$1_norun.log)" >> $L; }
b h0 th0d; b m tmd; n h thd; n h0 th0d; n m tmd; echo "O-BUILDS DONE $(date +%T)" >> $L

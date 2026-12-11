#!/bin/bash
Q=/private/tmp/qkt-75805f2; L=$Q/t2_times.txt
while :; do s=$(bash $Q/bin/slot.sh); echo "T2 $s" >> $Q/logs/slots.txt
  case "$s" in *SLOT-OK*FLOORS-OK*) break;; *FLOORS-FAIL*) echo "FLOORS-FAIL" >> $L; exit 3;; esac
  echo "T2 WAIT $(date +%T) $s" >> $L; sleep 280; done
echo "T2 slot: $s" >> $L
( cd /private/tmp/qkt-75805f2/c && HOME=/private/tmp/qkt-75805f2/home TMPDIR=/private/tmp/qkt-75805f2/tmpd COAGENT_TOOLS=/private/tmp/qkt-75805f2/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 CARGO_TARGET_DIR=/private/tmp/qkt-75805f2/tc RED_CONTROLS_LOG=/private/tmp/qkt-75805f2/red-normal.log COAGENT_TEST_TMP=/private/tmp/qkt-75805f2/tt-c CARGO_HOME=/private/tmp/qkt-75805f2/tools/cargo RUSTUP_HOME=/private/tmp/qkt-75805f2/tools/rustup PATH="/private/tmp/qkt-75805f2/tools/cargo/bin:$PATH" bash -c 'echo "command -v cargo: $(command -v cargo)"; rustc -Vv' ) > $Q/t2_env.txt 2>&1
shasum -a 256 $Q/c/Cargo.lock > $Q/t2_lock_before.txt
echo "T2 START $(date +%T)" >> $L
( cd /private/tmp/qkt-75805f2/c && HOME=/private/tmp/qkt-75805f2/home TMPDIR=/private/tmp/qkt-75805f2/tmpd COAGENT_TOOLS=/private/tmp/qkt-75805f2/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 CARGO_TARGET_DIR=/private/tmp/qkt-75805f2/tc RED_CONTROLS_LOG=/private/tmp/qkt-75805f2/red-normal.log COAGENT_TEST_TMP=/private/tmp/qkt-75805f2/tt-c CARGO_HOME=/private/tmp/qkt-75805f2/tools/cargo RUSTUP_HOME=/private/tmp/qkt-75805f2/tools/rustup PATH="/private/tmp/qkt-75805f2/tools/cargo/bin:$PATH" bash crates/coagent-policy/red-controls.sh ) > /private/tmp/qkt-75805f2/red.log 2>&1; echo "exit $?" >> $L
echo "T2 END $(date +%T)" >> $L
echo "lock cmp vs h: $(cmp $Q/c/Cargo.lock $Q/h/Cargo.lock && echo silent)" >> $L
echo "pgrep: $(pgrep -fl '/private/tmp/qkt-75805f[2]/t' | tr '\n' ';')" >> $L

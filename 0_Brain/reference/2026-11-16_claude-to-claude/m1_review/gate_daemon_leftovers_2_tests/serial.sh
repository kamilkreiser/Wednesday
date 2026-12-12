#!/bin/bash
# one runner, strictly serial
Q=/private/tmp/qdl2-58ef160; HV="bash $Q/work/hv3.sh"; J=$Q/work/joblog
tc() { echo "RUSTUP_TOOLCHAIN=1.100.0 $4 bash $Q/work/tc.sh $1 $2 $3"; }
DL='--test dl_saved_port --test dl_orphan --test dl_cert_line --test dl_end_status --test dl_confirming --test dl_reconnect'
BB='cargo build --manifest-path $T --workspace --bins --locked --offline; echo STEP bins exit $?'
for k in 2 3; do $HV light x1_test$k "$(tc $Q/x1 $Q/tx1 $Q/x1_run$k.log) 'cargo test --manifest-path \$T -p coagent-daemon --locked --offline --no-fail-fast $DL; echo STEP test exit \$?'"; done
for n in x9 y1 y2 y3; do ex=''; [ $n = x9 ] && ex='--test dn_cert'
  $HV heavy ${n}_bins "$(tc $Q/$n $Q/t$n $Q/$n.log) '$BB'"
  $HV heavy ${n}_test "$(tc $Q/$n $Q/t$n $Q/$n.log) 'cargo test --manifest-path \$T -p coagent-daemon --locked --offline --no-fail-fast $DL $ex; echo STEP test exit \$?'"
done
echo "M DONE" >> $J
shasum -a 256 $Q/c/Cargo.lock > $Q/work/clock.before
$HV heavy R1_red_subset "bash $Q/work/r1.sh"
shasum -a 256 $Q/c/Cargo.lock > $Q/work/clock.after; echo "R1 DONE" >> $J
for p in 'stop_leaves_relay dl_orphan' 'saved_port_once dl_saved_port' 'identity_line_every_attempt dl_cert_line'; do set -- $p
 $HV heavy R2_$1 "COAGENT_RED_DN=$1 RUSTUP_TOOLCHAIN=1.100.0 bash $Q/work/tc.sh $Q/h $Q/thr $Q/r2_$1.log 'cargo build --manifest-path \$T --workspace --bins --locked --offline; echo STEP bins exit \$?; cargo test --manifest-path \$T -p coagent-daemon --locked --offline --no-fail-fast --test $2; echo STEP test exit \$?'"
done; echo "R2 DONE" >> $J
bash $Q/work/ff.sh; echo "F DONE" >> $J
PY="HOME=$Q/home TMPDIR=$Q/tmpd /usr/bin/python3 -B $Q/probe"
for w in x8 item7 item1 item9; do $HV light P_h_$w "$PY/p.py $Q/th/debug J$w $w > $Q/pr/h_$w.log 2>&1"; done
for p in 'x8 x8' 'x7 item7' 'x1 item1' 'x9 item9'; do set -- $p; $HV light P_$1_$2 "$PY/p.py $Q/t$1/debug $1 $2 > $Q/pr/$1_$2.log 2>&1"; done
for k in 1 2; do $HV light P_tick_h$k "$PY/tick.py $Q/th/debug kh$k > $Q/pr/tick_h$k.log 2>&1"; $HV light P_tick_y1$k "$PY/tick.py $Q/ty1/debug ky$k > $Q/pr/tick_y1$k.log 2>&1"; done
echo "P DONE" >> $J
$HV heavy td_bins "$(tc $Q/d $Q/td $Q/td.log) '$BB'"
for x in h d; do $HV light A_raw_$x "$PY/endraw.py $Q/t$x/debug A$x > $Q/pr/endraw_$x.log 2>&1"; done
for x in h d; do k=light; [ $x = h ] && k=heavy
 $HV $k A_app_$x "COAGENT_TEST_BIN_DIR=$Q/t$x/debug COAGENT_TEST_SCRATCH=$Q/it RUSTUP_TOOLCHAIN=1.100.0 bash $Q/work/tc.sh $Q/h $Q/tapp $Q/app_$x.log 'cargo test --manifest-path $Q/h/apps/desktop/Cargo.toml --locked --offline --test as_ipc_against_a_real_daemon -- --test-threads=1; echo STEP app exit \$?'"
done
$HV heavy clippy_again "$(tc $Q/h $Q/tclip $Q/clippy2.log) 'cargo clippy --manifest-path \$T -p coagent-daemon --lib --locked --offline -- -D warnings; echo STEP clippy-lib exit \$?; cargo clippy --manifest-path \$T -p coagent-daemon --all-targets --locked --offline -- -D warnings; echo STEP clippy exit \$?'"
echo "ALL DONE" >> $J

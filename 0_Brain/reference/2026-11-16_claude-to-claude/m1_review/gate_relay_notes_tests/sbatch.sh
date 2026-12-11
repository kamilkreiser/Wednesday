. /private/tmp/qrn-82c0fc5/slot.sh
Q=/private/tmp/qrn-82c0fc5
until grep -q MBATCH-DONE $Q/slot.log; do sleep 15; done
run() { # name tree target tmpkind args...
  local name=$1 tree=$2 tgt=$3 kind=$4; shift 4
  ( . $Q/env.sh $tree $tgt $kind; date '+START %H:%M:%S'; cargo test --manifest-path $Q/$tree/Cargo.toml --locked --offline --no-fail-fast "$@"; echo "EXIT $?"; date '+END %H:%M:%S' ) > $Q/$name.log 2>&1
  leftovers "$name"; }
# (B)
slot B-db
for f in "-p coagent-relay --test rn_identity_blob" "-p coagent-relay --test rn_slow_reader" "-p coagent-cli --test rn_identity_notes"; do t=$(echo $f | awk '{print $4}'); run b_db_${t}_tmpd db tdb tmpd $f -- --nocapture; done
run b_db_rn_identity_notes_cs db tdb cs -p coagent-cli --test rn_identity_notes -- --nocapture
run b_db_rn_identity_blob_cs db tdb cs -p coagent-relay --test rn_identity_blob
slot B-db1; run b_db1 db1 tdb1 tmpd -p coagent-relay --test rn_identity_blob
slot B-db2; run b_db2_tmpd db2 tdb2 tmpd -p coagent-cli --test rn_identity_notes; run b_db2_cs db2 tdb2 cs -p coagent-cli --test rn_identity_notes
slot B-db3; run b_db3_tmpd db3 tdb3 tmpd -p coagent-cli --test rn_identity_notes; run b_db3_cs db3 tdb3 cs -p coagent-cli --test rn_identity_notes
# (R)
slot R-122; run r122_row r122 tr122 tmpd -p coagent-relay --test rn_slow_reader a_receiver_that_stops_reading -- --nocapture; run r122_file r122 tr122 tmpd -p coagent-relay --test rn_slow_reader -- --nocapture
slot R-123; run r123_row r123 tr123 tmpd -p coagent-relay --test rn_identity_blob
for n in 124 125 126; do
  case $n in 124) flt=a_leftover_that_cannot_be_removed; opp=leftover_temporary_files;; 125) flt=the_stdin_deadline_reports; opp=stdin_with_nothing_written;; 126) flt=an_unconfirmed_leftover; opp=a_start_in_another_letter_case;; esac
  slot R-$n
  for k in tmpd cs; do run r${n}_row_$k r$n tr$n $k -p coagent-cli --test rn_identity_notes $flt -- --nocapture; run r${n}_file_$k r$n tr$n $k -p coagent-cli --test rn_identity_notes -- --nocapture; done
  run r${n}_opp r$n tr$n tmpd -p coagent-cli $opp -- --nocapture
done
echo SBATCH-B-R-DONE >> $Q/slot.log
# (T1)
slot T1
date '+T1 start %H:%M:%S' > $Q/t1_times.txt
bash -c 'export COAGENT_TOOLS=/private/tmp/qrn-82c0fc5/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=/private/tmp/qrn-82c0fc5/home TMPDIR=/private/tmp/qrn-82c0fc5/tmpd; . /private/tmp/qrn-82c0fc5/h/scripts/env.sh; command -v cargo; rustc -Vv
export CARGO_TARGET_DIR=/private/tmp/qrn-82c0fc5/th
cargo fmt --manifest-path /private/tmp/qrn-82c0fc5/h/Cargo.toml --all --check; echo "STEP fmt exit $?"
cargo clippy --manifest-path /private/tmp/qrn-82c0fc5/h/Cargo.toml -p coagent-relay -p coagent-cli --all-targets --locked --offline -- -D warnings; echo "STEP clippy exit $?"
cargo test --manifest-path /private/tmp/qrn-82c0fc5/h/Cargo.toml -p coagent-relay -p coagent-cli --locked --offline --no-fail-fast -- --nocapture; echo "STEP relay-cli exit $?"
cargo test --manifest-path /private/tmp/qrn-82c0fc5/h/Cargo.toml -p coagent-relay -p coagent-cli --locked --offline -- --list > /private/tmp/qrn-82c0fc5/list_h.txt; echo "STEP list exit $?"' > $Q/suite.log 2>&1
date '+T1 end %H:%M:%S' >> $Q/t1_times.txt; leftovers T1
run suite_cs h th cs -p coagent-cli --test rn_identity_notes -- --nocapture
slot list-D
( . $Q/env.sh d td tmpd; cargo test --manifest-path $Q/d/Cargo.toml -p coagent-relay -p coagent-cli --locked --offline -- --list > $Q/list_d.txt 2> $Q/list_d.err; echo "EXIT $?" >> $Q/list_d.err ); leftovers list-D
echo SBATCH-T1-DONE >> $Q/slot.log
# (T1b)
for b in h:th:a1_h h2:th2:a1_h2; do IFS=: read tree tgt log <<< "$b"
  slot "T1b-$tree"; : > $Q/$log.log
  for i in $(seq 1 20); do
    echo "=== RUN $i start $(date '+%H:%M:%S') load $(sysctl -n vm.loadavg)" >> $Q/$log.log
    ( . $Q/env.sh $tree $tgt tmpd >/dev/null 2>&1; cargo test --manifest-path $Q/$tree/Cargo.toml -p coagent-relay --locked --offline --test rn_slow_reader -- --nocapture 2>&1; echo "EXIT $?" ) >> $Q/$log.log
  done; leftovers "T1b-$tree"
done
echo SBATCH-T1b-DONE >> $Q/slot.log
# (T2)
slot T2
shasum -a 256 $Q/c/Cargo.lock $Q/c/crates/coagent-relay/src/*.rs $Q/c/crates/coagent-cli/src/*.rs > $Q/t2_sha_before.txt
date '+T2 start %H:%M:%S' > $Q/t2_times.txt
( cd /private/tmp/qrn-82c0fc5/c && HOME=/private/tmp/qrn-82c0fc5/home TMPDIR=/private/tmp/qrn-82c0fc5/tmpd COAGENT_TOOLS=/private/tmp/qrn-82c0fc5/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 CARGO_TARGET_DIR=/private/tmp/qrn-82c0fc5/tc bash -c '. scripts/env.sh; command -v cargo; /usr/bin/python3 -B crates/coagent-relay/red-controls/run.py' ) > $Q/red.log 2>&1; echo "exit $?" >> $Q/red.log
date '+T2 end %H:%M:%S' >> $Q/t2_times.txt
shasum -a 256 $Q/c/Cargo.lock $Q/c/crates/coagent-relay/src/*.rs $Q/c/crates/coagent-cli/src/*.rs > $Q/t2_sha_after.txt; leftovers T2
echo SBATCH-DONE >> $Q/slot.log

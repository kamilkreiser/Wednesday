#!/bin/bash
# (R2): each lane red name by hand, whole test file, COAGENT_RED_DN for build and test; tree Q/h, target Q/thr
Q=/private/tmp/qdl-cf0e2be; mkdir -p $Q/r2; [ -e $Q/thr ] || mkdir $Q/thr
ROWS="stop_leaves_relay:dl_orphan end_pairing_field_dropped:dl_end_status end_already_field_dropped:dl_end_status restored_field_never_set:dl_end_status backoff_cap_ignored:dl_reconnect saved_port_once:dl_saved_port identity_line_every_attempt:dl_cert_line pairing_done_unproven:dl_confirming pairing_proof_not_latched:dl_confirming pin_mismatch_dropped:dn_cert identity_field_never_set:dn_cert identity_line_every_attempt:dn_cert"
$Q/bin/slot.sh R2 || exit 3
for r in $ROWS; do n=${r%%:*}; t=${r##*:}; log=$Q/r2/${n}__$t.log
  ( . $Q/bin/tc.sh $Q/h $Q/thr; export COAGENT_RED_DN=$n
    echo "== $n build $(date '+%T')"; cargo build --manifest-path $Q/h/Cargo.toml --workspace --bins --locked --offline 2>&1
    echo "== $n test $t $(date '+%T')"; cargo test --manifest-path $Q/h/Cargo.toml -p coagent-daemon --locked --offline --no-fail-fast --test $t 2>&1; echo "== end $(date '+%T')" ) > $log 2>&1
  printf '%s\t%s\t%s\t%s\n' $n $t "$(grep -E '^test result' $log | tail -1)" "$(grep -E '^test .* (ok|FAILED)$' $log | tr '\n' ' ')" >> $Q/r2/table.tsv
done
echo "R2 done $(date '+%T')" >> $Q/slot.log

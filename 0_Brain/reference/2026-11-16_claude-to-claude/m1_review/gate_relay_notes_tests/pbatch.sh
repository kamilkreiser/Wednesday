. /private/tmp/qrn-82c0fc5/slot.sh
Q=/private/tmp/qrn-82c0fc5
for t in p0 p1; do
  slot "P-$t-tmpd"
  ( . $Q/env.sh $t t$t tmpd; export QRN_MATCH_OUT=$Q/match_$t.txt; date '+START %H:%M:%S'; cargo test --manifest-path $Q/$t/Cargo.toml -p coagent-cli --locked --offline --test qrn_probe -- --nocapture --test-threads=1; echo "EXIT $?"; date '+END %H:%M:%S' ) > $Q/p_${t}_tmpd.log 2>&1
  leftovers "P-$t-tmpd"
  ( . $Q/env.sh $t t$t cs; unset QRN_MATCH_OUT; date '+START %H:%M:%S'; cargo test --manifest-path $Q/$t/Cargo.toml -p coagent-cli --locked --offline --test qrn_probe -- --nocapture --test-threads=1; echo "EXIT $?"; date '+END %H:%M:%S' ) > $Q/p_${t}_cs.log 2>&1
  leftovers "P-$t-cs"
done
echo PBATCH-DONE >> $Q/slot.log

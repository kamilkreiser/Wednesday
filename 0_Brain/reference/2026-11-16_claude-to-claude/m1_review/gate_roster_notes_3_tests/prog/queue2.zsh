. /private/tmp/r3qa/prog/env.zsh; . $Q/prog/slot.zsh
until /usr/bin/grep -q 'QUEUE1 DONE' "$S"; do sleep 5; done
for i in 1 2 3 4 5 6 7; do
  slot P_p${i}_build || exit; st "IN PROGRESS: probe p$i"
  cg P_p${i}_build $Q/p$i $Q/tp$i test "-p coagent-roster --locked --offline --test qa_rn3_probe --no-run"
  st "light run P_p$i: load $(sysctl -n vm.loadavg)"
  cg P_p$i $Q/p$i $Q/tp$i test "-p coagent-roster --locked --offline --test qa_rn3_probe --no-fail-fast -- --nocapture --test-threads=1"
done
A=rn_a_a_removed_devices_signing_key_under_a_fresh_noise_key_is_refused_at_the_starters_intake
F=rn_f_the_record_survives_the_later_versions_tried_and_a_reinvited_device_is_a_member
B=rn_b_a_removed_devices_noise_key_under_a_fresh_signing_key_is_refused_at_the_starters_intake
for x in "161 removed_keys_not_carried $A" "162 removed_keys_not_carried $F" "163 intake_removed_by_id_only $A" "164 intake_removed_by_id_only $B"; do
  set -- ${=x}; slot R_$1 || exit; st "IN PROGRESS: (R) by hand row :$1"
  RED=$2 cg R_$1 $Q/n $Q/tr-$1 test "--locked --offline -p coagent-roster --test rn_removed_keys -- --exact $3 --nocapture"
done
shasum -a 256 $Q/c/Cargo.lock > $Q/logs/red_lock.txt
slot red_whole || exit; st "IN PROGRESS: (R) WHOLE"
date '+%F %T %Z' > $Q/logs/red_whole.times
( cd /private/tmp/r3qa/c && HOME=/private/tmp/r3qa/home TMPDIR=/private/tmp/r3qa/tmpd COAGENT_TOOLS=/private/tmp/r3qa/tl CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 CARGO_TARGET_DIR=/private/tmp/r3qa/tc bash scripts/red-controls-roster.sh ) > $Q/logs/red_whole.log 2>&1; echo "exit $?" >> $Q/logs/red_whole.times
date '+%F %T %Z' >> $Q/logs/red_whole.times; shasum -a 256 $Q/c/Cargo.lock >> $Q/logs/red_lock.txt
st "RAN red_whole: $(tr '\n' ' ' < $Q/logs/red_whole.times)"; st "QUEUE2 DONE"

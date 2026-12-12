. /private/tmp/r3qa/prog/lib2.zsh
me=$$
( n=0; while kill -0 $me 2>/dev/null; do sleep 5; n=$((n+1)); if (( n % 180 == 0 )); then l=$(ls -t $Q/logs | head -n 1); st "check running; load $(load1); last log $l: $(tail -n 1 $Q/logs/$l | cut -c1-150)"; fi; done ) &
st "queue4 pid $me, its status loop pid $! (ends by itself with the queue)"
A=rn_a_a_removed_devices_signing_key_under_a_fresh_noise_key_is_refused_at_the_starters_intake
F=rn_f_the_record_survives_the_later_versions_tried_and_a_reinvited_device_is_a_member
B=rn_b_a_removed_devices_noise_key_under_a_fresh_signing_key_is_refused_at_the_starters_intake
for x in "162 removed_keys_not_carried $F" "163 intake_removed_by_id_only $A" "164 intake_removed_by_id_only $B"; do
  set -- ${=x}; [ -e $Q/tr-$1 ] && { st "target tr-$1 exists: not run"; exit 1; }
  slot R_$1 || exit; RED=$2 cg R_$1 $Q/n $Q/tr-$1 test "--locked --offline -p coagent-roster --test rn_removed_keys -- --exact $3 --nocapture"
done
slot red_whole || exit
{ date '+%F %T %Z'; shasum -a 256 /private/tmp/r3qa/c/Cargo.lock
( cd /private/tmp/r3qa/c && HOME=/private/tmp/r3qa/home TMPDIR=/private/tmp/r3qa/tmpd COAGENT_TOOLS=/private/tmp/r3qa/tl CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 CARGO_TARGET_DIR=/private/tmp/r3qa/tc bash scripts/red-controls-roster.sh ) 2>&1; x=$?
shasum -a 256 /private/tmp/r3qa/c/Cargo.lock; echo "exit=$x"; date '+%F %T %Z'; } > $Q/logs/red_whole.log 2>&1
st "RAN red_whole: $(/usr/bin/grep '^exit=' $Q/logs/red_whole.log), start $(head -n 1 $Q/logs/red_whole.log), end $(tail -n 1 $Q/logs/red_whole.log)"; left red_whole
lsr() { { date '+%F %T %Z'; git -C "$r" ls-remote origin refs/heads/main refs/heads/audit-notes; echo "exit=$?"; date '+%F %T %Z'; } > $Q/logs/G_refs.log 2>&1; }
lsr; /usr/bin/grep -q '^exit=0' $Q/logs/G_refs.log || { mv $Q/logs/G_refs.log $Q/logs/G_refs_first.log; lsr; }
st "(G) refs: $(tr '\n' ' ' < $Q/logs/G_refs.log)"
MG=$(/usr/bin/sed -n 's#[[:space:]]refs/heads/main$##p' $Q/logs/G_refs.log); ANG=$(/usr/bin/sed -n 's#[[:space:]]refs/heads/audit-notes$##p' $Q/logs/G_refs.log)
{ date '+%F %T %Z'; /usr/bin/python3 -B $Q/prog/G.py A $MG; echo "exit=$?"; date '+%F %T %Z'; } > $Q/logs/G_A.log 2>&1
st "(G) tree A join: $(/usr/bin/grep -e '^exit' -e '^conflicted ' -e 'result lines' -e 'dependant changed' $Q/logs/G_A.log | tr '\n' ' ')"
if /usr/bin/grep -q '^exit=0' $Q/logs/G_A.log; then
  slot GA_build || exit; cg GA_build $Q/ga $Q/tga test "-p coagent-roster -p coagent-proto -p coagent-crypto --locked --offline --no-run"
  slot GA_suite || exit; cg GA_suite $Q/ga $Q/tga test "-p coagent-roster -p coagent-proto -p coagent-crypto --locked --offline --no-fail-fast"
  slot GA_bins || exit; cg GA_bins $Q/ga $Q/tga build "--workspace --bins --locked --offline"
  for c in $(/usr/bin/sed -n 's/^dependant changed by the other side: //p' $Q/logs/G_A.log); do slot GA_$c || exit; cg GA_$c $Q/ga $Q/tga test "-p $c --locked --offline --no-fail-fast"; done
fi
{ date '+%F %T %Z'; /usr/bin/python3 -B $Q/prog/G.py B $ANG; echo "exit=$?"; date '+%F %T %Z'; } > $Q/logs/G_B.log 2>&1
st "(G) tree B join: $(/usr/bin/grep -e '^exit' -e '^conflicted ' -e 'result lines' $Q/logs/G_B.log | tr '\n' ' ')"
if /usr/bin/grep -q '^exit=0' $Q/logs/G_B.log; then slot GB_tests || exit; cg GB_tests $Q/gj $Q/tgb test "-p coagent-roster -p coagent-audit --locked --offline --no-fail-fast"; fi
slot M_yp || exit; cg M_yp $Q/yp $Q/typ test "-p coagent-roster --locked --offline --no-fail-fast -- --nocapture"
st "QUEUE4 DONE"

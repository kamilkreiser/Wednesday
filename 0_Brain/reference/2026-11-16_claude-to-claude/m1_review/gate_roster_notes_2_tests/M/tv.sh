. /private/tmp/qrn2-7c16ef9/b.sh /private/tmp/qrn2-7c16ef9/n; export CARGO_TARGET_DIR=/private/tmp/qrn2-7c16ef9/tv-$RN; ls -d $CARGO_TARGET_DIR
MP=/private/tmp/qrn2-7c16ef9/n/Cargo.toml; T=rn_h_one_version_removing_two_devices_records_both_at_the_three_deciders
COAGENT_RED_ROSTER=$RN cargo test --manifest-path $MP -p coagent-roster --locked --offline --test rn_removed_keys --no-run; echo "STEP build exit $?"
echo "light: load $(sysctl -n vm.loadavg)"
COAGENT_RED_ROSTER=$RN cargo test --manifest-path $MP -p coagent-roster --locked --offline --test rn_removed_keys -- --exact $T --nocapture; echo "STEP run exit $?"

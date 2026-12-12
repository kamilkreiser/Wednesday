. /private/tmp/qrn2-7c16ef9/b.sh /private/tmp/qrn2-7c16ef9/$PN
export CARGO_TARGET_DIR=/private/tmp/qrn2-7c16ef9/t$PN; ls -d $CARGO_TARGET_DIR
MP=/private/tmp/qrn2-7c16ef9/$PN/Cargo.toml
cargo test --manifest-path $MP -p coagent-roster --locked --offline --test qa_rn2_probe --no-run; echo "STEP build exit $?"
echo "light: load $(sysctl -n vm.loadavg)"
cargo test --manifest-path $MP -p coagent-roster --locked --offline --test qa_rn2_probe --no-fail-fast -- --nocapture --test-threads=1; echo "STEP probe exit $?"

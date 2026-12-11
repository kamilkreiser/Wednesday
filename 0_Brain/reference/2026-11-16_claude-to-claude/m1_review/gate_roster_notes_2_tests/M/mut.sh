. /private/tmp/qrn2-7c16ef9/b.sh /private/tmp/qrn2-7c16ef9/$MU
export CARGO_TARGET_DIR=/private/tmp/qrn2-7c16ef9/t$MU; ls -d $CARGO_TARGET_DIR
cargo test --manifest-path /private/tmp/qrn2-7c16ef9/$MU/Cargo.toml -p coagent-roster --locked --offline --no-fail-fast -- --nocapture; echo "STEP $MU exit $?"

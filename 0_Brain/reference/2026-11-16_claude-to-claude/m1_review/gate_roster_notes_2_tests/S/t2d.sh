. /private/tmp/qrn2-7c16ef9/b.sh /private/tmp/qrn2-7c16ef9/n
export CARGO_TARGET_DIR=/private/tmp/qrn2-7c16ef9/tnd; MP=/private/tmp/qrn2-7c16ef9/n/Cargo.toml
cargo test --manifest-path $MP -p coagent-daemon --locked --offline --no-fail-fast; echo "STEP daemon exit $?"

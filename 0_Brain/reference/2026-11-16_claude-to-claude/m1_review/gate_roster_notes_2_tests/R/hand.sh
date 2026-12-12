. /private/tmp/qrn2-7c16ef9/b.sh /private/tmp/qrn2-7c16ef9/n
export CARGO_TARGET_DIR=/private/tmp/qrn2-7c16ef9/$TD; ls -d $CARGO_TARGET_DIR
COAGENT_RED_ROSTER=$RN cargo test --manifest-path /private/tmp/qrn2-7c16ef9/n/Cargo.toml --locked --offline -p coagent-roster --test rn_removed_keys -- --exact $RT --nocapture; echo "STEP row exit $?"

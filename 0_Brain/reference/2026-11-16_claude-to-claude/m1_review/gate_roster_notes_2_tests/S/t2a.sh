. /private/tmp/qrn2-7c16ef9/b.sh /private/tmp/qrn2-7c16ef9/n; env | /usr/bin/grep -c '^COAGENT_RED'
export CARGO_TARGET_DIR=/private/tmp/qrn2-7c16ef9/tnd; ls -d $CARGO_TARGET_DIR; MP=/private/tmp/qrn2-7c16ef9/n/Cargo.toml
cargo build --manifest-path $MP --workspace --bins --locked --offline; echo "STEP bins exit $?"; date
cargo test --manifest-path $MP -p coagent-audit -p coagent-audit-host --locked --offline --no-fail-fast; echo "STEP audit exit $?"

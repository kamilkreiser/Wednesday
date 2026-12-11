. /private/tmp/qrn2-7c16ef9/b.sh /private/tmp/qrn2-7c16ef9/n
env | /usr/bin/grep -c '^COAGENT_RED'
export CARGO_TARGET_DIR=/private/tmp/qrn2-7c16ef9/tn
MP=/private/tmp/qrn2-7c16ef9/n/Cargo.toml
cargo fmt --manifest-path $MP --all --check; echo "STEP fmt exit $?"
cargo clippy --manifest-path $MP -p coagent-roster -p coagent-proto --all-targets --locked --offline -- -D warnings; echo "STEP clippy exit $?"
cargo test --manifest-path $MP -p coagent-roster -p coagent-proto -p coagent-crypto --locked --offline --no-fail-fast -- --nocapture; echo "STEP suite exit $?"
cargo test --manifest-path $MP -p coagent-roster -p coagent-proto --locked --offline -- --list > /private/tmp/qrn2-7c16ef9/list_n.txt; echo "STEP list exit $?"

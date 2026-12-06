set -x
export CARGO_TARGET_DIR=/private/tmp/qa-s4-2bd51c/th
cargo build --manifest-path apps/desktop/Cargo.toml --locked; echo "STEP build exit $?"
cargo fmt --manifest-path apps/desktop/Cargo.toml --all --check; echo "STEP fmt exit $?"
cargo clippy --manifest-path apps/desktop/Cargo.toml --all-targets --locked -- -D warnings; echo "STEP clippy exit $?"
COAGENT_TEST_BIN_DIR=/private/tmp/qa-s4-2bd51c/tr/debug COAGENT_TEST_SCRATCH=/private/tmp/qa-s4-2bd51c/it cargo test --manifest-path apps/desktop/Cargo.toml --locked -- --test-threads=1 --nocapture; echo "STEP test exit $?"
COAGENT_TEST_BIN_DIR=/private/tmp/qa-s4-2bd51c/tr/debug COAGENT_TEST_SCRATCH=/private/tmp/qa-s4-2bd51c/it cargo test --manifest-path apps/desktop/Cargo.toml --locked -- --list > /private/tmp/qa-s4-2bd51c/logs/T_list.txt 2>&1; echo "STEP list exit $?"

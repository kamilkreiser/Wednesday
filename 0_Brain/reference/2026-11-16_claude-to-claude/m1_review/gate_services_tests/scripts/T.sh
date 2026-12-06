set -x
export CARGO_TARGET_DIR=/private/tmp/qa-sv-4d3cea/th
cargo build --manifest-path apps/desktop/Cargo.toml --locked; echo "STEP build exit $?"
cargo fmt --manifest-path apps/desktop/Cargo.toml --all --check; echo "STEP fmt exit $?"
cargo clippy --manifest-path apps/desktop/Cargo.toml --all-targets --locked -- -D warnings; echo "STEP clippy exit $?"
COAGENT_TEST_BIN_DIR=/private/tmp/qa-sv-4d3cea/tr/debug COAGENT_TEST_SCRATCH=/private/tmp/qa-sv-4d3cea/it cargo test --manifest-path apps/desktop/Cargo.toml --locked -- --test-threads=1 --nocapture; echo "STEP test exit $?"
for t in aarch64-apple-darwin x86_64-apple-darwin x86_64-pc-windows-msvc aarch64-pc-windows-msvc; do cargo deny --manifest-path apps/desktop/Cargo.toml -t "$t" check licenses; echo "STEP deny $t exit $?"; done

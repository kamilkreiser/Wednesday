set -x
export CARGO_TARGET_DIR=/private/tmp/qa-s5-184b8b/th
cargo build --manifest-path apps/desktop/Cargo.toml --locked; echo "STEP build exit $?"
cargo fmt --manifest-path apps/desktop/Cargo.toml --all --check; echo "STEP fmt exit $?"
cargo clippy --manifest-path apps/desktop/Cargo.toml --all-targets --locked -- -D warnings; echo "STEP clippy exit $?"
COAGENT_TEST_BIN_DIR=/private/tmp/qa-s5-184b8b/tr/debug COAGENT_TEST_SCRATCH=/private/tmp/qa-s5-184b8b/it cargo test --manifest-path apps/desktop/Cargo.toml --locked -- --test-threads=1 --nocapture; echo "STEP test exit $?"
COAGENT_TEST_BIN_DIR=/private/tmp/qa-s5-184b8b/tr/debug COAGENT_TEST_SCRATCH=/private/tmp/qa-s5-184b8b/it cargo test --manifest-path apps/desktop/Cargo.toml --locked -- --list > /private/tmp/qa-s5-184b8b/logs/T_list.txt 2>&1; echo "STEP list exit $?"
for t in aarch64-apple-darwin x86_64-apple-darwin x86_64-pc-windows-msvc aarch64-pc-windows-msvc; do cargo deny --manifest-path apps/desktop/Cargo.toml -t "$t" check licenses; echo "STEP deny $t exit $?"; done

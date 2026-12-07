set -x
export CARGO_TARGET_DIR=/private/tmp/qa-s6-71d272/th
cargo build --manifest-path apps/desktop/Cargo.toml --locked; echo "STEP build exit $?"
cargo fmt --manifest-path apps/desktop/Cargo.toml --all --check; echo "STEP fmt exit $?"
cargo clippy --manifest-path apps/desktop/Cargo.toml --all-targets --locked -- -D warnings; echo "STEP clippy exit $?"
COAGENT_TEST_BIN_DIR=/private/tmp/qa-s6-71d272/tr/debug COAGENT_TEST_SCRATCH=/private/tmp/qa-s6-71d272/it cargo test --manifest-path apps/desktop/Cargo.toml --locked -- --test-threads=1 --nocapture; echo "STEP test exit $?"
COAGENT_TEST_BIN_DIR=/private/tmp/qa-s6-71d272/tr/debug COAGENT_TEST_SCRATCH=/private/tmp/qa-s6-71d272/it cargo test --manifest-path apps/desktop/Cargo.toml --locked -- --list > /private/tmp/qa-s6-71d272/logs/T_list.txt 2>&1; echo "STEP list exit $?"
for t in aarch64-apple-darwin x86_64-apple-darwin x86_64-pc-windows-msvc aarch64-pc-windows-msvc; do cargo deny --manifest-path apps/desktop/Cargo.toml -t "$t" check licenses; echo "STEP deny $t exit $?"; done

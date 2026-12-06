. scripts/env.sh
export RUSTUP_TOOLCHAIN=1.100.0 CARGO_TARGET_DIR=/private/tmp/qa-as-b4011c/readme/app
cargo build  --manifest-path apps/desktop/Cargo.toml --locked
cargo fmt    --manifest-path apps/desktop/Cargo.toml --all --check
cargo clippy --manifest-path apps/desktop/Cargo.toml --all-targets --locked -- -D warnings
# The integration tests need the root workspace's coagentd and coagent:
CARGO_TARGET_DIR=/private/tmp/qa-as-b4011c/readme/root cargo build --manifest-path Cargo.toml --locked -p coagent-daemon -p coagent-cli --bins
COAGENT_TEST_BIN_DIR=/private/tmp/qa-as-b4011c/readme/root/debug COAGENT_TEST_SCRATCH=/private/tmp/qa-as-b4011c/readme/it \
  cargo test --manifest-path apps/desktop/Cargo.toml --locked -- --test-threads=1
# Licences, for the two systems the app is built for (one target per run):
for t in aarch64-apple-darwin x86_64-apple-darwin x86_64-pc-windows-msvc aarch64-pc-windows-msvc; do
  cargo deny --manifest-path apps/desktop/Cargo.toml -t "$t" check licenses
done

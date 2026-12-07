. scripts/env.sh
export RUSTUP_TOOLCHAIN=1.100.0 CARGO_TARGET_DIR=/private/tmp/ql3-2f27833/rd/app
cargo build  --manifest-path apps/desktop/Cargo.toml --locked
cargo fmt    --manifest-path apps/desktop/Cargo.toml --all --check
cargo clippy --manifest-path apps/desktop/Cargo.toml --all-targets --locked -- -D warnings
# The integration tests need the root workspace's coagentd and coagent:
CARGO_TARGET_DIR=/private/tmp/ql3-2f27833/rd/root cargo build --manifest-path Cargo.toml --locked -p coagent-daemon -p coagent-cli --bins
COAGENT_TEST_BIN_DIR=/private/tmp/ql3-2f27833/rd/root/debug COAGENT_TEST_SCRATCH=/private/tmp/ql3-2f27833/rd/it \
  cargo test --manifest-path apps/desktop/Cargo.toml --locked -- --test-threads=1

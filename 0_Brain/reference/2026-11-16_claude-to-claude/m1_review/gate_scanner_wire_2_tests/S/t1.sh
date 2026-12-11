export COAGENT_TOOLS=/private/tmp/qsw2-a02ebe7/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=/private/tmp/qsw2-a02ebe7/home TMPDIR=/private/tmp/qsw2-a02ebe7/tmpd; . /private/tmp/qsw2-a02ebe7/h/scripts/env.sh; command -v cargo; rustc --version
export CARGO_TARGET_DIR=/private/tmp/qsw2-a02ebe7/th
cargo fmt --manifest-path /private/tmp/qsw2-a02ebe7/h/Cargo.toml --all --check; echo "STEP fmt exit $?"
cargo clippy --manifest-path /private/tmp/qsw2-a02ebe7/h/Cargo.toml -p coagent-daemon -p coagent-mcp --all-targets --locked --offline -- -D warnings; echo "STEP clippy exit $?"
cargo build --manifest-path /private/tmp/qsw2-a02ebe7/h/Cargo.toml --workspace --bins --locked --offline; echo "STEP bins exit $?"
cargo test --manifest-path /private/tmp/qsw2-a02ebe7/h/Cargo.toml -p coagent-mcp -p coagent-scanner -p coagent-hook --locked --offline --no-fail-fast; echo "STEP others exit $?"
cargo test --manifest-path /private/tmp/qsw2-a02ebe7/h/Cargo.toml -p coagent-daemon --locked --offline -- --list > /private/tmp/qsw2-a02ebe7/list_h.txt; echo "STEP list exit $?"

date
export COAGENT_TOOLS=/private/tmp/qn2/tl CARGO_NET_OFFLINE=true HOME=/private/tmp/qn2/home TMPDIR=/private/tmp/qn2/tmpd
. /private/tmp/qn2/n/scripts/env.sh
command -v cargo; rustc --version; echo "TC $RUSTUP_TOOLCHAIN"
export CARGO_TARGET_DIR=/private/tmp/qn2/tn
cargo build --manifest-path /private/tmp/qn2/n/Cargo.toml --workspace --bins --locked --offline; echo "STEP bins exit $?"
cargo test --manifest-path /private/tmp/qn2/n/Cargo.toml -p coagent-audit -p coagent-audit-host --locked --offline --no-run; echo "STEP norun exit $?"
date

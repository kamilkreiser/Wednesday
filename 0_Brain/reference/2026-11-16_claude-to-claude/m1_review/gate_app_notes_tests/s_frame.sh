# usage: RUSTUP_TOOLCHAIN=1.100.0 bash frame.sh <tree> <app target> <root target|-> <bin dir> <scratch> <step> [args...]
# steps: buildapp buildroot fmt clippy test <cargo-test args...>
export COAGENT_TOOLS=/private/tmp/qapn-6c2db79/tools CARGO_NET_OFFLINE=true HOME=/private/tmp/qapn-6c2db79/home TMPDIR=/private/tmp/qapn-6c2db79/tmpd
TREE="$1"; TAPP="$2"; TROOT="$3"; BIN="$4"; SCR="$5"; shift 5
export CARGO_TARGET_DIR="$TAPP"
. "$TREE/scripts/env.sh"
echo "START $(date) RUSTUP_TOOLCHAIN=$RUSTUP_TOOLCHAIN tree=$TREE target=$TAPP"
command -v cargo
rustc --version
export COAGENT_TEST_BIN_DIR="$BIN" COAGENT_TEST_SCRATCH="$SCR" COAGENT_TEST_NODE=/opt/homebrew/bin/node
APP="$TREE/apps/desktop/Cargo.toml"
for s in $1; do
  echo "STEP $s begins $(date)"
  case "$s" in
    buildapp) cargo build --manifest-path "$APP" --locked --offline; r=$? ;;
    buildroot) CARGO_TARGET_DIR="$TROOT" cargo build --manifest-path "$TREE/Cargo.toml" --locked --offline -p coagent-daemon -p coagent-cli --bins; r=$? ;;
    fmt) cargo fmt --manifest-path "$APP" --all --check; r=$? ;;
    clippy) cargo clippy --manifest-path "$APP" --all-targets --locked --offline -- -D warnings; r=$? ;;
    clippyother) cargo clippy --manifest-path "$APP" --all-targets --locked --offline -- -W warnings; r=$? ;;
    clippyv) cargo clippy -v --manifest-path "$APP" --all-targets --locked --offline -- -D warnings; r=$? ;;
    test) shift; cargo test --manifest-path "$APP" --locked --offline "$@"; r=$? ;;
  esac
  echo "STEP $s exit $r $(date)"
done
echo "END $(date)"

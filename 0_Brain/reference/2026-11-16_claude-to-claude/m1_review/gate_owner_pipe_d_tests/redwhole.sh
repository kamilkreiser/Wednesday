# the red script whole, once, in Q/c
date; shasum -a 256 /private/tmp/qop/c/Cargo.lock
export CARGO_TARGET_DIR=/private/tmp/qop/tc
[ -e "$CARGO_TARGET_DIR" ] && echo "target exists before the run" || echo "target new"
( cd /private/tmp/qop/c && . scripts/env.sh && command -v cargo && rustc --version && echo "TC $RUSTUP_TOOLCHAIN" && echo "target $CARGO_TARGET_DIR" && bash scripts/red-controls-daemon.sh; echo "script exit $?" )
shasum -a 256 /private/tmp/qop/c/Cargo.lock; date

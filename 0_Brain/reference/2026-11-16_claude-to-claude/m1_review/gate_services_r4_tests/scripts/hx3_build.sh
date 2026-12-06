export CARGO_TARGET_DIR=/private/tmp/qa-s4-2bd51c/th3x
cargo test --manifest-path apps/desktop/Cargo.toml --locked --test qa_sv_run --no-run 2>&1

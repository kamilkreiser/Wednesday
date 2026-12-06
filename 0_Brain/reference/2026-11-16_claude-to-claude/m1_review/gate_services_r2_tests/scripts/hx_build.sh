export CARGO_TARGET_DIR=/private/tmp/qa-s2-f3efdf/thx
cargo test --manifest-path apps/desktop/Cargo.toml --locked --test qa_sv_run --no-run 2>&1

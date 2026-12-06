export CARGO_TARGET_DIR=/private/tmp/qa-sv-4d3cea/thx
cargo test --manifest-path apps/desktop/Cargo.toml --locked --test qa_sv_run --no-run 2>&1

#!/bin/bash
Q=/private/tmp/qa-as-b4011c
python3 -B $Q/src/run.py --cwd $Q/h --log $Q/logs/T2_fmt.log --env CARGO_TARGET_DIR=$Q/th -- 'cargo fmt --manifest-path apps/desktop/Cargo.toml --all --check'
python3 -B $Q/src/run.py --cwd $Q/h --log $Q/logs/T3_clippy.log --env CARGO_TARGET_DIR=$Q/th -- 'cargo clippy --manifest-path apps/desktop/Cargo.toml --all-targets --locked -- -D warnings'
python3 -B $Q/src/run.py --cwd $Q/h --log $Q/logs/T4_list.log --env CARGO_TARGET_DIR=$Q/th -- 'cargo test --manifest-path apps/desktop/Cargo.toml --locked -- --list'
python3 -B $Q/src/run.py --cwd $Q/h --log $Q/logs/T5_test.log --env CARGO_TARGET_DIR=$Q/th --env COAGENT_TEST_BIN_DIR=$Q/tr/debug --env COAGENT_TEST_SCRATCH=$Q/it -- 'cargo test --manifest-path apps/desktop/Cargo.toml --locked -- --test-threads=1 --nocapture'

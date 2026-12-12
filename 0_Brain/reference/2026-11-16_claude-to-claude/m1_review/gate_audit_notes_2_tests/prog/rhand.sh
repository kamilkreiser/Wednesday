#!/bin/bash
. /private/tmp/qn2/prog/env.sh /private/tmp/qn2/n /private/tmp/qn2/thr
export COAGENT_AUDIT_RED=name_pass_substring
cargo test --manifest-path /private/tmp/qn2/n/Cargo.toml -p coagent-audit --locked --offline --no-fail-fast --test aun_redact_table -- --nocapture; echo "STEP rhand exit $?"; date

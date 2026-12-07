#!/bin/bash
# mx.sh <n>: copy Q/m<n> to Q/m<n>x, add the harness file only, build in its own empty target Q/tm<n>x
Q=/private/tmp/ql2-68cd610; n=$1; S=$Q/m$n; D=$Q/m${n}x; T=$Q/tm${n}x
[ -e $D ] && { echo "exists $D"; exit 1; }; [ -e $T ] && { echo "exists $T"; exit 1; }
/bin/cp -Rp $S $D && /bin/cp $Q/scripts/qa_ln_run.rs $D/apps/desktop/src-tauri/tests/qa_ln_run.rs
diff -r $S $D 2>&1 | grep -v 'Directory loop'
bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh
export CARGO_TARGET_DIR=$T COAGENT_TOOLS=$Q/tools RUSTUP_TOOLCHAIN=1.100.0 TMPDIR=$Q/tools/tmp
. $D/scripts/env.sh
t0=$(date +%s); cargo test --manifest-path $D/apps/desktop/src-tauri/Cargo.toml --locked --test qa_ln_run --no-run > $Q/logs/build_m${n}x.log 2>&1; e=$?
grep -E 'Compiling coagent-app|Executable' $Q/logs/build_m${n}x.log; echo "STEP build_m${n}x exit $e secs $(( $(date +%s)-t0 ))"

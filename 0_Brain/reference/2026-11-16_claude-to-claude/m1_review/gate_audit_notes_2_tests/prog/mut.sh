#!/bin/bash
# mut.sh <copy> : the brief's (M) command. mut.sh <copy> whole : the crate suite. Same target.
m=$1; . /private/tmp/qn2/prog/env.sh /private/tmp/qn2/$m /private/tmp/qn2/t$m
[ "$2" = whole ] || { [ -e "$CARGO_TARGET_DIR" ] && echo "TARGET EXISTS" || echo "TARGET EMPTY"; }
M="--manifest-path /private/tmp/qn2/$m/Cargo.toml -p coagent-audit --locked --offline --no-fail-fast"
if [ "$2" = whole ]; then cargo test $M
else cargo test $M --test aun_redact_table --test aun_fork --test aun_flag_wrappers --test gate --test gate_r2 --test redaction --test gate_r5 --test fix_notes_pinned --test receive -- --nocapture; fi
echo "STEP $m $2 exit $?"; date

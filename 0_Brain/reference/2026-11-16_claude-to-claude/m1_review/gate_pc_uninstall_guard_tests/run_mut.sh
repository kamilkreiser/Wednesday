#!/bin/bash
# usage: run_mut.sh <id> <hk|dm>   — lean, own empty target Q/k<id>T
Q=/private/tmp/qg-c8c078; id=$1; kind=$2; c=$Q/k$id; T=$Q/k${id}T; L=$Q/logs/mut_$id.log
{ date; df -g /private/tmp /Volumes/Laptop-DEV; bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh; } > $Q/logs/mut_$id.disk 2>&1
[ -e "$T" ] && { echo "target exists: $T"; exit 9; }
if [ "$kind" = hk ]; then CMD="cargo test --locked --manifest-path \"$c/apps/desktop/Cargo.toml\" --test pk_nsis_hooks -- --nocapture"
else CMD="cargo test --locked --no-fail-fast -p coagent-daemon --manifest-path \"$c/Cargo.toml\" --test redirect_check --test dn_help"; fi
date > $L.start
env -i HOME="$Q/home" TMPDIR="$Q/tmp" PATH=/usr/bin:/bin:/usr/sbin:/sbin COAGENT_TOOLS="$Q/tools" RUSTUP_TOOLCHAIN=1.100.0 CARGO_TARGET_DIR="$T" CARGO_PROFILE_DEV_DEBUG=0 CARGO_INCREMENTAL=0 /bin/bash -c ". \"$c/scripts/env.sh\" && rustc --version && $CMD" > $L 2>&1
echo "rc=$?" > $L.rc; date > $L.end

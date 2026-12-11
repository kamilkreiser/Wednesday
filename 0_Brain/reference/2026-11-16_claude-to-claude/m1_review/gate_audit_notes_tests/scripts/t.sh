#!/bin/bash
# (T): release timing. Targets: tbrl (Q/b), thrl (Q/h), tbnrl (Q/bn), trdbrl (Q/rdb), trdhrl (Q/rdh); each empty, one tree each.
Q=/private/tmp/qan-190b740
export COAGENT_TOOLS=$Q/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=$Q/home TMPDIR=$Q/tmpd; . $Q/h/scripts/env.sh; command -v cargo; rustc -Vv | head -1
ct(){ tree=$1; tgt=$2; test=$3; name=$4; shift 4
  echo "=== T $tree $test $name $(date '+%T')"
  env "$@" CARGO_TARGET_DIR=$Q/$tgt cargo test --release --manifest-path $Q/$tree/Cargo.toml -p coagent-audit --locked --offline --test $test -- --exact $name --include-ignored --nocapture 2>&1
  echo "=== EXIT $tree $test $name $?"; }
for i in 1 2 3; do
  ct b tbrl gate_attacks gate_redaction_time_scales_linearly X=1
  ct h thrl gate_attacks gate_redaction_time_scales_linearly X=1
done
for i in 1 2 3; do
  ct h thrl aun_redact_time aun_redaction_time_scales_linearly_on_the_new_rules X=1
  ct bn tbnrl aun_redact_time aun_redaction_time_scales_linearly_on_the_new_rules X=1
done
for i in 1 2; do
  ct rdb trdbrl qan_rd qan_rd_time QAN_RD_TIME=$Q/rd/units.hex
  ct rdh trdhrl qan_rd qan_rd_time QAN_RD_TIME=$Q/rd/units.hex
done
ct h thrl gate_r3_wrapper gate_r3::r3_release_flood_measurements X=1
echo "END $(date '+%T')"

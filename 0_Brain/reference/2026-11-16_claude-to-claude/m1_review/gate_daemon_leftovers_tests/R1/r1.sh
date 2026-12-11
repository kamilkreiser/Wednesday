#!/bin/bash
Q=/private/tmp/qdl-cf0e2be; log=$Q/r1.log
[ -n "$(ls -A $Q/tc 2>/dev/null)" ] && { echo "Q/tc not empty" > $log; exit 2; }; mkdir -p $Q/tc
$Q/bin/slot.sh R1 || exit 3
{ echo "R1 start $(date '+%F %T')"; echo "Cargo.lock before: $(shasum -a 256 $Q/c/Cargo.lock)"
  ( export COAGENT_TOOLS=$Q/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=$Q/home TMPDIR=$Q/tmpd CARGO_TARGET_DIR=$Q/tc
    export RED_ONLY='^(stop_leaves_relay|end_pairing_field_dropped|end_already_field_dropped|restored_field_never_set|backoff_cap_ignored|saved_port_once|identity_line_every_attempt|pairing_done_unproven|pairing_proof_not_latched|relay_orphan|orphan_on_guard_kill|pin_mismatch_dropped|identity_field_never_set|seal_without_place)$'
    cd /private/tmp/qdl-cf0e2be/c && . scripts/env.sh && command -v cargo && rustc -Vv && bash scripts/red-controls-daemon.sh; echo "RED SCRIPT exit $?" ) 2>&1
  echo "Cargo.lock after: $(shasum -a 256 $Q/c/Cargo.lock)"; echo "R1 end $(date '+%F %T')"; } > $log 2>&1
echo "R1 done $(date '+%T')" >> $Q/slot.log

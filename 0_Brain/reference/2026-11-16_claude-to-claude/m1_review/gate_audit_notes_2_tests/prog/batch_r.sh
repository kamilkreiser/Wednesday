#!/bin/bash
# cell (R): the row by hand, then the script whole
P=/private/tmp/qn2/prog; L=/private/tmp/qn2; S='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_AUDIT_NOTES_2.md'
bash $P/run1.sh "(R) row by hand" $L/r_hand.log bash $P/rhand.sh
bash $P/slot.sh "(R) script whole" >/dev/null || exit 9
echo "- (R) script whole: start $(date +%T); Cargo.lock $(shasum -a 256 $L/c/Cargo.lock | cut -c1-16)" >> "$S"
( cd /private/tmp/qn2/c && RUSTUP_TOOLCHAIN=1.100.0 HOME=/private/tmp/qn2/home TMPDIR=/private/tmp/qn2/tmpd COAGENT_TOOLS=/private/tmp/qn2/tl CARGO_NET_OFFLINE=true COAGENT_AUDIT_RED_TARGET=/private/tmp/qn2/tc COAGENT_AUDIT_RED_LOGS=/private/tmp/qn2/redlogs bash -c 'date; . scripts/env.sh; command -v cargo; rustc --version; echo "TC $RUSTUP_TOOLCHAIN"; bash scripts/red-controls-audit.sh; echo "script exit $?"; date' ) > $L/red.log 2>&1
echo "- (R) script whole: end $(date +%T); Cargo.lock $(shasum -a 256 $L/c/Cargo.lock | cut -c1-16)" >> "$S"

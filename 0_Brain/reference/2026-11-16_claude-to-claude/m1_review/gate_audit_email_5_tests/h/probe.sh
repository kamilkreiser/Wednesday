#!/bin/bash
# usage: probe.sh <copy dir under B> <target dir under B> <corpus name> <out tag>
B=/private/tmp/qae5-a9ce68; W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qae5/a9ce68"
echo "probe $1 target $2 corpus $3 tag $4 red=${COAGENT_AUDIT_RED:-none} redact.rs $(shasum -a 256 $B/$1/crates/coagent-audit/src/redact.rs | cut -c1-64) target-new: $([ -e $B/$2 ] && echo no || echo yes) $(date +%T)"
QAE_IN=$B/corp/$3.hex QAE_OUT=$B/corp/$3.$4.out bash "$W/r.sh" $B/$1 $B/$2 cargo test --locked -p coagent-audit --test qae5_probe -- --exact qae_dump --nocapture 2>&1
echo "exit=$? $(date +%T)"

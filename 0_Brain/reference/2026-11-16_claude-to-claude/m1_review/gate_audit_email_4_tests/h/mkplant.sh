#!/bin/bash
# usage: mkplant.sh <plant name> : qae4/pl/<name> = git archive 19e950f (fetch-only repo) + probe + ONE plant; diff kept
Q=/private/tmp/claude-501/qae4; N=$1; D=pl/$N
bash $Q/h/mkcopy.sh $D 19e950f >/dev/null || exit 2
python3 -B $Q/h/plant5.py $Q/$D $N || exit 3
diff -u $Q/ph/crates/coagent-audit/src/redact.rs $Q/$D/crates/coagent-audit/src/redact.rs > $Q/logs/plant/$N.diff
echo "$N: redact.rs $(shasum -a 256 $Q/$D/crates/coagent-audit/src/redact.rs | cut -c1-16) diff lines $(grep -c '^[-+][^-+]' $Q/logs/plant/$N.diff)"

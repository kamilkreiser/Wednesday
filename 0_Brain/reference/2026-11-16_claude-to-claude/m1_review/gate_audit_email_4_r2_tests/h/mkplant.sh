#!/bin/bash
# usage: mkplant.sh <plant name> <b|h> : qae4r2/pl<b|h>/<name> = git archive (19e950f|34c543b) from the fetch-only repo + probe + ONE plant; diff kept
Q=/private/tmp/claude-501/qae4r2; N=$1; K=$2; [ $K = b ] && R=19e950f911e8b52b8ba0bf314acbfef3cce895f9 || R=34c543b27950bf7c1bab9dad38afa7cb72616417
D=pl$K/$N; mkdir -p $Q/pl$K $Q/logs/plant
bash $Q/hx/mkcopy.sh $D $R probe >/dev/null || exit 2
python3 -B -I $Q/hx/plant6.py $Q/$D $N || exit 3
diff -u $Q/p$K/crates/coagent-audit/src/redact.rs $Q/$D/crates/coagent-audit/src/redact.rs > $Q/logs/plant/${K}_$N.diff
echo "$K $N: redact.rs $(shasum -a 256 $Q/$D/crates/coagent-audit/src/redact.rs | cut -c1-16) diff lines $(grep -c '^[-+][^-+]' $Q/logs/plant/${K}_$N.diff)"

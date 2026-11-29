#!/bin/bash
# usage: mkcopy.sh <name> <rev> [probe] : qae4r2/<name> = git archive <rev> from the fetch-only GitHub repo (qae4r2/gho), + the probe if 3rd arg is "probe"
Q=/private/tmp/claude-501/qae4r2; D=$Q/$1
[ -e "$D" ] && { echo "exists: $D"; exit 2; }
mkdir -p "$D" && git -C $Q/gho archive "$2" | tar -x -C "$D" || exit 3
if [ "$3" = probe ]; then
cp $Q/hx/qae4_probe.rs "$D/crates/coagent-audit/tests/qae4_probe.rs"
python3 -B - "$D/crates/coagent-audit/Cargo.toml" <<'PY'
import sys; p=sys.argv[1]; s=open(p).read(); assert '\n[lints]' in s; s=s.replace('\n[lints]', '[[test]]\nname = "qae4_probe"\n\n[lints]',1); open(p,'w').write(s)
PY
fi
echo "$1 = $2: redact.rs sha256 $(shasum -a 256 $D/crates/coagent-audit/src/redact.rs | cut -c1-64)"

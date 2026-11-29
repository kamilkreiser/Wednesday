#!/bin/bash
# usage: mkcopy.sh <name> <rev> [probe] : B/<name> = git archive <rev> from the fetch-only GitHub repo B/gho (+ the probe)
B=/private/tmp/qae5-a9ce68; W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qae5/a9ce68"; D=$B/$1
[ -e "$D" ] && { echo "exists: $D"; exit 2; }
mkdir -p "$D" && git -C $B/gho archive "$2" | tar -x -C "$D" || exit 3
if [ "$3" = probe ]; then
cp "$W/h/qae5_probe.rs" "$D/crates/coagent-audit/tests/qae5_probe.rs"
python3 -B - "$D/crates/coagent-audit/Cargo.toml" <<'PY'
import sys; p=sys.argv[1]; s=open(p).read(); assert s.count('\n[lints]')==1; s=s.replace('\n[lints]', '[[test]]\nname = "qae5_probe"\n\n[lints]',1); open(p,'w').write(s)
PY
fi
echo "$1 = $2: redact.rs sha256 $(shasum -a 256 $D/crates/coagent-audit/src/redact.rs | cut -c1-64)"

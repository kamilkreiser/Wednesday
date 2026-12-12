"""sums.py <test log>: every line beginning `test result:`, in order, with the last `Running`/`Doc-tests` line before it."""
import re, sys
from collections import Counter
t = open(sys.argv[1], errors="replace").read().splitlines()
target, rows, warn = "?", [], Counter()
for l in t:
    m = re.match(r"\s+(Running|Doc-tests) (.*)", l)
    if m:
        target = re.sub(r" \(.*", "", m.group(2)) if m.group(1) == "Running" else "doc-tests " + m.group(2)
    m = re.search(r"^test result: (\w+)\. (\d+) passed; (\d+) failed; (\d+) ignored; (\d+) measured; (\d+) filtered out", l)
    if m:
        rows.append((target, m.group(1)) + tuple(int(x) for x in m.groups()[1:]))
    if l.lstrip().startswith("warning:"):
        warn[l.strip()] += 1
for r in rows:
    print(f"{r[0]}: {r[1]}. {r[2]} passed; {r[3]} failed; {r[4]} ignored; {r[6]} filtered out")
print(f"lines {len(rows)}; not ok {sum(r[1] != 'ok' for r in rows)}; passed {sum(r[2] for r in rows)}, failed {sum(r[3] for r in rows)}, ignored {sum(r[4] for r in rows)}, filtered {sum(r[6] for r in rows)}")
print("panicked at:", [l.strip() for l in t if "panicked at" in l] or "none")
for w, n in warn.items():
    print(n, w)

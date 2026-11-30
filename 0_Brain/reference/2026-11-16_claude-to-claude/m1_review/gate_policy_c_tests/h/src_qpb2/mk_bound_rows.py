# QA-POLICY-B-R2 task A (b), (c): web fetch rows whose B work sits on 8 000 by the check's arithmetic (docs bounds row).
# The URL part (measured by the probe row A:work:probe, B pieces of the URL = 3 998 units: `https://example.com/` 20 +
# 234 dotted words of 17) is fixed; the prompt holds a dotted 2-character words (17 each) and b one-character words (6)
# and, for (c), one test piece at its end.  usage: python3 -B mk_bound_rows.py <out.jsonl>
import json, sys
URLW = 3998
url = "https://example.com/ " + " ".join(chr(0x8000 + i) + "." for i in range(393))
def prompt(a, b, tail=None):
    w = [chr(0x9000 + i) + "." for i in range(a)] + [chr(0xA000 + i) for i in range(b)]
    if tail: w.append(tail)
    return " ".join(w)
def comp(target):  # 17a + 6b = target, a as large as fits mixed
    for a in range(150, 0, -1):
        if (target - 17 * a) % 6 == 0 and target - 17 * a >= 0:
            return a, (target - 17 * a) // 6
rows = []
for total in (7999, 8000, 8001):
    a, b = comp(total - URLW)
    rows.append({"id": f"A:work:{total}:a{a}:b{b}", "grp": "A4", "tool": "WebFetch", "input": {"url": url, "prompt": prompt(a, b)}, "exp": total})
for base, tails in ((7994, {"ab": 6, "a.": 17, "a/": 17, "abc": 17, "ab.": 17, "a/b": 18, "一二": 6, "一.": 17}), (7983, {"abc": 17, "ab.": 17, "a/b": 18, "a.": 17, "a/": 17})):
    a, b = comp(base - URLW)
    for t, w in tails.items():
        rows.append({"id": f"A:piece:{base}+{t}", "grp": "A4", "tool": "WebFetch", "input": {"url": url, "prompt": prompt(a, b, t)}, "exp": base + w})
with open(sys.argv[1], "w", encoding="utf-8") as f:
    for r in rows: f.write(json.dumps(r, ensure_ascii=False) + "\n")
print(len(rows))

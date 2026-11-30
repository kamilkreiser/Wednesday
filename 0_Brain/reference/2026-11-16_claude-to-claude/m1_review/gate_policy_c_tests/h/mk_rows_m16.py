# QA-POLICY-C: two row kinds that reach M-1 and M-6 (URL windows holding bracketed tokens that the second reading of a
# non-string prompt reads anew). usage: mk_rows_m16.py <out>
import json, sys
rows = []
def heavy(p, i): return f"{p}{i}" + "/a" * 8
two = [a + b for a in "abcdefghijklm" for b in "nopqrstuvwxyz"]
# K-M6: tokens inside scan A's first 161 pieces of the URL
for n in (20, 30, 40):
    url = "https://example.com/ " + " ".join(f"[{heavy('v', i)}]" for i in range(n))
    for fill in range(40, 144, 4):
        prompt = [" ".join(f"x[{heavy('v', i)}" for i in range(n)) + " -" + "/a" * fill]
        rows.append({"id": f"K-M6:{n}:{fill}", "grp": "KM", "tool": "WebFetch", "input": {"url": url, "prompt": prompt}})
# K-M1: 161 short tokens first (scan A's share), then bracketed heavy tokens that scan B reads in the URL window
for n in (10, 20, 30):
    url = "https://example.com/ " + " ".join(two[:165]) + " " + " ".join(f"[{heavy('q', i)}]" for i in range(n))
    for fill in range(40, 144, 4):
        prompt = [" ".join(f"x[{heavy('q', i)}" for i in range(n)) + " -" + "/a" * fill]
        rows.append({"id": f"K-M1:{n}:{fill}", "grp": "KM", "tool": "WebFetch", "input": {"url": url, "prompt": prompt}})
open(sys.argv[1], "w").write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
print("rows", len(rows), "url lens", sorted({len(r["input"]["url"]) for r in rows}), "max prompt canon", max(len(json.dumps(r["input"]["prompt"], ensure_ascii=False, separators=(",", ":"))) for r in rows))

# QA-POLICY-B-R2 task C (1) and (2): an oracle that does not depend on how a word is joined to the working folder.
# (1) For one name, one working folder, one tool and one state: the EARLY row (name in scan A's pieces) and the LATE row
#     (after 200 words, scan B's) must answer the same at the head (and at cd7b6fd), and the base's EARLY answer must
#     equal the head's LATE answer. Every cell where the three trees differ is listed.
# (2) Names glued to ignorable characters: every cell identical at the three trees; the head never looser.
# usage: python3 -B ana_C.py <base.jsonl> <c7.jsonl> <head.jsonl> <states csv>
import json, sys
from collections import Counter, defaultdict
sys.path.insert(0, "/private/tmp/claude-501/qpb2/h")

def load(f, pref):
    d = {}
    for l in open(f, encoding="utf-8"):
        v = json.loads(l)
        if v.get("meta"):
            continue
        if v["id"].startswith(pref):
            d[v["id"]] = {s["st"]: (s["f4"], [c["h"] for c in s["cols"]], [c["c"] for c in s["cols"]]) for s in v["states"]}
    return d

B, C, H = (load(x, "C:") for x in sys.argv[1:4])
STS = sys.argv[4].split(",")
RANK = lambda c: 0 if c in ("U", "B") or c.startswith("allow") else (1 if c.startswith("a") or c.startswith("W") else 2)
# ---- (1)
pairs = Counter(); diffs = []; trees_differ = []; table = defaultdict(dict)
for rid in H:
    if not rid.startswith("C:cwd:") or ":early:" not in rid:
        continue
    late = rid.replace(":early:", ":late:")
    _, _, nm, cw, _, tool = rid.split(":", 5)
    for st in STS:
        he, hl = H[rid][st][0], H[late][st][0]
        ce, cl = C[rid][st][0], C[late][st][0]
        be, bl = B[rid][st][0], B[late][st][0]
        pairs["pairs"] += 1
        if he != hl: diffs.append(("head early != head late", nm, cw, tool, st, he, hl))
        if ce != cl: diffs.append(("c7 early != c7 late", nm, cw, tool, st, ce, cl))
        if be != hl: diffs.append(("base early != head late", nm, cw, tool, st, be, hl))
        for r in (rid, late):
            if not (B[r][st][1] == C[r][st][1] == H[r][st][1]):
                trees_differ.append((r, st, B[r][st][0], C[r][st][0], H[r][st][0]))
        table[(nm, cw)][st] = table[(nm, cw)].get(st, Counter()); table[(nm, cw)][st][(be, bl, he, hl)] += 1
print("(1) early/late pairs (name x folder x tool x state):", pairs["pairs"])
print("(1) pairs that differ:", len(diffs))
for d in diffs[:40]:
    print("   ", d)
c = Counter((d[0], d[1], d[2], d[4]) for d in diffs)
for k, v in sorted(c.items()):
    print("    by kind", k, v)
print("(1) row x state cells where the three trees differ (any of 12 columns):", len(trees_differ))
for t in trees_differ[:20]:
    print("   ", t)
print("(1) answers by name and folder (state: {(base early, base late, head early, head late): tools})")
for (nm, cw), v in sorted(table.items()):
    print(f"   {nm} | {cw}: " + "; ".join(f"{st}: " + ", ".join(f"{k[0]}/{k[1]}/{k[2]}/{k[3]} x{n}" for k, n in cnt.items()) for st, cnt in v.items()))
# ---- (2)
n = 0; nd = 0; looser = 0; codes = Counter()
for rid in H:
    if not rid.startswith("C:ign:"):
        continue
    for st in STS:
        n += 1
        b, c_, h = B[rid][st], C[rid][st], H[rid][st]
        if not (b[1] == c_[1] == h[1]):
            nd += 1
            if nd <= 10: print("   (2) differs:", rid, st, b[0], c_[0], h[0])
        for cb, ch in zip(b[2], h[2]):
            if RANK(ch) < RANK(cb): looser += 1
        codes[(rid.split(":")[2], rid.split(":")[5], st, h[0])] += 1
print("(2) ignorable rows x states:", n, "cells where the three trees differ:", nd, "head looser than base (cells):", looser)
agg = Counter()
for (nm, where, st, f4), k in codes.items():
    agg[(nm, where, st, f4)] += k
for k, v in sorted(agg.items()):
    print("   ", k, v)

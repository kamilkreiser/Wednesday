# QA-POLICY-C criterion (i) / C-5: the F-1 class = rows L L L L at main and not L at cd7b6fd (default list); the tree under
# test must give cd7b6fd's four columns on each, five lists; late-name rows X X X X under the lists that name them.
import json, sys
C7, MAIN, T = sys.argv[1:4]
L5 = ["default", "**/.env*", "long", "**/.env", "**/x"]
def ld(f):
    F = open(f); next(F); return [json.loads(l) for l in F]
c7, m, t = ld(C7), ld(MAIN), ld(T)
def f4(r, st): return [s for s in r["states"] if s["st"] == st][0]["f4"]
cls = [i for i, r in enumerate(m) if not r["id"].startswith("LATE") and f4(r, "default") == "L L L L" and "L" not in f4(c7[i], "default")]
bad = [(m[i]["id"], st, f4(c7[i], st), f4(t[i], st)) for i in cls for st in L5 if f4(t[i], st) != f4(c7[i], st)]
print("class rows", len(cls), sorted({m[i]["id"] for i in cls}))
print("cells", len(cls) * 5, "equal to cd7b6fd", len(cls) * 5 - len(bad), "NOT", len(bad), bad[:4])
late = [(r["id"], [n["name"] for n in r["names"]]) for r in t if r["id"].startswith("LATE")]
lb = []
for i, r in enumerate(t):
    if not r["id"].startswith("LATE"): continue
    sts = ["**/x"] if [n["name"] for n in r["names"]] == ["x"] else ["default", "**/.env*", "long", "**/.env"]
    for st in sts:
        if f4(r, st) != "X X X X": lb.append((r["id"], st, f4(r, st), "main", f4(m[i], st)))
print("late rows", len(late), "cells", sum(1 if r[1] == ["x"] else 4 for r in late), "not X X X X:", len(lb), lb[:6])

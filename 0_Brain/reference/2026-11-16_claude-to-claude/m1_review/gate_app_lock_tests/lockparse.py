"""lockparse.py <old lock> <new lock> <root lock>: the check's own lock reader (tomllib)."""
import sys, tomllib
from collections import defaultdict

def load(p):
    with open(p, "rb") as f:
        d = tomllib.load(f)
    pk = {}
    for x in d["package"]:
        k = (x["name"], x["version"], x.get("source", "-"))
        assert k not in pk, k
        pk[k] = (x.get("checksum", "-"), tuple(x.get("dependencies", [])))
    rest = {k: v for k, v in d.items() if k != "package"}
    return pk, rest

(old, orest), (new, nrest), (root, _) = (load(p) for p in sys.argv[1:4])
rootv = defaultdict(list)
for n, v, s in root:
    rootv[n].append(v)
oldv = defaultdict(set)
for n, v, s in old:
    oldv[n].add(v)
out = {c: [] for c in "abcdef"}
for k in old:
    if k not in new:
        out["a"].append(f"{k} checksum {old[k][0]}")
for k in old:
    if k in new and old[k][0] != new[k][0]:
        out["b"].append(f"{k} checksum {old[k][0]} -> {new[k][0]}")
for k in old:
    if k not in new:
        for m in new:
            if m[0] == k[0] and m not in old:
                out["b"].append(f"{k} -> {m}")
for k in new:
    if k not in old:
        out["c"].append(f"{k} checksum {new[k][0]} deps {list(new[k][1])}; root lock holds {rootv.get(k[0], [])}")
        if k[0] in oldv and k[1] not in oldv[k[0]]:
            out["e"].append(f"{k[0]} {sorted(oldv[k[0]])} -> {k[1]}")
for k in old:
    if k in new and old[k][1] != new[k][1]:
        o, n = list(old[k][1]), list(new[k][1])
        out["d"].append(f"{k} gains {[x for x in n if x not in o]} loses {[x for x in o if x not in n]} sorted {n == sorted(n)}")
if orest != nrest:
    out["f"].append(f"{orest} -> {nrest}")
names = {"a": "removed", "b": "changed version/source/checksum", "c": "added", "d": "dependency list changed",
         "e": "held name at a NEW version", "f": "top-level keys changed"}
print(f"packages old {len(old)} new {len(new)} root {len(root)}")
for c in "abcdef":
    print(f"({c}) {names[c]}: {len(out[c])}")
    for x in out[c]:
        print("    " + x)

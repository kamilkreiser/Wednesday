# QA-POLICY-B-R2 comparer (the check's OWN; rules from the brief section 4 C and the docs' bounds row, not from the code).
# usage: python3 -B -I cmp_r2.py <base.jsonl> <c7.jsonl> <head.jsonl> [label]
# Against the base 5cab5e4 (every cell of every state and column):
#   L0  no cell looser (Allow < Ask < Deny; an ask: tier not lower and reasons a superset; would_have_been likewise)
#   L1  command rows (Bash, PowerShell, Monitor without ws.url): command scans and every cell equal (full hash)
#   L2  every row: command scans, facts, canonical input and scan A's pieces equal; the base's InText list a prefix
# Against cd7b6fd (every cell):
#   C0  each differing cell is one of: (a) c7 L -> head X; (b) c7 L -> head equal to the base's cell (full hash), with
#       the check's arithmetic over the head's B pieces under the guard; (c) a non-string web fetch prompt -> head X.
#       Anything else is reported by class, tool and row kind.
#   C1  command rows: command scans and every cell equal to cd7b6fd
#   C2  prefix invariant: cd7b6fd's InText list a prefix of the head's on every row; on every row under the guard at
#       both trees, EQUAL, except non-string web fetch prompts
# Head on its own:
#   H0  the adapter's B pieces equal the action's (at c7 and head); the check's work arithmetic (docs bounds row) over
#       the head's B pieces equals the head's figure where not over; `over` iff pieces > 1 024 or work > 8 000;
#       every head L cell sits on a row whose B is over or whose command is too large (oversize text)
import json, sys
from collections import Counter, defaultdict

def my_work(p):
    if len(p) <= 2 and not any(c in p for c in "./\\"):
        return 6
    comps = len([c for c in p.replace("\\", "/").split("/") if c])
    return 16 + comps + len([c for c in p if c not in "/\\"]) // 8

RANK = {"A": 0, "Q": 1, "D": 2}
def tierv(t):
    return int(t.lstrip("T")) if t and t[0] == "T" else -1
def direction(b, h):
    if b["h"] == h["h"]:
        return "same"
    db, dh = b["d"], h["d"]
    if db["k"] == "W":
        if tierv(dh["tier"]) >= tierv(db["tier"]) and set(dh["rs"]) >= set(db["rs"]):
            return "stricter-w" if db != dh else "w-same-detail"
        return "LOOSER"
    if RANK[dh["k"]] > RANK[db["k"]]:
        return "stricter"
    if RANK[dh["k"]] < RANK[db["k"]]:
        return "LOOSER"
    if db["k"] == "Q":
        if tierv(dh["tier"]) < tierv(db["tier"]) or not set(dh["rs"]) >= set(db["rs"]):
            return "LOOSER"
        return "stricter-ask" if dh != db else "card"
    if db["k"] == "D":
        return "deny-other" if db["r"] != dh["r"] else "deny-text"
    return "allow-other"

def kind_of(rid):
    p = rid.split(":")
    return p[0] if p[0] not in ("A", "B", "C") else ":".join(p[:2])

def rclass(r):
    murl = r["tool"] == "Monitor" and any(w["k"] == "url" for w in r["wins"])
    if r["tool"] in ("Bash", "PowerShell") or (r["tool"] == "Monitor" and not murl):
        return "command"
    return "monitor_url" if murl else ("cmdfield" if r["cmds"] else "free")

files = [open(x, encoding="utf-8") for x in sys.argv[1:4]]
label = sys.argv[4] if len(sys.argv) > 4 else ""
metas = [json.loads(f.readline()) for f in files]
assert [m["head"] for m in metas] == [False, True, True], metas
assert len({m["rows"] for m in metas}) == 1 and len({tuple(m["states"]) for m in metas}) == 1, metas
cnt = Counter(); fails = defaultdict(list); cls_c7 = Counter(); lnon = Counter(); other_c7 = Counter(); ex = defaultdict(list)
dir_base = Counter(); prefix_longer = 0
for lb, lc, lh in zip(*files):
    rb, rc, rh = json.loads(lb), json.loads(lc), json.loads(lh)
    rid = rb["id"]
    assert rid == rc["id"] == rh["id"], rid
    cnt["rows"] += 1
    cl = rclass(rb); cnt["class:" + cl] += 1
    nonstr = any(w["k"] == "promptjson" for w in rb["wins"])
    # L2 / C1 row checks
    for name, other in (("base", rb), ("c7", rc)):
        if other["cmds"] != rh["cmds"]: fails[f"command scan differs vs {name}"].append(rid)
        if other["facts"] != rh["facts"]: fails[f"facts differ vs {name}"].append(rid)
        if other["canon"] != rh["canon"]: fails[f"canonical input differs vs {name}"].append(rid)
        if other["a_h"] != rh["a_h"]: fails[f"scan A pieces differ vs {name}"].append(rid)
    if rb["it_h"] != rb["a_h"]: fails["base InText is not scan A (harness)"].append(rid)
    if not rh["it_h"].startswith(rb["it_h"]): fails["L2 PREFIX: base InText not a prefix of head's"].append(rid)
    if not rh["it_h"].startswith(rc["it_h"]): fails["C2 PREFIX: c7 InText not a prefix of head's"].append(rid)
    if rh["it_n"] > rc["it_n"]: prefix_longer += 1
    hb, cb = rh["b_ad"], rc["b_ad"]
    if not hb["eq_action"]: fails["H0 adapter B != action B (head)"].append(rid)
    if not cb["eq_action"]: fails["H0 adapter B != action B (c7)"].append(rid)
    if not hb["over"] and not cb["over"] and rh["it_h"] != rc["it_h"] and not nonstr:
        fails["C2 EQUAL: admitted at both, InText lists differ (not a non-string prompt)"].append(rid)
    bp = rh.get("b_pieces")
    if bp is not None:
        w, n = sum(my_work(p) for p in bp), len(bp)
        if (n > 1024 or w > 8000) != hb["over"]:
            fails["H0 over != check's arithmetic"].append((rid, n, w, hb["over"]))
        if not hb["over"] and w != hb["work"]:
            fails["H0 work != check's arithmetic"].append((rid, w, hb["work"]))
        under = n <= 1024 and w <= 8000
    else:
        under = None
        fails["no B pieces recorded (QPB_BP)"].append(rid)
    for sb, sc, sh in zip(rb["states"], rc["states"], rh["states"]):
        st = sb["st"]
        for ci, (cbv, ccv, chv) in enumerate(zip(sb["cols"], sc["cols"], sh["cols"])):
            cnt["cells"] += 1
            d = direction(cbv, chv)
            dir_base[d] += 1
            if d == "LOOSER":
                fails["L0 LOOSER than base"].append((rid, st, ci, cbv["c"], chv["c"]))
            if cl == "command" and d != "same":
                fails["L1 command row differs vs base"].append((rid, st, ci))
            if chv["c"] == "L" and not (hb["over"] or rh["oversize"]):
                fails["H0 head L without over/oversize"].append((rid, st, ci))
            if ccv["h"] == chv["h"]:
                continue
            if cl == "command":
                fails["C1 command row differs vs c7"].append((rid, st, ci))
            tool = rb["tool"]
            k = kind_of(rid)
            if ccv["c"] == "L" and chv["c"] == "X":
                c = "a: L->X"
            elif ccv["c"] == "L" and chv["h"] == cbv["h"]:
                c = "b: L->base" if under else "b?: L->base but check's arithmetic OVER"
                if chv["c"] not in ("X", "L", "H", "r", "b") and not chv["c"].startswith("D:"):
                    lnon[(tool, k, ccv["c"] + "->" + chv["c"])] += 1
            elif nonstr and chv["c"] == "X":
                c = "c: non-string prompt -> X"
            else:
                c = f"OTHER: {ccv['c']}->{chv['c']}"
                other_c7[(c, tool, k)] += 1
                if len(ex[c]) < 5: ex[c].append((rid, st, ci))
            cls_c7[(c, tool, k)] += 1
            if c.startswith("OTHER") or c.startswith("b?"):
                fails["C0 cd7b6fd difference outside the allowed classes"].append((rid, st, ci, ccv["c"], chv["c"]))
print(f"== cmp_r2 {label}: rows {cnt['rows']} cells/tree {cnt['cells']} classes {dict((k, v) for k, v in cnt.items() if k.startswith('class:'))}")
print("head vs base directions:", dict(dir_base))
print("rows whose head InText list is longer than c7's (reach of the prefix rule):", prefix_longer)
print("-- cd7b6fd -> head difference classes (class, tool, kind): cells")
for k, v in sorted(cls_c7.items()):
    print(f"   {k}: {v}")
print("-- L -> non-deny (tool, kind, change): cells")
for k, v in sorted(lnon.items()):
    print(f"   {k}: {v}")
for c, e in ex.items():
    print("   example", c, e)
# reach (env QPB_REACH=1): the comparison must see both new kinds of check, so that trees running the same code cannot pass
ra = sum(v for k, v in cls_c7.items() if k[0].startswith("a:")); rc_ = sum(v for k, v in cls_c7.items() if k[0].startswith("c:"))
print(f"reach: L->X cells {ra}, non-string prompt -> X cells {rc_}")
import os
if os.environ.get("QPB_REACH") == "1" and (ra == 0 or rc_ == 0):
    fails["REACH: a class has 0 cells"].append((ra, rc_))
print("-- FAILURES")
for k in sorted(fails):
    v = fails[k]
    print(f"   {k}: {len(v)}  e.g. {v[:3]}")
if not fails:
    print("   none")
sys.exit(1 if any(not k.startswith("no B pieces") for k in fails) else 0)

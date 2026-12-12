import re, collections
def load(p):
    c, prog = collections.Counter(), "?"
    for l in open(p):
        if l.rstrip().endswith(": test"): c[l.strip()[:-6]] += 1
    return c
b, h = load("/private/tmp/qop/list_b.txt"), load("/private/tmp/qop/list_h.txt")
print("B", sum(b.values()), "H", sum(h.values())); print("B minus H (removed):", list((b-h).elements())); add = list((h-b).elements()); print("H minus B:", len(add), sorted(add))
p = collections.Counter(b); p["planted::name"] += 1; print("control, a name added to B's copy reported as a removal:", list((p-h).elements()))

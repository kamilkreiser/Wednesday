# usage: python3 -I mkmut.py <copydir> <relpath> <lineno> <mode replace|insert_before|insert_after> <old-substring-or-full-line> <new>
import sys
d, rel, ln, mode, old, new = sys.argv[1:7]
ln = int(ln); p = f"{d}/{rel}"
L = open(p, encoding="utf-8").read().split("\n")
cur = L[ln-1]
if mode == "replace":
    assert cur.count(old) == 1, (cur, old)
    L[ln-1] = cur.replace(old, new)
elif mode == "insert_before":
    assert old in cur, (cur, old); ind = cur[:len(cur)-len(cur.lstrip())]; L.insert(ln-1, ind + new)
elif mode == "insert_after":
    assert old in cur, (cur, old); ind = cur[:len(cur)-len(cur.lstrip())]; L.insert(ln, ind + new)
open(p, "w", encoding="utf-8").write("\n".join(L))
print(f"{d}: {rel}:{ln} {mode}")

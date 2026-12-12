"""treecmp.py <a> <b>: every path that differs between two trees (type, link target, bytes, path sets)."""
import os, sys

def walk(root):
    out = {}
    for d, dirs, files in os.walk(root, followlinks=False):
        for n in dirs + files:
            p = os.path.join(d, n)
            r = os.path.relpath(p, root)
            if os.path.islink(p):
                out[r] = ("link", os.readlink(p))
            elif os.path.isdir(p):
                out[r] = ("dir", "")
            else:
                with open(p, "rb") as f:
                    out[r] = ("file", f.read())
    return out

a, b = walk(sys.argv[1]), walk(sys.argv[2])
diff = []
for r in sorted(set(a) | set(b)):
    if r not in a:
        diff.append("only in second: " + r)
    elif r not in b:
        diff.append("only in first: " + r)
    elif a[r] != b[r]:
        diff.append("differs: " + r)
links = sum(1 for v in a.values() if v[0] == "link")
print(f"paths {len(a)} / {len(b)}, links compared {links}, differing {len(diff)}")
for x in diff:
    print("  " + x)

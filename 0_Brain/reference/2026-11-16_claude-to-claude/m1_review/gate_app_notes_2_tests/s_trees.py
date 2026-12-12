"""trees.py <a> <b>: every path that differs (links by readlink, files by bytes, path sets) and the links compared."""
import os, sys
def walk(r):
    d = {}
    for b, ds, fs in os.walk(r, followlinks=False):
        for n in ds + fs:
            p = os.path.join(b, n); k = os.path.relpath(p, r)
            d[k] = ('l', os.readlink(p)) if os.path.islink(p) else ('d', None) if os.path.isdir(p) else ('f', open(p, 'rb').read())
    return d
a, b = walk(sys.argv[1]), walk(sys.argv[2]); n = 0; links = 0
for k in sorted(a.keys() | b.keys()):
    if a.get(k) != b.get(k): print('differs:', k); n += 1
    elif a[k][0] == 'l': links += 1
print(f'paths {len(a)} {len(b)} differing {n} links compared equal {links}')

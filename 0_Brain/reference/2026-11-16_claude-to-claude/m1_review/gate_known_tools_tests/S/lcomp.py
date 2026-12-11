# usage: lcomp.py <list_d> <list_h> — multiset of '<name>: test' lines (binary not in stdout)
import sys, collections
def load(p): return collections.Counter(l[:-len(': test')] for l in open(p, encoding='utf-8').read().splitlines() if l.endswith(': test'))
d, h = load(sys.argv[1]), load(sys.argv[2])
print("D tests", sum(d.values()), "distinct", len(d), "| H tests", sum(h.values()), "distinct", len(h))
for n in sorted((d - h).elements()): print("REMOVED", n)
for n in sorted((h - d).elements()): print("ADDED", n)

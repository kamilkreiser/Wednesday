# compare two probe outputs line by line, per column. usage: a_cmp.py <a.out> <b.out>
import sys
C = ['find', 'find_window', 'emails', 'emails_window', 'clean', 'clean_window', 'redact', 'preview', 'summary', 'full']
a = open(sys.argv[1], 'rb').read().split(b'\n'); b = open(sys.argv[2], 'rb').read().split(b'\n')
assert len(a) == len(b), (len(a), len(b))
n = sum(1 for x in a if x); diff = 0; per = [0] * len(C)
for x, y in zip(a, b):
    if x == y: continue
    diff += 1; xs, ys = x.split(b'\t'), y.split(b'\t')
    for i in range(len(C)):
        if xs[i] != ys[i]: per[i] += 1
print(sys.argv[1].split('/')[-1], 'vs', sys.argv[2].split('/')[-1], ': inputs', n, 'differing', diff, '|', ', '.join('%s %d' % (c, p) for c, p in zip(C, per)))

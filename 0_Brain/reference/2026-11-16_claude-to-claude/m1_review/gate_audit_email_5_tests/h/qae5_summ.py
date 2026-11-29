# (S) summaries corpus (QA): N x form joined by a separator. usage: qae5_summ.py <out prefix>
import sys, json
OUT = sys.argv[1]; F = []
for form, sep, lo, hi in (('a@b.test:/', ' ', 250, 450), ('a@b.test:~', ' ', 250, 450), ('a@b.test:.git', ' ', 200, 350),
                          ('scp x alice@host.example.com:/x', ' ', 1, 520), ('a@b.test:/', '', 300, 450), ('a@b.test:/', ',', 300, 450)):
    for n in range(lo, hi + 1):
        F.append((form, sep, n, sep.join([form] * n)))
with open(OUT + '.hex', 'w') as h, open(OUT + '.meta.jsonl', 'w') as m:
    for form, sep, n, t in F:
        h.write(t.encode().hex() + '\n'); m.write(json.dumps({'form': form, 'sep': sep, 'n': n, 'raw': len(t.encode())}) + '\n')
print('inputs', len(F))

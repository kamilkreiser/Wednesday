# table of planted-control differentials: per control, per corpus: (b0)/unattributed/oracle-different inputs (clean text)
import re, sys
t = open(sys.argv[1]).read().split('\n'); rows = {}; first = {}
for l in t:
    m = re.match(r'\[([a-z_0-9]+)/(\w+)\] (.*)', l)
    if not m: continue
    n, c, rest = m.groups(); d = rows.setdefault(n, {}).setdefault(c, [None, None, None])
    if rest.startswith('(b0)'):
        d[0] = int(re.search(r': (\d+) of', rest).group(1))
        if d[0] and n + 'b0' not in first: first[n + 'b0'] = (c, rest.split('FIRST ', 1)[1][:260])
    if rest.startswith('(e) {'):
        u = re.search(r"'unattributed': (\d+)", rest); d[1] = int(u.group(1)) if u else 0
    if rest.startswith('(vi)'):
        x = re.search(r"'em': (\d+)", rest); d[2] = int(x.group(1)) if x else 0
    if rest.startswith('   first em:') and n + 'em' not in first: first[n + 'em'] = (c, rest[13:260])
C = ['c1', 'c2', 'c3', 'cb', 'ce', 'cf', 'cq']
print('| control | ' + ' | '.join(C) + ' |'); print('|---' * (len(C) + 1) + '|')
for n, d in rows.items():
    print(f'| {n} | ' + ' | '.join('/'.join('-' if v is None else str(v) for v in d.get(c, [None] * 3)) for c in C) + ' |')
print()
for k, v in first.items(): print(k, v)

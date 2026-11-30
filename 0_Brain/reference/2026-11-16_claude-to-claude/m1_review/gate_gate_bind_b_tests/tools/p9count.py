# P9 row counter (QA-GATE-BIND-B bd53c1). usage: p9count.py script <path> | log <path>
import re, sys, collections
mode, p = sys.argv[1], sys.argv[2]
if mode == 'script':
    rows = re.findall(r'^\s*"([A-Z0-9_]+)\|([^|]+)\|([^|]+)\|([^|]+)\|([^|]+)\|([^"|]+)"\s*$', open(p).read(), re.M)
    print('rows', len(rows), dict(collections.Counter(r[0] for r in rows)))
    for r in rows:
        if r[5].startswith('GBB'): print('  ', '|'.join(r))
else:
    L = open(p, errors='replace').read().split('\n')
    red = [l for l in L if 'RED (as required)' in l]; green = [l for l in L if 'STILL GREEN' in l]; err = [l for l in L if 'BUILD OR HARNESS ERROR' in l]
    fin = [l for l in L if l.startswith(('final clean run: green', 'FINAL RUN NOT GREEN'))]
    ex = [l for l in L if l.startswith('== exit')]
    print('RED %d, STILL GREEN %d, ERROR %d, rows %d; final: %s; %s' % (len(red), len(green), len(err), len(red)+len(green)+len(err), fin, ex))
    ok = len(green) == 0 and len(err) == 0 and fin and fin[0].startswith('final clean run: green')
    print('VERDICT', 'ALL RED + FINAL GREEN' if ok else 'NOT ALL RED OR FINAL NOT GREEN')

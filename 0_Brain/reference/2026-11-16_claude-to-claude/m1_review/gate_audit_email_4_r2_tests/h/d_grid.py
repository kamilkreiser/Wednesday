# D: the first check's 220-input class (I grid, dotless host without port, dotless local part, joins = ~ ! $ * + - _ % @ nothing),
# classified at the head with the first check's leak rule (copied); prints every input not 'whole'/'domain'.
import json, sys
sys.path.insert(0, '/private/tmp/claude-501/qae4r2/hx'); from qa4_lib import leak
W = '/private/tmp/claude-501/qae4r2/corp/'
meta = [json.loads(l) for l in open(W + 'cq.meta.jsonl')]
out = open(W + 'cq.' + sys.argv[1] + '.out', 'rb').read().split(b'\n')
inp = open(W + 'cq.hex').read().split('\n')
J = ['J' + c for c in '=~!$*+-_%'] + ['@', 'nothing']
H = ['http://localhost', 'http://intranet', 'http://db', 'http://h']
from collections import Counter
c = Counter(); n = 0; odd = []
for i, m in enumerate(meta):
    if m['sec'] != 'I' or m['host'] not in H or m['join'] not in J or m['dl']: continue
    n += 1; text = bytes.fromhex(inp[i]).decode(); pv = bytes.fromhex(out[i].split(b'\t')[7].decode()).decode()
    a = m['planted'][0]; outside = text.replace(a, '')
    k = leak(pv, a, outside); c[k] += 1
    if k not in ('whole', 'domain'): odd.append((i, m['tpl'], text[:200], pv[:200], k))
print('inputs', n, dict(c))
for o in odd: print('NOT KEPT:', o)

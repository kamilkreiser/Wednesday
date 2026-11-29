# QA-AUDIT-EMAIL-5 (QA): copied from QA-AUDIT-EMAIL-4's qa4_why.py; changes: the lib path and import, and the split of the colon classes by my clause values (b3 alone / b4 alone / both; user git or not).
# Original: QA-AUDIT-EMAIL-4 survivor classes at the head (NEW): for each planted address the copied leak rule flags in the
# head preview, why the head shows it, by MY oracle's grammar. Usage: python3 -I -B qa4_why.py <prefix> <head.out> <label>
import sys, json
from collections import Counter, defaultdict
sys.path.insert(0, '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qae5/a9ce68/h')
from qae5_lib import *
from qae5_lib import _next_tables
PFX, NEW, LABEL = sys.argv[1:4]
raws = [bytes.fromhex(l.strip()).decode() for l in open(PFX + '.hex')]
meta = [json.loads(l) for l in open(PFX + '.meta.jsonl')]
outs = [rec(l) for l in open(NEW)]
C = Counter(); EX = {}; T = defaultdict(Counter)
def why(b, ad):
    """the class of the first occurrence of `ad` in the clean text b"""
    p = b.find(ad.encode())
    if p < 0: return 'not in clean text'
    at = p + ad.encode().index(b'@')
    for st, ui, en in parts(b, 'new'):
        if st <= at < ui:
            seg = b[st:at]
            if b'@' in seg: return 'user-info: after an earlier @ in the part'
            s0 = at
            while s0 > st and b[s0 - 1] in LOCALB: s0 -= 1
            if s0 == st: return 'user-info: the user name and host read as an address'
            j = b[s0 - 1:s0]
            if j == b':': return 'user-info: after `:` (a password or a port)'
            return 'user-info: joined after the host by ' + repr(j.decode('latin1'))
    a = address(b, at)
    if a is None:
        s = at
        while s > 0 and b[s - 1] in LOCALB: s -= 1
        return 'not an address: no local part (only dots, or none) before the @' if b[s:at].strip(b'.') == b'' else 'not an address: domain test fails'
    s, e = a
    if e < len(b) and b[e] == 0x3A:
        q = e + 1
        c = clauses(b, s, at, e, _next_tables(b))
        g = ' (user git)' if c['b3'] else ''
        if q < len(b) and b[q] == 0x2F: return 'colon test: `:` then `/`' + g
        if q < len(b) and b[q] == 0x7E: return 'colon test: `:` then `~`' + g
        return 'colon test: user `git` or a `.git` token: ' + ('both' if c['b3'] and c['b4'] else 'b3 alone' if c['b3'] else 'b4 alone' if c['b4'] else 'neither')
    return 'OTHER (an address the grammar masks)'
for raw, m, o in zip(raws, meta, outs):
    outside = strip(raw)
    for ad in m['planted']: outside = outside.replace(ad, '')
    for ad in [x for x in m['planted'] if '@' in x]:
        oa = outside + '\x00' + '\x00'.join(y for y in m['planted'] if y != ad)
        k = leak(o['preview'], ad, oa)
        if not k: continue
        kind = 'domain only' if k == 'domain' else 'shown'
        w = why(o['cleanw'].encode(), ad)
        if w.startswith('OTHER') or w == 'not in clean text':
            # shown although masked where planted: another copy of the text (outside the window, or elsewhere)
            w2 = 'masked where planted, a copy shown elsewhere' if ad in outside or raw.count(ad) > 1 else w
            w = w2
        C[(w, kind)] += 1; T[w][m.get('tpl', m.get('template'))] += 1
        EX.setdefault((w, kind), (m.get('tpl', m.get('template')), raw[:110], o['preview'][:110]))
tot = sum(C.values())
print(f'[{LABEL}] head survivors {tot}: shown {sum(v for (w, k), v in C.items() if k == "shown")}, domain only {sum(v for (w, k), v in C.items() if k == "domain only")}')
for (w, k), v in sorted(C.items()):
    print(f'[{LABEL}]   {v:6} {k:11} {w}   e.g. {EX[(w, k)]}')
with open(f'{PFX}.{LABEL}.why.tsv', 'w') as f:
    for w, c in T.items():
        for tpl, v in c.most_common(): f.write(f'{w}\t{tpl}\t{v}\n')

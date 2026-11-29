# C-2 (QA): evaluate every extracted base pair at base and head through my probe's outputs. usage: qae5_c2.py <lib dir> <B> [control]
import sys, json
sys.path.insert(0, sys.argv[1]); import qae5_lib as L
B = sys.argv[2]; CTL = len(sys.argv) > 3
P = [json.loads(l) for l in open(B + '/pairs_base.jsonl')]
texts = [bytes.fromhex(l.strip()).decode() for l in open(B + '/corp/cx.hex')]
out = {}
for side in ('base', 'head'):
    R = [L.rec(l) for l in open(B + '/corp/cx.%s.out' % side)]; out[side] = dict(zip(texts, R))
def shows(p, addr):
    at = addr.find('@'); return addr in p or (at >= 1 and at + 2 <= len(addr) and addr[at - 1:at + 2] in p)
def holds(p, side):
    if p['kind'] == 'other' or p['text'] is None: return None
    r = out[side][p['text']]; pv = r['preview']
    if p['kind'] == 'masked': return (not shows(pv, p['addr'])) and pv == p['want'] and len(r['em']) > 0
    if p['kind'] == 'pinned': return pv == p['want']
    if p['kind'] == 'kept': return pv == p['text'] and len(r['em']) == 0
    if p['kind'] == 'notshown': return not shows(pv, p['addr'])
if CTL:   # control: one pair's expected answer changed by one byte in a scratch copy of the extraction
    k = next(i for i, p in enumerate(P) if p['kind'] == 'pinned' and p['want'])
    P[k] = dict(P[k]); P[k]['want'] = P[k]['want'][:-1] + chr(ord(P[k]['want'][-1]) ^ 1)
nb = nh = 0; flips = []; same_ans = 0; other_changed = []
for p in P:
    hb, hh = holds(p, 'base'), holds(p, 'head')
    if p['kind'] == 'other':
        for v in p['vals'][1:]:
            if v in out['base'] and (out['base'][v]['preview'] != out['head'][v]['preview'] or out['base'][v]['em'] != out['head'][v]['em']): other_changed.append((p['file'], p['line'], v))
        continue
    nb += hb is False; nh += hh is False
    if hb is False: print('FAILS AT BASE (extraction or control):', p['file'], p['line'], p['kind'], repr(p['name']))
    if hb and hh is False: flips.append(p)
print('pairs', len(P), 'judged', sum(1 for p in P if p['kind'] != 'other'), 'fail at base', nb, 'fail at head', nh, 'flips (hold at base, fail at head)', len(flips))
for p in flips:
    r = out['head'][p['text']]; print('  FLIP %s:%d %s %r: %r -> head %r' % (p['file'], p['line'], p['tag'] or p['fn'], p['name'], p['text'], r['preview']))
print('"other" tuples (secrets etc.) whose literal answer changed at head:', other_changed)

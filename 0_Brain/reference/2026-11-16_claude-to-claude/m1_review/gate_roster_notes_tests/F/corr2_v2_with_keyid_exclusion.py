#!/usr/bin/python3 -B -I
"""QA-ROSTER-NOTES: R2 CORRECTION 2 (ADDENDUM-1 section 2), Python only, on outputs already made.
Usage: corr2.py BASE_OUT HEAD_OUT [--shift K] [--plant]
Rebuilds, per case, the harness's `take` counter (rn_diff.rs:141-145: pool[n % 64], n from 1) and every
identity as (signing index, Noise index) into the sorted pool, from the recorded INPUTS (roster/sign lines,
the order of members in the verdict columns, the order of probe lines). An identity component that the
inputs do not fix (the removal a `direct twin` copied, chosen by the generator's rng) is kept as the SET of
possible indices; a line is decided only when every possibility gives the same answer.
Draws (addendum): 3 opening guests; 1 per `invite fresh` / `direct twin(sign|noise of removed)` line
(drawn before signing: counted when the version is refused, and on a `sign` Err line); after each
ACCEPTED version: 1 fresh, 2 per removal so far, 1 per twin_sign_member candidate (first two members other
than the starter, in body order).
A propose twin_sign_member(m) line is class (i) iff the candidate (m.sign, draw) shares an index with a
device removed at a version above the proposer's chain start (first version listing the proposer).
Controls: C2c (one index per short id across the seed; (k,k) short ids rise with k; fresh draws on the
starter or on a current (k,k) member <=> base CandidateIsMember on that fresh line).
"""
import sys, re
from collections import defaultdict, Counter

POOL = 64
args = [a for a in sys.argv[1:] if not a.startswith('--')]
SHIFT = int(sys.argv[sys.argv.index('--shift') + 1]) if '--shift' in sys.argv else 0
PLANT_LINE = int(sys.argv[sys.argv.index('--plant') + 1]) if '--plant' in sys.argv else None
args = args[:2]
bp, hp = args[0], args[1]

def load(p):
    out = []
    for l in open(p, encoding='utf-8').read().split('\n'):
        if not l: continue
        q = l.split('|', 5)
        if len(q) == 6: out.append(q)
    return out

B = load(bp); H = load(hp)
assert [x[:5] for x in B] == [x[:5] for x in H], 'key lists differ'

def S(x):  # a component as a set of indices
    return frozenset([x]) if isinstance(x, int) else frozenset(x)

class Dev:
    def __init__(self, s, n): self.s = S(s); self.n = S(n)
    def kk(self): return len(self.s) == 1 and self.s == self.n
    def __repr__(self): return f'({sorted(self.s)},{sorted(self.n)})'

cases = defaultdict(list)
for i, (b, h) in enumerate(zip(B, H)):
    if b[0] in ('roster', 'sign', 'intake', 'propose', 'dintake'):
        cases[int(b[1])].append((i, b, h))

short_of_index = {}      # (k,k) pool index -> short id (C2c)
index_of_short = {}      # short id -> pool index, for (k,k) identities
c2c_fail = []
fresh_check = Counter()
results = {}             # line no -> ('i' | 'N3' | 'undecided', why)
tsm_agree = Counter()

def bind_kk(sid, dev, where):
    if not dev.kk(): return
    k = next(iter(dev.s))
    if k in short_of_index and short_of_index[k] != sid: c2c_fail.append(('index->2 ids', k, short_of_index[k], sid, where))
    if sid in index_of_short and index_of_short[sid] != k: c2c_fail.append(('id->2 indices', sid, index_of_short[sid], k, where))
    short_of_index.setdefault(k, sid); index_of_short.setdefault(sid, k)

for case in sorted(cases):
    rows = cases[case]
    n = 1 + SHIFT
    body = []                     # [ [Dev, short or None] ] non-starter members, body order
    starter = Dev(0, 0)
    for _ in range(3):
        body.append([Dev(n % POOL, n % POOL), None]); n += 1
    version = 2
    first_listed = {}             # short -> version
    removals = []                 # (Dev, at)
    rsid = {}                     # removed short id -> Dev
    by_step = defaultdict(list)
    for r in rows: by_step[int(r[1][2])].append(r)
    for step in sorted(by_step):
        lines = by_step[step]
        head = [r for r in lines if r[1][0] in ('roster', 'sign')]
        assert len(head) == 1, (case, step)
        i, b, h = head[0]
        desc = b[3]
        # bind the held version's members to the verdict columns (body order)
        if b[0] == 'roster':
            cols = re.findall(r'member:([0-9a-f]{8})=', b[5])
            if len(cols) != len(body):
                c2c_fail.append(('verdict columns != body', case, step, len(cols), len(body)))
            for (slot, sid) in zip(body, cols):
                if slot[1] is None:
                    slot[1] = sid; first_listed.setdefault(sid, version); bind_kk(sid, slot[0], (case, step))
                elif slot[1] != sid:
                    c2c_fail.append(('column order', case, step, slot[1], sid))
            for slot in body:
                if len(slot) > 2 and slot[1] is not None and slot[1] in rsid:
                    slot[0] = rsid[slot[1]]; del slot[2:]
        invited = None
        rem_dev = None
        if desc == 'invite fresh':
            invited = Dev(n % POOL, n % POOL); n += 1
        elif desc == 'direct twin(sign of removed)':
            f = n % POOL; n += 1
            invited = Dev(set().union(*[d.s for d, _ in removals]), f)
        elif desc == 'direct twin(noise of removed)':
            f = n % POOL; n += 1
            invited = Dev(f, set().union(*[d.n for d, _ in removals]))
        elif desc == 'direct removed itself':
            invited = 'SAME'          # one of the removed devices, same key id
        m = re.match(r'^remove ([0-9a-f]{8})$', desc)
        accepted = b[0] == 'roster' and re.search(r'(^| )starter:[0-9a-f]{8}=Ok;', b[5]) is not None
        if not accepted: continue
        version += 1
        if m:
            sid = m.group(1)
            k = [x for x in body if x[1] == sid]
            if len(k) != 1: c2c_fail.append(('removed id not in body', case, step, sid)); continue
            removals.append((k[0][0], version)); rsid[sid] = k[0][0]
            body.remove(k[0])
        if invited == 'SAME':
            # the device re-added is one removed device: its short id appears later; bind then
            body.append([Dev(set().union(*[d.s for d, _ in removals]), set().union(*[d.n for d, _ in removals])), None])
            body[-1].append('same')
        elif invited is not None:
            body.append([invited, None])
        # probe draws
        n0 = n; n += 1
        R = len(removals); n += 2 * R
        tsm = body[:2]
        draws = {}
        for j, slot in enumerate(tsm):
            draws[j] = n % POOL; n += 1
        # bind unbound members from this step's probe lines (twin_sign_member order = body order)
        probe = [r for r in lines if r[1][0] in ('intake', 'propose', 'dintake')]
        tsm_ids = []
        for r in probe:
            mm = re.match(r'^twin_sign_member\(([0-9a-f]{8})\)', r[1][3])
            if mm and mm.group(1) not in tsm_ids: tsm_ids.append(mm.group(1))
        for slot, sid in zip(tsm, tsm_ids):
            if slot[1] is None:
                slot[1] = sid; first_listed.setdefault(sid, version); bind_kk(sid, slot[0], (case, step))
            elif slot[1] != sid: c2c_fail.append(('tsm order', case, step, slot[1], sid))
        for r in probe:
            mm = re.search(r' by ([0-9a-f]{8})$', r[1][3])
            if mm: first_listed.setdefault(mm.group(1), version)
        # 'direct removed itself' re-adds a removed key id: its identity is that removal's
        for slot in body:
            if len(slot) > 2 and slot[1] is not None and slot[1] in rsid:
                slot[0] = rsid[slot[1]]; del slot[2:]
        # fresh lines: C2c part 3
        fd = n0 % POOL
        on_member = fd == 0 or any(s[0].kk() and next(iter(s[0].s)) == fd for s in body)
        for r in probe:
            if r[1][0] == 'intake' and r[1][3] == 'fresh full':
                ism = r[1][5].startswith('Err(CandidateIsMember')
                fresh_check[(on_member, ism)] += 1
        # place twin_sign_member propose lines
        for r in probe:
            li, b2, h2 = r
            if b2[0] != 'propose': continue
            mm = re.match(r'^twin_sign_member\(([0-9a-f]{8})\) by ([0-9a-f]{8})$', b2[3])
            if not mm: continue
            sid, prop = mm.groups()
            j = tsm_ids.index(sid) if sid in tsm_ids else None
            if j is None or j >= len(tsm): results[li] = ('undecided', 'member not placed'); continue
            mdev = tsm[j][0]; a = draws[j]
            if PLANT_LINE is not None and li == PLANT_LINE: mdev = Dev(63, 63); a = 62   # C2a: indices shared with nothing
            frm = first_listed.get(prop)
            if frm is None: results[li] = ('undecided', 'proposer start unknown'); continue
            outs = set()
            for ms in mdev.s:
                # a removal whose identity IS the candidate (same key id) is not a twin of it (rn_diff.rs :376-380)
                live = [d for d, at in removals if at > frm and not (d.s == frozenset([ms]) and d.n == frozenset([a]))]
                sure = any((d.s == frozenset([ms])) or (d.n == frozenset([a])) for d in live)
                maybe = any((ms in d.s) or (a in d.n) for d in live)
                outs.add(True if sure else ('unsure' if maybe else False))
            if len(outs) != 1 or 'unsure' in outs: results[li] = ('undecided', f'{mdev} draw {a}'); continue
            share = outs.pop()
            elig = 'elig=1' in b2[4]
            tsm_agree[(share, elig)] += 1
            if share != elig: print('DISAGREE line', li + 1, '|'.join(b2), '|| head', h2[5], '| member', mdev, 'draw', a, 'from', frm, 'removals', [(d, at) for d, at in removals])
            results[li] = ('i' if share else 'none', f'{mdev} draw {a} from {frm}')

# report
mono = sorted(short_of_index.items())
rising = all(mono[k][1] < mono[k + 1][1] for k in range(len(mono) - 1))
print('C2c one index per short id:', 'HOLD' if not [f for f in c2c_fail if f[0].startswith(('index', 'id->'))] else 'BROKEN')
print('C2c (k,k) short ids rise with k:', 'HOLD' if rising else 'BROKEN', f'({len(mono)} indices bound)')
print('C2c fresh on starter/(k,k) member <=> CandidateIsMember:', dict(fresh_check),
      'HOLD' if fresh_check[(True, False)] == 0 and fresh_check[(False, True)] == 0 else 'BROKEN')
print('structure faults:', len([f for f in c2c_fail if not f[0].startswith(('index', 'id->'))]), c2c_fail[:5])
print('rebuild vs elig on every propose twin_sign_member line (share, elig):', dict(tsm_agree))
for k, v in Counter(r[0] for r in results.values()).items(): print('placed', k, v)
left = [i for i, (b, h) in enumerate(zip(B, H)) if b[0] == 'propose' and b[3].startswith('twin_sign_member(') and 'elig=1' in b[4] and b[5] == 'Ok' and h[5] == 'Err(CandidateRemoved)']
print('R2-candidate lines (propose twin_sign_member elig=1, base Ok, head CR):', len(left))
print('  of them placed (i):', sum(1 for i in left if results.get(i, ('?',))[0] == 'i'),
      '| none:', [ (i+1, results[i][1]) for i in left if results.get(i, ('?',))[0] == 'none'][:5],
      '| undecided:', [(i+1, results.get(i, ('missing',''))) for i in left if results.get(i, ('?',))[0] not in ('i', 'none')][:5])
if PLANT_LINE is not None: print('PLANT line', PLANT_LINE + 1, '->', results.get(PLANT_LINE))

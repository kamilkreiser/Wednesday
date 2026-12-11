#!/usr/bin/python3 -I
"""QA-PAIR-HARDEN comparer (check seat). Rules: STATUS "MY COMPARER RULES" (from <lb> section 6).
usage: qcompare.py <base.jsonl> <head.jsonl>      exit 0 pass, 1 fail
       qcompare.py --selftest                     decoder controls
"""
import json, re, sys

P = 2**255 - 19
D = (-121665 * pow(121666, P - 2, P)) % P
SQRT_M1 = pow(2, (P - 1) // 4, P)

def inv(a): return pow(a, P - 2, P)

def decode(b):
    """curve25519-dalek 4.1.3 CompressedEdwardsY::decompress: y = bytes with bit 255 masked (no y<p check);
    x from sqrt_ratio_i (nonnegative root), then negated if the sign bit is set (even when x = 0)."""
    yb = int.from_bytes(bytes(b), 'little')
    sign = yb >> 255
    y = (yb & ((1 << 255) - 1)) % P
    u = (y * y - 1) % P
    v = (D * y * y + 1) % P
    # sqrt_ratio_i
    x = (u * pow(v, 3, P)) * pow(u * pow(v, 7, P), (P - 5) // 8, P) % P
    chk = v * x * x % P
    if chk == u % P:
        pass
    elif chk == (-u) % P:
        x = x * SQRT_M1 % P
    elif u == 0:
        x = 0
    else:
        return None
    if x & 1:          # nonnegative root = even
        x = P - x
    if sign:
        x = (-x) % P
    return (x, y)

def add(p1, p2):
    x1, y1 = p1; x2, y2 = p2
    t = D * x1 * x2 * y1 * y2 % P
    x3 = (x1 * y2 + y1 * x2) * inv(1 + t) % P
    y3 = (y1 * y2 + x1 * x2) * inv(1 - t) % P
    return (x3, y3)

def small_order(b):
    pt = decode(b)
    if pt is None:
        return False
    q = pt
    for _ in range(3):
        q = add(q, q)
    return q == (0, 1)

def elem_of(fault):
    if not fault.startswith('SmallOrder'):
        return None
    m = re.search(r'elem: \[([0-9, ]+)\]', fault)
    if not m:
        return 'unparsable'
    b = [int(x) for x in m.group(1).split(',')]
    return b if len(b) == 32 else 'unparsable'

def to_inviter(fault):
    m = re.search(r'to_inviter: (true|false)', fault)
    return m.group(1) == 'true'

REFUSE = 'PakeMsg->Err(UnexpectedMessage("pake.msg"))'

def judge(b, h):
    """returns (kind, ok, why)"""
    elem = elem_of(b['fault'])
    if elem == 'unparsable':
        return ('R?', False, 'element bytes not parsable from fault text')
    in_class = elem is not None and small_order(elem)
    fields = ['inviter', 'joiner', 'inviter_failed', 'joiner_failed', 'fired', 'tag']
    if not in_class:
        diff = [f for f in fields if b.get(f) != h.get(f)]
        return ('R1', not diff, 'differs: ' + ','.join(diff) if diff else '')
    S = 'inviter' if to_inviter(b['fault']) else 'joiner'
    O = 'joiner' if S == 'inviter' else 'inviter'
    sd, sh, od, oh = b[S], h[S], b[O], h[O]
    kd = next((i for i, e in enumerate(sd) if e.startswith('PakeMsg->')), None)
    if kd is None:
        return ('R2', False, 'base S has no PakeMsg event')
    if sd[kd].startswith('PakeMsg->Err('):
        diff = [f for f in fields if b.get(f) != h.get(f)]
        return ('R1(base refused)', not diff, ','.join(diff))
    if sh[:kd] != sd[:kd]:
        return ('R2', False, 'S prefix differs')
    if len(sh) <= kd or sh[kd] != REFUSE:
        return ('R2', False, f'head S did not refuse at the pake message: {sh[kd] if len(sh) > kd else None}')
    if any(not e.endswith('->Err(Finished)') for e in sh[kd + 1:]):
        return ('R2', False, 'S has a non-Finished event after the refusal')
    if h[S + '_failed'] is not True:
        return ('R2', False, 'head S not failed')
    j = next((i for i, e in enumerate(oh) if e == 'Abort->Err(PeerAborted)'), None)
    if j is None:
        return ('R2', False, 'O never got the abort')
    if oh[:j] != od[:j]:
        return ('R2', False, 'O events before the abort differ from base')
    if any(not e.endswith('->Err(Finished)') for e in oh[j + 1:]):
        return ('R2', False, 'O has a non-Finished event after the abort')
    if h[O + '_failed'] is not True:
        return ('R2', False, 'head O not failed')
    if b['fired'] != h['fired']:
        return ('R2', False, 'fired differs')
    if h['tag'] != {'side': S, 'event': kd}:
        return ('R2', False, f'tag {h["tag"]}')
    return ('R2', True, '')

def main():
    if sys.argv[1] == '--selftest':
        # EIGHT_TORSION canonical encodings (curve25519-dalek constants, as compressed by the probe)
        enc = ['01' + '00' * 31, '00' * 32, 'ec' + 'ff' * 30 + '7f', '00' * 31 + '80']
        for e in enc:
            print('selftest', e[:8], 'small_order', small_order(bytes.fromhex(e)))
        bp = bytes.fromhex('5866666666666666666666666666666666666666666666666666666666666666')
        print('selftest basepoint small_order', small_order(bp), 'decodes', decode(bp) is not None)
        nd = (2).to_bytes(32, 'little')
        print('selftest y=2 decodes', decode(nd) is not None)
        return
    base = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
    head = [json.loads(l) for l in open(sys.argv[2]) if l.strip()]
    fails = 0
    if [x['id'] for x in base] != [x['id'] for x in head]:
        print('FAIL R0 id lists differ'); sys.exit(1)
    cnt = {}
    for b, h in zip(base, head):
        if (b['method'], b['fault']) != (h['method'], h['fault']):
            print('FAIL R0', b['id'], 'method/fault differ'); fails += 1; continue
        kind, ok, why = judge(b, h)
        cnt[(kind, ok)] = cnt.get((kind, ok), 0) + 1
        if not ok:
            fails += 1
            print('FAIL', kind, b['id'], why)
    print(f'inputs {len(base)}; ' + '; '.join(f'{k}{"" if ok else " FAIL"}: {n}' for (k, ok), n in sorted(cnt.items())) + f'; failures {fails}')
    sys.exit(1 if fails else 0)

main()

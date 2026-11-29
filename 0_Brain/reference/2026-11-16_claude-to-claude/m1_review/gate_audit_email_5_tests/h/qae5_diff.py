# QA-AUDIT-EMAIL-5 comparer (QA, new). usage: python3 -B -I qae5_diff.py <lib dir> <corpus.hex> <base.out> <head.out> <head grammar> <label> [maxshow]
# Rules R0-R4 as written in my STATUS at 04:20 before any run.
import sys, json
from multiprocessing import Pool
sys.path.insert(0, sys.argv[1]); import qae5_lib as L
CORP, BO, HO, HG, LAB = sys.argv[2:7]; MAXSHOW = int(sys.argv[7]) if len(sys.argv) > 7 else 3

def canon(sp): return sorted(set(sp))

def one(args):
    i, hx, bl, hl = args
    raw = bytes.fromhex(hx).decode()
    B = L.rec(bl); H = L.rec(hl); r = {'i': i}
    ident = bl.rstrip('\n') == hl.rstrip('\n'); r['ident'] = ident
    probs = []
    # R1 model, both sides
    for side, X in (('base', B), ('head', H)):
        if X['redact'] != L.mask(X['clean'], X['find']): probs.append(side + ':model-redact')
        if X['preview'] != L.trunc(L.mask(X['cleanw'], X['findw'])): probs.append(side + ':model-preview')
        if X['summ'] != L.summ_of(raw, X['redact']): probs.append(side + ':model-summary')
    if B['clean'] != H['clean'] or B['cleanw'] != H['cleanw']: probs.append('clean-differs')
    # R2 headline, positional
    hl_hits = []
    for col, txt in (('find', 'clean'), ('findw', 'cleanw')):
        bb = B[txt].encode()
        cb = L.covered(bb, B[col]); ch = L.covered(bb, H[col])
        lost = sorted(cb - ch)
        if lost: hl_hits.append('%s: base-covered byte %d not covered at head' % (col, lost[0]))
    cbw = L.covered(B['cleanw'].encode(), B['findw'])
    pv, shown = L.shown_positions(H['cleanw'], H['findw'], True)
    if pv != H['preview']: probs.append('head:preview-rebuild')
    x = sorted(shown & cbw)
    if x: hl_hits.append('preview shows base-masked byte %d' % x[0])
    if not H['summ'].startswith('E:') and H['summ'] != 'N':
        cbc = L.covered(B['clean'].encode(), B['find'])
        sm, shown2 = L.shown_positions(H['clean'], H['find'], False)
        if sm != H['summ']: probs.append('head:summary-rebuild')
        x = sorted(shown2 & cbc)
        if x: hl_hits.append('summary shows base-masked byte %d' % x[0])
    r['headline'] = hl_hits
    # R3
    for fc, ec in (('find', 'em'), ('findw', 'emw')):
        bf, hf, be, he = set(B[fc]), set(H[fc]), set(B[ec]), set(H[ec])
        if not bf <= hf: probs.append('R3i:%s' % fc)
        if hf != bf | (he - be): probs.append('R3ii:%s' % fc)
        if not be <= he: probs.append('R3iii:%s' % ec)
    # R4 (iv) classes of new emails spans (clean), my BASE-grammar clause values
    bor, cl = L.oracle(B['clean'], 'base', want_clauses=True)
    classes = []; unat = []
    for s, e in sorted(set(H['em']) - set(B['em'])):
        c = cl.get(s)
        if c is None or not c['a'] or c['b3'] or not (c['b1'] or c['b2'] or c['b4']):
            unat.append((s, e, c)); continue
        k = 'D(b1)' if c['b1'] else 'D(b2)' if c['b2'] else 'D4'
        classes.append((k, bool(c['b4']) and k != 'D4'))
    neww = sorted(set(H['emw']) - set(B['emw']))
    clw = (L.oracle(B['cleanw'], 'base', want_clauses=True)[1] if B['cleanw'] != B['clean'] else cl) if neww else {}
    for s, e in neww:
        c = clw.get(s)
        if c is None or not c['a'] or c['b3'] or not (c['b1'] or c['b2'] or c['b4']): unat.append(('w', s, e, c))
    r['classes'] = classes; r['unat'] = [str(u)[:200] for u in unat]
    # (vi) and the base self-test
    r['ora_head'] = canon(H['em']) != canon(L.oracle(H['clean'], HG)) or canon(H['emw']) != canon(L.oracle(H['cleanw'], HG))
    r['ora_base'] = canon(B['em']) != canon(bor) or canon(B['emw']) != canon(L.oracle(B['cleanw'], 'base'))
    r['probs'] = probs
    if not ident or hl_hits or probs or unat or r['ora_head'] or r['ora_base']:
        r['text'] = raw[:300]; r['bpv'] = B['preview'][:300]; r['hpv'] = H['preview'][:300]
        r['bem'] = B['em'][:8]; r['hem'] = H['em'][:8]
    return r

def gen():
    with open(CORP) as c, open(BO) as b, open(HO) as h:
        i = 0
        for x, y, z in zip(c, b, h):
            yield (i, x.strip(), y, z); i += 1
if __name__ == '__main__':
    nc = sum(1 for _ in open(CORP)); nb = sum(1 for _ in open(BO)); nh = sum(1 for _ in open(HO))
    assert nc == nb == nh, (nc, nb, nh)
    T = dict(label=LAB, grammar=HG, inputs=nc, identical=0, differing=0, headline=0, unattributed=0, ora_head=0, ora_base=0, problems=0,
             span={'D(b1)': 0, 'D(b2)': 0, 'D4': 0, 'D_with_b4': 0}, inp={'D(b1)': 0, 'D(b2)': 0, 'D4': 0, 'more_than_one_class': 0})
    first = {}
    with Pool(8) as pool:
        for r in pool.imap(one, gen(), chunksize=64):
            T['identical' if r['ident'] else 'differing'] += 1
            for k, w in r['classes']:
                T['span'][k] += 1; T['span']['D_with_b4'] += w
            ks = set(k for k, _ in r['classes'])
            for k in ks: T['inp'][k] += 1
            if len(ks) > 1: T['inp']['more_than_one_class'] += 1
            for key, cond in (('headline', r['headline']), ('unattributed', r['unat']), ('ora_head', r['ora_head']), ('ora_base', r['ora_base']), ('problems', r['probs'])):
                if cond:
                    T[key] += 1
                    first.setdefault(key, [])
                    if len(first[key]) < MAXSHOW: first[key].append({k: r[k] for k in ('i', 'text', 'bpv', 'hpv', 'bem', 'hem', 'headline', 'unat', 'probs') if k in r})
    T['first'] = first
    print(json.dumps(T, ensure_ascii=True))

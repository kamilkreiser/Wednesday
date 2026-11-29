# QA-AUDIT-EMAIL-4 differential (NEW code): model self-check, (b0) promise search, attribution (i)-(vi) with MY oracle
# on every input, class by byte, hosts by two definitions, survivors by the copied leak check.
# Usage: python3 -I -B qa4_diff.py <corpus prefix> <base.out> <head.out> <label> [--surv] [--hosts] [--orc old|new]
#   --orc: which grammar the head is expected to follow for (vi) ('new' default; 'old' for an item-A-alone copy)
import sys, json, os
from collections import Counter
sys.path.insert(0, '/private/tmp/claude-501/qae4/h')
from qa4_lib import *
a = sys.argv[1:]; PFX, OLD, NEW, LABEL = a[:4]
SURV = '--surv' in a; HOSTS = '--hosts' in a; ORCRULE = a[a.index('--orc') + 1] if '--orc' in a else 'new'
raws = [bytes.fromhex(l.strip()).decode() for l in open(PFX + '.hex')]
meta = [json.loads(l) for l in open(PFX + '.meta.jsonl')]
for m in meta:
    m.setdefault('tpl', m.get('template')); m.setdefault('sec', m.get('section')); m.setdefault('planted', [])
old = [rec(l) for l in open(OLD)]; new = [rec(l) for l in open(NEW)]
assert len(raws) == len(meta) == len(old) == len(new), (len(raws), len(meta), len(old), len(new))
def P(*x): print(f'[{LABEL}]', *x, flush=True)
bad = Counter()
for raw, o, nw in zip(raws, old, new):
    for x in (o, nw):
        if strip(raw) != x['clean']: bad['strip'] += 1
        if window(raw) != x['cleanw']: bad['window'] += 1
        if mask(x['clean'], x['find']) != x['redact']: bad['redact'] += 1
        if trunc(mask(x['cleanw'], x['findw'])) != x['preview']: bad['preview'] += 1
        if x['summ'] != summ_of(raw, x['redact']): bad['summary'] += 1
P(f'inputs {len(raws)}; model self-check mismatches (both sides): {dict(bad) or 0}')
# ---- oracle cache: per input, per (clean, window): old, new, lit, new-lowercase-xn
CACHE = PFX + '.qa4orc.json'
if os.path.exists(CACHE): ORC = json.load(open(CACHE))
else:
    ORC = []
    for raw in raws:
        row = []
        for t in (strip(raw), window(raw)):
            bt = t.encode(); tk = tokens(bt)
            if b'@' not in bt: row.append([[], [], [], []]); continue
            o = oracle(bt, pl=parts(bt, 'old', tk)); nn = oracle(bt, pl=parts(bt, 'new', tk))
            l = oracle(bt, pl=parts(bt, 'lit', tk)) if b'%' in bt else nn
            lc = oracle(bt, ok=dom_ok_lc, pl=parts(bt, 'new', tk)) if b'xn--' in bt.lower() else nn
            row.append([o, nn, l, lc])
        ORC.append(row)
    json.dump(ORC, open(CACHE, 'w'))
ORC = [[[sorted(tuple(x) for x in l) for l in kt] for kt in r] for r in ORC]
ob = [i for i, o in enumerate(old) if sorted(o['em']) != ORC[i][0][0] or sorted(o['emw']) != ORC[i][1][0]]
P(f'CONTROL base emails vs my oracle with the third lane end set: {len(ob)} inputs differ' + (f'; first #{ob[0]} {raws[ob[0]][:120]!r}' if ob else ''))
# ---- (b0)
def contained(O, N):
    j = 0
    for s, e in O:
        while j < len(N) and N[j][1] <= s: j += 1
        if not (j < len(N) and N[j][0] <= s and e <= N[j][1]): return (s, e)
    return None
b0 = [];
for i, (raw, o, nw) in enumerate(zip(raws, old, new)):
    hit = None
    for kc, kt in (('find', 'clean'), ('findw', 'cleanw')):
        bb = o[kt].encode(); x = contained(widen(bb, o[kc]), widen(bb, nw[kc]))
        if x: hit = f'{kc}: base span {x} {bb[x[0]:x[1]][:60]!r} not covered at head'; break
    if not hit:
        bb = o['cleanw'].encode()
        for s, e in widen(bb, o['findw']):
            seg = bb[s:e].decode('utf-8', 'ignore')
            if len(seg) < 4: continue
            for tag, txt, otxt in (('preview', nw['preview'], o['preview']), ('summary', nw['summ'], o['summ'])):
                if txt.startswith('E:') or txt == 'N': continue
                if seg in txt and seg not in otxt and seg not in o['cleanw'].replace(seg, '', 1):
                    hit = f'{tag} shows base-masked {seg[:60]!r}'; break
            if hit: break
    if hit: b0.append((i, meta[i]['sec'], meta[i]['tpl'], hit, raw[:140], o['preview'][:140], nw['preview'][:140]))
P(f'(b0) inputs where the head shows a byte the base masked: {len(b0)} of {len(raws)}' + (f'; FIRST {b0[0]}' if b0 else ''))
# ---- (e) differential with attribution
cnt = Counter(); byK = Counter(); multi = 0; firstu = None; orcd = Counter(); orcfirst = {}; secdiff = Counter()
hostsH1 = Counter(); hostsH2 = Counter(); hrows = []; multi_rows = []
for i, (raw, m, o, nw) in enumerate(zip(raws, meta, old, new)):
    for j, ke in ((0, 'em'), (1, 'emw')):
        got = sorted(nw[ke]); o_, nn, l, lc = ORC[i][j]
        exp = nn if ORCRULE == 'new' else o_
        if got != exp:
            k = 'OTHER'
            if ORCRULE == 'new' and got == l: k = 'never'   # impossible branch kept for clarity
            orcd[ke] += 1; orcfirst.setdefault(ke, (i, m['sec'], m['tpl'], raw[:140], got[:5], exp[:5]))
        if ORCRULE == 'new' and l != nn: orcd['named decision %: literal reading differs (' + ke + ')'] += 1; orcfirst.setdefault('pct ' + ke, (i, m['tpl'], raw[:140], nn[:5], l[:5]))
        if ORCRULE == 'new' and lc != nn: orcd['named decision xn-- case (' + ke + ')'] += 1; orcfirst.setdefault('xn ' + ke, (i, m['tpl'], raw[:140]))
    same = (merge(o['find']) == merge(nw['find']) and merge(o['findw']) == merge(nw['findw']) and o['redact'] == nw['redact']
            and o['preview'] == nw['preview'] and o['summ'] == nw['summ'])
    if same and sorted(o['em']) == sorted(nw['em']) and sorted(o['emw']) == sorted(nw['emw']): cnt['identical'] += 1; continue
    if same: cnt['differing in emails only (outputs equal)'] += 1
    cnt['differing'] += 1; secdiff[m['sec']] += 1
    why = []; ks = set(); mh = False
    for kc, ke, kt in (('find', 'em', 'clean'), ('findw', 'emw', 'cleanw')):
        bt = nw[kt].encode(); O, N = merge(o[kc]), merge(nw[kc]); oe, ne = set(o[ke]), set(nw[ke])
        if contained(O, N): why.append(f'(i) {kc}')
        if N != merge(o[kc] + nw[ke]): why.append(f'(ii) {kc}')
        if not oe <= ne: why.append(f'(iii) {ke}')
        if sorted(nw[ke]) != ORC[i][0 if kt == 'clean' else 1][1 if ORCRULE == 'new' else 0]: why.append(f'(vi) {ke}')
        if ne - oe:
            tk = tokens(bt); PO = parts(bt, 'old', tk); PN = parts(bt, 'new', tk)
            for sp in sorted(ne - oe):
                at = bt.find(b'@', sp[0])
                hit = None
                for (st, ui, en), (_, ui2, _) in zip(PO, PN):
                    if st <= at < ui and at >= ui2: hit = (st, ui, en, ui2); break
                if not hit: why.append(f'(iv) {ke} span {sp} not class C'); continue
                st, ui, en, ui2 = hit; K = cls_byte(bt[ui2])
                inside = {cls_byte(bt[k]) for k in range(ui2, at) if ends_part(bt, k, 'new') and not ends_part(bt, k, 'old')}
                if kc == 'find':
                    byK[K] += 1
                    if HOSTS:
                        if sp[1] == ui and ui < en and bt[ui] in b'/?#': hostsH1[K] += 1; hrows.append(('H1', i, m['tpl'], K, raw[:120], o['preview'][:120], nw['preview'][:120]))
                        lastat = bt.rfind(b'@', st, ui)
                        if at == lastat and sp[1] == ui: hostsH2[K] += 1
                ks.add(K)
                if len(inside) > 1: mh = True
    u = merge(o['find'] + nw['em']); uw = merge(o['findw'] + nw['emw']); red = mask(nw['clean'], u)
    if nw['redact'] != red or nw['preview'] != trunc(mask(nw['cleanw'], uw)) or nw['summ'] != summ_of(raw, red): why.append('(v) outputs')
    if why:
        cnt['unattributed'] += 1; firstu = firstu or (i, m['sec'], m['tpl'], raw[:160], o['preview'][:140], nw['preview'][:140], why[:4])
    else:
        cnt['attributed'] += 1; cnt['attributed ' + ('+'.join(sorted(ks)) if ks else '(no new emails span)')] += 1
        if mh: multi += 1; multi_rows.append((i, m['tpl'], raw[:100]))
P(f'(e) {dict(sorted(cnt.items()))}; inputs with more than one class in the sheltered stretch: {multi}')
P(f'(e) new spans (clean text) by class: {dict(sorted(byK.items()))}; differing by section: {dict(sorted(secdiff.items()))}')
if firstu: P('FIRST UNATTRIBUTED:', firstu)
P(f'(vi) head emails vs my oracle ({ORCRULE} grammar), every input: {dict(orcd) or 0}')
for k, v in orcfirst.items(): P(f'   first {k}:', v)
if multi_rows: P('   first multi:', multi_rows[0])
if HOSTS:
    P(f'hosts newly hidden, H1 (the last check: domain ends where the base part ended at / ? #): {dict(hostsH1)} total {sum(hostsH1.values())}')
    P(f'hosts newly hidden, H2 (the builder: last @ of the base part, span ends at the part end): {dict(hostsH2)} total {sum(hostsH2.values())}')
    with open(f'{PFX}.{LABEL}.hosts.tsv', 'w') as f:
        for r in hrows: f.write('\t'.join(map(str, r)) + '\n')
if SURV:
    from collections import defaultdict
    rows = defaultdict(Counter); ex = {}; ctl = Counter()
    for raw, m, o, nw in zip(raws, meta, old, new):
        outside = strip(raw)
        for ad in m['planted']: outside = outside.replace(ad, '')
        for ad in [x for x in m['planted'] if '@' in x]:
            oa = outside + '\x00' + '\x00'.join(y for y in m['planted'] if y != ad)
            ctl['planted'] += 1
            if leak(trunc(strip(raw)[:65536]), ad, oa): ctl['identity flags'] += 1
            c = rows[(m['sec'], m['tpl'])]; c['n'] += 1
            for tag, x in (('base', o), ('head', nw)):
                k = leak(x['preview'], ad, oa)
                if k == 'domain': c[tag + ' domain'] += 1
                elif k: c[tag + ' shown'] += 1
                if x['summ'].startswith('E:'): c[tag + ' sum refused'] += 1
                if tag == 'head' and k and (m['sec'], m['tpl']) not in ex: ex[(m['sec'], m['tpl'])] = (raw[:110], x['preview'][:110], k)
    tot = Counter()
    for c in rows.values(): tot.update(c)
    P(f'survivors: planted {tot["n"]}; address shown base {tot["base shown"]} -> head {tot["head shown"]}; domain only base {tot["base domain"]} -> head {tot["head domain"]}; summaries refused base {tot["base sum refused"]} head {tot["head sum refused"]}; leak control: identity previews flag {ctl["identity flags"]} of {ctl["planted"]}')
    with open(f'{PFX}.{LABEL}.surv.tsv', 'w') as f:
        for k in sorted(rows):
            c = rows[k]
            f.write('\t'.join(map(str, [k[0], k[1], c['n'], c['base shown'], c['head shown'], c['base domain'], c['head domain'], repr(ex.get(k, ''))])) + '\n')

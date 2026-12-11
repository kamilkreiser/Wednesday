import collections
Q='/private/tmp/qph-fc59c31'
d=[l for l in open(f'{Q}/logs/qph_p0.txt').read().split('\n') if l]; h=[l for l in open(f'{Q}/logs/qph_p1.txt').read().split('\n') if l]
print('lines D',len(d),'H',len(h))
diffs=[(a,b) for a,b in zip(d,h) if a!=b]
print('differing lines',len(diffs), collections.Counter(a.split('|')[1] for a,b in diffs))
bad=[]
for a,b in diffs:
    f=a.split('|'); g=b.split('|')
    if f[1]=='elem':
        ok = 'so=true' in f[4] and f[6]=='Ok' and g[6]=='Err(UnexpectedMessage("pake.msg"))'
    elif f[1]=='handle':
        ok = f[4]=='frameside_ok=true' and g[5]=='Err(UnexpectedMessage("pake.msg"))' and g[6]=='failed=true'
    elif f[1]=='e2e':
        ok = 'smallorder' in f[2]
    else: ok=False
    if not ok: bad.append((a,b))
print('differences outside the small-order class:',len(bad))
for x in bad: print('BAD',x)
el=[l.split('|') for l in h if l.startswith('QPH|elem|')]
so=[f for f in el if 'so=true' in f[4]]
print('H elem lines',len(el),'small-order lines',len(so),'all refused at H:',all(f[6]=='Err(UnexpectedMessage("pake.msg"))' for f in so))
print('distinct small-order encodings: canonical',len({f[3] for f in so if 'canon=true' in f[4]}),'non-canonical',len({f[3] for f in so if 'canon=false' in f[4]}))
print('non-canonical small-order:',sorted({f[2] for f in so if 'canon=false' in f[4]}))
nso=[f for f in el if 'so=false' in f[4]]
print('decodable not-small-order:',len(nso),'results H',collections.Counter(f[6] for f in nso),' nodecode:',collections.Counter(f[6] for f in el if f[4]=='nodecode'))
print('non-canonical NOT small-order (decodes):',sorted({f[2] for f in nso if 'canon=false' in f[4]}))
for l in h:
    if l.split('|')[1] in ('mixed','honest'): print(l)
for l in d+h:
    if l.startswith('QPH|handle|') and ('|torsion3|' in l or 'link' in l): print(l)
for l in d+h:
    if l.startswith('QPH|e2e|smallorder') or (l.startswith('QPH|e2e|code_honest') ): print(l)

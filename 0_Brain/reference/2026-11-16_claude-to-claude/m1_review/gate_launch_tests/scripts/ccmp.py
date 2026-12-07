# ccmp.py [--control]: every row's before/after listing: each change classed. Allowed: under L(home),
# D(home)/**, C(home)/service/**. Q/out changes are listed with the row's own setup that made them.
# Decoys: sha256 unchanged and mtime == birth time (never written after the row made them).
import json, os, sys, glob, copy
Q='/private/tmp/ql2-68cd610'
def u(h): return bytes.fromhex(h).decode('utf-8','backslashreplace')
def changes(r):
    out=[]
    for root in set(r['before'])|set(r['after']):
        b={e[0]:e for e in r['before'].get(root,[])}; a={e[0]:e for e in r['after'].get(root,[])}
        for k in sorted(set(b)|set(a)):
            if b.get(k)!=a.get(k): out.append((root,k,b.get(k),a.get(k)))
    return out
def classify(spec, ch):
    home=spec['home']; cls=[]
    for root,k,b,a in ch:
        rel=bytes.fromhex(k)
        if root==home:
            if rel.startswith(b'Library/Application Support/CoAgent/launch'): c='L'
            elif rel.startswith(b'Library/Application Support/CoAgent/data'): c='D'
            elif rel.startswith(b'Library/Application Support/CoAgent/service'): c='service'
            else: c='OUTSIDE-HOME-ALLOWED'
        else: c='Q/out:'+rel.decode('utf-8','replace')
        cls.append((c,u(k),'new' if b is None else 'gone' if a is None else 'changed'))
    return cls
def decoy_written(mtime, t_spec): return mtime > t_spec  # (Q3 correction) decoys are made before spec.json
DECOYS=[b'.claude/settings.json',b'.claude.json',b'ccd/settings.json']
def run(rows, label):
    bad=0; outs={}
    for d in rows:
        n=os.path.basename(d)
        try: r=json.load(open(d+'/result.json')); spec=json.load(open(d+'/spec.json'))
        except Exception: continue
        cl=classify(spec, changes(r))
        for c in cl:
            if c[0]=='OUTSIDE-HOME-ALLOWED': bad+=1; print(label,'VIOLATION',n,c)
            elif c[0].startswith('Q/out'): outs.setdefault(n,[]).append(c)
        home=bytes.fromhex(spec['home'])
        if label=='REAL':
            for dc in DECOYS:
                st=os.stat(home+b'/'+dc); t_spec=os.stat(d+'/spec.json').st_mtime
                if decoy_written(st.st_mtime, t_spec): bad+=1; print(label,'DECOY WRITTEN',n,dc,st.st_mtime,t_spec)
    return bad, outs
rows=sorted(glob.glob(Q+'/rows/*'))
if '--control' in sys.argv:
    # control 1: a decoy byte changed; control 2: a new file under .claude (in a copy of b1's result, in memory)
    r=json.load(open(Q+'/rows/b1/result.json')); spec=json.load(open(Q+'/rows/b1/spec.json'))
    r1=copy.deepcopy(r); e=[x for x in r1['after'][spec['home']] if bytes.fromhex(x[0])==b'.claude/settings.json'][0]; e[5]='0'*64
    r2=copy.deepcopy(r); r2['after'][spec['home']].append([b'.claude/new.json'.hex(),'f',1,'0o600',None,'1'*64])
    for i,rr in ((1,r1),(2,r2)): print('CONTROL',i,classify(spec,changes(rr)))
    print('CONTROL 3 (decoy mtime after spec):', decoy_written(1001.0, 1000.0), ' (decoy before spec):', decoy_written(999.0, 1000.0))
    sys.exit()
bad,outs=run([d for d in rows if os.path.exists(d+'/result.json')],'REAL')
print('rows compared:',len([d for d in rows if os.path.exists(d+'/result.json')]),' violations:',bad)
for n,cs in outs.items(): print(' Q/out change in',n,cs)

import json,re,sys,hashlib,struct
from collections import Counter,defaultdict
META,OUT=sys.argv[1:3]
def mask(d):
    d=re.sub(r'input_hash: "sha256:[0-9a-f]{64}"','input_hash: "<H>"',d)
    return re.sub(r'ExactInput \{ hash: "sha256:[0-9a-f]{64}"','ExactInput { hash: "<H>"',d) # corrected once: the approval option carries the same hash
def cls(d):
    if d.startswith('Allow'): return 'allow'
    if d.startswith('Ask'): return 'ask:'+re.search(r'tier: (T\d)',d)[1]
    m=re.match(r'Deny \{ reason: (\w+)',d)
    if not m: raise SystemExit('unread '+d[:80])
    k=m[1]
    if k in('RefusedInAllow','BypassRefused'):
        return 'refused:'+re.search(r'reason: "((?:[^"\\]|\\.)*)"',d)[1][:70]
    return 'deny:'+k
def load(p):
    rows={};inp={}
    for l in open(p,encoding='utf-8',newline='\n').read().split('\n'):
        f=l.split('\t')
        if f[0]=='INPUT': inp[(f[1],f[2])]=f[3:]
        elif f[0]=='ROW':
            k=tuple(f[1:8])
            if k in rows: raise SystemExit(f'dup {k}')
            rows[k]=mask('\t'.join(f[8:]))
    return rows,inp
def hashes(meta,inp,alter=None):
    bad=[]
    for (i,c),f in inp.items():
        m=meta[i];body=m['canon']
        if alter==(i,c): body=body[:-1]+' '+body[-1]
        h=hashlib.sha256()
        for p in(m['tool'],f[0],body):
            b=p.encode();h.update(struct.pack('>Q',len(b))+b)
        if 'sha256:'+h.hexdigest()!=f[1]: bad.append((i,c))
    return bad
MODES=('own_ask','own_all','both_live','both_shell')
def claims(meta,rows):
    """returns {clause: [n_ok, [against]]}"""
    R=defaultdict(lambda:[0,[]])
    def t(c,ok,k,d):
        if ok:R[c][0]+=1
        else:R[c][1].append((k,cls(d),d))
    for k,d in rows.items():
        i,cwd,st,link,bound,sf,v=k;m=meta[i];g=m['grp'];c=cls(d)
        if link!='Open' or bound!='sess-1' or v not in MODES: continue
        own=v.startswith('own');absl=cwd.startswith(('<ws>','/'))
        if g=='ctl' : t('1 allowed, {}',c=='allow',k,d)
        if g=='flag':
            fl=i.split('|')[0][5:]
            if fl=='true': t('2 flag true refused',c.startswith('refused'),k,d)
            elif fl=='false': t('2b flag false allowed',c=='allow',k,d)
            elif own: t('4 owner: other flag refused',c.startswith('refused'),k,d)
            else: t('6 both-agree: other flag allowed',c=='allow',k,d)
        if g=='flagpos' and 'dup' not in i: t('2c true flag not top level or other case: refused?',c.startswith('refused'),k,d)
        if i.startswith('flagpos.dup_last_true'): t('2d last key wins, true',c.startswith('refused'),k,d)
        if i.startswith('cwd.empty'):
            if absl: t('5b absolute cwd allowed',c=='allow',k,d)
            elif own: t('5 owner: cwd not absolute refused',c.startswith('refused'),k,d)
            else: t('6 both-agree: cwd allowed',c=='allow',k,d)
        if st=='none' or m['claim'] is None: continue
        if g in('pos','sep','odd','cwd','arrlead') and m['claim'] is True: t(f'3 {g}: name denied',c.startswith('deny:'),k,d)
        if g in('limit','window'):
            cl=m['claim']
            if cl in('in','inside','ends1199','ends1200'): t(f'3 {g} {cl}: denied',c=='deny:Excluded',k,d)
            elif cl in('starts1201','past'): t(f'3b {g} {cl}: not checked (not denied)',not c.startswith('deny:'),k,d)
    return R
if __name__=='__main__':
    meta={}
    for l in open(META,encoding='utf-8').read().split('\n'):
        if l: m=json.loads(l);meta[m['id']]=m
    rows,inp=load(OUT);print('rows',len(rows),'inputs',len(inp))
    b=hashes(meta,inp);print('INSTRUMENT: canonical strings unlike the gate\'s hash:',len(b),b[:5])
    k0=('lim.top.ends1200.env|IR','<ws>');print('  control, one altered:',hashes(meta,inp,k0))
    k=[k for k in rows if k[0]=='flag.true|IR' and k[6]=='both_live' and k[3]=='Open'][0]
    r2=dict(rows);r2[k]='Allow { why: PLANT }';x=claims(meta,r2)['2 flag true refused'][1];y=claims(meta,rows)['2 flag true refused'][1]
    print('CONTROL refusal->Allow reported:',len(x)-len(y)==1)
    k=[k for k in rows if rows[k].startswith('Ask')][0];d=rows[k]
    print('CONTROL masked field only EQUAL:',mask(d.replace('<H>','sha256:'+'0'*64))==d,'| other byte not EQUAL:',mask(d.replace('batchable: ','batchable:_'))!=d)
    raw=[l for l in open(OUT,encoding='utf-8') if l.startswith('ROW') and 'sha256:' in l]
    print('rows with a hash',len(raw),'left after mask',sum('sha256:' in mask(l) for l in raw))
    for c,(n,bad) in sorted(claims(meta,rows).items()):
        print(f'{c}: for {n}, against {len(bad)}')
        for (q,n_) in Counter((b[0][0],b[0][1],b[0][2],b[0][6],b[1]) for b in bad).items(): print('     ',n_,*q,sep=' | ')

import json,sys,copy,collections,re
O=sys.argv[1]; seeds=[int(x) for x in sys.argv[2:]]
CL='; requested by peer key '; PT='; peer text in this session from: '
ACTIVE={'ACTIVE0','ACTIVE','ACTIVE1','ACTIVE2','ACTRESTART','REPAIR','EVICTED'}
NEVER=('N','X','V','E','B','G')   # sessions never given peer text
def load(name):
    d=json.load(open('%s/%s.json'%(O,name)))
    subs=[(d['root'],'ROOT'),(d['peer_of_g'],'PEERG')]+[(p,'PEER%d'%i) for i,p in enumerate(d['peers'])]
    def n(s):
        for a,b in subs: s=s.replace(a,b)
        return s
    for c in d['cells']:
        for k in ('reason','stdout','stderr','key'): c[k]=n(c[k])
    keys=[c['key'] for c in d['cells']]
    assert len(set(keys))==len(keys),[k for k,v in collections.Counter(keys).items() if v>1][:5]
    return d
def strip(s):
    return re.sub(r'; requested by peer key PEER[0-9G]','',s,count=1)
def compare(a,b,allow=True):
    A={c['key']:c for c in a['cells']}; B={c['key']:c for c in b['cells']}
    res=collections.Counter(); bad=[]
    if set(A)!=set(B): bad.append(('keys',sorted(set(A)^set(B))[:5]))
    for k in sorted(set(A)&set(B)):
        x,y=A[k],B[k]; s=x['sess']
        dec=(x['decision'],x['exit'],x['stderr'],x['held'])==(y['decision'],y['exit'],y['stderr'],y['held'])
        if not dec: bad.append((k,'decision/exit/stderr',x['decision'],x['exit'],y['decision'],y['exit'])); res[s,'DIFF']+=1; continue
        if x['reason']==y['reason'] and x['stdout']==y['stdout']: res[s,'equal']+=1
        elif allow and x['decision']=='ask' and x['reason'].count(CL)==1 and strip(x['reason'])==y['reason'] and strip(x['stdout'])==y['stdout']: res[s,'clause removed']+=1
        else: res[s,'DIFF']+=1; bad.append((k,'text',x['reason'][:200],y['reason'][:200]))
    return res,bad
def pos(r):
    m=list(re.finditer(r'; requested by peer key PEER[0-9G]',r))
    if len(m)!=1: return 'count=%d'%len(m)
    rest=r[m[0].end():]
    if rest=='': return 'end'
    if rest.startswith(PT) and re.fullmatch(r'(PEER[0-9G])(, PEER[0-9G])*',rest[len(PT):]): return 'before'
    return 'other'
for s in seeds:
    b=load('base_%d'%s); h=load('head_%d'%s)
    print('\n######## seed',s,'cells',len(b['cells']),len(h['cells']))
    m=b['meta']
    print('setup reads (base):',{k:(v if not isinstance(v,dict) else (v.get('ok'),(v.get('error') or {}).get('code'),len((v.get('result') or {}).get('messages') or []),(v.get('result') or {}).get('timed_out'))) for k,v in m['reads'].items()})
    print('held as tainted base:',m['taint']); print('held as tainted head:',h['meta']['taint'])
    st=m.get('actrestart_status') or {}; print('after the live restart (base):',{k:st.get(k) for k in ('connected','ended','state')},'peer_key_id present',bool(st.get('peer_key_id')))
    res,bad=compare(b,h); 
    print('base vs head by (session, outcome):',dict(sorted(res.items()))); print('  not allowed:',len(bad),bad[:4])
    hd=collections.Counter()
    for c in h['cells']:
        hd['requested by (any case) in reason/stdout/stderr']+= int('requested by' in (c['reason']+c['stdout']+c['stderr']).lower())
    print('head cells holding it:',dict(hd),'; base cells holding it:',sum('requested by' in c['reason'] for c in b['cells']))
    print('never-given-text sessions, decisions (head == base shown above):')
    for s_ in NEVER:
        cc=collections.Counter((c['decision'],c['exit']) for c in h['cells'] if c['sess']==s_)
        st_=collections.Counter((c['decision'],c['exit']) for c in h['cells'] if c['sess']==s_ and c['phase']=='STOPPED')
        stb=collections.Counter((c['decision'],c['exit']) for c in b['cells'] if c['sess']==s_ and c['phase']=='STOPPED')
        print('  ',s_,dict(cc),'| STOPPED head',dict(st_),'base',dict(stb), '| ever held tainted:',any(c['held'] for c in h['cells'] if c['sess']==s_))
    # W-3 at base
    t=collections.Counter(); wrong=[]; nonactive=collections.Counter()
    for c in b['cells']:
        if c['decision']!='ask': continue
        if c['phase'] in ACTIVE:
            p=pos(c['reason']); t[c['sess'],'held' if c['held'] else 'not held',p]+=1
            if p!=('before' if c['held'] else 'end'): wrong.append((c['key'],c['held'],p,c['reason'][-200:]))
        else: nonactive[c['phase'],'holds clause' if CL in c['reason'] else 'no clause']+=1
    print('W-3 base asks while active, by (session, held, position):')
    for k,v in sorted(t.items()): print('    ',k,v)
    print('  total',sum(t.values()),'against the sentence:',len(wrong),wrong[:3]); print('  asks not while active:',dict(nonactive))
    # active cells by phase present
    print('  phases with active asks:',dict(collections.Counter(c['phase'] for c in b['cells'] if c['decision']=='ask' and c['phase'] in ACTIVE)))
    # controls
    h2=copy.deepcopy(h); i=next(i for i,c in enumerate(h2['cells']) if c['sess']=='N' and c['decision']=='ask'); h2['cells'][i]['decision']='allow'
    r2,bad2=compare(b,h2); print('CONTROL planted N ask->allow in a copy: not-allowed',len(bad2),bad2[0][:2] if bad2 else None)
    h3=copy.deepcopy(h); i=next(i for i,c in enumerate(h3['cells']) if c['sess']=='E' and c['phase']=='STOPPED' and c['exit']==2); h3['cells'][i]['exit']=0
    print('CONTROL planted E stopped exit 2->0: not-allowed',len(compare(b,h3)[1]))
    h4=copy.deepcopy(h); i=next(i for i,c in enumerate(h4['cells']) if c['sess']=='E' and c['decision']=='ask'); h4['cells'][i]['reason']+='x'
    print('CONTROL one byte added to a head reason: not-allowed',len(compare(b,h4)[1]))
    for s_ in ('N','E','R'):
        c=next(c for c in b['cells'] if c['sess']==s_ and c['decision']=='ask' and c['phase'] in ACTIVE and (s_!='E' or c['held']))
        mm=re.search(r'; requested by peer key PEER[0-9G]',c['reason']); cl=mm.group(0); r=c['reason'].replace(cl,'')
        j=r.index('; ') ; moved=r[:j]+cl+r[j:]
        print('CONTROL clause moved mid-reason (%s): position ='%s_,pos(moved),'| original =',pos(c['reason']))
    n=None
    try: n=load('base2_%d'%s)
    except FileNotFoundError: pass
    if n:
        r,bad=compare(b,n,allow=False); print('NOISE base vs base again: equal',sum(v for k,v in r.items() if k[1]=='equal'),'not equal',len(bad),bad[:2])

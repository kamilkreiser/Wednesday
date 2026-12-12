import sys;sys.argv=['x','/private/tmp/qk3n/o/meta.jsonl','/private/tmp/qk3n/o/p1.tsv'];sys.path.insert(0,'/private/tmp/qk3n/bin')
from judge import *
meta={}
for l in open(META,encoding='utf-8').read().split('\n'):
    if l: m=json.loads(l);meta[m['id']]=m
rows,inp=load(OUT);g=defaultdict(Counter);P=defaultdict(set)
for k,d in rows.items():
    m=meta[k[0]]
    if m['grp'] in('limit','window','limglue','glue') and k[2]!='none':
        v='none' if k[6]=='none' else 'modes'
        a=k[0].split('|')[0].split('.')
        key=(m['grp'],m['tool'].split('__')[-1] if m['grp']=='window' else '', a[2] if m['grp']in('limit','limglue') else '.'.join(a[1:-1]),k[2],v)
        g[key][cls(d)[:40]]+=1; P[key].add(tuple(m['pos'] or ()))
for k,v in sorted(g.items()): print(*k,dict(v),'pos',sorted(P[k])[:3])

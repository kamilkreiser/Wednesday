import sys;sys.argv=[sys.argv[0]]+sys.argv[1:]
sys.path.insert(0,'/private/tmp/qk3n/bin')
from judge import *
meta={}
for l in open(META,encoding='utf-8').read().split('\n'):
    if l: m=json.loads(l);meta[m['id']]=m
rows,inp=load(OUT)
for c,(n,bad) in sorted(claims(meta,rows).items()):
    g=defaultdict(Counter)
    for k,x,_ in bad: g[(k[0].split('|IR')[0].split('|WT')[0],k[2],x)][(k[0][-2:],k[6])]+=1
    print(f'{c}: for {n}, against {len(bad)}')
    for q,v in g.items(): print('    ',*q,'| tools x views:',len(v),'surfaces',set(v.values()))

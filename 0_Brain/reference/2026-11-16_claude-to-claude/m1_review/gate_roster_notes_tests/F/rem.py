import sys,re,runpy
from collections import Counter
# re-run qcmp_c1 logic collecting all fails: import module and monkeypatch report
ns=runpy.run_path('/private/tmp/qro-846fcbc/cmp/qcmp_c1.py',run_name='x')
cap={}
def rep(c,fails): cap['f']=fails; return 0
ns['main'].__globals__['report']=rep
ns['main'](sys.argv[1],sys.argv[2])
f=cap['f']; c=Counter()
for x in f:
    k=x[1]; c[(x[0],k[0],k[3].split('(')[0], k[4], x[2], x[3])]+=1
for k,v in sorted(c.items()): print(v,k)

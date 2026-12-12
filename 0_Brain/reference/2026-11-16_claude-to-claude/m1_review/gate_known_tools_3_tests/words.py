import re,subprocess
Q='/private/tmp/qk3n/o/'
W=re.compile(r'\b(never|every|only|always|all|nothing|none|no one)\b',re.I)
def added(p):
    f=None;o=[]
    for l in open(p,encoding='utf-8').read().split('\n'):
        if l.startswith('+++ '): f=l[6:];continue
        if l.startswith('+'): o.append((f,l[1:]))
    return o
import sys
for nm in('x4n.diff','n4n.diff'):
    a=added(Q+nm);print('==',nm,'added lines',len(a))
    ctl=[('c','Never at column 0'),('c','    it is all here')]
    print('  control hits',sum(bool(W.search(t)) for _,t in ctl),'of 2')
    for f,t in a:
        for m in W.finditer(t): print('  ',f.split('/')[-1],'|',m[0],'| …'+t[max(0,m.start()-70):m.end()+60]+'…')

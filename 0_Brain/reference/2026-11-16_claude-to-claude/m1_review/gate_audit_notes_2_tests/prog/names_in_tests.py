# every name-like token in the audit, audit-host and daemon tests at N that holds an ordinary word or a pass/pw next to one
import re,glob,os
W="compass encompass bypass surpass trespass overpass underpass passenger passengers passage passages passive upward upwards".split()
root='/private/tmp/qn2/n/crates'
hits={}
nfiles=0
for d,_,fs in os.walk(root):
    for f in fs:
        if not f.endswith('.rs') and not f.endswith('.txt') and not f.endswith('.json'): continue
        nfiles+=1
        s=open(os.path.join(d,f),errors='replace').read()
        for m in re.finditer(r'[A-Za-z0-9_.\-]+',s):
            t=m.group(0)
            if any(w in t.lower() for w in W):
                ln=s.count('\n',0,m.start())+1
                hits.setdefault(t,[]).append(os.path.relpath(os.path.join(d,f),root)+':'+str(ln))
print('files',nfiles)
for t,v in sorted(hits.items()): print(repr(t),len(v),v[:4])

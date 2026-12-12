"""ADDENDUM-1 step B: fresh archives of N3 (Q/n3c) and MI (Q/mic); every tree used again laid against its reference."""
import os, subprocess, sys, re
from collections import Counter
Q='/private/tmp/qa2n'; R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
N='e87103bedca836c86cdde01270a19e0cfeabe861'; M='1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac'; MI='7034b233cfd781eec5802c97550e67fd95d0bacb'
S='apps/desktop/src-tauri/'
def ex(d,s):
    os.mkdir(d); a=subprocess.Popen(['git','-C',R,'archive',s],stdout=subprocess.PIPE); x=subprocess.run(['tar','-x','-C',d],stdin=a.stdout); a.stdout.close(); assert a.wait()==0 and x.returncode==0; print('archive',s,'->',d)
def cmp(a,b):
    o=subprocess.run(['/usr/bin/python3','-B',Q+'/prog/trees.py',Q+'/'+a,Q+'/'+b],capture_output=True,text=True).stdout
    return {l[9:] for l in o.splitlines() if l.startswith('differs: ')}, o.splitlines()[-1]
ex(Q+'/n3c',N); ex(Q+'/mic',MI)
bad=0
def want(a,b,w,links=None):
    global bad
    d,last=cmp(a,b); ok=d==set(w); bad+=not ok
    print('OK ' if ok else 'BAD',f'{b} against {a}:',sorted(d) if len(d)<9 else f'{len(d)} paths','|',last); return d
want('n3c','ref',[])
WF,CK,MD,PR=S+'src/service/workfolder.rs',S+'src/plugin/checks.rs',S+'src/service/mod.rs',S+'tests/zz_qa2.rs'
gen=[S+'gen',S+'gen/schemas']+[S+'gen/schemas/'+x for x in('acl-manifests.json','capabilities.json','desktop-schema.json','macOS-schema.json')]
want('ref','o1',[WF]); want('ref','o2',[CK]); want('ref','o3',[MD]); want('ref','bm1p',[WF,PR])
want('ref','p1',[WF,PR]); want('ref','p2',[CK,PR]); want('ref','p3',[MD,PR]); want('ref','h',gen); want('ref','pf',gen+[PR])
pb=open(Q+'/prog/zz_qa2.rs','rb').read()
for k in('bm1p','p1','p2','p3','pf'): print('probe bytes equal to prog/zz_qa2.rs in',k,open(f'{Q}/{k}/{PR}','rb').read()==pb)
for a,b,p in(('o1','p1',WF),('o2','p2',CK),('o3','p3',MD),('m1','bm1p',WF)): print(f'mutated file of {b} equals {a}:',open(f'{Q}/{a}/{p}','rb').read()==open(f'{Q}/{b}/{p}','rb').read())
want('mic','mg',[])
g=lambda *a: subprocess.run(['git','-C',R,*a],capture_output=True,check=True).stdout
names=set(g('diff','--name-only',M,N).decode().split('\n'))-{''}
d=want('mg','gj',names|set()); print('git diff --name-only M N3:',len(names),'| extra folders or paths:',sorted(d-names),'missing:',sorted(names-d))
df=[p for p in names if p!='BACKLOG.md' and open(f'{Q}/gj/{p}','rb').read()!=open(f'{Q}/ref/{p}','rb').read()]; print('gj paths unlike Q/ref (BACKLOG aside):',df)
bl=lambda s:g('show',f'{s}:BACKLOG.md'); b,m,n=bl(M),bl(MI),bl(N); res=open(Q+'/gj/BACKLOG.md','rb').read()
K=re.compile(rb'^(<<<<<<<|=======$|>>>>>>>)',re.M); LL=lambda d:d.splitlines(keepends=True)
def sub(a,c):
    it=iter(c); return all(x in it for x in a)
def proofs(d):
    ls=LL(d); return {'no marker':not K.search(d),'base sub':sub(LL(b),ls),'MG sub':sub(LL(m),ls),'N3 sub':sub(LL(n),ls),'every line of a side':set(ls)<=set(LL(m))|set(LL(n)),'count':len(ls)==len(LL(m))+len(LL(n))-len(LL(b))}
print('BACKLOG proofs',proofs(res),len(res),'bytes; = main then the append:',res==m+n[len(b):])
ls=LL(res); k=len(LL(b))+2
print('controls fail: dropped',not all(proofs(b''.join(ls[:k]+ls[k+1:])).values()),'added',not all(proofs(b''.join(ls[:k]+[b'a line of neither side\n']+ls[k:])).values()),'marker',not proofs(b''.join(ls[:k]+[b'<<<<<<< x\n']+ls[k:]))['no marker'])
print('RESULT bad trees:',bad)

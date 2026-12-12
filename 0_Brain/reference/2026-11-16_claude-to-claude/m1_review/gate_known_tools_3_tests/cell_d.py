import subprocess,re,sys,hashlib
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
BD='/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/'
H='88fd7ba855d8a0b8364c385ab66a68178a434e87';N='1fb59430a3971eb89b3d11d5f7149a6f7dd6201f';N4='ecf58203a9d887c7226af1b61e6eb6aed490c6a5'
X4='d552acab558fe7800a35e7795241eada37ee174a';M='fc59c31c648cbfaf0d3c1846ca25af8904edc860';MN='1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac'
W='1efb5e1c0e5af890f0ab0b11199e84c26ee46bb9'
def g(*a,raw=False):
    o=subprocess.run(['git','-C',R,*a],capture_output=True)
    if o.returncode: raise SystemExit(f'git {a}: {o.stderr}')
    return o.stdout if raw else o.stdout.decode()
blob=lambda s,p:g('show',f'{s}:{p}',raw=True)
names=lambda a,b:g('diff','--name-only',a,b).split('\n')[:-1]
P='crates/coagent-policy/'
KN=P+'src/known.rs';T30=P+'tests/t30_own_inbox_tools.rs';PO='docs/POLICY.md';BL='BACKLOG.md'
print('== D1 paths')
for nm,a,b,al in(('X4..N4',X4,N4,{BL,KN,T30,PO}),('N4..N',N4,N,{BL,KN,PO})):
    d=names(a,b);print(nm,len(d),d,'outside:',[x for x in d if x not in al])
c=names(H,X4);print('control H..X4 through filter:',len([x for x in c if x not in{BL,KN,T30,PO}]),'outside of',len(c))
print('rev-list N4..N',g('rev-list','--count',f'{N4}..{N}').strip(),'N^',g('rev-parse',N+'^').strip()==N4)
print('== D2 hunks')
def hunks(a,b,p):
    out=[]
    for l in g('diff','-U0',a,b,'--',p).split('\n'):
        m=re.match(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@',l)
        if m: out.append([int(m[1]),int(m[2] or 1),int(m[3]),int(m[4] or 1),[]])
        elif out and l[:1] in('+','-'): out[-1][4].append(l)
    return out
allow={(X4,N4,KN):[(107,108)],(X4,N4,PO):[(165,165),(267,270),(871,875)],(N4,N,KN):[(109,112)],(N4,N,PO):[(165,165),(268,273),(662,662),(875,881)]}
def judge(al,show=True):
    bad=0
    for(a,b,p),rs in al.items():
        for h in hunks(a,b,p):
            lo,hi=h[0],h[0]+max(h[1],1)-1
            ok=any(x<=lo and hi<=y for x,y in rs); bad+=not ok
            if show: print(p,f'-{h[0]},{h[1]} +{h[2]},{h[3]}','in' if ok else 'OUTSIDE')
            elif not ok: print('  control reports',p,lo,hi)
    return bad
print('outside:',judge(allow))
al2=dict(allow);al2[(N4,N,PO)]=[(165,165),(268,273),(662,662)];print('control, one range out:',judge(al2,False))
for a,b in((X4,N4),(N4,N)):
    ls=[l for h in hunks(a,b,KN) for l in h[4]];print('known.rs lines',len(ls),'not doc:',[l for l in ls if not l[1:].lstrip().startswith('///')])
ls=[l for h in hunks(M,H,P+'src/action.rs') for l in h[4]];print('control action.rs not doc:',len([l for l in ls if not l[1:].lstrip().startswith('///')]))
print('t30 blob N4=N',blob(N4,T30)==blob(N,T30))
print('t30 hunks');[print('\n'.join(h[4])) for h in hunks(X4,N4,T30)]
a=blob(N4,PO).decode().split('\n')[661];b=blob(N,PO).decode().split('\n')[663]
ot='Text after the first 1 200 characters of a field: not checked against the exclusions |'
i=b.index('Text after the first 1 200 characters of a window');print('§8 prefix equal',a.endswith(ot) and a[:-len(ot)]==b[:i],'| old len',len(a),'new',len(b))
bx,b4,bn,bw=[blob(s,BL) for s in(X4,N4,N,W)]
print('BACKLOG prefix X4<W<N4<N',bw.startswith(bx),b4.startswith(bw),bn.startswith(b4),'sizes',len(bx),len(bw),len(b4),len(bn))
f=bytearray(bx);f[1000]^=1;print('control flipped byte',b4.startswith(bytes(f)))
print('== D3 removed lines');
for a,b in((X4,N4),(N4,N)):
    for p in(KN,PO,T30):
        for h in hunks(a,b,p):
            for l in h[4]:
                if l[0]=='-':print(p.split('/')[-1],l[:260])
print('== D4 blob equal H/N')
for p in['src/action.rs','src/engine.rs','src/bypass.rs','src/owner_mode.rs','src/glob.rs','src/rules.rs','src/shell/mod.rs','src/hash.rs','src/text.rs','red-controls.sh','Cargo.toml']: print(p,g('rev-parse',f'{H}:{P}{p}')==g('rev-parse',f'{N}:{P}{p}'))
for p in['Cargo.toml','Cargo.lock','rust-toolchain.toml']: print('root',p,g('rev-parse',f'{H}:{p}')==g('rev-parse',f'{N}:{p}'))
print('control known.rs',g('rev-parse',f'{H}:{KN}')==g('rev-parse',f'{N}:{KN}'))
print('src diff H..N:',g('diff','--name-only',H,N,'--',P+'src').split())
print('== D5 protected')
lb=open(BD+'2026-12-11_coagent_KNOWN-TOOLS_brief.md').read().split('\n')[116:134]
rows=[(re.search(r'`([^`]+)`',l)[1],re.search(r'[0-9a-f]{64}',l)[0]) for l in lb]
def chk(rows):
    r=[]
    for n_,h in rows:
        p='tests/'+n_
        if not p.startswith('crates'):p=P+p
        hh,hn=[hashlib.sha256(blob(s,p)).hexdigest() for s in(H,N)]
        if not(hh==hn==h): r.append((n_,'H=N',hh==hn,'N=table',hn==h))
    return r
print(len(rows),'rows; unlike:',chk(rows));r2=list(rows);r2[3]=(r2[3][0],'0'*64);print('control:',chk(r2))
print('== D6 landing');a=names(MN,N);b=names(M,H);print(len(a),a==b,'control',a==b[1:])
add=[l[1:] for l in g('diff',X4,N).split('\n') if l.startswith('+') and not l.startswith('+++')]
pat=re.compile(r'\bunsafe\b|^\s*pub\b')
print('added',len(add),'pub/unsafe',[l for l in add if pat.search(l)],'control',len([l for l in add+['    pub fn x()'] if pat.search(l)]))
print('== X')
print('parents',g('log','-1','--format=%P',X4).split()==[H,MN]); print('MN..X4=M..H',names(MN,X4)==names(M,H),'H..X4=M..MN',names(H,X4)==names(M,MN))
bid=lambda s,p:subprocess.run(['git','-C',R,'rev-parse','-q','--verify',f'{s}:{p}'],capture_output=True,text=True).stdout
print('lane blobs unlike',[p for p in names(M,H) if p!=BL and bid(X4,p)!=bid(H,p)],'main blobs unlike',[p for p in names(M,MN) if p!=BL and bid(X4,p)!=bid(MN,p)])
bm,bh,bmn=[blob(s,BL) for s in(M,H,MN)]
pr=lambda x:(x.startswith(bmn),x[len(bmn):]==bh[len(bm):]);print('BACKLOG proofs',pr(bx),'lane bytes',len(bh)-len(bm),'M prefix of H',bh.startswith(bm));f=bytearray(bx);f[-5]^=1;print('control',pr(bytes(f)))
mk=lambda x:sum(1 for l in x.decode().split('\n') if l.startswith(('<<<<<<<','>>>>>>>','|||||||')) or l=='=======');print('markers',mk(bx),mk(bn),'control',mk(bx+b'<<<<<<< x\n'))
def tree(ents):
    top={}
    for path,(mode,oid) in ents.items():
        h,_,t=path.partition('/')
        if t: top.setdefault(h,{})[t]=(mode,oid)
        else: top[h]=(mode,oid)
    items=[]
    for k,v in top.items():
        if isinstance(v,dict): items.append((k+'/', b'40000',k,tree(v)))
        else: items.append((k,v[0].lstrip('0').encode(),k,v[1]))
    items.sort(key=lambda i:i[0].encode())
    body=b''.join(m+b' '+k.encode()+b'\0'+bytes.fromhex(o) for _,m,k,o in items)
    return hashlib.sha1(b'tree %d\0'%len(body)+body).hexdigest()
def ents(s):
    e={}
    for l in g('ls-tree','-r','-z',s).split('\0')[:-1]:
        m,p=l.split('\t',1);mode,_,oid=m.split();e[p]=(mode,oid)
    return e
T=lambda s:g('rev-parse',s+'^{tree}').strip()
eh,em=ents(H),ents(MN);print('control trees',tree(eh)==T(H),tree(em)==T(MN))
d=dict(em)
for p in names(M,H):
    if p==BL: continue
    if p in eh:d[p]=eh[p]
    else:d.pop(p,None)
nb=bmn+bh[len(bm):];d[BL]=(em[BL][0],hashlib.sha1(b'blob %d\0'%len(nb)+nb).hexdigest())
print('derived',tree(d),'X4 tree',T(X4),tree(d)==T(X4))
print('message lines',[l for l in g('log','-1','--format=%B',X4).split('\n') if l])

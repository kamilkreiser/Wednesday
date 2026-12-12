import subprocess,re,hashlib,sys
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
LB='/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-11_coagent_DAEMON-LEFTOVERS_brief.md'
H,H1,D,M,X=[l for l in '''58ef160ff9a6bd792f2dc1c3f664e3fcd24731c3 cf0e2bea9e9359dad177ee15093d2430eed1ba01 d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac 78e12ef57da6061af95b11f9e4f0ac4b457415ab'''.split()]
def g(*a): return subprocess.run(['git','-C',R,*a],check=True,capture_output=True).stdout
def names(a,b): return sorted(g('diff','--no-renames','--name-only',a,b).decode().split('\n')[:-1])
def show(s,p): return g('show',s+':'+p)
def blob(s,p):
    r=subprocess.run(['git','-C',R,'rev-parse','--verify','-q',s+':'+p],capture_output=True); return r.stdout.decode().strip() or 'ABSENT'
bad=[]
def ck(n,ok,extra=''):
    print(('OK   ' if ok else 'FAIL ')+n,extra); 
    if not ok: bad.append(n)
cd='crates/coagent-daemon/'
SC=['BACKLOG.md',cd+'src/engine.rs',cd+'tests/dl_cert_line.rs',cd+'tests/dl_orphan.rs',cd+'tests/dl_saved_port.rs','docs/DAEMON.md','scripts/red-controls-daemon.sh']
open('/private/tmp/qdl2-58ef160/work/scope.pat','w').write('\n'.join(SC)+'\n')
xh=names(X,H)
ck('D1 X..H paths == Scope (7)',[p for p in xh if p not in SC]==[] and set(SC)<=set(xh),len(xh))
ctl=[p for p in names(D,M) if p not in SC]; ck('D1 control: filter over D..M non-empty',len(ctl)>0,len(ctl))
def s2(a,b):
    out=[];f=None;plus=[]
    for l in g('diff','-U0',a,b,'--','crates').decode().split('\n'):
        if l.startswith('diff --git'): f=l.split(' b/')[-1]; hd=True; continue
        if l.startswith('@@'): hd=False; continue
        if hd: continue
        if re.match(r'^crates/[^/]+/(src/|build\.rs$)',f) and l[:1] in '+-' and l:
            plus.append(l)
            if not l[1:].lstrip(' ').startswith('//'): out.append((f,l))
    return out,plus
c,_=s2(D,H1); ck('D2 S2 control D..H1 nonzero',len(c)>0,len(c))
c,pl=s2(X,H); ck('D2 S2 X..H == 0',len(c)==0,(len(c),'changed product lines:',len(pl))); [print('     ',l) for l in pl]
def hunks(f):
    hs=[];cur=None
    for l in g('diff','-U0',X,H,'--',f).decode().split('\n'):
        m=re.match(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@',l)
        if m: cur=[m.groups(),[],[]]; hs.append(cur)
        elif cur and l[:1]=='-': cur[1].append(l[1:])
        elif cur and l[:1]=='+': cur[2].append(l[1:])
    return hs
for f in SC:
    print('  --',f)
    for h in hunks(f):
        print('     hunk',h[0],'-%d +%d'%(len(h[1]),len(h[2])))
        for l in h[1]: print('       -',l)
        if f.endswith('DAEMON.md') or f.endswith('.sh'):
            for l in h[2]: print('       +',l)
mi=sum(len(h[1]) for f in SC[2:4] for h in hunks(f)); ck('D3 dl_orphan, dl_cert_line: no line removed',mi==0)
hs=hunks(SC[4]); ck('D3 dl_saved_port: only the import removed',[l for h in hs for l in h[1]]==['use std::time::Duration;'] and hs[0][2]==['use std::time::{Duration, Instant};'] and len(hs)==2)
sx,sh=show(X,SC[4]),show(H,SC[4]); ck('D3 dl_saved_port: rest appended (X file with import swapped is a byte prefix)',sh.startswith(sx.replace(b'use std::time::Duration;',b'use std::time::{Duration, Instant};',1)))
h=hunks(SC[6]); s=show(H,SC[6]).decode(); i=s.index('ROWS=('); row='\n'.join(h[0][2]); j=s.index('\n)\n',i)
ck('D3 red script: one row inside ROWS',len(h)==1 and len(h[0][2])==1 and h[0][1]==[] and i<s.index(row)<j)
d=show(H,'docs/DAEMON.md').decode().split('\n'); a=[n for n,l in enumerate(d,1) if 'Daemon leftovers (lane DAEMON-LEFTOVERS)' in l and l.startswith('#')][0]
b=[n for n,l in enumerate(d,1) if n>a and l.startswith('#')][0]
hh=hunks('docs/DAEMON.md'); ck('D3 DAEMON.md hunks inside the section',all(a<int(x[0][2]) and int(x[0][2])+len(x[2])<=b for x in hh),(a,b))
# text: old section text with whitespace normalised plus exactly the three sentences
norm=lambda t:' '.join(t.split())
dx=norm(show(X,'docs/DAEMON.md').decode()); dh=norm(show(H,'docs/DAEMON.md').decode())
import difflib
A,B=dx.split(' '),dh.split(' ')
ops=[o for o in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes() if o[0]!='equal']
for o in ops: print('      word op',o[0],'old:',' '.join(A[o[1]:o[2]]),'| new:',' '.join(B[o[3]:o[4]]))
ck('D3 DAEMON.md: three pure insertions by words',[o[0] for o in ops]==['insert']*3)
bx,bh=show(X,'BACKLOG.md'),show(H,'BACKLOG.md'); ck('D3 BACKLOG X prefix of H',bh.startswith(bx),(len(bx),len(bh)))
fl=bytearray(bx); fl[1000]^=1; ck('D3 control flipped byte reported',not bh.startswith(bytes(fl)))
mh,dh1=names(M,H),names(D,H1); ck('D4 M..H == D..H1',mh==dh1,len(mh)); ck('D4 control: dropped name reported',mh!=dh1[1:])
for p in mh:
    if p not in xh: ck('D4 blob H1==H '+p,blob(H1,p)==blob(H,p))
tb=[l.split('  ',1) for l in open(LB).read().split('\n')[203:232] if re.match(r'^[0-9a-f]{64}  ',l)]
def prot(t): return [p for s_,p in t if hashlib.sha256(show(H,p)).hexdigest()!=s_]
ck('D5 protected sha256 25 equal',len(tb)==25 and prot(tb)==[],len(tb))
t2=[list(x) for x in tb]; t2[7][0]='0'+t2[7][0][1:] if t2[7][0][0]!='0' else '1'+t2[7][0][1:]; ck('D5 control: changed hash reported',prot(t2)==[tb[7][1]],prot(t2))
cr=[l.split('\t')[1] for l in g('ls-tree',H,'crates/').decode().split('\n')[:-1]]
for p in ['apps']+[c for c in cr if c!='crates/coagent-daemon']: ck('D5 tree M==H '+p,blob(M,p)==blob(H,p),blob(H,p)[:12])
for p in ['src/relay_child.rs','build.rs','tests/common','tests/gate','tests/rr_support']: ck('D5 H1==H '+p,blob(H1,cd+p)==blob(H,cd+p)!='ABSENT',blob(H,cd+p)[:12])
ck('D5 H1==H M0-OUTCOMES',blob(H1,'docs/M0-OUTCOMES.md')==blob(H,'docs/M0-OUTCOMES.md'))
ck('D5 control engine.rs differs',blob(H1,SC[1])!=blob(H,SC[1]))
def danger(t):
    r=[];f=''
    for l in t.split('\n'):
        if l.startswith('+++ '): f=l; continue
        if l.startswith('+') and ((re.search(r'\bunsafe\b',l) and '.rs' in f) or (re.match(r'^\+\s*pub\b',l) and '.rs' in f) or 'Cargo.' in f or re.match(r'^\+\s*extern crate',l)): r.append(l)
    return r
t=g('diff',X,H).decode(); ck('D6 no unsafe/pub/dependency',danger(t)==[],danger(t))
t3=t.replace('+++ b/'+SC[1]+'\n','+++ b/'+SC[1]+'\n+    pub fn planted() { unsafe {} }\n'); ck('D6 control planted found',len(danger(t3))==1)
print('=== X')
ck('X1 parents',g('log','-1','--format=%P',X).decode().split()==[H1,M])
ck('X2 M..X == D..H1',names(M,X)==dh1,len(dh1)); dm=names(D,M); ck('X2 H1..X == D..M',names(H1,X)==dm,len(dm))
for p in dh1:
    if p!='BACKLOG.md': ck('X3 blob X==H1 '+p,blob(X,p)==blob(H1,p))
ck('X3b blobs X==M on main paths but BACKLOG',all(blob(X,p)==blob(M,p) for p in dm if p!='BACKLOG.md'))
bm,bd,b1=show(M,'BACKLOG.md'),show(D,'BACKLOG.md'),show(H1,'BACKLOG.md')
ck('X4 M BACKLOG prefix',bx.startswith(bm),(len(bm),len(bx),bx.count(b'\n'),blob(X,'BACKLOG.md'))); ck('X4 D prefix of H1',b1.startswith(bd)); ck('X4 rest == lane bytes',bx[len(bm):]==b1[len(bd):],len(b1)-len(bd))
fl=bytearray(bx); fl[-5]^=1; ck('X4 control flipped byte reported',bytes(fl)[len(bm):]!=b1[len(bd):])
mk=lambda b:len(re.findall(rb'^(?:<<<<<<<|=======$|>>>>>>>)',b,re.M)); ck('X5 markers 0',mk(bx)==0 and mk(bh)==0); ck('X5 control planted',mk(bx+b'<'*7+b' x\n')==1)
# tree rebuild
def flat(s): 
    o={}
    for e in g('ls-tree','-r','-z',s).decode().split('\0')[:-1]:
        m,p=e.split('\t',1); md,ty,i=m.split(); o[p]=(md,i)
    return o
def mktree(fm):
    tr={}
    for p,v in fm.items():
        q=p.split('/'); n=tr
        for x in q[:-1]: n=n.setdefault(x,{})
        n[q[-1]]=v
    def wr(n):
        es=[]
        for k,v in n.items():
            if isinstance(v,dict): es.append((k.encode()+b'/',b'40000 '+k.encode()+b'\0'+bytes.fromhex(wr(v))))
            else: es.append((k.encode(),v[0].encode()+b' '+k.encode()+b'\0'+bytes.fromhex(v[1])))
        b=b''.join(e for _,e in sorted(es)); return hashlib.sha1(b'tree %d\0'%len(b)+b).hexdigest()
    return wr(tr)
rt=lambda s:g('rev-parse',s+'^{tree}').decode().strip()
fM,f1=flat(M),flat(H1); ck('X6 control own program: H1 tree',mktree(f1)==rt(H1),rt(H1)); ck('X6 control M tree',mktree(fM)==rt(M),rt(M))
z=dict(fM)
for p in dh1: z[p]=f1[p]
body=bm+b1[len(bd):]; z['BACKLOG.md']=(fM['BACKLOG.md'][0],hashlib.sha1(b'blob %d\0'%len(body)+body).hexdigest())
ck('X6 derived tree == X^{tree}',mktree(z)==rt(X),(mktree(z),rt(X))); print('H tree',rt(H))
print('X message:',repr(g('log','-1','--format=%B',X).decode()))
print('FAILED:',bad or 'none')

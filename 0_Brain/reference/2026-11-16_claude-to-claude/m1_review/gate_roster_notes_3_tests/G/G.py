# G.py A|B <MG or ANG> : trial join of N3 with that commit, in the scratch repository only
import subprocess,sys,os,re,hashlib
Q='/private/tmp/r3qa'; R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'; SR=Q+'/sr'
N3='8424e22b12a3de50cd2cb4b4cd54090385a6c95d'; M='1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac'
which,OTH=sys.argv[1],sys.argv[2]
E={'HOME':Q+'/home','TMPDIR':Q+'/tmpd','GIT_CONFIG_GLOBAL':'/dev/null','GIT_CONFIG_NOSYSTEM':'1','PATH':os.environ['PATH']}
def g(*a,ck=True): return subprocess.run(['git','-C',R,*a],capture_output=True,check=ck)
def out(*a): return g(*a).stdout.decode().strip()
def s(*a,wt=None,ck=True):
  c=['git','-c','user.name=check','-c','user.email=check@invalid','-c','commit.gpgsign=false','-c','merge.conflictStyle=diff3','--git-dir='+SR+'/.git','--work-tree='+(wt or SR)]
  p=subprocess.run(c+list(a),capture_output=True,env=E,cwd=wt or SR)
  if ck and p.returncode: print('FAILED',a,p.returncode,p.stdout.decode()[-600:],p.stderr.decode()[-600:]); sys.exit(1)
  return p
def so(*a,**k): return s(*a,**k).stdout.decode().strip()
def tree(sha,d):
  if not os.path.isdir(d):
    os.mkdir(d); a=subprocess.Popen(['git','-C',R,'archive',sha],stdout=subprocess.PIPE); subprocess.run(['tar','-x','-C',d],stdin=a.stdout,check=True); a.wait()
print('cat-file',out('cat-file','-t',OTH))
for a,b in ((OTH,N3),(N3,OTH),(M,OTH)): print('is-ancestor',a[:8],b[:8],'rc',g('merge-base','--is-ancestor',a,b,ck=False).returncode)
base=out('merge-base',N3,OTH); print('merge base',base,'is M',base==M)
po,pn=[set(out('diff','--name-only',base,x).split('\n')) for x in (OTH,N3)]; print('paths of the other side',len(po),sorted(po) if len(po)<40 else ''); print('shared',sorted(po&pn))
bb,bo,bn=[g('show',x+':BACKLOG.md').stdout for x in (base,OTH,N3)]; print("base BACKLOG a byte prefix of the other's",bo.startswith(bb),"of N3's",bn.startswith(bb))
if not os.path.isdir(SR): os.mkdir(SR); subprocess.run(['git','init','-q','-b','root',SR],env=E,check=True); print('remotes',repr(so('remote')))
def commit(br,sha,d,frm=None):
  tree(sha,d)
  if s('rev-parse','-q','--verify','refs/heads/'+br,ck=False).returncode==0: print('branch',br,'present'); return
  if frm: s('branch',br,frm)
  s('symbolic-ref','HEAD','refs/heads/'+br); s('add','-A','-f',wt=d); s('commit','-q','--allow-empty','-m',br,wt=d)
  t,w=so('rev-parse',br+'^{tree}'),out('rev-parse',sha+'^{tree}'); print('branch',br,'tree',t,'project',w,'equal',t==w,'parents',so('log','-1','--format=%p',br) or '(root)')
  if t!=w: print('STOP Q1 for (G)'); sys.exit(1)
gb=Q+'/gb'; r0,nb='root','n'
if which=='B':
  f=open(Q+'/gbase.txt').read().strip()
  if f!=base: gb,r0,nb=Q+'/gb2','root2','n2'
else: open(Q+'/gbase.txt','w').write(base)
if r0=='root2' and s('rev-parse','-q','--verify','refs/heads/root2',ck=False).returncode:
  s('symbolic-ref','HEAD','refs/heads/root2')
commit(r0,base,gb); commit(nb,N3,Q+'/gn',r0)
side,dst,jb=('m',Q+'/gm','a') if which=='A' else ('an',Q+'/gan','b')
commit(side,OTH,dst,r0)
s('checkout','-q','-f','-b',jb,nb); print('base git will use',so('merge-base',jb,side)==so('rev-parse',r0))
p=s('merge','--no-ff','--no-edit',side,ck=False); print('join rc',p.returncode,p.stdout.decode().strip()[-400:])
conf=so('diff','--name-only','--diff-filter=U').split(); print('conflicted',conf)
if conf:
  if not set(conf)<={'BACKLOG.md','docs/M0-OUTCOMES.md'}: print('NOT RESOLVED: other paths'); sys.exit(2)
  for c in conf:
    f=SR+'/'+c; raw=open(f,'rb').read(); L=raw.split(b'\n'); res=[]; i=0; h=[]
    open(f'{Q}/logs/G_{which}_{os.path.basename(c)}.conflicted.hex','w').write('\n'.join(raw.hex()[k:k+64] for k in range(0,len(raw.hex()),64))+'\n'); print('conflicted copy sha256',hashlib.sha256(raw).hexdigest())
    while i<len(L):
      if L[i].startswith(b'<<<<<<< '):
        a=i+1; x=next(k for k in range(a,len(L)) if L[k].startswith(b'||||||| ')); y=next(k for k in range(x,len(L)) if L[k]==b'======='); z=next(k for k in range(y,len(L)) if L[k].startswith(b'>>>>>>> '))
        h.append((i+1,x-a,y-x-1,z-y-1))
        if y-x-1: print('NOT RESOLVED: base part not empty',h); sys.exit(2)
        res+=L[y+1:z]+L[a:x]; i=z+1
      else: res.append(L[i]); i+=1
    print(c,'hunks (line, N3 side, base part, other side)',h)
    rb=b'\n'.join(res); B,O,S=[g('show',x+':'+c).stdout for x in (base,OTH,N3)]
    def sub(a,b):
      it=iter(b); return all(x in it for x in a)
    def proofs(t):
      l=t.split(b'\n'); b_,o_,n_=[x.split(b'\n') for x in (B,O,S)]; sides=set(o_)|set(n_)
      return dict(marker=not any(re.match(rb'^(<<<<<<<|=======$|>>>>>>>)',x) for x in l),base=sub(b_,l),other=sub(o_,l),n3=sub(n_,l),lines=all(x in sides for x in l),count=len(l)==len(b_)+(len(o_)-len(b_))+(len(n_)-len(b_)))
    print('result lines',rb.count(b'\n'),'proofs',proofs(rb))
    l=rb.split(b'\n'); u=next(x for x in O.split(b'\n') if x and l.count(x)==1 and x not in B.split(b'\n')); d=list(l); d.remove(u)
    print('control, a line of the other side dropped',proofs(b'\n'.join(d))); print('control, a foreign line',proofs(rb+b'zz foreign\n')); print('control, a marker',proofs(rb+b'<<<<<<< x\n')['marker'])
    if not all(proofs(rb).values()): print('PROOF FAILS'); sys.exit(2)
    open(f,'wb').write(rb); s('add',c)
  s('commit','-q','--no-edit')
jt=so('rev-parse',jb+'^{tree}'); print('joined tree',jt)
for p in ('crates/coagent-roster','crates/coagent-proto','crates/coagent-crypto','scripts/red-controls-roster.sh'):
  a=so('rev-parse',f'{jb}:{p}'); b=out('rev-parse',f'{N3}:{p}'); print('id',p,a[:12],b[:12],'equal',a==b)
for p in ('Cargo.lock','crates/coagent-daemon'): print('id',p,so('rev-parse',f'{jb}:{p}')[:12],'other side',out('rev-parse',f'{OTH}:{p}')[:12])
x=Q+('/ga' if which=='A' else '/gj'); os.mkdir(x); a=subprocess.Popen(['git','--git-dir='+SR+'/.git','archive',jb],stdout=subprocess.PIPE,env=E); subprocess.run(['tar','-x','-C',x],stdin=a.stdout,check=True); a.wait(); print('exported',x)
for c in sorted(os.listdir(x+'/crates')):
  if any(q.startswith(f'crates/{c}/') for q in po) and 'coagent-roster' in out('show',f'{OTH}:crates/{c}/Cargo.toml'): print('dependant changed by the other side:',c)

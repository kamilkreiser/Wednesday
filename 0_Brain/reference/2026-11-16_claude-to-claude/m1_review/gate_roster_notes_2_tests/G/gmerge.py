# (G): scratch repo, tree proofs, merge of N with ANG, program resolution. usage: gmerge.py <ANG sha>
import subprocess,os,sys,hashlib,re
Q='/private/tmp/qrn2-7c16ef9'; repo=os.environ['repo']; N,D=os.environ['N'],os.environ['D']; AN=sys.argv[1]; G=Q+'/mg'
env=dict(os.environ,HOME=Q+'/home',TMPDIR=Q+'/tmpd',GIT_CONFIG_GLOBAL='/dev/null',GIT_CONFIG_NOSYSTEM='1')
def g(*a,ok=True,wt=None):
    r=subprocess.run(['git','-C',G,'-c','user.name=check','-c','user.email=check@invalid','-c','commit.gpgsign=false','-c','merge.conflictStyle=diff3',*( ['--work-tree='+wt] if wt else []),*a],capture_output=True,env=env)
    if ok and r.returncode: sys.exit(f'git {a}: {r.stderr.decode()}')
    return r
rr=lambda *a:subprocess.run(['git','-C',repo,*a],capture_output=True,check=True).stdout
for s,d in ((D,'gd'),(N,'gn'),(AN,'gan')):
    os.mkdir(f'{Q}/{d}'); p=subprocess.Popen(['git','-C',repo,'archive',s],stdout=subprocess.PIPE); subprocess.run(['tar','-x','-C',f'{Q}/{d}'],stdin=p.stdout,check=True)
os.mkdir(G); g('init','-q')
bad=0
def commit(branch,d,sha,parent):
    global bad
    g('symbolic-ref','HEAD','refs/heads/'+branch)
    if parent: g('update-ref','refs/heads/'+branch,parent)
    g('read-tree','--empty'); g('add','-A','-f',wt=f'{Q}/{d}'); g('commit','-q','-m',branch,wt=f'{Q}/{d}')
    t=g('rev-parse',branch+'^{tree}').stdout.decode().strip(); w=rr('rev-parse',sha+'^{tree}').decode().strip(); print('tree proof',branch,t,'OK' if t==w else 'DIFFERS '+w); bad+=t!=w
    return g('rev-parse',branch).stdout.decode().strip()
b=commit('base','gd',D,None); commit('n','gn',N,b); commit('an','gan',AN,b)
if bad: sys.exit('STOP Q1 for (G)')
g('checkout','-q','-f','n'); g('checkout','-q','-f','-b','na'); print('merge-base n an == base',g('merge-base','n','an').stdout.decode().strip()==b)
m=g('merge','--no-ff','--no-edit','an',ok=False); print('merge rc',m.returncode,m.stdout.decode())
conf=g('diff','--name-only','--diff-filter=U').stdout.decode().split(); print('conflicted',conf)
if conf:
    if not set(conf)<={'BACKLOG.md','docs/M0-OUTCOMES.md'}: sys.exit('other conflict: no resolution')
    for p in conf:
        raw=open(f'{G}/{p}','rb').read(); out=os.environ['EV']+'/G/conflicted_'+p.replace('/','_')+'.hex'
        h=raw.hex()
        if len(raw)<1500000: open(out,'w').write('\n'.join(h[i:i+64] for i in range(0,len(h),64))+'\n')
        print('conflicted copy sha256',hashlib.sha256(raw).hexdigest(),'bytes',len(raw))
        L=raw.split(b'\n'); res=[];i=0;hunks=0
        while i<len(L):
            if L[i].startswith(b'<<<<<<< '):
                hunks+=1; ours=[];base=[];theirs=[];cur=ours;i+=1
                while not L[i].startswith(b'>>>>>>> '):
                    if L[i].startswith(b'||||||| '): cur=base
                    elif L[i]==b'=======': cur=theirs
                    else: cur.append(L[i])
                    i+=1
                print('hunk',hunks,'ours',len(ours),'base',len(base),'theirs',len(theirs),'at line',len(res)+1)
                if base: sys.exit('non-empty base: no resolution')
                res+=theirs+ours
            else: res.append(L[i])
            i+=1
        R=b'\n'.join(res); open(f'{G}/{p}','wb').write(R)
        S=lambda s:rr('show',f'{s}:{p}').split(b'\n')
        dl,nl,al=S(D),S(N),S(AN)
        def subseq(a,b):
            it=iter(b); return all(any(x==y for y in it) for x in a)
        def proofs(res):
            import collections
            both=set(nl)|set(al)
            return [not any(re.match(rb'^(<<<<<<<|=======$|>>>>>>>|\|\|\|\|\|\|\|)',l) for l in res),subseq(dl,res),subseq(al,res),subseq(nl,res),all(l in both for l in res),len(res)==len(al)+len(nl)-len(dl)]
        print('lines D',len(dl)-1,'N',len(nl)-1,'AN',len(al)-1,'result',len(res)-1,'proofs (marker, D, AN, N subseq, union, count)',proofs(res))
        k=next(i for i,l in enumerate(res) if l.strip() and al.count(l)==1 and l not in dl)
        print('control dropped',proofs(res[:k]+res[k+1:]),'control foreign line',proofs(res[:9]+[b'a line of neither side']+res[9:]))
    g('add',*conf); g('commit','-q','--no-edit')
print('na tree',g('rev-parse','na^{tree}').stdout.decode().strip())
os.mkdir(Q+'/gb'); a=subprocess.Popen(['git','-C',G,'archive','na'],stdout=subprocess.PIPE,env=env); subprocess.run(['tar','-x','-C',Q+'/gb'],stdin=a.stdout,check=True); print('exported gb')

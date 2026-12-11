import subprocess,re,hashlib,sys,os
repo=os.environ['repo']; g=lambda *a:subprocess.run(['git','-C',repo,*a],capture_output=True,check=True).stdout
N,H,D,M,X,T=[os.environ[k] for k in 'NHDMXT']
def names(a,b,*p): return sorted(g('diff','--name-only',a,b,*p).decode().split('\n')[:-1])
ok=lambda c:'OK' if c else 'DIFFERS'
pat=[r'^BACKLOG\.md$',r'^crates/coagent-roster/tests/rn_removed_keys\.rs$']
f=lambda l,p=pat:[x for x in l if not any(re.match(q,x) for q in p)]
print('== scope X N',names(X,N),'outside:',f(names(X,N)),'| control D H outside:',len(f(names(D,H))))
print('X T',names(X,T),ok(names(X,T)==['crates/coagent-roster/tests/rn_removed_keys.rs']),'| T N',names(T,N),ok(names(T,N)==['BACKLOG.md']))
blob=lambda s,p:g('show',f'{s}:{p}')
for p in names(X,N):
    a,b=blob(X,p),blob(N,p); c=bytearray(a); c[len(a)//2]^=1
    print('prefix',p,len(a),len(b),ok(b.startswith(a)),'control flipped byte prefix:',b.startswith(bytes(c)))
def src(a,b):
    cur=None;cnt={};inh=False
    for l in g('diff','-U0',a,b,'--','crates').decode().split('\n'):
        if l.startswith('diff --git'): cur=None; inh=True
        elif l.startswith('@@'): inh=False
        elif inh and l.startswith('+++ ') : cur=l[6:]
        elif inh and l.startswith('--- ') and l[4:]!='/dev/null': old=l[6:]
        elif not inh and l[:1] in '+-' and l:
            p=cur if cur else old
            if re.match(r'^crates/[^/]+/(src/|build\.rs$)',p): cnt[p]=cnt.get(p,0)+1
    return cnt
c=src(D,H); print('== src/build.rs control D H',sum(c.values()),c); c=src(X,N); print('src/build.rs X N',sum(c.values()),c)
rp=lambda s,p:g('rev-parse',f'{s}:{p}').decode().strip()
print('src tree N==H',rp(N,'crates/coagent-roster/src'),ok(rp(N,'crates/coagent-roster/src')==rp(H,'crates/coagent-roster/src')),'| control tests tree differs:',rp(N,'crates/coagent-roster/tests')!=rp(H,'crates/coagent-roster/tests'))
a,b=names(M,N),names(D,H); print('== M N',len(a),'D H',len(b),ok(a==b),'| control one dropped equal:',a==b[:-1])
for p in a:
    if p not in names(X,N): print('blob H==N',p,ok(rp(H,p)==rp(N,p)))
lb=open(os.environ['BD']+'/2026-12-11_coagent_ROSTER-NOTES_brief.md').read().split('\n')[111:141]
bad=0;n=0
for l in lb:
    h,p=re.match(r'^([0-9a-f]{64})  (.+)$',l).groups(); n+=1
    if hashlib.sha256(blob(N,p)).hexdigest()!=h: bad+=1; print('PROTECTED DIFFERS',p)
print('== protected',n,'differ',bad,'| control lib.rs vs line1:',hashlib.sha256(blob(N,'crates/coagent-roster/src/lib.rs')).hexdigest()==lb[0][:64])
x=b'\n'.join(blob(N,'crates/coagent-roster/tests/api_stability.rs').split(b'\n')[:218])+b'\n'
print('api_stability head218',hashlib.sha256(x).hexdigest(),ok(hashlib.sha256(x).hexdigest() in open(os.environ['BD']+'/2026-12-11_coagent_ROSTER-NOTES_brief.md').read().split('\n')[142]))
for p in ['crates/coagent-roster/src','crates/coagent-roster/build.rs','scripts/red-controls-roster.sh','docs/ROSTER.md','crates/coagent-proto/src/envelope.rs']: print('H==N',p,rp(N,p)[:10],ok(rp(N,p)==rp(H,p)))
for p in ['crates/coagent-crypto','crates/coagent-cli','crates/coagent-relay','apps','Cargo.toml','Cargo.lock','crates/coagent-proto/src/handshake.rs']: print('M==N',p,rp(N,p)[:10],ok(rp(N,p)==rp(M,p)))
print('control tests H==N / M==N:',rp(N,'crates/coagent-roster/tests')==rp(H,'crates/coagent-roster/tests'),rp(N,'crates/coagent-roster/tests')==rp(M,'crates/coagent-roster/tests'))
def pub(t):
    return [l for l in t.split('\n') if l[:1] in '+-' and not l.startswith(('+++','---')) and not re.match(r'^[-+]\s*//[/!]',l) and re.search(r'\bpub\b',l)]
d=g('diff',D,N,'--','crates/coagent-roster/src').decode()
print('== pub lines',pub(d),'| controls',pub('+pub fn x() {}\n+    pub(crate) fn y() {}\n+/// pub doc'))
u=lambda t:[l for l in t.split('\n') if l.startswith('+') and not l.startswith('+++') and re.search(r'\bunsafe\b',l)]
print('unsafe X N',u(g('diff',X,N).decode()),'| control',u('+    unsafe { x }'))

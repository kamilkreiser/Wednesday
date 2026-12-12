import re,subprocess,hashlib
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
LB='/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-11_coagent_ROSTER-NOTES_brief.md'
g=lambda *a: subprocess.run(['git','-C',R,*a],capture_output=True,check=True).stdout
N3='8424e22b12a3de50cd2cb4b4cd54090385a6c95d';T3='2405b13356e907f9e2631c40072a33b1416d1634';N='7c16ef9490c1ae8de99002eb24e9f5525c98c9ef';M='1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac';D='82617aeec08413eade5180d3596ca2eebd44e22b';H='846fcbcc2470057c66cd98bc9afbd802502c7971'
T='crates/coagent-roster/tests/rn_removed_keys.rs'
names=lambda a,b: sorted(g('diff','--name-only',a,b).decode().split('\n')[:-1])
for a,b,w,l in [(N,N3,['BACKLOG.md',T],'N N3'),(N,T3,[T],'N T3'),(T3,N3,['BACKLOG.md'],'T3 N3')]:
  x=names(a,b); print(l,x,'as named',x==sorted(w),'| control, one name dropped, equal:',x[1:]==sorted(w))
mn,dh=names(M,N3),names(D,H); print('M N3',len(mn),'D H',len(dh),'equal',mn==dh,'| control dropped:',mn[1:]==dh)
for p in (T,'BACKLOG.md'):
  a,b=g('show',f'{N}:{p}'),g('show',f'{N3}:{p}'); f=bytes([a[0]^1])+a[1:]
  print(p,len(a),a.count(b'\n'),'->',len(b),b.count(b'\n'),'prefix',b.startswith(a),'control flipped',b.startswith(f))
def s2(a,b):
  out={};cur=None
  for l in g('diff','-U0',a,b,'--','crates').decode().split('\n'):
    if l.startswith('diff --git '): cur=l.split(' b/')[-1]; inh=True; continue
    if l.startswith('@@'): inh=False; continue
    if not inh and l[:1] in '+-' and l and re.match(r'^crates/[^/]+/(src/|build\.rs$)',cur): out[cur]=out.get(cur,0)+1
  return out
c=s2(D,H); print('S2 control D H',sum(c.values()),len(c),c); x=s2(N,N3); print('S2 N N3',sum(x.values()),len(x))
for p in ['crates/coagent-roster/src','crates/coagent-roster/build.rs','crates/coagent-roster/Cargo.toml','Cargo.toml','Cargo.lock','scripts/red-controls-roster.sh','crates/coagent-roster/tests/common','crates/coagent-roster/tests/deputy_common','crates/coagent-roster/tests/prop_common','crates/coagent-proto','crates/coagent-crypto',T]:
  a,b=[g('rev-parse',f'{s}:{p}').decode().strip() for s in (N,N3)]; print('id',p,a[:12],b[:12],'equal',a==b)
L=open(LB).read().split('\n')[111:141]; ok=0; first=None
for l in L:
  h,p=re.match(r'^([0-9a-f]{64})  (\S+)$',l).groups(); first=first or h
  e=hashlib.sha256(g('show',f'{N3}:{p}')).hexdigest()==h; ok+=e
  if not e: print('PROTECTED differs',p)
print('protected lines',len(L),'equal',ok,'| control lib.rs against first hash',hashlib.sha256(g('show',f'{N3}:crates/coagent-roster/src/lib.rs')).hexdigest()==first)
a=g('show',f'{N3}:crates/coagent-roster/tests/api_stability.rs'); print('api 218',hashlib.sha256(b''.join(a.splitlines(True)[:218])).hexdigest())
def pu(t): return [l for l in t.split('\n') if re.match(r'^[-+](?![-+]{2} )',l) and re.search(r'\b(pub|unsafe)\b',l)]
d=g('diff',N,N3,'--','crates').decode(); print('pub/unsafe lines',pu(d),'| controls',len(pu(d+'\n+pub fn a() {}\n+    pub(crate) fn b() {}\n+unsafe {}\n+    unsafe fn c() {}')))

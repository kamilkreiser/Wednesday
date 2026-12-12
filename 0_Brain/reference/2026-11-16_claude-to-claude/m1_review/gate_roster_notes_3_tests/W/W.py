import re,subprocess,hashlib
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
A='/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-12_coagent_ROSTER-NOTES_ADDENDUM-3_fix-round-after-second-no-go.md'
g=lambda *a: subprocess.run(['git','-C',R,*a],capture_output=True,check=True).stdout
N3='8424e22b12a3de50cd2cb4b4cd54090385a6c95d';T3='2405b13356e907f9e2631c40072a33b1416d1634';N='7c16ef9490c1ae8de99002eb24e9f5525c98c9ef'
T='crates/coagent-roster/tests/rn_removed_keys.rs'
raw=open(A,'rb').read(); L=raw.split(b'\n'); m=[i for i,l in enumerate(L) if l==b'~~~']; print('~~~ at',[i+1 for i in m])
blk=lambda a,b: b''.join(l+b'\n' for l in L[a+1:b])
tb,bb=blk(m[0],m[1]),blk(m[-2],m[-1])
bid=lambda b: hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest()
n,n3=g('show',N+':BACKLOG.md'),g('show',N3+':BACKLOG.md'); ap=n3[len(n):]
print('append',len(ap),ap.count(b'\n'),bid(ap),'| N3 blob',bid(n3),'| control N blob',bid(n))
print('append == order block:',ap==bb,'| control one byte changed:',ap==bb[:-2]+b'x\n')
t,t3=g('show',f'{N}:{T}'),g('show',f'{N3}:{T}'); tp=t3[len(t):]; ns=lambda b: re.sub(rb'\s+',b'',b)
print('test part == order block, no white space:',ns(tp)==ns(tb),'| control:',ns(tp+b'x')==ns(tb))
# trailing commas rustfmt adds
def nc(b): return re.sub(rb',(?=[)\]}])',b'',ns(b))
print('the same with trailing commas before a closing bracket dropped:',nc(tp)==nc(tb),'| control:',nc(tp+b'x')==nc(tb))
if nc(tp)!=nc(tb):
  a,b=nc(tp),nc(tb); i=next(i for i in range(min(len(a),len(b))) if a[i]!=b[i]); print(i,a[i-60:i+60],b[i-60:i+60])
for s in (T3,N3):
  msg=g('log','-1','--format=%B',s).decode().strip().split('\n'); print(s[:8],'subject words in the order, count',raw.decode().count('`'+msg[0]+'`'),'| other lines',[re.sub('<.*>','<…>',x) for x in msg[1:] if x])
add=[l[1:] for l in g('diff','-U0',N,N3).decode().split('\n') if l.startswith('+') and not l.startswith('+++ ')]
print('added lines',len(add))
pat=re.compile(r'\b(never|every|only|always|nothing|no|none|any|all)\b',re.I)
for l in add:
  for h in pat.finditer(l): print('  word',h[0],'|',l[max(0,h.start()-50):h.end()+50])
print('control',bool(pat.search('this is Always so')))
br=g('show',N3+':crates/coagent-roster/build.rs').decode(); rr=br[br.index('RED_ROSTER'):]; nm=re.findall(r'"([a-z0-9_]+)"',rr)
print('RED_ROSTER names',len(nm),[x for x in nm if 'remov' in x or 'observer' in x or 'record' in x])

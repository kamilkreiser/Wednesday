import re,os,collections
Q='/private/tmp/r3qa/'; S=open(Q+'n/scripts/red-controls-roster.sh').read().split('\n'); B=open(Q+'n/crates/coagent-roster/build.rs').read()
a=S.index('ROWS=('); z=next(i for i in range(a,len(S)) if S[i]==')'); e=S.index('EQUIV=('); y=next(i for i in range(e,len(S)) if S[i]==')')
rows=[(i+1,*S[i].strip().strip('"').split('|')) for i in range(a+1,z) if S[i].strip().startswith('"')]; eq=[S[i] for i in range(e+1,y) if S[i].strip().startswith('"')]
print('rows',len(rows),'equiv',len(eq)); d=collections.defaultdict(list)
for k,r in enumerate(rows): d[(r[1],r[2])].append((k+1,r[0],r[3]))
for k,v in d.items():
  if len(v)>1: print('pair',k,[(x[0],x[1]) for x in v],'adjacent',v[1][0]-v[0][0]==1)
for t in ('rn_h_','rn_i_','rn_j_','rn_k_','rn_a_'): print('rows naming',t,sum(r[3].startswith(t) for r in rows))
for i,l in enumerate(B.split('\n'),1):
  if re.search(r'remov|observer|carried',l): print('build.rs',i,l.strip()[:150])
L=Q+'tl/tmp/m3-roster/red/'
if os.path.isdir(L) and os.path.exists(Q+'logs/red_whole.log'):
  print('row logs',len(os.listdir(L)))
  for k,v in d.items():
    if len(v)>1: print('log',k,'compile lines',open(L+f'{k[0]}.{k[1]}.log').read().count('Compiling coagent-roster'))

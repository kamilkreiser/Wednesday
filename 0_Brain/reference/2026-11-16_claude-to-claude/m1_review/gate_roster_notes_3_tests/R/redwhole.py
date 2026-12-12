import re,os
Q='/private/tmp/r3qa/'; S=open(Q+'n/scripts/red-controls-roster.sh').read().split('\n'); t=open(Q+'logs/red_whole.log',errors='replace').read()
def block(h):
  a=S.index(h); z=next(i for i in range(a,len(S)) if S[i]==')'); return [S[i].strip().strip('"').split('|') for i in range(a+1,z) if S[i].strip().startswith('"')]
rows,eq=block('ROWS=('),block('EQUIV=(')
got=re.findall(r'^(\S+) +(.+?) +(RED|NOT-RED) +(\S+)\n      panic: (.*)$',t,re.M); got=[g for g in got if g[0]!='RED']
want=[(r[0],r[4].strip(),r[2]) for r in rows]; have=[(g[0],g[1].strip(),g[3]) for g in got]
print('script rows',len(rows),'log rows',len(got),'in the same order',want==have,'| control, one dropped',want[1:]==have,'| RED',sum(g[2]=='RED' for g in got),'NOT-RED',sum(g[2]!='RED' for g in got))
L=Q+'tl/tmp/m3-roster/red/'; print('row text in the panic line the script prints',sum(r[3] in g[4] for r,g in zip(rows,got)),'of',len(got))
for r,g in zip(rows,got):
  if r[2].startswith('rn_') : print('  lane row',g[0],g[1],g[2],'|',g[4][:110])
print([l for l in t.split('\n') if re.match(r'^(rows:|equivalence rows|RED:|NOT-RED:|GREEN|ROSTER|exit=|      property|2026-)',l)])
e=re.findall(r'^(\S+) +(GREEN|NOT-GREEN) +(\S+) \(',t,re.M); print('script EQUIV',len(eq),'log',len(e),e)
print('Cargo.lock',re.findall(r'^([0-9a-f]{64})',t,re.M))
F=sorted(os.listdir(L)); print('logs in Q/tl/tmp/m3-roster/red',len(F),'distinct names expected',len({(r[0],r[1]) for r in rows})+len(eq)+3)
g=open(L+'green.log').read(); b=re.findall(r'Running \S+(?: \S+)? \((\S+)\)',g); print('green binaries',len(b),'outside Q/tc',sum(not x.startswith(Q+'tc/') for x in b),'result totals',sum(map(int,re.findall(r'(\d+) passed',g))),'Doc-tests',g.count('Doc-tests'))
c={f:open(L+f,errors='replace').read() for f in F}; n=[f for f in F if f'Compiling coagent-roster v0.0.1 ({Q}c/crates/coagent-roster)' in c[f]]; print('logs with a compile line of Q/c',len(n),'without',[f for f in F if f not in n])
print('binaries outside Q/tc in any log',sum(not x.startswith(Q+'tc/') for f in F for x in re.findall(r'Running \S+(?: \S+)? \((\S+)\)',c[f])))

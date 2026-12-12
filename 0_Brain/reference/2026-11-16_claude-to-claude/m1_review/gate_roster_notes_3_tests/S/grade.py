# grade.py <log> <tree> : totals, failing tests, panics, labels, tags, compile lines, warnings
import sys,re,collections,ast
t=open(sys.argv[1],errors='replace').read(); tree=sys.argv[2]
D=re.findall(r'^(2026-\d\d-\d\d \d\d:\d\d:\d\d) ',t,re.M); import datetime as dt
f=lambda x: dt.datetime.strptime(x,'%Y-%m-%d %H:%M:%S'); print(sys.argv[1].split('/')[-1],D[0][11:],D[-1][11:],int((f(D[-1])-f(D[0])).total_seconds()),'s',re.findall(r'^exit=.*',t,re.M),re.findall(r'^rustc .*',t,re.M))
c=re.findall(r'^\s+Compiling (.*)',t,re.M); print(' Compiling',len(c),[x for x in c if x.startswith('coagent-')]); print(' names the tree:',any(f'coagent-roster v0.0.1 ({tree}/crates/coagent-roster)' in x for x in c),'| Finished',re.findall(r'Finished .* in ([^\n]+)',t),'| no toolchain',t.count('env.sh: no toolchain'),'| RED banner',t.count('RED CONTROL BUILD (roster)'))
r=re.findall(r'test result: (\w+)\. (\d+) passed; (\d+) failed; (\d+) ignored',t); run=re.findall(r'^\s+(Running [^\n]+|Doc-tests [^\n]+)',t,re.M)
print(' result lines',len(r),'running/doc lines',len(run),'totals',sum(int(x[1]) for x in r),sum(int(x[2]) for x in r),sum(int(x[3]) for x in r),'| binaries outside the target',sum('/private/tmp/r3qa/t' not in x for x in run if x.startswith('Running')))
fl=set(); 
for b in re.findall(r'^failures:\n((?:    \S+\n)+)',t,re.M): fl|={x.strip() for x in b.strip().split('\n')}
print(' failing',sorted(fl))
for m in re.finditer(r"thread '([^']+)' \(\d+\) panicked at ([^\n]+):\n([^\n]*)",t): print('  panic',m[1][:60],m[2],'|',m[3][:1600])
print(' panicked at, total',t.count('panicked at'))
for g in ('RN-H ','RN-I ','RN-J ','RN-K '):
  o=[t[m.start():t.find('\n',m.start())] for m in re.finditer(re.escape(g)+'(?=the |propose)',t)]; print('  tag',g,t.count(g),'ending CandidateRemoved',sum(x.endswith('(CandidateRemoved)') for x in o))
w=collections.Counter(re.findall(r'^(warning: .*)',t,re.M)); print(' warnings',dict(w))

import re,sys
t=open(sys.argv[1],errors='replace').read()
r=re.findall(r'^test result: (\w+)\. (\d+) passed; (\d+) failed; (\d+) ignored',t,re.M)
print('result lines',len(r),'ok',sum(x[0]=='ok' for x in r),'passed',sum(int(x[1]) for x in r),'failed',sum(int(x[2]) for x in r),'ignored',sum(int(x[3]) for x in r))
ls=t.split('\n')
for i,l in enumerate(ls):
    if 'panicked at' in l: print('PANIC',l[:230],'||',ls[i+1][:200])
    if re.match(r'^test .*FAILED',l): print(l)
print('void words',[w for w in('no toolchain','is not installed','syncing channel','downloading component','installing component','not built') if w in t])
w={}
for l in ls:
    if l.startswith('warning:'): w[l]=w.get(l,0)+1
print(w); print([l.strip() for l in ls if re.search(r'(Compiling|Checking) coagent-daemon|^rustc |bin/cargo$|^TC |^STEP|RED CONTROL BUILD',l)])

import re,sys
t=open(sys.argv[1],errors='replace').read()
bins=re.split(r'(?=^\s+(?:Running|Doc-tests) )',t,flags=re.M)
tot=[0,0,0];n=0;roster=0
for b in bins[1:]:
    h=b.split('\n')[0].strip(); rs=re.findall(r'^test result: (\w+)\. (\d+) passed; (\d+) failed; (\d+) ignored',b,re.M)
    for r in rs:
        n+=1
        for i in range(3): tot[i]+=int(r[i+1])
    print(h.split(' (')[0][:70],re.findall(r'debug/build/([\w-]+)/',h),rs)
    if 'coagent-roster' in h or h=='Doc-tests coagent_roster': roster+=sum(int(r[1]) for r in rs)
print('result lines',n,'all in file',len(re.findall(r'^test result:',t,re.M)),'passed/failed/ignored',tot,'roster passed',roster)
print('Compiling',len(re.findall(r'^\s*Compiling ',t,re.M)),re.findall(r'^\s*Compiling coagent.*',t,re.M))
L=t.split('\n')
for i,l in enumerate(L):
    if 'panicked at' in l: print('PANIC',l[:200],'|',L[i+1][:900])
print('FAILED tests',sorted(set(re.findall(r'^test (\S+) .*FAILED',t,re.M)+re.findall(r'^    (\w[\w:]*)$',t.split('failures:')[-1],re.M) if 'failures:' in t else set())))
w={}
for l in L:
    if l.startswith('warning:'): w[l]=w.get(l,0)+1
print('warnings',w); print([l for l in L if l.startswith('STEP') or 'Finished' in l or l.startswith('rustc ')])

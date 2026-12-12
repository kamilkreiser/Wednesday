import re,sys
for p in sys.argv[1:]:
    s=open(p,errors='replace').read(); L=s.split('\n')
    print('##',p.split('/')[-1],'|',[l for l in L if l.startswith('TREE') or l.startswith('TARGET') or l.startswith('STEP') or l.startswith('TC')],'audit compiled:',sorted(set(re.findall(r'Compiling coagent-audit v\S+ \((\S+)\)',s))),'n',len(re.findall(r'^\s+Compiling',s,re.M)),re.findall(r'Finished .* in (.*)',s)[:1],'RED BUILD',s.count('RED CONTROL BUILD'),'void',any(x in s for x in('no toolchain','is not installed','syncing channel')))
    res=re.findall(r'^test result: (\w+)\. (\d+) passed; (\d+) failed; (\d+) ignored',s,re.M); print('   results',len(res),[sum(int(r[i]) for r in res) for i in(1,2,3)])
    print('   FAILED:',re.findall(r'^test (\S+) (?:- should panic )?\.\.\. FAILED|^(\S+) \.\.\. FAILED',s,re.M), sorted(set(re.findall(r'^    (\S+)$',s.split('failures:')[-1],re.M))) if 'failures:' in s else '')
    for i,l in enumerate(L):
        if 'panicked at' in l: print('   PANIC',l[:150],'|',L[i+1][:500])

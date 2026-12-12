# t1read.py <h|b>: reads the suite's logs
import re,sys,collections
Q='/private/tmp/qapn-6c2db79'; k=sys.argv[1]
rd=lambda n:open(f'{Q}/{n}',encoding='utf8',errors='replace').read()
for n in (['blind_build_h.log'] if k=='h' else [])+[f't1_{k}_1build.log',f't1_{k}_2suite.log',f'list_{k}.txt',f't1_{k}_3nocapture.log']:
    t=rd(n); print('==',n,len(t))
    for l in t.split('\n'):
        if re.match(r'^(STEP|START|END)',l) or l.startswith('rustc ') or l.endswith('/bin/cargo') or re.search(r'(Compiling|Checking) (coagent-app|coagent-daemon) ',l): print('  ',l.strip())
    print('   void words:',[w for w in ('no toolchain','is not installed','syncing channel','downloading component','installing component') if w in t])
    r=re.findall(r'test result: (\w+)\. (\d+) passed; (\d+) failed; (\d+) ignored',t)
    print('   result lines',len(r),'passed',sum(int(x[1]) for x in r),'failed',sum(int(x[2]) for x in r),'ignored',sum(int(x[3]) for x in r))
    f=[l for l in t.split('\n') if re.search(r'\.\.\. FAILED|^test .*FAILED',l)]; print('   failed:',f)
    for l in t.split('\n'):
        if re.search(r'NOT RUN|SKIPPED',l): print('   skip:',l.strip()[:230])
    L=t.split('\n')
    for i,l in enumerate(L):
        if 'panicked at' in l: print('   panic:',l.strip()[:200],'|',L[i+1].strip()[:200])
    print('   red controls fired:',len(re.findall(r'(?i)red control[^\n]*fired',t)))
    c=collections.Counter(l.strip() for l in L if re.match(r'^\s*warning:',l)); print('   warnings:',dict(c))

import os,re,subprocess,sys
L='/private/tmp/an5-a51b2c/logs'
def st(p):
    return subprocess.run(['stat','-f','%SB | %Sm','-t','%H:%M:%S',p],capture_output=True).stdout.decode().strip()
logs=[os.path.join(L,f) for f in sorted(os.listdir(L))]
q='/private/tmp/an5-a51b2c/_quarantine_2026-12-12/e_run1'
logs+=[os.path.join(dp,f) for dp,_,fs in os.walk(q) if dp.endswith('logs') or dp==q for f in fs if f.endswith('.log')]
for p in sorted(logs,key=lambda p: os.stat(p).st_birthtime):
    s=open(p,errors='replace').read()
    c=re.findall(r'Compiling (coagent-\S+) v\S+ \(([^)]+)\)',s); ck=re.findall(r'Checking (coagent-\S+) v\S+ \(([^)]+)\)',s)
    allc=len(re.findall(r'^\s+Compiling ',s,re.M))
    run=re.findall(r'Running \S+ \(([^)]+)\)',s)
    tg=sorted({re.sub(r'/(debug|release)/.*','/\\1',r) for r in run})
    fin=re.findall(r'Finished .*? in (\S+(?: \S+s)?)',s)
    ex=re.findall(r'^(?:[\w-]+ )?exit=\S+|^[\w-]+ exit=\S+',s,re.M)
    res=re.findall(r'test result: \S+ (\d+) passed; (\d+) failed; (\d+) ignored',s)
    md=re.findall(r'^== mode.*|^== end.*',s,re.M)
    print('##',p.replace('/private/tmp/an5-a51b2c/',''),st(p))
    for m in md: print('   ',m)
    print('    rustc',re.findall(r'^rustc .*',s,re.M)[:1],'red',re.findall(r'red variables set: \d+',s)[:1],'Compiling',allc,'coagent',sorted(set(c))[:12],'Checking',len(ck))
    print('    Finished',fin,'| Running',len(run),tg,'| results',len(res),[sum(int(r[i]) for r in res) for i in range(3)],'| exits',ex)

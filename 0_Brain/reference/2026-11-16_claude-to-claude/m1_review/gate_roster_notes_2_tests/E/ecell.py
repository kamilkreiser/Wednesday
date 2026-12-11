import os,re,subprocess,glob
L='/private/tmp/rn2-fd22d1/logs/'
st=lambda p:subprocess.run(['stat','-f','%SB | %Sm','-t','%H:%M:%S',p],capture_output=True,text=True).stdout.strip() or 'ABSENT'
for f in sorted(os.listdir(L),key=lambda f:os.stat(L+f).st_birthtime):
    t=open(L+f,errors='replace').read()
    comp=re.findall(r'^\s*Compiling (\S+) v\S+(?: \((.*?)\))?',t,re.M); chk=re.findall(r'^\s*Checking (\S+) v\S+(?: \((.*?)\))?',t,re.M)
    run=re.findall(r'Running .*?\((/.*?)\)',t)
    res=re.findall(r'^test result: (\w+)\. (\d+) passed; (\d+) failed; (\d+) ignored',t,re.M)
    print('##',f,st(L+f),'bytes',len(t))
    print('  Compiling',len(comp),'Checking',len(chk),'trees',sorted({p for _,p in comp+chk if p}))
    print('  coagent',[c for c,_ in comp if c.startswith('coagent')],'| check',[c for c,_ in chk if c.startswith('coagent')])
    print('  Finished',re.findall(r'Finished .*',t))
    print('  results',len(res),'pass',sum(int(r[1]) for r in res),'fail',sum(int(r[2]) for r in res),'ign',sum(int(r[3]) for r in res),'| panicked',re.findall(r'panicked at .*',t)[:4],'| banner','RED CONTROL BUILD' in t)
    pre=sorted({re.match(r'(/private/tmp/rn2-fd22d1/(?:mut/tx9|target))/',p).group(1) if re.match(r'/private/tmp/rn2-fd22d1/(?:mut/tx9|target)/',p) else 'OTHER '+p for p in run})
    print('  Running',len(run),'targets',pre)
    for p in run: print('     ',os.path.basename(p),st(p))
    print('  heads',repr(t[:200]))
for p in ['/private/tmp/rn2-fd22d1','/private/tmp/rn2-fd22d1/target','/private/tmp/rn2-fd22d1/mut/x9','/private/tmp/rn2-fd22d1/mut/clean','/private/tmp/rn2-fd22d1/mut/tx9','/private/tmp/rn2-fd22d1/tools/tmp/m3-roster/red','/private/tmp/rn2-fd22d1/tools/tmp/m3-roster/red/green.log']: print(p,st(p))

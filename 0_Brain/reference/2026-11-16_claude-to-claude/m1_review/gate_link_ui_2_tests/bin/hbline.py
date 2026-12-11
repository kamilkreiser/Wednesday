import subprocess,time,glob,os
p='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_LINK_UI_2.md'
L=open(p).read().rstrip('\n').split('\n')
logs=sorted(glob.glob('/private/tmp/ql2-179f738/*.log'),key=os.path.getmtime)
last=''
if logs:
    t=[x for x in open(logs[-1],errors='replace').read().split('\n') if x.strip()]
    last=(os.path.basename(logs[-1])+': '+(t[-1] if t else ''))[:200]
load=subprocess.run(['sysctl','-n','vm.loadavg'],capture_output=True,text=True).stdout.strip()
L=L[:-1]+['- heartbeat %s load %s; %s'%(time.strftime('%H:%M:%S'),load,last),L[-1]]
open(p,'w').write('\n'.join(L)+'\n')

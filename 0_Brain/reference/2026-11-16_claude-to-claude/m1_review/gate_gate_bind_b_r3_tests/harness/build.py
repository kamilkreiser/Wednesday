import os, subprocess, sys, time, shutil
P='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent'
W=P+'/tools/tmp/qgbbr3/a09759'; T=P+'/tools/target/qgbbr3-a09759'; S='/private/tmp/qgbbr3-a09759'
env={k:v for k,v in os.environ.items() if not k.startswith(('CARGO','RUST','COAGENT'))}
env.update(COAGENT_TOOLS=S+'/tools', CARGO_HOME=S+'/tools/cargo', RUSTUP_HOME=S+'/tools/rustup', TMPDIR=W+'/tmpdir', PATH=S+'/tools/cargo/bin:'+env['PATH'])
def gate():
    while True:
        r=subprocess.run(['bash','/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh'],capture_output=True,text=True)
        n=r.stdout.strip().split('\n')[-1] if r.stdout.strip() else 'ERR'
        a=shutil.disk_usage('/Volumes/Laptop-DEV').free/2**30; b=shutil.disk_usage('/private/tmp').free/2**30
        print(time.strftime('%T'),'heavy',n,'avail GiB',round(a,1),round(b,1),flush=True)
        if a<8 or b<8: sys.exit('STOP Q-DISK')
        if r.returncode==0 and n.isdigit() and int(n)<=2: return
        time.sleep(180)
def run(label,tree,target,args):
    gate()
    e=dict(env,CARGO_TARGET_DIR=T+'/'+target)
    t=time.time()
    with open(W+'/logs/'+label+'.log','w') as f:
        rc=subprocess.run(['cargo']+args,cwd=T+'/'+tree,env=e,stdout=f,stderr=subprocess.STDOUT).returncode
    print(time.strftime('%T'),label,'rc',rc,'%.0fs'%(time.time()-t),flush=True)
    return rc
for step in sys.argv[1:]:
    if step=='fetch': run('fetch','head','t-dbg-head',['fetch','--locked'])
    if step=='fmt': run('fmt_head','head','t-dbg-head',['fmt','--all','--check'])
    if step=='tests':
        run('bins_head','head','t-dbg-head',['build','--workspace','--bins','--locked'])
        run('gbb_gate_head','head','t-dbg-head',['test','--locked','-p','coagent-daemon','--test','gbb_gate'])
        run('la_wrap_head','head','t-dbg-head',['test','--locked','-p','coagent-daemon','--test','la_wrap'])
        run('list_head','head','t-dbg-head',['test','--locked','-p','coagent-daemon','--','--list'])
    if step=='listprev': run('list_prev','prev','t-dbg-prev',['test','--locked','-p','coagent-daemon','--','--list'])
    if step=='release':
        run('rel_base','main','t-rel-base',['build','--release','--workspace','--bins','--locked'])
        run('rel_head','head','t-rel-head',['build','--release','--workspace','--bins','--locked'])

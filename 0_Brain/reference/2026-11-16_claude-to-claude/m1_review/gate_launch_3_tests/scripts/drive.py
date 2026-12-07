# drive.py <test-binary> <row>... : per row: generate, run the harness row alone, keep the stand-in and
# opener records made during it, the processes before/after, and timing. Never removes anything.
import os, sys, json, subprocess, time
Q='/private/tmp/ql3-2f27833'
sys.path.insert(0, Q+'/scripts'); import gen_rows
binp=sys.argv[1]
def lines(p):
    try: return open(p,'rb').read().split(b'\n')[:-1]
    except FileNotFoundError: return []
def procs():
    # every process whose arguments name Q, but shells, this driver and ps itself (their command text names Q)
    o=subprocess.run(['/bin/ps','-axww','-o','pid=,comm=,args='],capture_output=True).stdout.decode(errors='replace')
    out=[]
    for l in o.splitlines():
        f=l.split(None,2)
        if len(f)<3 or '/private/tmp/ql3-2f27833' not in f[2]: continue
        if f[1] in ('/bin/zsh','zsh','-zsh','bash','/bin/bash','ps','/bin/ps') or 'drive.py' in f[2] or int(f[0])==os.getpid(): continue
        out.append(l.strip())
    return sorted(out)
for name in sys.argv[2:]:
    if name not in ('pc',): gen_rows.make(name)
    rdir=f'{Q}/rows/{name}'
    r0=len(lines(Q+'/sa/rec.jsonl')); o0=len(lines(Q+'/sa/open.jsonl')); f0=len(lines(Q+'/sa/fo_run.jsonl')); p0=procs()
    t=time.time()
    test = 'pc_rows' if name=='pc' else name
    cp=subprocess.run([binp,'--exact',test,'--test-threads=1','--nocapture'],cwd=rdir,
        env={'PATH':'/usr/bin:/bin','TMPDIR':Q+'/tools/tmp'},capture_output=True,timeout=900)
    secs=time.time()-t
    p1=procs()
    rec=[json.loads(x) for x in lines(Q+'/sa/rec.jsonl')[r0:]]; opn=[json.loads(x) for x in lines(Q+'/sa/open.jsonl')[o0:]]; forun=[json.loads(x) for x in lines(Q+'/sa/fo_run.jsonl')[f0:]]
    json.dump({'exit':cp.returncode,'secs':secs,'stdout':cp.stdout.decode(errors='replace'),'stderr':cp.stderr.decode(errors='replace'),
               'rec':rec,'open':opn,'fo_run':forun,'procs_before':p0,'procs_after':p1}, open(rdir+'/drive.json','w'))
    ok='ok' if cp.returncode==0 else 'EXIT %d'%cp.returncode
    print(f'{name}: {ok} {secs:.1f}s rec={len(rec)} open={len(opn)} fo_run={[x["exit"] for x in forun]} procs_after={len(p1)}', flush=True)
    if cp.returncode!=0: print(cp.stdout.decode(errors='replace')[-1500:]); print(cp.stderr.decode(errors='replace')[-1500:])

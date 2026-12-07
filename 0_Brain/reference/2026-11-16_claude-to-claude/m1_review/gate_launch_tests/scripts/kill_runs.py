import os, json, subprocess, time, signal
Q='/private/tmp/ql2-68cd610'; BIN=os.environ['QA_BIN']
OLD=b'#!/bin/sh\n# an older launch file\nexit 0\n'
NEW=bytes.fromhex(open(Q+'/rows/kmeasure/new.hex').read())
MAXS=0.009052; N=40
os.makedirs(Q+'/kill',exist_ok=True); os.chmod(Q+'/kill',0o700)
res=[]
def child(spec, rdir):
    return subprocess.Popen([BIN,'--exact','k_child','--test-threads=1','--nocapture'],cwd=rdir,
        env={'PATH':'/usr/bin:/bin','TMPDIR':Q+'/tools/tmp','QA_K':spec},stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
for n in range(N):
    home=f'{Q}/kill/k{n}'; os.makedirs(home); os.chmod(home,0o700)
    C=home+'/Library/Application Support/CoAgent'; L=C+'/launch'
    for d in (home+'/Library',home+'/Library/Application Support',C,L): os.makedirs(d,exist_ok=True); os.chmod(d,0o700)
    F=L+'/start-claude.command'; open(F,'wb').write(OLD); os.chmod(F,0o700)
    rdir=f'{Q}/kill/r{n}'; os.makedirs(rdir)
    spec={'name':'k%d'%n,'home':home.encode().hex(),'bin':(Q+'/tr/debug').encode().hex(),'ws':'', 'env':[[b'HOME'.hex(),home.encode().hex()],[b'PATH'.hex(),b'/usr/bin:/bin'.hex()]],
          'sys':[(Q+'/sys/none/opt').encode().hex(),(Q+'/sys/none/usr').encode().hex()],'opener':(Q+'/sa/fake-open').encode().hex(),'bound_ms':10000,'list':[],'new':NEW.hex()}
    sp=rdir+'/spec.json'; json.dump(spec,open(sp,'w'))
    delay=1.5*MAXS*n/(N-1)
    p=child(sp,rdir); t0=time.time()
    while not os.path.exists(rdir+'/k.started') and p.poll() is None and time.time()-t0<10: time.sleep(0.0002)
    time.sleep(delay); os.kill(p.pid,signal.SIGKILL) if p.poll() is None else None; p.wait()
    killed=p.returncode==-9
    fb=open(F,'rb').read(); newleft=os.path.lexists(F+'.new')
    nb=open(F+'.new','rb').read() if newleft and os.path.isfile(F+'.new') else None
    kind='old' if fb==OLD else 'new' if fb==NEW else 'PARTIAL/OTHER'
    done=os.path.exists(rdir+'/k.done')
    # the next start's write (no kill)
    os.rename(rdir+'/k.started',rdir+'/k.started.1')
    if done: os.rename(rdir+'/k.done',rdir+'/k.done.1')
    p2=child(sp,rdir); p2.wait(timeout=60)
    after=open(F,'rb').read(); nx=open(rdir+'/k.done').read() if os.path.exists(rdir+'/k.done') else None
    res.append({'n':n,'delay_ms':delay*1000,'killed':killed,'write_finished_before_kill':done,'file':kind,'new_left':newleft,'new_left_len':None if nb is None else len(nb),
                'next_write':nx,'next_file_is_new':after==NEW,'new_left_after_next':os.path.lexists(F+'.new')})
json.dump(res,open(Q+'/kill/results.json','w'),indent=1)
from collections import Counter
print(Counter((r['killed'],r['write_finished_before_kill'],r['file'],r['new_left']) for r in res))
print('next start file new in all:',all(r['next_file_is_new'] for r in res),' .new left after next:',sum(r['new_left_after_next'] for r in res))
print('PARTIAL:',[r['n'] for r in res if r['file']=='PARTIAL/OTHER'])

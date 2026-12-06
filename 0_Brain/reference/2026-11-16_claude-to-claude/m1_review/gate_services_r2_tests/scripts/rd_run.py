import subprocess, time, sys
Q='/private/tmp/qa-s2-f3efdf'
env={'COAGENT_TOOLS':Q+'/tools','PATH':'/usr/bin:/bin','HOME':Q+'/rd/home'}
t=time.time()
with open(Q+'/logs/RD.log','wb') as f:
    r=subprocess.run(['/bin/bash','-e','-x',Q+'/w/readme_block_run.sh'],cwd=Q+'/h',env=env,stdout=f,stderr=subprocess.STDOUT)
print(f'exit={r.returncode} seconds={time.time()-t:.1f}')

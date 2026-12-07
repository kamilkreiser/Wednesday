import subprocess, time
Q='/private/tmp/ql2-68cd610'
t0=time.time()
r=subprocess.run(['/usr/bin/env','-i','COAGENT_TOOLS='+Q+'/tools','PATH=/usr/bin:/bin','HOME='+Q+'/rd/home','/bin/bash','-e','-x',Q+'/scripts/readme_block.sh'],cwd=Q+'/h',capture_output=True)
open(Q+'/logs/readme_block.log','w').write(r.stdout.decode(errors='replace')+'\n---STDERR---\n'+r.stderr.decode(errors='replace')+f'\nEXIT {r.returncode} SECS {time.time()-t0:.0f}\n')

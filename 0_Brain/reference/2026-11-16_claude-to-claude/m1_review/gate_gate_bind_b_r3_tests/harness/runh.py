import subprocess, secrets, sys, os, time
W='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qgbbr3/a09759'; T='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/target/qgbbr3-a09759'
seeds=[secrets.randbits(32), secrets.randbits(32)]
print('seeds',seeds,flush=True)
jobs=[('base_%d'%seeds[0],'t-rel-base',seeds[0]),('head_%d'%seeds[0],'t-rel-head',seeds[0]),('base2_%d'%seeds[0],'t-rel-base',seeds[0]),
      ('base_%d'%seeds[1],'t-rel-base',seeds[1]),('head_%d'%seeds[1],'t-rel-head',seeds[1])]
for name,t,s in jobs:
    t0=time.time()
    r=subprocess.run([sys.executable,'-B','-I',W+'/scratch/r3h.py',T+'/'+t+'/release',W+'/out/'+name+'.json',str(s)],capture_output=True,text=True)
    print(name,'rc',r.returncode,'%.0fs'%(time.time()-t0),r.stdout.strip(),r.stderr[-1500:],flush=True)

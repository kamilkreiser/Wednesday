# run a command with a given cwd (no `cd` in the shell). usage: python3 -B run.py <cwd> <log> cmd...
import subprocess, sys, time
cwd, log, cmd = sys.argv[1], sys.argv[2], sys.argv[3:]
t0 = time.time()
with open(log, 'ab') as f:
    f.write(("== start %s cwd=%s cmd=%s\n" % (time.strftime('%F %T'), cwd, cmd)).encode()); f.flush()
    rc = subprocess.run(cmd, cwd=cwd, stdout=f, stderr=subprocess.STDOUT).returncode
    f.write(("== exit %d after %d s\n" % (rc, time.time()-t0)).encode())
sys.exit(rc)

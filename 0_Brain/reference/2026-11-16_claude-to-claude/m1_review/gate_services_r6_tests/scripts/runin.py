# usage: python3 -B runin.py <cwd> <logfile> <bash script text>
# runs `bash -c <script>` with cwd=<cwd>, a fixed environment, tee to logfile, prints seconds and exit.
import os, subprocess, sys, time
cwd, log, script = sys.argv[1], sys.argv[2], sys.argv[3]
Q = '/private/tmp/qa-s6-71d272'
env = {'PATH': '/usr/bin:/bin:/usr/sbin:/sbin', 'HOME': Q + '/tools/home', 'COAGENT_TOOLS': Q + '/tools',
       'RUSTUP_TOOLCHAIN': '1.100.0', 'TMPDIR': Q + '/tools/tmp', 'LANG': 'C'}
pre = '. ' + Q + '/h6/scripts/env.sh; '
t0 = time.time()
with open(log, 'ab') as f:
    f.write(('### cwd=%s\n### %s\n' % (cwd, script)).encode())
    p = subprocess.run(['/bin/bash', '-c', pre + script], cwd=cwd, env=env, stdout=f, stderr=subprocess.STDOUT)
    dt = time.time() - t0
    f.write(('### exit=%d seconds=%.1f\n' % (p.returncode, dt)).encode())
print('exit=%d seconds=%.1f' % (p.returncode, dt))
sys.exit(p.returncode)

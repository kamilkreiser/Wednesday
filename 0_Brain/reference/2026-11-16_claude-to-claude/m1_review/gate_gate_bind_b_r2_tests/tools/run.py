# Seat QA-GATE-BIND-B-R2 (b4af4a). Run one command with the seat's toolchain env and a given working
# directory (no `cd` in any shell). Reads the heavy-run count and the free disk before a cargo build.
# usage: python3 -B run.py <cwd> <target-name|-> <log-name> cmd...
import os, shutil, subprocess, sys, time

H = 'b4af4a'
C = '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent'
T = C + '/tools/target/qgbbr2-' + H
W = C + '/tools/tmp/qgbbr2/' + H
S = '/private/tmp/qgbbr2-' + H

cwd, target, logname, cmd = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
env = {
    'COAGENT_TOOLS': S + '/tools',
    'RUSTUP_HOME': S + '/tools/rustup',
    'CARGO_HOME': S + '/tools/cargo',
    'PATH': S + '/tools/cargo/bin:/usr/bin:/bin:/usr/sbin:/sbin',
    'TMPDIR': W + '/tmpdir',
    'HOME': os.environ['HOME'],
}
if target != '-':
    env['CARGO_TARGET_DIR'] = T + '/' + target
heavy = '-'
if cmd[0] == 'cargo' and len(cmd) > 1 and cmd[1] in ('build', 'test', 'clippy'):
    while True:
        r = subprocess.run(['bash', '/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh'],
                           capture_output=True, text=True)
        heavy = r.stdout.strip()
        free = [shutil.disk_usage(p).free / 2**30 for p in ('/Volumes/Laptop-DEV', '/private/tmp')]
        if min(free) < 8:
            print('STOP Q-DISK: free GiB', free)
            sys.exit(97)
        if r.returncode == 0 and heavy.isdigit() and int(heavy) <= 2:
            break
        print(time.strftime('%T'), 'heavy count', repr(heavy), 'rc', r.returncode, '- waiting', flush=True)
        time.sleep(180)
    heavy = '%s (free GiB %.0f / %.0f)' % (heavy, free[0], free[1])
t0 = time.time()
log = W + '/logs/' + logname + '.log'
with open(log, 'ab') as f:
    f.write(('== start %s heavy=%s cwd=%s target=%s cmd=%s\n' % (time.strftime('%F %T'), heavy, cwd, target, cmd)).encode())
    f.flush()
    rc = subprocess.run(cmd, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT).returncode
    f.write(('== exit %d after %d s\n' % (rc, time.time() - t0)).encode())
print('%s: heavy=%s exit %d after %d s' % (logname, heavy, rc, time.time() - t0))
sys.exit(rc)

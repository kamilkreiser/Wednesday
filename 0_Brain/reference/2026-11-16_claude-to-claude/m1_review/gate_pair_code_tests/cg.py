#!/usr/bin/env python3
# usage: cg.py <tree> <target> <logname> -- <cargo args...>   (runs cargo in <tree>, env from scripts/env.sh)
import os, sys, subprocess, time
Q='/private/tmp/qa-pc-6eef74'
tree, target, log = sys.argv[1], sys.argv[2], sys.argv[3]
assert sys.argv[4] == '--'
args = sys.argv[5:]
env = dict(os.environ)
env.update(COAGENT_TOOLS=f'{Q}/tools', CARGO_TARGET_DIR=target, TMPDIR=f'{Q}/tools/tmp')
extra = os.environ.get('CG_EXTRA_ENV')
if extra:
    for kv in extra.split(';'):
        k, v = kv.split('=', 1); env[k] = v
lp = f'{Q}/logs/{log}.log'
t0 = time.time()
with open(lp, 'w') as f:
    f.write(f'# cwd={tree} target={target} args={args} start={time.strftime("%H:%M:%S")}\n'); f.flush()
    r = subprocess.run(['bash', '-c', '. scripts/env.sh && exec cargo "$@"', 'cg'] + args, cwd=tree, env=env, stdout=f, stderr=subprocess.STDOUT)
    f.write(f'# exit={r.returncode} seconds={time.time()-t0:.0f} end={time.strftime("%H:%M:%S")}\n')
print(f'{log}: exit={r.returncode} seconds={time.time()-t0:.0f}')
sys.exit(r.returncode)

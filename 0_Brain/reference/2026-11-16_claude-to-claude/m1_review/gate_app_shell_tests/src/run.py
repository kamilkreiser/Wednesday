#!/usr/bin/env python3
"""QA-APP-SHELL runner: run one bash command line with cwd set by subprocess (never cd),
after `. scripts/env.sh` of the given tree, with the check's tool environment.
usage: run.py --cwd DIR --log FILE [--env K=V ...] [--noenv] -- 'command line'
Writes the command, start/end epoch, seconds and exit code to the log (stdout+stderr inside)."""
import os, subprocess, sys, time

Q = "/private/tmp/qa-as-b4011c"
a = sys.argv[1:]
cwd = log = None
extra = {}
source_env = True
while a and a[0] != "--":
    k = a.pop(0)
    if k == "--cwd":
        cwd = a.pop(0)
    elif k == "--log":
        log = a.pop(0)
    elif k == "--env":
        kv = a.pop(0)
        n, v = kv.split("=", 1)
        extra[n] = v
    elif k == "--noenv":
        source_env = False
    else:
        sys.exit("bad arg " + k)
a.pop(0)
cmd = a[0]
env = {k: v for k, v in os.environ.items() if not k.startswith(("CARGO", "RUSTUP", "COAGENT"))}
env.update({"COAGENT_TOOLS": Q + "/tools", "RUSTUP_TOOLCHAIN": "1.100.0", "TMPDIR": Q + "/tools/tmp"})
env.update(extra)
line = (". scripts/env.sh && " + cmd) if source_env else cmd
s = time.time()
with open(log, "w") as f:
    f.write("# cwd: %s\n# env extra: %s\n# cmd: %s\n# start: %d\n" % (cwd, extra, line, s))
    f.flush()
    p = subprocess.run(["/bin/bash", "-c", line], cwd=cwd, env=env, stdout=f, stderr=subprocess.STDOUT)
    e = time.time()
    f.write("\n# end: %d\n# seconds: %d\n# exit: %d\n" % (e, e - s, p.returncode))
print("exit=%d seconds=%d log=%s" % (p.returncode, e - s, log))
sys.exit(p.returncode)

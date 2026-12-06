#!/usr/bin/env python3
"""QA-DAEMON-SERVICE wrapper: run one program with cwd set, the Q toolchain env, a log, and timing.
usage: run.py <cwd> <target-dir|-> <log> [KEY=VAL ...] -- <argv...>
Never cd: the child's working directory is set by subprocess."""
import os, subprocess, sys, time

Q = "/private/tmp/qa-ds-44f38e"
cwd, target, log = sys.argv[1], sys.argv[2], sys.argv[3]
rest = sys.argv[4:]
i = rest.index("--")
extra, argv = rest[:i], rest[i + 1:]
env = dict(os.environ)
tools = Q + "/tools"
env.update({
    "COAGENT_TOOLS": tools,
    "RUSTUP_HOME": tools + "/rustup",
    "CARGO_HOME": tools + "/cargo",
    "TMPDIR": tools + "/tmp",
    "PATH": tools + "/cargo/bin:" + env.get("PATH", "/usr/bin:/bin"),
})
if target != "-":
    env["CARGO_TARGET_DIR"] = target
for kv in extra:
    k, v = kv.split("=", 1)
    env[k] = v
t0 = time.time()
with open(log, "ab") as f:
    f.write(("== %s cwd=%s target=%s extra=%s argv=%s\n" % (time.strftime("%H:%M:%S"), cwd, target, extra, argv)).encode())
    f.flush()
    p = subprocess.run(argv, cwd=cwd, env=env, stdout=f, stderr=subprocess.STDOUT)
    t1 = time.time()
    f.write(("== exit %d after %.1f s\n" % (p.returncode, t1 - t0)).encode())
print("exit %d after %.1f s (log %s)" % (p.returncode, t1 - t0, log))
sys.exit(p.returncode)

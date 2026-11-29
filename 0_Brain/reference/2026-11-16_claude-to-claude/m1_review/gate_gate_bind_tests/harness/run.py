#!/usr/bin/env python3 -B
"""QA-GATE-BIND wrapper: run one command with a set working directory (no `cd`), the check's own
toolchain environment, and a named target dir; stdout+stderr to a log file; exit code to <log>.rc.

usage: python3 -B run.py <cwd> <target dir or -> <log> [VAR=VALUE ...] -- <command ...>
"""
import os, subprocess, sys, time

Q = "/private/tmp/qgb-5145c1"
cwd, target, log = sys.argv[1], sys.argv[2], sys.argv[3]
rest = sys.argv[4:]
sep = rest.index("--")
extra, cmd = rest[:sep], rest[sep + 1:]
env = {
    "PATH": f"{Q}/tools/cargo/bin:/usr/bin:/bin:/usr/sbin:/sbin",
    "HOME": os.environ["HOME"],
    "COAGENT_TOOLS": f"{Q}/tools",
    "RUSTUP_HOME": f"{Q}/tools/rustup",
    "CARGO_HOME": f"{Q}/tools/cargo",
    "TMPDIR": f"{Q}/tools/tmp/",
    "LANG": "C",
}
tc = open(os.path.join(cwd, "rust-toolchain.toml")).read() if os.path.exists(os.path.join(cwd, "rust-toolchain.toml")) else ""
for line in tc.splitlines():
    if line.strip().startswith("channel"):
        env["RUSTUP_TOOLCHAIN"] = line.split("=", 1)[1].strip().strip('"')
if target != "-":
    env["CARGO_TARGET_DIR"] = target
for kv in extra:
    k, v = kv.split("=", 1)
    env[k] = v
t0 = time.time()
with open(log, "ab") as f:
    f.write(f"== {time.strftime('%F %T')} cwd={cwd} target={target} extra={extra} cmd={cmd}\n".encode())
    f.flush()
    rc = subprocess.run(cmd, cwd=cwd, env=env, stdout=f, stderr=subprocess.STDOUT).returncode
    f.write(f"== exit {rc} after {time.time()-t0:.0f} s\n".encode())
open(log + ".rc", "w").write(f"{rc}\n")
sys.exit(rc)

# QA-POLICY-C wrapper: run a command with its working directory set by the child (never a shell cd).
# usage: python3 -B run.py <cwd> <CARGO_TARGET_DIR> <COAGENT_TEST_TMP> <RED_CONTROLS_LOG> <cmd> [args...]
# Sets the toolchain as scripts/env.sh would with COAGENT_TOOLS=/private/tmp/qpc-81eead/tools, and RUSTUP_TOOLCHAIN=1.100.0.
import os, subprocess, sys
cwd, tgt, tmp, rlog = sys.argv[1:5]
cmd = sys.argv[5:]
T = "/private/tmp/qpc-81eead/tools"
env = dict(os.environ, COAGENT_TOOLS=T, RUSTUP_HOME=T + "/rustup", CARGO_HOME=T + "/cargo", RUSTUP_TOOLCHAIN="1.100.0",
           CARGO_TARGET_DIR=tgt, COAGENT_TEST_TMP=tmp, RED_CONTROLS_LOG=rlog)
env["PATH"] = T + "/cargo/bin:" + env.get("PATH", "")
os.makedirs(tmp, exist_ok=True)
print(f"RUN cwd={cwd} CARGO_TARGET_DIR={tgt} COAGENT_TEST_TMP={tmp} RED_CONTROLS_LOG={rlog} cmd={' '.join(cmd)}", flush=True)
sys.exit(subprocess.run(cmd, cwd=cwd, env=env).returncode)

"""QA-POLICY-C-R2 builds and tests (R4, R5), one cargo command at a time. Before each: df on the project
volume (floor 8 GiB, else STOP Q-DISK) and, before each test run, the heavy-run count (start at 0-2, wait
at 3 or more). Every command: its own CARGO_TARGET_DIR (empty at a tree's first command), --manifest-path,
no cd. Logs under logs/; a progress line is appended to STATUS before each step."""
import os
import subprocess
import sys
import time

C = "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent"
T = C + "/tools/target/qpcr2-616b8d"
W = C + "/tools/tmp/qpcr2/616b8d"
STATUS = C + "/5_Project_History/STATUS_QA_POLICY_C_R2.md"
HEAVY = "/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh"

env = {k: v for k, v in os.environ.items()
       if not k.startswith(("CARGO", "RUSTUP", "RUSTC", "RUSTFLAGS", "COAGENT"))}
env.update({
    "CARGO_HOME": T + "/tools/cargo",
    "RUSTUP_HOME": T + "/tools/rustup",
    "RUSTUP_TOOLCHAIN": "1.100.0",
    "PATH": T + "/tools/cargo/bin:" + env["PATH"],
    "TMPDIR": W + "/tmp",
    "COAGENT_TEST_TMP": W + "/testtmp",
})


def now():
    return time.strftime("%F %T")


def note(text):
    with open(STATUS, "a") as f:
        f.write(f"IN PROGRESS: {now()} {text}\n")
    print(now(), text, flush=True)


def df():
    out = subprocess.run(["df", "-h", "/Volumes/Laptop-DEV"], capture_output=True, text=True).stdout
    s = os.statvfs("/Volumes/Laptop-DEV")
    return s.f_bavail * s.f_frsize / 2**30, out.strip().split("\n")[-1]


def heavy():
    r = subprocess.run(["bash", HEAVY], capture_output=True, text=True)
    if r.returncode == 0 and r.stdout.strip().isdigit():
        return int(r.stdout.strip())
    return 99  # no number = full


def run(label, tree, target, cargo_args, is_test, fresh=False):
    sub, rest = cargo_args[0], cargo_args[1:]
    n = None
    if is_test:
        n = heavy()
        while n >= 3:
            note(f"waiting: heavy count {n} before {label}")
            time.sleep(180)
            n = heavy()
    free, line = df()
    if free < 8:
        with open(STATUS, "a") as f:
            f.write(f"{line}\nSTOP Q-DISK\n")
        sys.exit(3)
    tdir = f"{T}/{target}"
    empty = not os.path.exists(tdir) or not os.listdir(tdir)
    if fresh and not empty:
        note(f"{label}: target {target} not empty, refusing")
        sys.exit(4)
    cmd = [T + "/tools/cargo/bin/cargo", sub, "--manifest-path", f"{T}/{tree}/Cargo.toml", *rest]
    note(f"running {label} (heavy {n if n is not None else 'n/a'}, df avail {free:.0f}Gi)")
    log = f"{W}/logs/{label}.log"
    with open(log, "x") as f:
        f.write(f"# {now()} heavy={n} df: {line}\n# CARGO_TARGET_DIR={tdir} (empty at start: {empty})\n"
                f"# TMPDIR={env['TMPDIR']}\n# COAGENT_TEST_TMP={env['COAGENT_TEST_TMP']}\n# cmd: {cmd}\n")
        f.flush()
        t0 = time.time()
        rc = subprocess.run(cmd, env={**env, "CARGO_TARGET_DIR": tdir}, stdout=f, stderr=subprocess.STDOUT,
                            stdin=subprocess.DEVNULL).returncode
        f.write(f"# rc={rc} seconds={time.time() - t0:.0f} end={now()}\n")
    note(f"{label} done rc={rc} in {time.time() - t0:.0f}s")
    return rc


P = ["--locked", "-p", "coagent-policy"]
T29 = [*P, "--test", "t29_free_text"]

run("00_fetch", "head", "tgt-fetch", ["fetch", "--locked"], False)
# R4 control: the test list at 827cc93
run("01_base7_list", "base7", "tgt-base7", ["test", *T29, "--", "--list"], True, fresh=True)
# R4 at the head, one empty target
run("02_head_t29", "head", "tgt-head", ["test", *T29], True, fresh=True)
run("03_head_lib", "head", "tgt-head", ["test", *P, "--lib"], True)
run("04_head_t28", "head", "tgt-head", ["test", *P, "--test", "t28_at_names"], True)
run("05_head_t29_list", "head", "tgt-head", ["test", *T29, "--", "--list"], True)
run("06_head_fmt", "head", "tgt-head", ["fmt", "--all", "--check"], False)
run("07_head_clippy", "head", "tgt-clippy", ["clippy", "-p", "coagent-policy", "--all-targets", "--locked", "--",
                                              "-D", "warnings"], False, fresh=True)
# R5: each mutant copy, its own empty target, the whole t29 target (so every red test is visible)
run("08_M1_t29", "M1", "tgt-M1", ["test", "-v", *T29], True, fresh=True)
run("09_M6_t29", "M6", "tgt-M6", ["test", "-v", *T29], True, fresh=True)
note("all cargo runs finished")

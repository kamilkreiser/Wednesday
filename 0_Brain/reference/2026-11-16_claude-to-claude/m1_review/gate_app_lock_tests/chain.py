"""chain.py: the heavy runs one at a time, the slot rule read before each; times are from `date`."""
import os, re, subprocess, sys, time

Q = "/private/tmp/qal-c2fcc7"
ST = "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_APP_LOCK.md"
APP = "/apps/desktop/Cargo.toml"
TESTV = ["COAGENT_TEST_BIN_DIR=" + Q + "/thr/debug", "COAGENT_TEST_SCRATCH=" + Q + "/it", "COAGENT_TEST_NODE=/opt/homebrew/bin/node"]
PIN = ["COAGENT_TAURI_CLI_SRC=" + Q + "/tools/cargo/registry/src/index.crates.io-1949cf8c6b5b557f/tauri-cli-2.13.0",
       "COAGENT_TEST_NODE=/opt/homebrew/bin/node"]
H = Q + "/h"
STEPS = [
    ("build", H, "th", [], ["build", "--manifest-path", H + APP, "--locked", "--offline"]),
    ("clippy", H, "th", [], ["clippy", "--manifest-path", H + APP, "--all-targets", "--locked", "--offline", "--", "-D", "warnings"]),
    ("root", H, "thr", [], ["build", "--manifest-path", H + "/Cargo.toml", "--locked", "--offline", "-p", "coagent-daemon", "-p", "coagent-cli", "--bins"]),
    ("test", H, "th", TESTV, ["test", "--manifest-path", H + APP, "--locked", "--offline", "--", "--test-threads=1"]),
    ("pin", H, "th", PIN, ["test", "--manifest-path", H + APP, "--locked", "--offline", "--test", "pk_bundler_pin", "--", "--nocapture"]),
    ("mutant-M3-build", Q + "/k3", "tk3", [], ["build", "--manifest-path", Q + "/k3" + APP, "--locked", "--offline"]),
]

def sh(*a):
    return subprocess.run(a, capture_output=True, text=True).stdout.strip()

def date():
    return sh("date", "+%F %T %Z")

def status(t):
    with open(ST, "a") as f:
        f.write(t + "\n")

def load(log):
    d, u = date(), sh("uptime")
    log.write(d + "\n" + u + "\n"); log.flush()
    return float(re.search(r"load averages?: ([0-9.]+)", u).group(1)), d

def slot(name):
    with open(f"{Q}/logs/slot-{name}-c.log", "a") as log:
        while True:
            log.write(date() + "\n")
            r = subprocess.run(["bash", "/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh"], capture_output=True, text=True)
            n = r.stdout.strip()
            full = r.returncode != 0 or not n.isdigit() or int(n) >= 3
            d = sh("df", "-g", "/private/tmp", "/Volumes/Laptop-DEV")
            log.write(f"heavy_runs: {n!r} rc {r.returncode}\n{d}\n")
            av = [int(x.split()[3]) for x in d.splitlines()[1:]]
            if av[0] < 8 or av[1] <= 5:
                status("STOP Q-DISK: " + d.replace("\n", " / ")); sys.exit(1)
            l1, _ = load(log)
            time.sleep(22)
            l2, t = load(log)
            if not full and l1 < 8 and l2 < 8:
                status(f"- {t} {name}: slot free (heavy {n}, loads {l1:.2f} {l2:.2f}, disks {av[0]}/{av[1]} GiB)\nIN PROGRESS: {name} running")
                return
            status(f"- {t} {name}: WAIT 5 minutes (heavy {n}, loads {l1:.2f} {l2:.2f})\nIN PROGRESS: {name} waiting for a slot")
            time.sleep(300)

only = sys.argv[1:]
if not only:
    while time.strftime("%H%M") < "1745":
        time.sleep(5)
for name, tree, target, env, cargo in STEPS:
    if only and name not in only:
        continue
    slot(name)
    subprocess.run(["bash", Q + "/helpers/run.sh", name, tree, Q + "/" + target, *env, "--", *cargo])
    text = open(f"{Q}/logs/{name}.log").read()
    code = re.findall(r"^exit=(\d+)$", text, re.M)[-1:]
    left = sh("pgrep", "-fl", "/private/tmp/qal-c2fcc7[/]")
    with open(f"{Q}/logs/left-{name}.log", "w") as f:
        f.write(date() + "\n" + left + "\n")
    status(f"- {date()} {name} ended: exit={code}, du {sh('du', '-sh', Q + '/' + target).split()[0]}; leftover lines: {left or 'none'}\nIN PROGRESS: after {name}")
    print(name, code, flush=True)
    if code != ["0"] and name in ("build", "root"):
        break
status("IN PROGRESS: the chain of heavy runs has ended")

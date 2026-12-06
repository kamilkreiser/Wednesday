#!/usr/bin/env python3
"""(X) one launch of the app, closed form (brief section 4 (X) as ruled). Nothing is clicked or typed.
(1) gated Q daemon Q/x/d + two gate events; (2) stamp, launch coagent-app once with COAGENT_APP_DATA_DIR=Q/x/d;
(3) +5 s alive?, lsof -U of the app (no daemon.sock) and of the daemon (control: must show it), no path of the
owner's data folder; (4) +10 s second start, must exit within 5 s, first alive; (5) +15 s window list of the
first pid, one screencapture -l of its own layer-0 window; (6) <= +60 s SIGTERM, wait 15 s, else kill that pid;
(7) list files under ~/Library newer than the stamp naming coagent / org.example, and /tmp entries."""
import json, os, signal, subprocess, sys, time

Q = "/private/tmp/qa-as-b4011c"
X = Q + "/x"
BIN = Q + "/tr/debug"
APP = Q + "/th/debug/coagent-app"
D = X + "/d"
out = {}
for sub in ("home", "tmp", "ws"):
    os.makedirs(X + "/" + sub, exist_ok=True)
WS = os.path.realpath(X + "/ws")
DENV = {"PATH": "/usr/bin:/bin", "HOME": X + "/home", "TMPDIR": X + "/tmp"}


def ctl(req):
    o = subprocess.run([BIN + "/coagentd", "ctl", "--data-dir", D, json.dumps(req)], env={"PATH": "/usr/bin:/bin"},
                       capture_output=True, timeout=20)
    return json.loads(o.stdout)


def lsof_u(pid):
    return subprocess.run(["lsof", "-a", "-p", str(pid), "-U"], capture_output=True, text=True).stdout


def lsof_all(pid):
    return subprocess.run(["lsof", "-p", str(pid)], capture_output=True, text=True).stdout


t = {}
# (1)
dp = subprocess.Popen([BIN + "/coagentd", "--data-dir", D, "--coagent", BIN + "/coagent", "--idle-exit-secs", "300",
                       "--gate", "--workspace", WS], env=DENV, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                      stderr=open(X + "/daemon.stderr", "w"))
for _ in range(150):
    try:
        if ctl({"v": 1, "id": 1, "cmd": "status"}).get("ok"):
            break
    except Exception:
        pass
    time.sleep(0.1)
for i in (1, 2):
    r = ctl({"v": 1, "id": i, "cmd": "gate", "args": {"event": {"hook_event_name": "PreToolUse", "session_id": "x-s1", "tool_name": "Write"}}})
    assert r.get("ok"), r
out["daemon_pid"] = dp.pid
# (2)
open(X + "/stamp", "w").write("stamp\n")
time.sleep(1.1)
out["launch_date"] = subprocess.run(["date"], capture_output=True, text=True).stdout.strip()
env = dict(os.environ)
env["COAGENT_APP_DATA_DIR"] = D
t0 = time.time()
log = open(X + "/app.log", "w")
ap = subprocess.Popen([APP], env=env, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT)
out["app_pid"] = ap.pid


def at(sec):
    d = t0 + sec - time.time()
    if d > 0:
        time.sleep(d)


# (3)
at(5)
out["t5_alive"] = ap.poll() is None
out["t5_lsof_app_U"] = lsof_u(ap.pid)
out["t5_app_holds_daemon_sock"] = (D + "/ipc/daemon.sock") in out["t5_lsof_app_U"]
out["t5_control_daemon_lsof_U_shows_sock"] = (D + "/ipc/daemon.sock") in lsof_u(dp.pid)
la = lsof_all(ap.pid)
out["t5_app_names_owner_data_folder"] = "Application Support/CoAgent" in la
out["t5_app_names_Q_daemon_folder"] = D in la
# (4)
at(10)
t2 = time.time()
sp = subprocess.Popen([APP], env=env, stdin=subprocess.DEVNULL, stdout=open(X + "/app2.log", "w"), stderr=subprocess.STDOUT)
try:
    out["second_exit_code"] = sp.wait(timeout=5)
    out["second_exit_after_s"] = round(time.time() - t2, 2)
except subprocess.TimeoutExpired:
    out["second_exit_code"] = None
    out["second_exit_after_s"] = ">5"
    sp.send_signal(signal.SIGTERM)
    try:
        sp.wait(timeout=15)
    except subprocess.TimeoutExpired:
        sp.kill()
out["t10_first_alive_after_second"] = ap.poll() is None
# (5)
at(15)
wl = subprocess.run([X + "/winid", str(ap.pid)], capture_output=True, text=True).stdout
out["t15_windows_of_first_pid"] = wl
cand = [l.split("\t") for l in wl.splitlines() if l.split("\t")[1:3] == ["0", "true"]]
if cand:
    wid = cand[0][0]
    r = subprocess.run(["screencapture", "-x", "-o", "-l", wid, X + "/window.png"], capture_output=True, text=True)
    out["capture"] = {"window_id": wid, "rc": r.returncode, "stderr": r.stderr.strip(),
                      "file": os.path.exists(X + "/window.png") and os.path.getsize(X + "/window.png")}
else:
    out["capture"] = "no on-screen layer-0 window of the first pid: no picture"
out["t15_alive"] = ap.poll() is None
out["t15_lsof_app_U"] = lsof_u(ap.pid)
# (6)
at(20)
ap.send_signal(signal.SIGTERM)
try:
    out["app_exit_code"] = ap.wait(timeout=15)
    out["app_killed"] = False
except subprocess.TimeoutExpired:
    ap.kill()
    out["app_exit_code"] = ap.wait()
    out["app_killed"] = True
out["app_ran_s"] = round(time.time() - t0, 1)
time.sleep(0.5)
out["pgrep_coagent_app"] = subprocess.run(["pgrep", "-fl", "coagent-app"], capture_output=True, text=True).stdout
# (7)
f = subprocess.run(["find", os.path.expanduser("~/Library"), "-maxdepth", "3", "-newer", X + "/stamp", "(", "-iname", "*coagent*",
                    "-o", "-iname", "org.example*", ")"], capture_output=True, text=True)
out["library_new_files"] = f.stdout
out["tmp_entries"] = subprocess.run("ls -la /tmp/ | grep -i -E 'coagent|org_example'", shell=True, capture_output=True, text=True).stdout
# stop the Q daemon
dp.send_signal(signal.SIGTERM)
out["daemon_exit"] = dp.wait(timeout=15)
out["app_log"] = open(X + "/app.log").read()[-2000:]
out["app2_log"] = open(X + "/app2.log").read()[-2000:]
print(json.dumps(out, indent=1))

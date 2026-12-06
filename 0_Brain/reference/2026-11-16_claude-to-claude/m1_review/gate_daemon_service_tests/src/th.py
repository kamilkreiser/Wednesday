#!/usr/bin/env python3
"""QA-DAEMON-SERVICE (T): the reply race. N fresh head daemons, one after another.
usage: th.py <head bin> <out dir> <n>"""
import json, os, subprocess, sys, threading, time

HB, OUT, N = sys.argv[1], sys.argv[2], int(sys.argv[3])
os.makedirs(OUT)
WANT = {"v": 1, "id": 1, "ok": True, "result": {"stopping": True}}
recs = []
for k in range(N):
    run = os.path.join(OUT, "r%02d" % k)
    home, tmp = os.path.join(run, "home"), os.path.join(run, "tmp")
    os.makedirs(home); os.makedirs(tmp)
    d = os.path.join(run, "d")
    env = {"PATH": "/usr/bin:/bin", "HOME": home, "TMPDIR": tmp}
    p = subprocess.Popen([os.path.join(HB, "coagentd"), "--data-dir", d, "--coagent", os.path.join(HB, "coagent"),
                          "--idle-exit-secs", "300"], env=env, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                         stderr=open(os.path.join(run, "stderr"), "wb"), cwd=run)
    ex = {}
    def w():
        ex["code"] = p.wait(); ex["t"] = time.monotonic()
    th = threading.Thread(target=w); th.start()
    sock = os.path.join(d, "ipc", "daemon.sock")
    t0 = time.monotonic()
    while not os.path.exists(sock) and time.monotonic() - t0 < 15:
        time.sleep(0.01)
    c = subprocess.run([os.path.join(HB, "coagentd"), "ctl", "--data-dir", d, '{"v":1,"id":1,"cmd":"shutdown"}'],
                       env=env, capture_output=True, cwd=run, timeout=30)
    tc = time.monotonic()
    th.join(15)
    out = c.stdout
    try:
        ok = json.loads(out) == WANT
    except Exception:
        ok = False
    recs.append({"k": k, "ctl_exit": c.returncode, "stdout": out.decode(errors="replace"), "reply_ok": ok,
                 "daemon_exit": ex.get("code"), "ms_ctl_exit_to_daemon_exit": round((ex["t"] - tc) * 1000, 1) if "t" in ex else None})
json.dump(recs, open(os.path.join(OUT, "records.json"), "w"), indent=1)
good = [r for r in recs if r["reply_ok"] and r["ctl_exit"] == 0 and r["daemon_exit"] == 0]
ms = [r["ms_ctl_exit_to_daemon_exit"] for r in recs if r["ms_ctl_exit_to_daemon_exit"] is not None]
print("runs %d; reply equal + ctl exit 0 + daemon exit 0: %d; lost/bad: %s" % (N, len(good), [r for r in recs if r not in good]))
print("ms ctl exit -> daemon exit: min %.1f median %.1f max %.1f" % (min(ms), sorted(ms)[len(ms) // 2], max(ms)))
print("distinct stdout bytes:", sorted(set(r["stdout"] for r in recs)))

#!/usr/bin/env python3
"""QA-DAEMON-SERVICE (I): the idle values, base against head. No client ever connects.
usage: ih.py <base bin> <head bin> <out dir>"""
import json, os, signal, subprocess, sys, threading, time

BB, HB, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(OUT)
VALUES = ["0", "1", "2", "300", "600", "18446744073709551615", "18446744073709551616", "+5", "05", " 5", "5 ",
          "-0", "1e3", "0x10", "never", "Never", "NEVER", "never ", "nevers", "", None]


def one(side, binp, k, v):
    run = os.path.join(OUT, side, "v%02d" % k)  # names by index: the disk ignores case
    os.makedirs(run)
    home, tmp = os.path.join(run, "home"), os.path.join(run, "tmp")
    os.makedirs(home); os.makedirs(tmp)
    errp = os.path.join(run, "stderr")
    argv = [os.path.join(binp, "coagentd"), "--data-dir", os.path.join(run, "d"), "--coagent", os.path.join(binp, "coagent")]
    if v is not None:
        argv += ["--idle-exit-secs", v]
    t0 = time.monotonic()
    p = subprocess.Popen(argv, env={"PATH": "/usr/bin:/bin", "HOME": home, "TMPDIR": tmp}, stdin=subprocess.DEVNULL,
                         stdout=subprocess.DEVNULL, stderr=open(errp, "wb"), cwd=run)
    exit_at = {}
    def w():
        exit_at["code"] = p.wait()
        exit_at["t"] = time.monotonic() - t0
    th = threading.Thread(target=w); th.start()
    th.join(3.0)
    alive3 = th.is_alive()
    th.join(7.0)  # total 10 s
    rec = {"side": side, "value": v, "alive_at_3s": alive3}
    if th.is_alive():
        rec["alive_at_10s"] = True
        os.kill(p.pid, signal.SIGTERM)
        th.join(15)
        rec["sigterm_exit"] = exit_at.get("code")
    else:
        rec["alive_at_10s"] = False
        rec["exit"] = exit_at["code"]
        rec["exit_s"] = round(exit_at["t"], 2)
    err = open(errp, "rb").read().decode(errors="replace")
    rec["stderr"] = err.splitlines()
    rec["idle_exit"] = "coagentd: idle; exiting" in err
    rec["data_folder_made"] = os.path.exists(os.path.join(run, "d"))
    return rec


recs = []
for k, v in enumerate(VALUES):
    for side, b in (("base", BB), ("head", HB)):
        recs.append(one(side, b, k, v))
json.dump(recs, open(os.path.join(OUT, "records.json"), "w"), indent=1)

# compare (rule of section 4 (I))
OLD = "coagentd: --idle-exit-secs needs a number"
NEW = "coagentd: --idle-exit-secs needs a number or never"
diffs, allowed, rows = [], [], []
import re
KEY = re.compile(r"[0-9a-f]{64}")
for k, v in enumerate(VALUES):
    b, h = recs[2 * k], recs[2 * k + 1]
    def summary(r):
        if r["alive_at_10s"]:
            return "alive 10 s; SIGTERM exit %s" % r["sigterm_exit"]
        return "exit %s at %.2f s%s" % (r["exit"], r["exit_s"], " (idle)" if r["idle_exit"] else "")
    rows.append((repr(v) if v is not None else "(absent)", summary(b), summary(h)))
    bs = [KEY.sub("<K>", l) for l in b["stderr"]]
    hs = [KEY.sub("<K>", l) for l in h["stderr"]]
    if v == "never":
        ok = (not b["alive_at_10s"] and b.get("exit") == 2 and bs == [OLD]) and h["alive_at_10s"] and h["sigterm_exit"] == 0 and not h["idle_exit"]
        (allowed if ok else diffs).append(("A2 never", summary(b), summary(h), bs, hs))
        continue
    if bs == [OLD] and hs == [NEW] and b.get("exit") == 2 and h.get("exit") == 2:
        allowed.append(("A3 %r" % v, summary(b), summary(h)))
        continue
    same = b["alive_at_3s"] == h["alive_at_3s"] and b["alive_at_10s"] == h["alive_at_10s"] and b.get("exit") == h.get("exit") \
        and b.get("sigterm_exit") == h.get("sigterm_exit") and b["idle_exit"] == h["idle_exit"] and bs == hs
    if same and "exit_s" in b and b["idle_exit"]:
        same = abs(b["exit_s"] - h["exit_s"]) <= 1.5
    if not same:
        diffs.append((repr(v), summary(b), summary(h), bs, hs))
with open(os.path.join(OUT, "table.txt"), "w") as f:
    f.write("| value | base | head |\n|---|---|---|\n")
    for r in rows:
        f.write("| `%s` | %s | %s |\n" % r)
    f.write("\nALLOWED %d\n" % len(allowed))
    for a in allowed:
        f.write("  %s\n" % (a,))
    f.write("DIFFERENCES %d\n" % len(diffs))
    for d in diffs:
        f.write("  %s\n" % (d,))
print(open(os.path.join(OUT, "table.txt")).read())

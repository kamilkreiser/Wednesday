#!/usr/bin/env python3
"""R2 items (4)/(5): print the named cells base vs head per seed; must-fire control. usage: cells.py <W> <seed>..."""
import json, sys, os, shutil, subprocess
W = sys.argv[1]
def load(p):
    d = {}
    for b in ("gated", "m1", "z", "ttl"):
        try:
            for l in open(f"{p}.{b}"):
                x = json.loads(l); d[x["k"].split("/", 1)[1]] = x["v"]
        except FileNotFoundError: pass
    return d
def short(v):
    if isinstance(v, dict) and "ok" in v:
        if v.get("ok"): return f"ok msgs={len((v.get('result') or {}).get('messages') or [])}"
        return f"{v['error']['code']}: {v['error']['message']}"
    if isinstance(v, dict) and "code" in v: return f"hook exit={v['code']} stdout_sha={hash(v['stdout'])%10**8}"
    if isinstance(v, str): return f"gate.json={v!r}"
    return json.dumps(v)[:80]
M1 = ["read_args_array", "read_args_array_x", "read_args_array_id", "read_args_string", "read_args_number", "read_args_true",
      "wait_args_array_x", "wait_args_array_null", "wait_args_string", "wait_args_number", "wait_args_array",
      "read_no_args", "read_empty", "read_null_args", "wait_plain"]
for s in sys.argv[2:]:
    B, H = load(f"{W}/out/base/{s}/out"), load(f"{W}/out/head/{s}/out")
    print(f"== seed {s}")
    for n in M1:
        print(f"  M1 {n:22s} base: {short(B.get(n)):55s} head: {short(H.get(n))}  equal={B.get(n)==H.get(n) or short(B.get(n))==short(H.get(n))}")
    w2 = sorted(k for k in H if k.startswith("W2H:"))
    print(f"  W-2 call_id shapes accepted at head: {sum(1 for k in w2 if H[k].get('ok'))}/{len(w2)}: {[k[4:] for k in w2]}")
    for n in ["tuid:empty", "P:tuid:empty:read_none", "P:tuid:empty:read_named", "tuid:empty:status", "tuid:empty:gate",
              "tuid:one_byte", "tuid:one_byte:read", "tuid:one_byte:gate"]:
        b, h = B.get(n), H.get(n)
        if n.endswith(":status"):
            sb = {k: (b or {}).get("session", {}).get(k) for k in ("unread", "unread_bytes", "recv_upto")}
            sh = {k: (h or {}).get("session", {}).get(k) for k in ("unread", "unread_bytes", "recv_upto")}
            print(f"  {n:26s} base: {sb} head: {sh}")
        else:
            print(f"  {n:26s} base: {short(b) if b is not None else '-':55s} head: {short(h) if h is not None else '-'}  {'byte-equal' if b == h else ''}")
# must-fire control: a copy of seed 1's head output, one M1 array cell planted as released
s = sys.argv[2]; src = f"{W}/out/head/{s}/out"; dst = f"{W}/out/mustfire/{s}/out"
os.makedirs(os.path.dirname(dst), exist_ok=True)
for b in ("gated", "z", "ttl"): shutil.copy(f"{src}.{b}", f"{dst}.{b}")
n = 0
with open(f"{src}.m1") as fi, open(f"{dst}.m1", "w") as fo:
    for l in fi:
        x = json.loads(l)
        if x["k"].endswith("/read_args_array_x"):
            x["v"] = {"id": 7, "ok": True, "result": {"ack": 1, "messages": []}, "v": 1}; n += 1
        fo.write(json.dumps(x) + "\n")
r = subprocess.run(["python3", "-I", "-B", f"{W}/harness/qgb_compare.py", f"{W}/out/base/{s}/out", dst, "--noise", f"{W}/out/noise.json"], capture_output=True, text=True)
print(f"must-fire control (M1 read_args_array_x planted ok, {n} cell): exit {r.returncode}; " + [l for l in r.stdout.splitlines() if l.startswith("differences")][0])

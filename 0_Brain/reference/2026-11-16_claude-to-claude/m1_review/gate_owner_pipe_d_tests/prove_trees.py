"""prove_trees.py : addendum step B. Fresh copies h0c (H) and b0c (B), then every tree used again against its reference."""
import subprocess, os, time
Q = "/private/tmp/qop"; repo = "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files"
H = "8d69cc56b508396fa2e39b3051f38b84a50726ca"; B = "1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac"
T = "crates/coagent-daemon/tests/"
now = lambda: time.strftime("%H:%M:%S")
for n, s in [("h0c", H), ("b0c", B)]:
    d = f"{Q}/{n}"; os.mkdir(d)
    a = subprocess.run(["git", "-C", repo, "archive", s], capture_output=True, check=True).stdout
    subprocess.run(["tar", "-x", "-C", d], input=a, check=True); print(now(), n, "made,", sum(len(f) for _, _, f in os.walk(d)), "files")
def diff(a, b):
    r = subprocess.run(["diff", "-r", "--no-dereference", f"{Q}/{a}", f"{Q}/{b}"], capture_output=True, text=True); return r.returncode, r.stdout, r.stderr
def strip(out):
    """lines of diff output, with the two folder names made plain"""
    return out
rc, o, e = diff("h0", "h0c"); print(now(), "h0 against h0c: rc", rc, repr(o[:300]), e[:200])
rc, o, e = diff("b", "b0c"); print(now(), "b against b0c: rc", rc, repr(o[:300]), e[:200])
# the hunk each edited copy must show, taken from the earlier logs (before the probe or harness file went in)
def logged(p):
    out, cur = {}, None
    for l in open(p).read().split("\n"):
        if l.startswith("== "): cur = l[3:].split(":")[0].split(" ")[0]; out[cur] = []
        elif cur is not None: out[cur].append(l)
    return {k: "\n".join(v) for k, v in out.items()}
want = logged(f"{Q}/trees.log"); want.update(logged(f"{Q}/difftrees.log"))
def only(tree, f): return f"Only in {Q}/{tree}/{T[:-1]}: {f}"
def clean(s): return [l for l in s.split("\n") if l.strip() and not l.startswith(("y", "pl", "cmp "))]
bad = []
for n, ref, extra in [("h", "h0", None), ("c", "h0", None), ("y-inline", "h0", None)] + [(f"y{i}", "h0", "qop_probe.rs") for i in range(7)] \
        + [("pr", "h0", "qop_probe.rs"), ("dh", "h0", "qop_diff.rs"), ("pl1", "h0", "qop_diff.rs"), ("pl2", "h0", "qop_diff.rs"), ("db", "b0c", "qop_diff.rs")]:
    rc, o, e = diff(ref, n); got = [l for l in o.split("\n") if l.strip()]
    ok = not e
    if extra:
        x = only(n, extra); ok = ok and got.count(x) == 1; got = [l for l in got if l != x]
        c = subprocess.run(["cmp", f"{Q}/src/{extra}", f"{Q}/{n}/{T}{extra}"], capture_output=True); ok = ok and c.returncode == 0
        cm = f"; cmp {extra} rc {c.returncode}"
    else: cm = ""
    exp = clean(want.get(n, "")) if n not in ("h", "c") else []
    ok = ok and got == exp
    print(now(), f"{n} against {ref}: rc {rc}; hunk lines {len(got)}, as the earlier log names them {got == exp}" + (f"; plus only {extra}" if extra else "") + cm, "-> AS NAMED" if ok else "-> DIFFERS")
    if not ok: bad.append(n); print(o[:1500], e[:300], exp[:5])
# control: y0's own difference read against y1's logged hunk must not match
rc, o, e = diff("h0", "y0"); got = [l for l in o.split("\n") if l.strip() and not l.startswith("Only in")]
print("control: y0's hunk against y1's logged hunk equal?", got == clean(want["y1"]), "(must be False)")
print("trees that differ otherwise:", bad)

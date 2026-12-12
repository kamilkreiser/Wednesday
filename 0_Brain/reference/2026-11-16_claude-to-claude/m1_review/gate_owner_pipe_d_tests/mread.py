"""mread.py <n>... : each mutant's named run and probe: results, failing tests with the first panic, probe cases unlike H's."""
import re, sys, os
Q = "/private/tmp/qop"
def cases(p):
    c, info = {}, []
    for l in open(p, errors="replace"):
        l = l.rstrip("\n"); l = re.sub(r"^test \w+ \.\.\. ", "", l)
        if l.startswith("CASE|"): f = l.split("|"); c[(f[1], f[2])] = (f[3], f[4], f[5])
        if l.startswith("INFO|"): info.append(l)
    return c, info
Hc, Hi = cases(f"{Q}/probe_h.log")
for n in sys.argv[1:]:
    p = f"{Q}/m_y{n}.log"
    if not os.path.exists(p): print(f"y{n}: no run yet"); continue
    t = open(p, errors="replace").read()
    r = re.findall(r"^test result: (\w+)\. (\d+) passed; (\d+) failed; (\d+) ignored", t, re.M)
    print(f"== y{n}: {re.findall(r'^STEP .*', t, re.M)}; compiled from its tree: {('/y%s/crates/coagent-daemon)' % n) in t}; result lines {len(r)}, passed {sum(int(x[1]) for x in r)}, failed {sum(int(x[2]) for x in r)}")
    print("   failing:", sorted(set(re.findall(r"^test (\S+) \.\.\. FAILED", t, re.M))), "| errors:", re.findall(r"^error.*", t, re.M)[:4])
    L = t.split("\n")
    for i, l in enumerate(L):
        if "panicked at" in l: print("   ", l[:160], "|", " ".join(L[i+1:i+4])[:260])
    q = f"{Q}/mp_y{n}.log"
    if os.path.exists(q):
        c, info = cases(q)
        print(f"   probe: {len(c)} cases (H {len(Hc)}); missing {[k for k in Hc if k not in c]}")
        for k, v in c.items():
            if v[1] != Hc.get(k, (None, None))[1]: print(f"   UNLIKE H {k}: H {Hc[k][1]!r}; mutant {v[1]!r}")
        for i in info:
            if re.search(r"racer|burst|stalled `state`|exit after|listener already", i): print("   ", i)

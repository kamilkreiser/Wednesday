import re, sys
for p in sys.argv[1:]:
    t = open(p, errors="replace").read(); L = t.splitlines()
    res = [l for l in L if "test result:" in l]
    ok = [l for l in res if "test result: ok" in l]
    tot = [0,0,0]
    for l in res:
        m = re.search(r"(\d+) passed; (\d+) failed; (\d+) ignored", l)
        if m: tot = [a+int(b) for a,b in zip(tot, m.groups())]
    rc = len(re.findall(r"red control [0-9a-z]+ fired", t, re.I))
    rcs = len(re.findall(r"red control [0-9]+ fired", t, re.I))
    anyc = len(re.findall(r"control [^ ]+ fired", t, re.I))
    pan = [i for i,l in enumerate(L) if re.search("panicked at", l, re.I)]
    wz = sorted(set(re.findall(r"^test (wz_\w+) \.\.\. (\w+)", t, re.M)))
    warn = [l for l in L if l.startswith("warning:")]
    print(f"== {p}\nresult lines {len(res)}, ok {len(ok)}, other: {[l for l in res if l not in ok]}")
    print(f"passed/failed/ignored {tot}; red control [0-9a-z]+ fired (ci) {rc}; strict [0-9]+ {rcs}; 'control X fired' any {anyc}")
    print(f"wz_ tests {len(wz)}; not ok: {[w for w in wz if w[1]!='ok']}")
    print(f"panicked-at lines {len(pan)}")
    for i in pan: print("  ", L[i]); print("   >", L[i+1] if i+1 < len(L) else "")
    from collections import Counter
    for w,c in Counter(warn).items(): print(f"  WARN x{c}: {w}")
    for l in L:
        if re.search(r"NOT RUN|SKIPPED|NOT checked", l): print("  SKIP:", l.strip()[:220])

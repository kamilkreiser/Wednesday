# usage: dcomp.py <log_h> <log_d>  — per-test results keyed by (test binary stem, test name)
import sys, re
def load(p):
    res = {}; cur = None; tot = [0, 0, 0]; nres = 0; panics = []
    lines = open(p, encoding="utf-8", errors="replace").read().splitlines()
    for i, l in enumerate(lines):
        m = re.match(r'\s+Running (?:unittests )?(\S+) \((.*)\)', l)
        if m: cur = re.sub(r'-[0-9a-f]{16}$', '', m.group(2).rsplit('/', 1)[-1]) + ':' + m.group(1); continue
        m = re.match(r'\s+Doc-tests (\S+)', l)
        if m: cur = 'doc:' + m.group(1); continue
        m = re.match(r'^test (.+?) \.\.\. (ok|FAILED|ignored)(?:, .*)?$', l)
        if m:
            k = (cur, m.group(1))
            if k in res: print("DUP", k)
            res[k] = m.group(2); continue
        m = re.match(r'^test result: \w+\. (\d+) passed; (\d+) failed; (\d+) ignored', l)
        if m:
            nres += 1
            for j in range(3): tot[j] += int(m.group(j + 1))
        if 'panicked at' in l: panics.append((cur, l.strip(), lines[i + 1].strip() if i + 1 < len(lines) else ''))
    return res, tot, nres, panics
H, th, nh, ph = load(sys.argv[1]); D, td, nd, pd = load(sys.argv[2])
print(f"H: {len(H)} result lines, {nh} 'test result' lines, passed/failed/ignored {th}")
print(f"D: {len(D)} result lines, {nd} 'test result' lines, passed/failed/ignored {td}")
diff = 0
for k in sorted(set(H) | set(D), key=str):
    if H.get(k) != D.get(k): diff += 1; print("DIFF", k, "H=", H.get(k), "D=", D.get(k))
print("differing tests:", diff)
for tag, P in (("H", ph), ("D", pd)):
    for c, l, n in P: print(f"PANIC {tag} [{c}] {l} || {n}")

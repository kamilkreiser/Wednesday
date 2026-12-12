"""Cell (E): facts of every log of the lane's round scratch, read only."""
import os, re, sys, subprocess, time
L = '/private/tmp/an3-92c065/logs'
D = re.compile(r'^20\d\d-\d\d-\d\d (\d\d:\d\d:\d\d) AEDT$')
def hm(t): return time.strftime('%H:%M:%S', time.localtime(t))
rows = []
for n in os.listdir(L):
    if not n.endswith('.log'): continue
    st = os.stat(os.path.join(L, n)); t = open(os.path.join(L, n), 'rb').read().decode('utf-8', 'replace'); ls = t.splitlines()
    ds = [m.group(1) for m in map(D.match, ls) if m]
    rp = [x[:7] for x in ls if re.fullmatch(r'[0-9a-f]{40}', x)]
    por = '-'
    if 'porcelain-end' in ls:
        i = ls.index('porcelain-end'); j = i - 1
        while j >= 0 and not re.fullmatch(r'[0-9a-f]{40}', ls[j]): j -= 1
        por = str(i - j - 1)
    ex = re.findall(r'^exit=(\d+)$', t, re.M)
    comp = re.findall(r'Compiling coagent-(app|daemon) v0\.0\.1 \(([^)]*)\)', t)
    fin = re.findall(r'Finished .*? in ([0-9.ms ]+)', t)
    res = re.findall(r'test result: (\w+)\. (\d+) passed; (\d+) failed; (\d+) ignored', t)
    rows.append((st.st_birthtime, n, hm(st.st_birthtime), hm(st.st_mtime), ds[:1], ds[-1:], len(ds), rp, por, ex,
                 [(a, p.replace('/private/tmp/an3-92c065', '<an3>').replace('/apps/desktop/src-tauri', '/..').replace('/crates/coagent-daemon', '/..')) for a, p in comp], fin,
                 (len(res), sum(int(r[1]) for r in res), sum(int(r[2]) for r in res), sum(int(r[3]) for r in res)) if res else None))
rows.sort()
for r in rows:
    print(f'{r[1]} | {r[2]} | {r[3]} | {"".join(r[4])} | {"".join(r[5])} | rev {",".join(r[7])} | porc {r[8]} | exit {",".join(r[9])} | {r[10] or ""} | fin {r[11] or ""} | tests {r[12] or ""}')

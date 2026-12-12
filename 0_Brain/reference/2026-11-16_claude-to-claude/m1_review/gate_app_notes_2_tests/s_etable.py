"""Cell (E): the run table as markdown, plus checks of times and binaries. Reads only."""
import os, re, subprocess, time
X = '/private/tmp/an3-92c065'; L = X + '/logs'
LS = '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_APP_NOTES.md'
REPO = '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
H, T, W, K = '6c2db79743a91bd9483d8204f16cd0c192c45782', '9127ca523dd259b33b5f838b632767626ca7de88', 'b54c08c7b1e4091ee0b8fa56c2e63ee35a01ea1f', 'e87103bedca836c86cdde01270a19e0cfeabe861'
NAME = {H[:7]: 'H', T[:7]: 'T', W[:7]: 'W', K[:7]: 'N3'}
at = {}
for s, n in ((H, 'H'), (T, 'T'), (W, 'W'), (K, 'N3')):
    at[n] = subprocess.run(['git', '-C', REPO, 'log', '-1', '--format=%ct', s], capture_output=True, text=True).stdout.strip()
D = re.compile(r'^20\d\d-\d\d-\d\d (\d\d:\d\d:\d\d) AEDT$'); hm = lambda t: time.strftime('%H:%M:%S', time.localtime(t))
lsl = open(LS, encoding='utf-8').read().splitlines()[240:]
def cited(n):
    for i, x in enumerate(lsl, 241):
        if re.search(r'(?<![\w-])' + re.escape(n) + r'(?![\w-])', x): return str(i)
    return '-'
push = os.stat(L + '/final-push.log').st_birthtime
want = {}
def tree(n):
    if n.startswith(('a0', 'a1', 'p0', 'item1-edit', 'item1-fmt', 'item1-clippy')) and n != 'p0-after': return 'H'
    if n == 'item4-append': return 'W'
    if n in ('p0-after', 'scope') or n.startswith(('closing', 'copy-n3', 'n3-', 'final')): return 'N3'
    return 'T'
print('| log | `<ls>` line | born, changed | first, last `date` | commit printed | porcelain lines | exit | compiled | born after its commit, before the push | mark |\n|---|---|---|---|---|---|---|---|---|---|')
alltimes = set(); rows = []
for n in os.listdir(L):
    st = os.stat(L + '/' + n); t = open(L + '/' + n, 'rb').read().decode('utf-8', 'replace'); ls = t.splitlines()
    ds = [m.group(1) for m in map(D.match, ls) if m]; alltimes.update(ds); rows.append((st.st_birthtime, n[:-4], st, t, ls, ds))
for b, n, st, t, ls, ds in sorted(rows, key=lambda r: r[0]):
    aux = n.startswith(('slot', 'after', 'a0-links'))
    rv = [NAME.get(x[:7], x[:7]) for x in ls if re.fullmatch(r'[0-9a-f]{40}', x)]
    por = '-'
    if 'porcelain-end' in ls:
        i = ls.index('porcelain-end'); j = i - 1
        while j >= 0 and not re.fullmatch(r'[0-9a-f]{40}', ls[j]): j -= 1
        por = str(i - j - 1)
    ex = re.findall(r'^exit=(\d+)$', t, re.M); comp = re.findall(r'Compiling coagent-app v0\.0\.1 \(([^)]*)\)', t)
    w = tree(n); good = aux or (rv and set(rv) == {w} and bool(ex)); order = b >= int(at[w]) and (b <= push or n.startswith('final'))
    edge = abs(st.st_birthtime - time.mktime(time.strptime('2026-12-12 ' + ds[0], '%Y-%m-%d %H:%M:%S'))) < 2 and abs(st.st_mtime - time.mktime(time.strptime('2026-12-12 ' + ds[-1], '%Y-%m-%d %H:%M:%S'))) < 2
    print(f'| {n} | {cited(n)} | {hm(st.st_birthtime)}, {hm(st.st_mtime)} | {ds[0]}, {ds[-1]} | {"/".join(rv) or "none"} | {por} | {",".join(ex) or "none"} | {"; ".join(c.replace(X, "<an3>").replace("/apps/desktop/src-tauri", "").split("coagent/")[-1] for c in comp) or "-"} | {"yes" if order else "NO"} | {"SHOWN" if good and order and edge else "LOOK"} |')
print('\nTimes written in `<ls>` 241-352 that no log of the round holds as a `date` line:')
for i, x in enumerate(lsl, 241):
    miss = [m for m in re.findall(r'\b\d\d:\d\d:\d\d\b', x) if m not in alltimes]
    if miss: print(f'- line {i}: {", ".join(miss)}')
print('\nTest binaries the three runs name (stat only):')
for n in ('clean', 'bm1b', 'bm3', 'n3-test'):
    t = open(L + '/' + n + '.log', encoding='utf-8', errors='replace').read(); ps = re.findall(r'Running [^(]*\((/[^)]*)\)', t)
    ex = [p for p in ps if os.path.exists(p)]
    bs = [os.stat(p) for p in ex]
    print(f'- {n}: {len(ps)} named, {len(ex)} there, written {hm(min(s.st_mtime for s in bs))} to {hm(max(s.st_mtime for s in bs))}' if ex else f'- {n}: {len(ps)} named, none there')

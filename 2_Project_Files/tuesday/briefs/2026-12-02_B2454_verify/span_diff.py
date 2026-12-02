"""B2454 reviewer: for each string leaf that differs (after the strict normalisation), print the differing SPANS only."""
import json, re, sys, pathlib, difflib
P = pathlib.Path('/Volumes/Datasec_DEV/!CODING/Datasec/Datasec Security Composer/1_Project_Definition/Briefs')
REH = P / '2026-11-30_B2334A_evidence/snippets'; NEW = P / '2026-12-02_B2437_C116_evidence/snippets'
SUBS = [('REHEARSAL EXAMPLE A — D-023 On — Quandarra Freight Co (fictional) — 2026-11-30', '<A>'),
        ('EXAMPLE A — D-023 On — Quandarra Freight Co (fictional) — 2026-12-02', '<A>'),
        ('REHEARSAL EXAMPLE B — D-023 Manual approval — Yarrowind Survey Group (fictional) — 2026-11-30', '<B>'),
        ('EXAMPLE B — D-023 Manual approval — Yarrowind Survey Group (fictional) — 2026-12-02', '<B>'),
        ('2026-11-30_B2334A_evidence', '<ev>'), ('2026-12-02_B2437_C116_evidence', '<ev>'), ('2027-11-30', '<expiry>'), ('2027-12-02', '<expiry>')]
def norm(t):
    for x, y in SUBS: t = t.replace(x, y)
    t = re.sub(r'https?://[^/"\s\\]+', '<base>', t).replace('<demo>', '<base>')
    t = re.sub(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}', '<uuid>', t)
    t = re.sub(r'20\d\d-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d+)?Z?', '<ts>', t)
    return t
def walk(x, y, path):
    if isinstance(x, dict) and isinstance(y, dict):
        for k in sorted(set(x) | set(y)):
            if k not in x or k not in y: print(f'  {path}.{k}: key only in {"demo" if k in y else "rehearsal"}'); continue
            walk(x[k], y[k], f'{path}.{k}')
    elif isinstance(x, list) and isinstance(y, list):
        if len(x) != len(y): print(f'  {path}: list len {len(x)} vs {len(y)}')
        for i in range(min(len(x), len(y))): walk(x[i], y[i], f'{path}[{i}]')
    elif isinstance(x, str) and isinstance(y, str):
        nx, ny = norm(x), norm(y)
        if nx != ny:
            sm = difflib.SequenceMatcher(None, nx, ny, autojunk=False)
            spans = [(t, nx[i1:i2], ny[j1:j2]) for t, i1, i2, j1, j2 in sm.get_opcodes() if t != 'equal']
            print(f'  {path}: len {len(x)}/{len(y)}; {len(spans)} spans')
            for t, a, b in spans[:30]: print(f'     {t}: R={a[:90]!r} D={b[:90]!r}')
    elif x != y: print(f'  {path}: {x!r} vs {y!r}')
for name in sys.argv[1:]:
    a = json.loads((REH / f'{name}.out.json').read_text()); b = json.loads((NEW / f'{name}.out.json').read_text())
    print(name); walk(a, b, '$')

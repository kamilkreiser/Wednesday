"""B2454 reviewer: strict comparison of the demo answers vs the rehearsal's. Only the kit's own by-nature classes are
normalised (uuids, ISO timestamps, base URL, the two example names, the evidence folder, the expiry). Everything the seat
added (dates in prose, len, 12+ hex, register rows, slices, env badge) is LEFT IN, so every residual line is printed."""
import json, re, sys, pathlib, difflib
P = pathlib.Path('/Volumes/Datasec_DEV/!CODING/Datasec/Datasec Security Composer/1_Project_Definition/Briefs')
REH = P / '2026-11-30_B2334A_evidence/snippets'; NEW = P / '2026-12-02_B2437_C116_evidence/snippets'
SUBS = [('REHEARSAL EXAMPLE A — D-023 On — Quandarra Freight Co (fictional) — 2026-11-30', '<A>'),
        ('EXAMPLE A — D-023 On — Quandarra Freight Co (fictional) — 2026-12-02', '<A>'),
        ('REHEARSAL EXAMPLE B — D-023 Manual approval — Yarrowind Survey Group (fictional) — 2026-11-30', '<B>'),
        ('EXAMPLE B — D-023 Manual approval — Yarrowind Survey Group (fictional) — 2026-12-02', '<B>'),
        ('2026-11-30_B2334A_evidence', '<ev>'), ('2026-12-02_B2437_C116_evidence', '<ev>'),
        ('2027-11-30', '<expiry>'), ('2027-12-02', '<expiry>')]
def norm(t):
    for x, y in SUBS: t = t.replace(x, y)
    t = re.sub(r'https?://[^/"\s\\]+', '<base>', t).replace('<demo>', '<base>')
    t = re.sub(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}', '<uuid>', t)
    t = re.sub(r'20\d\d-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d+)?Z?', '<ts>', t)
    return t
name = sys.argv[1]
a = json.loads((REH / f'{name}.out.json').read_text()); b = json.loads((NEW / f'{name}.out.json').read_text())
na = norm(json.dumps(a, indent=1, ensure_ascii=False)).split('\n'); nb = norm(json.dumps(b, indent=1, ensure_ascii=False)).split('\n')
d = [l for l in difflib.unified_diff(na, nb, n=0, lineterm='') if not l.startswith(('---', '+++', '@@'))]
print(f'{name}: residual lines {len(d)} (ok {a.get("ok")}/{b.get("ok")})')
for l in d: print('  ' + l[:300])

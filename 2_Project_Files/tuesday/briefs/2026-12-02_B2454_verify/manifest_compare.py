"""B2454 reviewer: compare the demo's on-request manifest.json with the rehearsal's, order-free. Normalise uuids, ISO times,
64-hex hashes, the example name/date; sort every list of dicts by its JSON text. Print the differing paths."""
import json, re, sys
def load(p):
    t = open(p).read()
    for x in ('REHEARSAL EXAMPLE A — D-023 On — Quandarra Freight Co (fictional) — 2026-11-30','EXAMPLE A — D-023 On — Quandarra Freight Co (fictional) — 2026-12-02',
              'REHEARSAL EXAMPLE B — D-023 Manual approval — Yarrowind Survey Group (fictional) — 2026-11-30','EXAMPLE B — D-023 Manual approval — Yarrowind Survey Group (fictional) — 2026-12-02'):
        t = t.replace(x, '<NAME>')
    t = re.sub(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}', '<uuid>', t)
    t = re.sub(r'20\d\d-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d+)?(Z|[+-]\d\d:\d\d)?', '<ts>', t)
    t = re.sub(r'(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])', '<h64>', t)
    t = t.replace('2027-11-30', '<expiry>').replace('2027-12-02', '<expiry>')
    return json.loads(t)
def canon(x):
    if isinstance(x, dict): return {k: canon(v) for k, v in x.items()}
    if isinstance(x, list):
        y = [canon(v) for v in x]
        return sorted(y, key=lambda v: json.dumps(v, sort_keys=True, ensure_ascii=False))
    return x
out = []
def walk(a, b, p):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b: out.append(f'{p}.{k} only in {"demo" if k in b else "rehearsal"}'); continue
            walk(a[k], b[k], f'{p}.{k}')
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b): out.append(f'{p}: len {len(a)} vs {len(b)}')
        for i in range(min(len(a), len(b))): walk(a[i], b[i], f'{p}[{i}]')
    elif a != b: out.append(f'{p}: {str(a)[:100]!r} vs {str(b)[:100]!r}')
a, b = canon(load(sys.argv[1])), canon(load(sys.argv[2]))
walk(a, b, '$')
print(f'differences {len(out)}')
for l in out[:60]: print('  ' + l)
if len(sys.argv) > 3:
    # control: drop one exception-like entry from the demo copy
    s = json.dumps(b); b2 = json.loads(s.replace('firmware_downgrade', 'firmware_downgradx', 1)); out.clear(); walk(a, b2, '$'); print(f'control (one word changed in demo): differences {len(out)}')

"""Rescan a finished scenario folder (rule (S), correction 1 of the WORDS rule: single words match as
WHOLE words — not inside a longer word of letters; joined, UTF-16LE and hex forms match as substrings).
Usage: python3 -B -I rescan.py <scenario dir>   (codes and relay fps read from its events.jsonl)
Prints a REDACTED JSON report: per needle label, where it was found."""
import json, re, sys, pathlib

def needles_for_code(code, tag):
    parts = code.split('-'); words = parts[1:]
    out = {}
    for i, w in enumerate(words):
        for v, cs in ((w, 'lower'), (w.upper(), 'upper')):
            out[f'{tag}w{i+1}/{cs}'] = ('word', v.encode())
            out[f'{tag}w{i+1}/{cs}/utf16le'] = ('sub', v.encode('utf-16-le'))
        out[f'{tag}w{i+1}/hex'] = ('sub', w.encode().hex().encode())
    j = '-'.join(words)
    for v, cs in ((j, 'lower'), (j.upper(), 'upper')):
        out[f'{tag}joined/{cs}'] = ('sub', v.encode())
        out[f'{tag}joined/{cs}/utf16le'] = ('sub', v.encode('utf-16-le'))
    out[f'{tag}joined/hex'] = ('sub', j.encode().hex().encode())
    return out

def needles_for_fp(h, label):
    h = h.lower(); u = h.upper()
    return {f'{label}/lower': ('sub', h.encode()), f'{label}/upper': ('sub', u.encode()),
            f'{label}/colon': ('sub', ':'.join(u[i:i+2] for i in range(0, 64, 2)).encode()),
            f'{label}/sha256:': ('sub', ('sha256:' + h).encode())}

def find(blob, kind, n):
    if kind == 'sub':
        return n in blob
    return re.search(rb'(?<![A-Za-z])' + re.escape(n) + rb'(?![A-Za-z])', blob) is not None

def scan_dir(root):
    root = pathlib.Path(root)
    ev = [json.loads(l) for l in (root / 'events.jsonl').read_text().splitlines() if l.strip()]
    codes = []
    for e in ev:
        if e.get('ev') == 'ctl':
            try:
                r = json.loads(e['reply'])
            except Exception:
                continue
            c = (r.get('result') or {}).get('code') if isinstance(r, dict) else None
            if c: codes.append(c)
    fps = {e['key']: e['fp'].split(':', 1)[1] for e in ev if e.get('ev') == 'relay'}
    # tools' own pins (forwarding doubles) from their ready files
    for rf in root.glob('*.ready'):
        t = rf.read_text().split()
        if t and re.fullmatch(r'[0-9a-f]{64}', t[0]): fps[rf.stem] = t[0]
    # the own relay child's pin, if any status shows it in a session
    nd = {}
    for i, c in enumerate(codes): nd.update(needles_for_code(c, f'code{i+1}:'))
    for k, h in fps.items(): nd.update(needles_for_fp(h, f'fp:{k}'))
    targets = []
    for d in sorted(p for p in root.iterdir() if p.is_dir() and p.name not in ('home', 'tmp') and not p.name.endswith('_copy')):
        targets += [(str(p.relative_to(root)), p.read_bytes()) for p in d.rglob('*') if p.is_file() and not p.is_symlink()]
    for f in sorted(root.glob('*.stderr')):
        targets.append((f.name, f.read_bytes()))
    for i, e in enumerate(ev):
        if e.get('ev') == 'ctl' and '"status"' in e.get('req', ''):
            targets.append((f'status#{i}[{e["key"]}]', e['reply'].encode()))
    hits = {}
    for where, blob in targets:
        for lab, (kind, n) in nd.items():
            if find(blob, kind, n) or (kind == 'word' and find(blob.lower(), kind, n.lower())):
                hits.setdefault(lab, []).append(where)
    return {'codes': len(codes), 'fps': sorted(fps), 'targets': len(targets), 'hits': hits}

if __name__ == '__main__':
    print(json.dumps(scan_dir(sys.argv[1]), indent=1))

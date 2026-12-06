"""QA-APP-FIX (G): byte scan. usage: g_scan.py <files-list-file> <needle>... (needles only on the command line)."""
import sys, urllib.parse, json
files = [l.rstrip('\n') for l in open(sys.argv[1]) if l.strip()]
needles = [n for n in sys.argv[2:] if n]
def forms(n):
    f = {n, n.lower(), n.upper(), urllib.parse.quote(n), urllib.parse.quote(n).lower(), n.replace(' ', '\\ '), n.replace('/', '\\/'), n.replace('/', '\\\\')}
    out = set()
    for x in f:
        out.add(x.encode('utf-8')); out.add(x.encode('utf-16-le'))
    return out
hits = []
for p in files:
    data = open(p, 'rb').read(); low = data.lower()
    for n in needles:
        for fb in forms(n):
            hay = low if fb.isascii() else data
            needle = fb.lower() if fb.isascii() else fb
            i = hay.find(needle)
            while i >= 0:
                ls = data.rfind(b'\n', 0, i) + 1; le = data.find(b'\n', i); le = len(data) if le < 0 else le
                hits.append({'file': p, 'needle_index': needles.index(n), 'line': data[ls:le].decode('utf-8', 'replace')[:200]})
                i = hay.find(needle, i + 1)
uniq = {(h['file'], h['line']): h for h in hits}
print(json.dumps({'files': len(files), 'needles': len(needles), 'hits': list(uniq.values())}, indent=1))

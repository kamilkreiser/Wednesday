# nscan3.py <file> -- <needle>... : needles ONLY from argv; prints per hit: needle sha256[:12], form, where (file:line tag); never the needle.
import sys, hashlib, urllib.parse, json
f = sys.argv[1]; needles = [n for n in sys.argv[3:] if len(n) >= 3]
data = open(f, 'rb').read()
lines = data.split(b'\n')
GENERIC = set(sys.stdin.read().split()) if not sys.stdin.isatty() else set()
def forms(n):
    yield 'plain', n.encode()
    yield 'url', urllib.parse.quote(n).encode()
    yield 'bslash', n.replace('\\', '\\\\').encode()
    yield 'json-u', json.dumps(n, ensure_ascii=True)[1:-1].encode()
    yield 'json-u-all', ''.join('\\u%04x' % ord(c) for c in n).encode()
    yield 'utf16le', n.encode('utf-16-le')
hits = 0; seen = set()
for n in sorted(set(needles)):
    h = hashlib.sha256(n.encode()).hexdigest()[:12]
    for form, b in forms(n):
        for i, l in enumerate(lines, 1):
            if b.lower() in l.lower():
                key = (h, i)
                if key in seen: continue
                seen.add(key); hits += 1
                tag = l.split(b':', 2)[0][:80].decode(errors='replace') + ':' + (l.split(b':', 2)[1].decode(errors='replace') if l.count(b':') >= 2 else '')
                print(f'HIT needle={h} generic={h in GENERIC} form={form} at={tag}')
print(f'needles={len(set(needles))} hits={hits}')

# python3 -I names.py <files-list-file> <needle> ...   (needles only on the command line)
import sys, urllib.parse, json, re
files = [l.rstrip('\n') for l in open(sys.argv[1]) if l.strip()]
needles = [n for n in sys.argv[2:] if len(n) >= 3]
def forms(n):
    out = set()
    for v in {n, n.lower(), n.upper()}:
        out.add(v.encode()); out.add(urllib.parse.quote(v).encode()); out.add(urllib.parse.quote_plus(v).encode())
        out.add(v.replace('/', '\\/').encode()); out.add(v.replace('\\', '\\\\').encode()); out.add(v.replace(' ', '\\ ').encode())
        out.add(''.join('\\u%04x' % ord(c) for c in v).encode()); out.add(''.join('\\u%04X' % ord(c) for c in v).encode())
        out.add(v.encode('utf-16-le'))
    return out
hits = 0
for f in files:
    b = open(f, 'rb').read(); low = b.lower()
    for i, n in enumerate(needles):
        for fm in forms(n):
            if fm in b or fm.lower() in low:
                hits += 1; print(f"HIT {n!r} in {f[len("/private/tmp/qa-sv-4d3cea/nscan/"):]}"); break
print('files', len(files), 'needles', len(needles), 'hits', hits)

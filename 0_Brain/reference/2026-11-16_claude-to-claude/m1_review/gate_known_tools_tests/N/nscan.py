#!/usr/bin/python3 -B
"""(N) name scan. Needles come ONLY from argv after '--'; never written anywhere. Prints counts and 12-hex hashes.
usage: nscan.py <textfile|-> <label> -- needle..."""
import sys, re, hashlib, urllib.parse
src, label = sys.argv[1], sys.argv[2]
needles = sys.argv[sys.argv.index('--') + 1:]
data = sys.stdin.buffer.read() if src == '-' else open(src, 'rb').read()
text = data.decode('utf-8', 'replace').lower()
def forms(n):
    f = {n, n.replace('/', '\\/'), n.replace(' ', '\\ '), urllib.parse.quote(n), urllib.parse.quote(n, safe=''),
         re.sub(r'[^a-z0-9]+', '-', n.lower()).strip('-'), re.sub(r'[^a-z0-9]+', '_', n.lower()).strip('_'),
         n.replace(' ', '')}
    return {x.lower() for x in f if len(x) >= 3}
tot = 0
for n in needles:
    c = sum(text.count(x) for x in forms(n))
    if c:
        tot += c
        print('%s HIT needle#%s count=%d' % (label, hashlib.sha256(n.encode()).hexdigest()[:12], c))
print('%s needles=%d total_hits=%d bytes=%d' % (label, len(needles), tot, len(data)))

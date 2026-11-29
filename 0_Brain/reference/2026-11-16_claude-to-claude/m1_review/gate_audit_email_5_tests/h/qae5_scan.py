# (G) byte scan (QA). usage: python3 -B -I qae5_scan.py <dir of head files> <dir of base files> -- <word>...
# Words come ONLY from the command line; never printed in full (a hit names the word by its index and the form).
# Forms per word: plain, slug (lower, non-alnum -> '-'), slug with '_', no-separator, URL-encoded (quote, quote_plus, %-every-byte),
# backslash-escaped (each non-alnum byte preceded by '\'), UTF-16LE. Every form matched in any letter case (ASCII fold).
import sys, os, re, urllib.parse
i = sys.argv.index('--'); HD, BD = sys.argv[1:3]; WORDS = [w for w in sys.argv[i + 1:] if w]
def forms(w):
    f = {'plain': w, 'slug': re.sub(r'[^a-z0-9]+', '-', w.lower()).strip('-'), 'slug_': re.sub(r'[^a-z0-9]+', '_', w.lower()).strip('_'),
         'nosep': re.sub(r'[^a-z0-9]+', '', w.lower()), 'url': urllib.parse.quote(w, safe=''), 'url+': urllib.parse.quote_plus(w),
         'urlall': ''.join('%%%02X' % b for b in w.encode()), 'bslash': ''.join('\\' + c if not c.isalnum() else c for c in w)}
    out = {k: v.encode().lower() for k, v in f.items() if len(v) >= 3}
    out['utf16le'] = w.lower().encode('utf-16-le')
    return out
F = [(k, n, v) for k, w in enumerate(WORDS) for n, v in forms(w).items()]
hits = []
for root, _, files in os.walk(HD):
    for fn in files:
        p = os.path.join(root, fn); rel = os.path.relpath(p, HD); data = open(p, 'rb').read()
        bp = os.path.join(BD, rel); base = set(open(bp, 'rb').read().split(b'\n')) if os.path.exists(bp) else set()
        low = data.lower(); lines = data.split(b'\n')
        starts = [0]
        for l in lines: starts.append(starts[-1] + len(l) + 1)
        for k, n, v in F:
            for m in re.finditer(re.escape(v), low):
                ln = next(j for j in range(len(lines)) if starts[j + 1] > m.start())
                hits.append((rel, ln + 1, k, n, lines[ln] in base, lines[ln][max(0, m.start() - starts[ln] - 20): m.start() - starts[ln] + len(v) + 20]))
seen = set(); uniq = []
for h in hits:
    key = (h[0], h[1], h[2])
    if key in seen: continue
    seen.add(key); uniq.append(h)
print('words', len(WORDS), 'forms', len(F), 'hits (file, line, word) ', len(uniq), 'on base-identical lines', sum(1 for h in uniq if h[4]), 'on new lines', sum(1 for h in uniq if not h[4]))
for h in uniq:
    if not h[4]: print('NEW-LINE HIT', h[0], h[1], 'word#%d' % h[2], h[3], 'context', h[5][:30].count(b'/'), 'slashes')

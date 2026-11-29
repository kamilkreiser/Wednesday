# F: byte scan (case-insensitive) of files for the words given on the command line; prints counts per file only (no word).
# usage: f_scan.py <file>... -- <word>...
import sys
i = sys.argv.index('--'); files, words = sys.argv[1:i], [w.encode().lower() for w in sys.argv[i + 1:]]
print('words', len(words))
for f in files:
    b = open(f, 'rb').read().lower(); hits = sum(b.count(w) for w in words)
    per = [str(b.count(w)) for w in words]
    print('%s: bytes %d hits %d per-word-index %s' % (f.split('/')[-1], len(b), hits, ','.join('%d:%s' % (k, c) for k, c in enumerate(per) if c != '0')))

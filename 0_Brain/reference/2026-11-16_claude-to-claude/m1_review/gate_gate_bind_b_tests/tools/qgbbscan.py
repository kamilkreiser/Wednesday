"""QA-GATE-BIND-B P13 byte scan (seat bd53c1). Lives outside the repository. Words are given on the
command line at run time only (after `--`), never written to a file.

usage: python3 -B -I qgbbscan.py <gho> <base> <head> [--extra-file <path>]... -- <word> <word> ...
Scans the files `git diff --name-only base head` WHOLE at head and the commit messages of base..head.
Each word is searched in any letter case, URL-encoded, backslash-escaped, as a slug, and as UTF-16LE.
Fixed patterns: `toolu_` ids, UUIDs, 32+ hex runs, the card-id prefix `general-c2c-`, `@` + dotted domain.
A hit on a line byte-identical to a line of the same file at base is LISTED (not graded).
"""
import re, subprocess, sys, urllib.parse

args = sys.argv[1:]
gho, base, head = args[0], args[1], args[2]
rest = args[3:]
extra = []
while rest and rest[0] == '--extra-file':
    extra.append(rest[1]); rest = rest[2:]
assert rest[0] == '--'
words = [w for w in rest[1:] if w]

def git(*a):
    return subprocess.run(['git', '--no-optional-locks', '-C', gho] + list(a), capture_output=True, check=True).stdout

def variants(w):
    v = {w, urllib.parse.quote(w), urllib.parse.quote(w, safe=''), urllib.parse.quote_plus(w),
         re.sub(r'([ !$&*()\[\]{}\'";<>?`|\\~#])', r'\\\1', w),
         re.sub(r'[^a-z0-9]+', '-', w.lower()).strip('-'), re.sub(r'[^a-z0-9]+', '_', w.lower()).strip('_'),
         re.sub(r'[^a-z0-9]+', '', w.lower())}
    v = {x for x in v if len(x) >= 3}
    out = []
    for x in sorted(v):
        out.append((x, re.compile(re.escape(x.encode()), re.I)))
        u = x.encode('utf-16le')
        out.append((x + ' [utf16le]', re.compile(re.escape(u), re.I)))
    return out

PATTERNS = [('toolu_id', re.compile(rb'toolu_[A-Za-z0-9]{6,}')),
            ('uuid', re.compile(rb'[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}')),
            ('hex32+', re.compile(rb'(?<![0-9a-fA-F])[0-9a-fA-F]{32,}(?![0-9a-fA-F])')),
            ('card-id prefix', re.compile(rb'general-c2c-', re.I)),
            ('@domain', re.compile(rb'@[A-Za-z0-9_-]+(?:\.[A-Za-z0-9_-]+)+'))]
WORDS = [(w, vn, rx) for w in words for vn, rx in variants(w)]

def scan(label, data, base_lines):
    hits = []
    for i, line in enumerate(data.split(b'\n'), 1):
        found = set()
        for w, vn, rx in WORDS:
            if rx.search(line):
                found.add('word#%d(%s)' % (words.index(w), 'variant' if vn != w else 'as given'))
        for pn, rx in PATTERNS:
            for m in rx.finditer(line):
                found.add('%s:%s' % (pn, m.group(0)[:40].decode('latin-1')))
        if found:
            hits.append((label, i, line in base_lines, sorted(found), line[:120].decode('utf-8', 'replace')))
    return hits

files = git('diff', '--name-only', base, head).decode().split()
allhits = []
for f in files:
    h = git('show', '%s:%s' % (head, f))
    try:
        b = set(git('show', '%s:%s' % (base, f)).split(b'\n'))
    except subprocess.CalledProcessError:
        b = set()
    allhits += scan(f, h, b)
for c in git('rev-list', '%s..%s' % (base, head)).decode().split():
    allhits += scan('commit ' + c[:7], git('log', '-1', '--format=%B', c), set())
for e in extra:
    allhits += scan('EXTRA ' + e.split('/')[-1], open(e, 'rb').read(), set())
new = [h for h in allhits if not h[2]]
old = [h for h in allhits if h[2]]
print('files scanned:', files, '+ %d commit messages' % len(git('rev-list', '%s..%s' % (base, head)).split()), '+ extra', [e.split('/')[-1] for e in extra])
print('words given: %d (variants searched: %d)' % (len(words), len(WORDS)))
print('hits on lines byte-identical to a base line (listed, not graded): %d' % len(old))
for h in old:
    print('   OLD', h[0], h[1], h[3])
print('hits on NEW lines: %d' % len(new))
for h in new:
    print('   NEW', h[0], h[1], h[3], '|', h[4][:100])

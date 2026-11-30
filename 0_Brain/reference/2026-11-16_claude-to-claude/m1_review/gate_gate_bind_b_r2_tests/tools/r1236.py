# QA-GATE-BIND-B-R2 (b4af4a): proofs R1, R2, R3, R6, each with its control. Reads my own clone only.
import re, subprocess

C = '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent'
G = C + '/tools/target/qgbbr2-b4af4a/gho'
MAIN, PREV, HEAD = ('945087df630682d89bba4751ab79371842472471', '55f64a18260b95eb1620e4128dc0f0cfd6708fea',
                    'd37f2d1bda28884a4d9f9b1d5f91bc01e70eafe7')
RS, SH = 'crates/coagent-daemon/tests/gbb_gate.rs', 'scripts/red-controls-daemon.sh'


def git(*a, ok=(0,)):
    r = subprocess.run(['git', '-C', G] + list(a), capture_output=True)
    assert r.returncode in ok, (a, r.returncode, r.stderr)
    return r.stdout


def blob(c, p):
    return git('show', '%s:%s' % (c, p))


print('== R1 scope')
want = sorted(['BACKLOG.md', RS, 'docs/DAEMON.md', SH])
got = sorted(git('diff', '--name-only', PREV, HEAD).decode().split())
print('fix range files:', got)
print('exactly the four:', got == want)
ctl = git('diff', '--name-only', MAIN, PREV).decode().split()
print('control 945087d..55f64a1 reports %d files: %s' % (len(ctl), ctl))
print('ancestry: parents of head:', git('log', '--format=%P', '-1', HEAD).decode().strip())

print('== R2 no code byte')
MARK = {RS: re.compile(rb'^\s*//'), SH: re.compile(rb'^\s*#')}


def strip(b, p):
    return b''.join(l for l in b.splitlines(keepends=True) if not MARK[p].match(l))


def noncomment_changes(old, new, p):
    """Changed lines (as git diff -U0 prints them) that are not whole comment lines."""
    import tempfile, os
    W = C + '/tools/tmp/qgbbr2/b4af4a/scratch'
    paths = []
    for tag, b in (('a', old), ('b', new)):
        fd, q = tempfile.mkstemp(prefix='r2' + tag, dir=W)
        os.write(fd, b); os.close(fd); paths.append(q)
    out = git('diff', '--no-index', '-U0', paths[0], paths[1], ok=(0, 1))
    lines, inhunk = [], False
    for l in out.splitlines():
        if l.startswith(b'@@'):
            inhunk = True; continue
        if inhunk and l[:1] in (b'+', b'-'):
            lines.append(l)
    return len(lines), [l for l in lines if not MARK[p].match(l[1:])]


for p in (RS, SH):
    a, b = blob(PREV, p), blob(HEAD, p)
    n, bad = noncomment_changes(a, b, p)
    print('%s: changed -U0 lines %d, not whole comment lines %d; raw equal %s; comment-stripped equal %s (%d bytes)' % (
        p, n, len(bad), a == b, strip(a, p) == strip(b, p), len(strip(b, p))))
    # control 1: one code byte changed
    old_code, new_code = ((b'"ask"', b'"asK"') if p == RS else (b'COAGENT_RED_DAEMON|', b'COAGENT_RED_DAEMOM|'))
    assert old_code in b
    c1 = b.replace(old_code, new_code, 1)
    assert c1 != b
    print('  control code byte (%s -> %s): stripped equal %s, bad lines %d' % (
        old_code.decode(), new_code.decode(), strip(a, p) == strip(c1, p), len(noncomment_changes(a, c1, p)[1])))
    # control 2: one comment marker removed (a line this round wrote)
    ls = b.splitlines(keepends=True)
    changed = set(l[1:] for l in git('diff', '-U0', PREV, HEAD, '--', p).splitlines() if l.startswith(b'+') and not l.startswith(b'+++'))
    i = next(i for i, l in enumerate(ls) if l.rstrip(b'\n') in changed)
    ls[i] = re.sub(rb'^(\s*)(//!|//|#)', rb'\1', ls[i])
    c2 = b''.join(ls)
    assert c2 != b
    print('  control marker removed (line %d): stripped equal %s, bad lines %d' % (
        i + 1, strip(a, p) == strip(c2, p), len(noncomment_changes(a, c2, p)[1])))

print('== R3 BACKLOG append only')
a, b = blob(PREV, 'BACKLOG.md'), blob(HEAD, 'BACKLOG.md')
tail = b[len(a):]
print('prefix:', b.startswith(a), '; prev ends with newline:', a.endswith(b'\n'), '; appended bytes', len(tail),
      '; appended lines', tail.count(b'\n'), '; lines %d -> %d' % (a.count(b'\n'), b.count(b'\n')))
flip = bytearray(b); k = len(a) // 2; flip[k] ^= 1
print('control flipped byte at offset %d of the old part: prefix %s' % (k, bytes(flip).startswith(a)))
print('main also a prefix:', b.startswith(blob(MAIN, 'BACKLOG.md')))

print('== R6 pointers')
text = b.decode()
all_lines = text.split('\n')
corr = tail.decode().rstrip('\n').split('\n')
assert len(corr) == 5
others = [l for l in all_lines if l not in corr]
entries = [l for l in others if re.match(r'^(- \[[ x]\] |- )', l)]
boxed = [l for l in others if re.match(r'^- \[[ x]\] ', l)]


def first_words(name, pool):
    if name.endswith(' …'):
        pre = name[:-2]
        return [l for l in pool if re.sub(r'^- (\[[ x]\] )?', '', l).startswith(pre)]
    pre, post = name.split(' … ')
    return [l for l in pool if re.sub(r'^- (\[[ x]\] )?', '', l).startswith(pre) and post in l]


found = 0
for n, l in enumerate(corr, 1):
    names = []
    for m in re.finditer(r'entry "', l):
        rest = l[m.end():]
        ends = [(rest.find(e), e) for e in ('…"', ' … C-33"') if rest.find(e) >= 0]
        i, e = min(ends, key=lambda x: x[0] + len(x[1]))
        names.append(rest[:i + len(e) - 1])
    for name in names:
        hits = first_words(name, boxed)
        anyhits = first_words(name, entries)
        lineno = [all_lines.index(h) + 1 for h in hits]
        altered = name.replace('a', 'e', 1) if 'a' in name else 'X' + name[1:]
        found += 1
        print('line %d name %r: entry first words %d (any bullet %d) at %s; control (one byte changed %r): %d' % (
            n, name, len(hits), len(anyhits), lineno, altered[:40], len(first_words(altered, entries))))
        if not name.endswith('…'):
            pass
    fm = re.findall(r'…", "([^"]+)": ', l)
    for field in fm:
        h = first_words(names[0], boxed)[0]
        i = all_lines.index(h) + 1
        block = []
        while i < len(all_lines) and all_lines[i].startswith('  '):
            block.append(all_lines[i]); i += 1
        fc = [x for x in block if re.match(r'^\s*- %s( \([a-z]+\))?:' % re.escape(field), x)]
        print('   field %r in that entry: %d' % (field, len(fc)))
print('quoted entry names checked:', found)

doc = blob(HEAD, 'docs/DAEMON.md').decode()
s8 = doc[doc.index('\n## 8.'):]
nxt = re.search(r'\n## (?!8\.)', s8[1:])
if nxt:
    s8 = s8[:nxt.start() + 1]
heads = re.findall(r'(?m)^### Decisions\b.*$', s8)
print('docs/DAEMON.md "## 8." headings %d; in §8 "### Decisions" headings %d %s; control "### Decisionz": %d' % (
    len(re.findall(r'(?m)^## 8\.', doc)), len(heads), heads, len(re.findall(r'(?m)^### Decisionz\b', s8))))
for p in (RS, SH):
    t = re.sub(r'(?m)^\s*(//!|#)\s?', '', blob(HEAD, p).decode())
    print('  pointer words in %s (comment markers removed, joined): %d' % (
        p, ' '.join(t.split()).count('docs/DAEMON.md §8 "Decisions"')))
for c, tag in ((HEAD, 'd37f2d1'), (PREV, '55f64a1')):
    r = subprocess.run(['git', '-C', G, 'grep', '-n', '-F', 'STATUS Item 0', c], capture_output=True, text=True)
    print('"STATUS Item 0" at %s: %d lines %s' % (tag, len(r.stdout.splitlines()),
          [x.split(':', 1)[1][:60] for x in r.stdout.splitlines()]))
    # also across a line break inside comments
    n = 0
    for p in git('ls-tree', '-r', '--name-only', c).decode().split('\n'):
        if p:
            t = blob(c, p).decode('utf-8', 'replace')
            t = re.sub(r'(?m)^\s*(//!|///|//|#)\s?', '', t)
            n += ' '.join(t.split()).count('STATUS Item 0')
    print('   same, every file whitespace-joined with comment markers removed: %d' % n)

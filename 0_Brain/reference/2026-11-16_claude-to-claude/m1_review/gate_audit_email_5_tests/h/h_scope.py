# QA-AUDIT-EMAIL-5 property (H), by program (QA). usage: python3 -B -I h_scope.py <gho> <AUDIT-EMAIL-2 brief> <W/h>
import sys, subprocess, hashlib, re
G, BRIEF, HD = sys.argv[1:4]
BASE, A, HEAD = '4aa910411365fbc5c808ea36a5806ba8ed3ad6b2', 'c1073086be75c539708e654b955df9221db84252', '0609a3f6612134f3a50d1e14cefb09b60c0e0c2e'
def git(*a, ok=(0,)):
    p = subprocess.run(['git', '-C', G] + list(a), capture_output=True)
    if p.returncode not in ok: raise RuntimeError((a, p.returncode, p.stderr[:200]))
    return p
def show(rev, path):
    p = subprocess.run(['git', '-C', G, 'show', f'{rev}:{path}'], capture_output=True)
    return p.returncode, p.stdout
out = []
def say(*x): out.append(' '.join(str(y) for y in x)); print(*x)
# 1 scope
OWNED = ['BACKLOG.md', 'crates/coagent-audit/Cargo.toml', 'crates/coagent-audit/build.rs', 'crates/coagent-audit/src/redact.rs',
         'crates/coagent-audit/tests/ae2_email.rs', 'crates/coagent-audit/tests/ae3_email.rs', 'crates/coagent-audit/tests/ae4_email.rs',
         'crates/coagent-audit/tests/ae5_email.rs', 'crates/coagent-audit/tests/ae_email.rs', 'docs/AUDIT.md', 'docs/M0-OUTCOMES.md', 'scripts/red-controls-audit.sh']
def outside(r1, r2):
    names = git('diff', '--name-only', r1, r2).stdout.decode().split()
    return names, [n for n in names if n not in OWNED]
names, bad = outside(BASE, HEAD); say('H1 name-only', len(names), 'paths; outside the owned list:', bad or 'none'); assert sorted(names) == sorted(OWNED)
cn, cb = outside(BASE + '~3', BASE); say('H1 control (range 4aa9104~3..4aa9104):', len(cn), 'paths; reported outside:', cb[:3], '...' if len(cb) > 3 else ''); assert cb
# 2 protected
L = open(BRIEF).read().split('\n')[102:125]
prot = [re.match(r'^- `([^`]+)` ([0-9a-f]{64})$', l).groups() for l in L]; assert len(prot) == 23
for rev, nm in ((BASE, 'base'), (A, 'itemA'), (HEAD, 'head')):
    eq = 0
    for p, h in prot:
        rc, b = show(rev, 'crates/coagent-audit/tests/' + p); assert rc == 0, p
        eq += hashlib.sha256(b).hexdigest() == h
    say(f'H2 protected 23 at {nm}: {eq} of 23 equal to the AUDIT-EMAIL-2 brief values')
rc, b = show(BASE, 'crates/coagent-audit/tests/ae5_email.rs'); say('H2 control: missing path at base rc', rc, 'bytes', len(b), '(refused, not hashed)'); assert rc == 128
for rev, nm in ((BASE, 'base'), (A, 'itemA'), (HEAD, 'head')):
    t = git('rev-parse', f'{rev}:crates/coagent-audit-host').stdout.decode().strip()
    hs = {f: hashlib.sha256(show(rev, 'crates/coagent-audit/tests/' + f)[1]).hexdigest()[:16] for f in ('ae_email.rs', 'ae2_email.rs', 'ae3_email.rs', 'ae4_email.rs')}
    say(f'H2 {nm}: host tree {t}; owned test files sha256[:16] {hs}')
say('H2 ae2_email.rs head full sha256', hashlib.sha256(show(HEAD, 'crates/coagent-audit/tests/ae2_email.rs')[1]).hexdigest())
# 3 bodies
open('/private/tmp/qae5-a9ce68/redact_base.rs', 'wb').write(show(BASE, 'crates/coagent-audit/src/redact.rs')[1])
open('/private/tmp/qae5-a9ce68/redact_head.rs', 'wb').write(show(HEAD, 'crates/coagent-audit/src/redact.rs')[1])
p = subprocess.run(['python3', '-B', '-I', HD + '/qa_bodies.py', '/private/tmp/qae5-a9ce68/redact_base.rs', '/private/tmp/qae5-a9ce68/redact_head.rs'], capture_output=True, text=True)
say('H3 bodies:', [l for l in p.stdout.split('\n') if not l.startswith('same')])
s = open('/private/tmp/qae5-a9ce68/redact_head.rs').read(); s2 = s.replace('fn email_xn(label: &[u8]) -> bool {', 'fn email_xn(label: &[u8]) -> bool  {', 1); assert s2 != s
open('/private/tmp/qae5-a9ce68/redact_ctl.rs', 'w').write(s2)
p = subprocess.run(['python3', '-B', '-I', HD + '/qa_bodies.py', '/private/tmp/qae5-a9ce68/redact_head.rs', '/private/tmp/qae5-a9ce68/redact_ctl.rs'], capture_output=True, text=True)
say('H3 control (one byte added in email_xn of a scratch copy):', [l for l in p.stdout.split('\n') if not l.startswith('same')])
# 4 emails: every changed line a comment line or inside led (head :993-997)
d = git('diff', '-U0', BASE, HEAD, '--', 'crates/coagent-audit/src/redact.rs').stdout.decode().split('\n')
ln = 0; nonc = []
for l in d:
    m = re.match(r'^@@ -(\d+)(?:,\d+)? \+(\d+)(?:,(\d+))? @@', l)
    if m: ln = int(m.group(2)); continue
    if l.startswith('+++') or l.startswith('---'): continue
    if l.startswith('+'):
        if not l[1:].lstrip().startswith('//') and not (993 <= ln <= 997): nonc.append(('+', ln, l))
        ln += 1
    elif l.startswith('-'):
        if not l[1:].lstrip().startswith('//'): nonc.append(('-', l))
say('H4 redact.rs non-comment changed lines outside head :993-997 (added) / all removed non-comment lines:', nonc)
# 5 build.rs / Cargo.toml / red script
def lines(rev, p): return show(rev, p)[1].decode().split('\n')
for p in ('crates/coagent-audit/build.rs', 'crates/coagent-audit/Cargo.toml', 'scripts/red-controls-audit.sh'):
    b, h = lines(BASE, p), lines(HEAD, p)
    import difflib
    ops = [o for o in difflib.SequenceMatcher(a=b, b=h, autojunk=False).get_opcodes() if o[0] != 'equal']
    say('H5', p, 'ops', [(o[0], o[1], o[2], h[o[3]:o[4]]) for o in ops])
bb = lines(BASE, 'crates/coagent-audit/build.rs'); hb = lines(HEAD, 'crates/coagent-audit/build.rs')
def red_names(L):
    i = L.index('const RED: &[&str] = &['); j = L.index('];', i)
    return [x for x in L[i + 1:j] if re.match(r'^\s*"[a-z0-9_]+",$', x)]
say('H5 build.rs RED name lines base', len(red_names(bb)), 'head', len(red_names(hb)), '; email_ names at head', sum('"email_' in x for x in red_names(hb)))
def rows(L):
    i = L.index('ROWS=('); j = L.index(')', i)
    return L[i + 1:j]
rb, rh = rows(lines(BASE, 'scripts/red-controls-audit.sh')), rows(lines(HEAD, 'scripts/red-controls-audit.sh'))
say('H5 red ROWS base', len([r for r in rb if r.strip().startswith('"')]), 'head', len([r for r in rh if r.strip().startswith('"')]), '; base rows a prefix of head rows:', rh[:len(rb)] == rb, '; appended:', rh[len(rb):])
mut = lambda L: L[L.index('MUTANTS=('):L.index(')', L.index('MUTANTS=('))+1]
say('H5 MUTANTS unchanged:', mut(lines(BASE, 'scripts/red-controls-audit.sh')) == mut(lines(HEAD, 'scripts/red-controls-audit.sh')))
rc = list(rb); rc[3], rc[4] = rc[4], rc[3]
say('H5 control (copy with two base rows swapped): base rows a prefix:', (rh[:len(rb)] == rc))
# 6 BACKLOG inserted-only, M0 prefix
def ins_only(p):
    b = show(BASE, p)[1]; h = show(HEAD, p)[1]
    d = git('diff', '-U0', BASE, HEAD, '--', p).stdout.decode().split('\n')
    hl = h.split(b'\n'); drop = set(); removed = 0
    for l in d:
        m = re.match(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@', l)
        if m:
            st = int(m.group(3)); cnt = int(m.group(4)) if m.group(4) is not None else 1
            removed += int(m.group(2)) if m.group(2) is not None else 1
            drop.update(range(st - 1, st - 1 + cnt))
    rest = b'\n'.join(x for k, x in enumerate(hl) if k not in drop)
    return len(drop), removed, rest == b, b, rest
n, r, eq, b, rest = ins_only('BACKLOG.md'); say('H6 BACKLOG.md inserted', n, 'removed', r, 'rest == base', eq)
ctl = bytearray(b); ctl[1000] ^= 1; say('H6 control: one flipped byte in the base part: equal', bytes(ctl) == rest)
b = show(BASE, 'docs/M0-OUTCOMES.md')[1]; h = show(HEAD, 'docs/M0-OUTCOMES.md')[1]
say('H6 M0 base is a byte prefix of head:', h.startswith(b), 'appended lines', h[len(b):].count(b'\n'))
ctl = bytearray(b); ctl[500] ^= 1; say('H6 control: flipped byte: prefix', h.startswith(bytes(ctl)))
# 7 AUDIT.md hunks
d = git('diff', '-U0', BASE, HEAD, '--', 'docs/AUDIT.md').stdout.decode().split('\n')
hk = [(int(m.group(1)), int(m.group(2)) if m.group(2) is not None else 1) for m in (re.match(r'^@@ -(\d+)(?:,(\d+))? ', l) for l in d) if m]
okr = lambda s, c: (38 <= s and s + max(c, 1) - 1 <= 46) or (686 <= s and s + max(c, 1) - 1 <= 722) or (s == 918 and c <= 1)
say('H7 AUDIT.md base hunks (start, count):', hk, 'all inside :38-46, :686-722, :918:', all(okr(s, c) for s, c in hk))
# 8 Cargo.lock, root Cargo.toml, unsafe, dependency
say('H8 Cargo.lock / root Cargo.toml diff bytes:', len(git('diff', BASE, HEAD, '--', 'Cargo.lock', 'Cargo.toml').stdout))
full = git('diff', BASE, HEAD).stdout.decode().split('\n')
added = [l for l in full if l.startswith('+') and not l.startswith('+++')]
def flags(lines): return [l for l in lines if re.search(r'\bunsafe\b', l) or re.match(r'^\+\s*[a-z0-9_-]+\s*=\s*(\{|")', l) and 'name' not in l]
say('H8 added lines', len(added), 'with unsafe or a dependency-shaped line:', flags(added))
say('H8 control (planted lines):', flags(added + ['+    let p = unsafe { x.get_unchecked(0) };', '+serde_yaml = "0.9"']))
open('/private/tmp/qae5-a9ce68/h_scope.txt', 'w').write('\n'.join(out) + '\n')

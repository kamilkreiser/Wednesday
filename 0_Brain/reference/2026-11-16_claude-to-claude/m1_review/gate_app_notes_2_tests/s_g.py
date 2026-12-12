"""Cell (G) steps 2 to 4: the trial join in a scratch repository. g.py <MG>"""
import hashlib, os, re, subprocess, sys
Q = '/private/tmp/qa2n'; R = '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'; N = 'e87103bedca836c86cdde01270a19e0cfeabe861'; MG = sys.argv[1]
def r(*a, ok=True):
    p = subprocess.run(['git', '-C', R, *a], capture_output=True); assert p.returncode == 0 or not ok, p.stderr; return p
txt = lambda *a: r(*a).stdout.decode().strip()
print('cat-file', txt('cat-file', '-t', MG)); print('MG ancestor of N3 rc', r('merge-base', '--is-ancestor', MG, N, ok=False).returncode, '| N3 ancestor of MG rc', r('merge-base', '--is-ancestor', N, MG, ok=False).returncode)
B = txt('merge-base', N, MG); print('base', B)
pm, pn = (set(txt('diff', '--name-only', B, x).split('\n')) for x in (MG, N)); print('base..MG paths', len(pm), sorted(pm)); print('shared with base..N3', sorted(pm & pn))
bl = lambda s: r('show', f'{s}:BACKLOG.md').stdout; b, m, n = bl(B), bl(MG), bl(N); print('base BACKLOG a byte prefix of MG', m.startswith(b), 'of N3', n.startswith(b))
E = {'HOME': Q + '/home', 'TMPDIR': Q + '/tmpd', 'GIT_CONFIG_GLOBAL': '/dev/null', 'GIT_CONFIG_NOSYSTEM': '1', 'PATH': os.environ['PATH']}; SR = Q + '/sr'
def g(*a, wt=None, ok=True):
    p = subprocess.run(['git', '-C', SR, '-c', 'user.name=check', '-c', 'user.email=check@invalid', '-c', 'commit.gpgsign=false', '-c', 'merge.conflictStyle=diff3', *([f'--work-tree={wt}'] if wt else []), *a], env=E, capture_output=True)
    assert p.returncode == 0 or not ok, (a, p.stderr); return p
os.mkdir(SR); subprocess.run(['git', 'init', '-q', SR], env=E, check=True, capture_output=True)
def ex(d, s):
    os.mkdir(d); a = subprocess.Popen(['git', '-C', R, 'archive', s], stdout=subprocess.PIPE); subprocess.run(['tar', '-x', '-C', d], stdin=a.stdout, check=True); a.stdout.close(); assert a.wait() == 0
for d, s in (('gb', B), ('gn', N), ('gm', MG), ('mg', MG)): ex(f'{Q}/{d}', s)
g('symbolic-ref', 'HEAD', 'refs/heads/root'); g('add', '-A', '-f', wt=Q + '/gb'); g('commit', '-q', '-m', 'base'); root = g('rev-parse', 'HEAD').stdout.decode().strip()
for br, d in (('n', 'gn'), ('m', 'gm')): g('branch', br, root); g('symbolic-ref', 'HEAD', 'refs/heads/' + br); g('add', '-A', '-f', wt=f'{Q}/{d}'); g('commit', '-q', '-m', br)
for br, s in (('root', B), ('n', N), ('m', MG)):
    a, c = g('rev-parse', br + '^{tree}').stdout.decode().strip(), txt('rev-parse', s + '^{tree}'); print('tree', br, a == c, a[:12]); assert a == c, 'STOP Q1 for (G)'
g('checkout', '-q', '-f', '-b', 'a', 'n'); j = g('merge', '--no-ff', '--no-edit', 'm', ok=False); print('join rc', j.returncode, j.stdout.decode().replace('\n', ' | '))
cf = g('diff', '--name-only', '--diff-filter=U').stdout.decode().split(); print('conflicted', cf); assert cf == ['BACKLOG.md']
raw = open(SR + '/BACKLOG.md', 'rb').read(); out = []; st = None; h = []
for l in raw.splitlines(keepends=True):
    if l.startswith(b'<<<<<<< '): st = 'o'; h.append({'o': [], 'b': [], 't': []})
    elif st == 'o' and l.startswith(b'||||||| '): st = 'b'
    elif st == 'b' and l.rstrip(b'\n') == b'=======': st = 't'
    elif st == 't' and l.startswith(b'>>>>>>> '): out += h[-1]['t'] + h[-1]['o']; st = None
    elif st: h[-1][st].append(l)
    else: out.append(l)
print('hunks', [{k: len(v) for k, v in x.items()} for x in h]); assert all(not x['b'] for x in h)
hexf = lambda d: '\n'.join(d.hex()[i:i + 64] for i in range(0, 2 * len(d), 64)) + '\n'
open(Q + '/logs/g_conflicted_BACKLOG.hex', 'w').write(hexf(raw)); print('conflicted copy sha256', hashlib.sha256(raw).hexdigest(), len(raw), 'bytes')
MK = re.compile(rb'^(<<<<<<<|=======$|>>>>>>>)', re.M); L = lambda d: d.splitlines(keepends=True)
def sub(a, c):
    it = iter(c); return all(x in it for x in a)
from collections import Counter
def proofs(d):
    ls = L(d); return {'no marker': not MK.search(d), 'base sub': sub(L(b), ls), 'MG sub': sub(L(m), ls), 'N3 sub': sub(L(n), ls), 'every line of a side': set(ls) <= set(L(m)) | set(L(n)), 'count': len(ls) == len(L(b)) + (len(L(m)) - len(L(b))) + (len(L(n)) - len(L(b)))}
res = b''.join(out); print('proofs', proofs(res)); print('result = MG bytes then N3 bytes after base:', res == m + n[len(b):], len(res))
ls = L(res); k = len(L(b)) + 2
c1 = b''.join(ls[:k] + ls[k + 1:]); c2 = b''.join(ls[:k] + [b'a line of neither side\n'] + ls[k:]); c3 = b''.join(ls[:k] + [b'<<<<<<< x\n'] + ls[k:])
print('controls fail a proof: dropped', not all(proofs(c1).values()), 'added', not all(proofs(c2).values()), 'marker', not proofs(c3)['no marker'])
assert all(proofs(res).values()); open(SR + '/BACKLOG.md', 'wb').write(res); g('add', 'BACKLOG.md'); g('commit', '-q', '--no-edit'); os.mkdir(Q + '/gj')
a = subprocess.Popen(['git', '-C', SR, 'archive', 'a'], stdout=subprocess.PIPE, env=E); subprocess.run(['tar', '-x', '-C', Q + '/gj'], stdin=a.stdout, check=True); a.stdout.close(); assert a.wait() == 0
print('joined tree exported to Q/gj', g('rev-parse', 'a^{tree}').stdout.decode()[:12])
for s in ('Cargo.lock', 'apps/desktop/Cargo.lock', 'crates/coagent-daemon/Cargo.toml'): print(s, 'at MG: coagent-scanner', r('show', f'{MG}:{s}').stdout.count(b'coagent-scanner'), 'control coagent-daemon', r('show', f'{MG}:{s}').stdout.count(b'coagent-daemon'))

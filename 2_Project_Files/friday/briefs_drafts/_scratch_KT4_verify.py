import subprocess, hashlib, re, sys, io, contextlib
R = '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
B = '/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/'
ORDER = B + '2026-12-12_coagent_KT4-fixorder_candidate_UNREAD-BY-FRIDAY.md'
H = '88fd7ba855d8a0b8364c385ab66a68178a434e87'
M = 'fc59c31c648cbfaf0d3c1846ca25af8904edc860'
MN = '1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac'
def blob(rev, path):
    return subprocess.run(['git', '-C', R, 'show', rev + ':' + path], capture_output=True, check=True).stdout
def sha1(b):
    return hashlib.sha1(b'blob %d\0' % len(b) + b).hexdigest()
text = open(ORDER, encoding='utf-8').read()
docs = {}
for m in re.finditer(r"^cat >>? (\S+|'[^']+') <<'(\w+)'\n(.*?)^\2\n", text, re.M | re.S):
    name = m.group(1).strip("'").rsplit('/', 1)[-1]
    docs.setdefault(name, []).append(m.group(3).encode())
print('heredocs', {k: len(v) for k, v in docs.items()})
one = {k: v[0] for k, v in docs.items()}
for k in ('p1_old', 'p1_new', 'p2_old', 'p2_new', 'p3_old', 'p3_new', 'p4_old', 'p4_new'):
    print('wc -c', k, len(one[k]))
def strip(b):
    return b[:-1] if b.endswith(b'\n') else b
def swap(src, k):
    o, n = strip(one[k + '_old']), strip(one[k + '_new'])
    before = (src.count(o), src.count(n))
    dst = src.replace(o, n, 1)
    return dst, before, (dst.count(o), dst.count(n))
pol = blob(H, 'docs/POLICY.md')
for k in ('p1', 'p2', 'p3'):
    pol, b, a = swap(pol, k)
    print(k, 'before', b, 'after', a)
print('POLICY', pol.count(b'\n'), len(pol), sha1(pol))
kn, b, a = swap(blob(H, 'crates/coagent-policy/src/known.rs'), 'p4')
print('p4 before', b, 'after', a, 'known', kn.count(b'\n'), len(kn), sha1(kn))
# merge helper on real blobs
mh = one['kt4_merge.py'].decode()
bM, bH, bMN = blob(M, 'BACKLOG.md'), blob(H, 'BACKLOG.md'), blob(MN, 'BACKLOG.md')
res = bMN + bH[len(bM):]
paths = {}
for nm, b in (('res', res), ('mn', bMN), ('h', bH), ('m', bM)):
    p = B + '_scratch_KT4_' + nm + '.bin'
    open(p, 'wb').write(b)
    paths[nm] = p
buf = io.StringIO()
old_argv = sys.argv
sys.argv = ['kt4_merge.py', paths['res'], paths['mn'], paths['h'], paths['m']]
with contextlib.redirect_stdout(buf):
    exec(compile(mh, 'kt4_merge.py', 'exec'), {'__name__': '__main__'})
sys.argv = old_argv
print('MERGE HELPER OUTPUT:\n' + buf.getvalue().rstrip())
print('X4 BACKLOG sha1', sha1(res))
blkB, blkC = docs['BACKLOG.md'][0], docs['BACKLOG.md'][1]
w = res + blkB
n = w + blkC
print('blockB', len(blkB), blkB.count(b'\n'), sha1(blkB), 'W', w.count(b'\n'), len(w), sha1(w))
print('blockC', len(blkC), blkC.count(b'\n'), sha1(blkC), 'N', n.count(b'\n'), len(n), sha1(n))
cnt = one['kt4_count.py'].decode()
oldp = re.search(r"old = '([^']*)'", cnt).group(1)
newp = re.search(r"new = '([^']*)'", cnt).group(1)
def count(b):
    s = re.sub(r'\s+', ' ', b.decode().replace('///', ' '))
    return s.count(oldp), s.count(newp)
print('count H', count(blob(H, 'docs/POLICY.md')), count(blob(H, 'crates/coagent-policy/src/known.rs')), count(bH))
print('count new', count(pol), count(kn), count(n))
# t30
t = blob(H, 'crates/coagent-policy/tests/t30_own_inbox_tools.rs')
for k in ('t1', 't2', 't3', 't4'):
    t, b, a = swap(t, k)
    print(k, 'before', b, 'after', a)
print('t30 sha1', sha1(t))
for i, l in enumerate(t.decode().split('\n'), 1):
    if 'assert!(ok, "T30-I: Grep glob' in l or 'a0.targets, "T30-I targets' in l:
        print('t30 line', i)
# mutants
act = blob(H, 'crates/coagent-policy/src/action.rs')
for k in ('yw', 'yd', 'yg', 'my3'):
    d, b, a = swap(act, k)
    print('mutant', k, 'before', b, 'after', a, 'delta', len(d) - len(act))
# swap helper behaviour check on p1 via exec
sw = one['kt4_swap.py'].decode()
tp = B + '_scratch_KT4_swaptest.bin'
open(tp, 'wb').write(blob(H, 'docs/POLICY.md'))
op, np_ = B + '_scratch_KT4_p1_old.txt', B + '_scratch_KT4_p1_new.txt'
open(op, 'wb').write(one['p1_old']); open(np_, 'wb').write(one['p1_new'])
buf = io.StringIO()
sys.argv = ['kt4_swap.py', tp, op, np_]
with contextlib.redirect_stdout(buf):
    exec(compile(sw, 'kt4_swap.py', 'exec'), {'__name__': '__main__'})
print('SWAP HELPER OUTPUT:', buf.getvalue().strip().replace('\n', ' | '))
# absolutes in every added text
added = b''.join([one['p1_new'], one['p2_new'], one['p3_new'], one['p4_new'], blkB, blkC, one['t4_new']]).decode()
print('absolutes', re.findall(r'(?i)\b(never|every|only|always)\b', added))

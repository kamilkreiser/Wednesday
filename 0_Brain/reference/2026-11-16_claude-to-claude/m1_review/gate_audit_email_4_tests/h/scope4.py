# QA-AUDIT-EMAIL-4 scope checks by program (new). Usage: python3 -I -B scope4.py
import subprocess, re
G = '/private/tmp/claude-501/qae4/gho'; B = '627431877d5fa3b86f91ec23d0dc2879c800eb33'; Hd = '19e950f911e8b52b8ba0bf314acbfef3cce895f9'
def show(rev, p):
    r = subprocess.run(['git', '-C', G, 'show', f'{rev}:{p}'], capture_output=True); return r.stdout.decode() if r.returncode == 0 else None
def hunks(p):
    d = subprocess.run(['git', '-C', G, 'diff', '-U0', B, Hd, '--', p], capture_output=True, text=True).stdout
    out = []
    for m in re.finditer(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@', d, re.M):
        a, na, c, nc = int(m[1]), int(m[2] or 1), int(m[3]), int(m[4] or 1); out.append((a, na, c, nc))
    return out, d
# redact.rs: removed lines inside base doc comment 696-788 or body 789-937
h, d = hunks('crates/coagent-audit/src/redact.rs')
rem = [(a, na) for a, na, c, nc in h if na]
print('redact.rs hunks (base start,count -> head start,count):', h)
print('redact.rs removed lines outside base 696-937:', [x for x in rem if not (696 <= x[0] and x[0] + x[1] - 1 <= 937)], 'removed total', sum(n for _, n in rem))
# ae3_email.rs exact
b3, h3 = show(B, 'crates/coagent-audit/tests/ae3_email.rs').split('\n'), show(Hd, 'crates/coagent-audit/tests/ae3_email.rs').split('\n')
new_c = ['//! Every helper names the kind of failure first, so a red row\'s evidence tells an address shown',
         '//! from an address masked differently; a kind alone does not tell which branch failed, and the',
         '//! fixed text of row AE3-6 was compared with a one-byte over-mask only.']
print('ae3 head :12-14 == build brief :122 lines:', h3[11:14] == new_c, '; base :12-14 were:', b3[11:14])
h, d = hunks('crates/coagent-audit/tests/ae3_email.rs'); print('ae3 hunks:', h)
print(d)
print('==== docs/AUDIT.md hunks', hunks('docs/AUDIT.md')[0])
allowed = [(37, 44), (681, 705), (901, 901)]
print('AUDIT.md hunks outside base :37-44, :681-705, :901:', [x for x in hunks('docs/AUDIT.md')[0] if not any(a <= x[0] and x[0] + max(x[1], 1) - 1 <= b + (1 if x[1] == 0 else 0) for a, b in allowed)])
for p in ('BACKLOG.md', 'docs/M0-OUTCOMES.md', 'crates/coagent-audit/build.rs', 'crates/coagent-audit/Cargo.toml', 'scripts/red-controls-audit.sh'):
    print(p, 'hunks', hunks(p)[0])
bm, hm = show(B, 'docs/M0-OUTCOMES.md'), show(Hd, 'docs/M0-OUTCOMES.md')
print('M0 base is a byte prefix of head:', hm.startswith(bm), len(bm), len(hm), 'head lines', hm.count('\n'))
def rows(s):
    L = s.split('\n'); i = L.index('ROWS=('); j = L.index(')', i); R = [x for x in L[i + 1:j] if x.strip() and not x.strip().startswith('#')]
    mi = next(k for k, x in enumerate(L) if x.startswith('MUTANTS=(')); mj = L.index(')', mi)
    return L, i, j, R, [x for x in L[mi + 1:mj] if x.strip() and not x.strip().startswith('#')], L[mi:mj + 1]
Lb, ib, jb, Rb, Mb, MBb = rows(show(B, 'scripts/red-controls-audit.sh')); Lh, ih, jh, Rh, Mh, MBh = rows(show(Hd, 'scripts/red-controls-audit.sh'))
print('red rows base', len(Rb), 'head', len(Rh), 'ROWS=( at', ib + 1, ih + 1, ') at', jb + 1, jh + 1, '; base rows a prefix in order:', Rh[:len(Rb)] == Rb, '; MUTANTS', len(Mb), len(Mh), 'unchanged:', MBb == MBh)
print('appended lines:'); [print('   ', x) for x in Lh[jb:jh]]
print('head lines == base lines with appended block:', Lh[:jb] + Lh[jh:] == Lb[:jb] + Lb[jb:] if False else Lh[:jb] == Lb[:jb] and Lh[jh:] == Lb[jb:])
bb, hb = show(B, 'crates/coagent-audit/build.rs').split('\n'), show(Hd, 'crates/coagent-audit/build.rs').split('\n')
nl = lambda L: sum(1 for x in L if x.startswith('    "'))
print('build.rs name lines', nl(bb), nl(hb)); k = bb.index('];'); print('build.rs base kept around insert:', hb[:k] == bb[:k] and hb[k + 8:] == bb[k:]); [print('   ', x) for x in hb[k:k + 8]]
cb, ch = show(B, 'crates/coagent-audit/Cargo.toml').split('\n'), show(Hd, 'crates/coagent-audit/Cargo.toml').split('\n')
print('Cargo.toml inserted:', [x for x in ch if x not in cb or ch.count(x) != cb.count(x)][:6], ch[127:136])

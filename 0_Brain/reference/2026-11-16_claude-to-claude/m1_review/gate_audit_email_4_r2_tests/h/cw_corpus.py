# D and E inputs (NEW, mine): one input per line, a label file beside. usage: cw_corpus.py <out prefix>
import sys
OUT = sys.argv[1]; T = []
def add(lab, t): T.append((lab, t))
PL = [lambda t: t, lambda t: 'a,b,' + t + ',c', lambda t: 'ts=1 level=info url=' + t + ' status=200', lambda t: '{"msg":"see ' + t + '"}', lambda t: './a\0' + t + '\0./b']
# D: the nine joins of AE4-8k, and the same after other dotless hosts and in the five placements
for h in ('http://localhost', 'http://intranet', 'http://db', 'http://h'):
    for j in '=~!$*+-_%':
        for k, p in enumerate(PL): add('D|%s|%s|pl%d' % (h, j, k), p(h + j + 'alice@example.org'))
# E new-test doc comment: other RFC 3986 user-info bytes after a dotless host
for j in ":'&(),;" + 'aZ9':
    add('E8k|%r' % j, 'http://localhost' + j + 'alice@example.org')
# N-1: user names with an end byte, a control byte, `\`, `^`, 0x7F; and without
for c in [chr(i) for i in range(0x20)] + ['\x7f', '\\', '^'] + list('/?#,;)]}|&([{'):
    add('N1-end|%02x' % ord(c), 'https://ali' + c + 'ce@example.org')
for c in "=~!$*+-_%'" + ':':
    add('N1-ok|%r' % c, 'https://ali' + c + 'ce@example.org')
for t in ('https://alice@example.org', 'ssh://git@host.example.com/r', 'x://alice@example.org', 'https://ali.ce@example.org'):
    add('N1-ex', t)
# N-2
for t in ('https://first.last^@git.example.com/r', 'https://bob:p.w^@host.example.com/r', 'https://first.@git.example.com/r',
          'https://bob:pw.@host.example.com/r', 'https://.@git.example.com/r', 'https://..@git.example.com/r', 'https://first.last@git.example.com/r',
          'https://first.last\\@git.example.com/r', 'https://first.last-@git.example.com/r', 'https://first.last=@git.example.com/r',
          'https://first.last\x01@git.example.com/r', 'https://bob:p,w@host.example.com/r', 'https://bob:pw,@host.example.com/r',
          'https://alice%40example.org@git.example.com/repo.git', 'https://fi^rst.last@git.example.com/r', 'https://first.last~@git.example.com/r'):
    add('N2', t)
# the round's new samples, as written
for t in ('git.@host.example:x/y', 'git..@host.example:x/y', 'http://localhost\x02alice@example.org', 'http://localhost\x08alice@example.org',
          'http://localhost\x0ealice@example.org', 'http://localhost\x1falice@example.org', 'deploy git.@host.example.com:team/repo'):
    add('S', t)
# the control-byte gaps: every control byte after a dotless host
for i in list(range(0x20)) + [0x7f]:
    add('CB|%02x' % i, 'http://localhost' + chr(i) + 'alice@example.org')
open(OUT + '.hex', 'w').write('\n'.join(t.encode().hex() for _, t in T) + '\n')
open(OUT + '.lab', 'w').write('\n'.join(l for l, _ in T) + '\n')
print('inputs', len(T))

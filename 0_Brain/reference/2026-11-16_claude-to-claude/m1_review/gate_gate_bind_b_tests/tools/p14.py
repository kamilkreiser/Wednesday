# P14: test names by program from `--list --format terse` logs (target binary, name)
import re, sys, os
L = os.environ['QW'] + '/logs/'
def names(p):
    s, cur = set(), None
    for l in open(p, errors='replace'):
        m = re.match(r'\s+Running (.+?) \(', l)
        if m: cur = m.group(1)
        m = re.match(r'(.*): test$', l.rstrip('\n'))
        if m: s.add((cur, m.group(1)))
    return s
tag = sys.argv[1] if len(sys.argv) > 1 else 'base'
for p in ('coagent-daemon', 'coagent-mcp', 'coagent-hook'):
    b, h = names(L + 'p14_list_%s_%s.log' % (tag, p)), names(L + 'p14_list_head_%s.log' % p)
    print(p, 'base', len(b), 'head', len(h), 'removed', sorted(b - h), 'added', sorted(h - b))
    c = set(h); c.discard(sorted(h)[0])
    print('   CONTROL one name dropped from a copy of the head set -> removed reported:', sorted(b - c) != sorted(b - h))

# R4: coagent-daemon `--list` at 55f64a1 and d37f2d1, compared by (test binary, test name).
import collections, re, sys

W = '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qgbbr2/b4af4a/logs/'


def parse(path):
    out, cur = collections.Counter(), None
    summaries = 0
    for l in open(path, errors='replace'):
        m = re.match(r'\s+Running (unittests )?(\S+) \(', l)
        if m:
            cur = m.group(2); continue
        m = re.match(r'\s+Doc-tests (\S+)', l)
        if m:
            cur = 'doc:' + m.group(1); continue
        m = re.match(r'(\S.*): (test|benchmark)$', l.rstrip('\n'))
        if m:
            out[(cur, m.group(1))] += 1
        m = re.match(r'(\d+) tests?, (\d+) benchmarks?', l)
        if m:
            summaries += int(m.group(1))
    return out, summaries


p, ps = parse(W + 'r4_list_prev.log')
h, hs = parse(W + 'r4_list_head.log')
print('55f64a1: %d names (summary lines add to %d); d37f2d1: %d names (summary %d)' % (
    sum(p.values()), ps, sum(h.values()), hs))
print('equal:', p == h, '; only 55f64a1:', sorted((p - h).elements()), '; only d37f2d1:', sorted((h - p).elements()))
c = collections.Counter(h)
k = sorted(c)[len(c) // 2]
c[k] -= 1; c[(k[0], k[1] + '_x')] += 1
c = +c
print('control (one name %s edited): equal %s; only 55f64a1 %s; only copy %s' % (
    k, p == c, sorted((p - c).elements()), sorted((c - p).elements())))

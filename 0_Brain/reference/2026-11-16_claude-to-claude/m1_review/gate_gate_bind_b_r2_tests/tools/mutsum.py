# Summarise the guard-test runs: own-path compile line, each test's result, first panic of each failure.
import re

W = '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qgbbr2/b4af4a'
for n, build, tree in (('head_guard', 'r4_head_build', 'head'), ('m8', 'm8_build', 'm8'), ('m9', 'm9_build', 'm9'),
                       ('m8u', 'm8u_build', 'm8u'), ('m9u', 'm9u_build', 'm9u'), ('mall', 'mall_build', 'mall')):
    want = '/qgbbr2-b4af4a/%s/crates/coagent-daemon)' % tree
    own = [sum(want in l and 'Compiling coagent-daemon' in l for l in open(W + '/logs/%s.log' % f))
           for f in (build, n + '_tests')]
    lines = open(W + '/logs/%s_tests.log' % n, errors='replace').read().split('\n')
    print('## %s  "Compiling coagent-daemon (own path)" in build/test log: %s' % (n, own))
    binary = None
    for i, l in enumerate(lines):
        m = re.match(r'\s+Running tests/(\w+)\.rs', l)
        if m:
            binary = m.group(1)
        if re.match(r'^test \S+ \.\.\. ', l) or l.startswith('test result'):
            print('  [%s] %s' % (binary, l[:150]))
        if 'panicked at' in l:
            print('    PANIC', l.split("' ")[0][:60] if False else l[:140])
            for x in lines[i + 1:i + 4]:
                print('      ', x[:170])
    print('  ', lines[-2])

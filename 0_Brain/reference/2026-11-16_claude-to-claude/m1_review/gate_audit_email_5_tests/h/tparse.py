# parse a cargo test log: per target, result line; per failing test, its first panic message line. usage: tparse.py <log>...
import sys, re
for p in sys.argv[1:]:
    s = open(p, errors='replace').read().split('\n'); tgt = None; out = []
    fails = {}; cur = None
    for i, l in enumerate(s):
        m = re.match(r'\s*Running tests/(\S+)\.rs', l)
        if m: tgt = m.group(1)
        m = re.match(r'test result: (\w+)\. (\d+) passed; (\d+) failed', l)
        if m and tgt: out.append('%s:%s/%s' % (tgt, m.group(2), m.group(3)))
        m = re.match(r"thread '([^']+)' .*panicked at (\S+):", l)
        if m and m.group(1) not in fails:
            fails[m.group(1)] = (tgt, m.group(2), s[i + 1][:230] if i + 1 < len(s) else '')
    print('==', p.split('/')[-1], ' '.join(out))
    for k, (t, where, msg) in fails.items(): print('   FAIL', t, k, '@', where, '|', msg)

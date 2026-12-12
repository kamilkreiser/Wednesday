"""The test names at N3 against the first check's list at H, as multisets of (program, name)."""
import re
from collections import Counter
def names(t):
    c = Counter(); cur = '?'
    for l in t.splitlines():
        m = re.search(r'Running (?:unittests )?(\S+)', l)
        if m: cur = m.group(1).split('src-tauri/')[-1]
        elif re.match(r'\s*Doc-tests', l): cur = 'doc'
        m = re.fullmatch(r'(.+): test', l)
        if m: c[(cur, m.group(1))] += 1
    return c
Q = '/private/tmp/qa2n'; E = '/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_app_notes_tests/list_h.txt'
t = open(Q + '/logs/t1_6list.log', encoding='utf-8', errors='replace').read()
open(Q + '/list_n3.txt', 'w').write('\n'.join(l for l in t.splitlines() if re.search(r'Running |Doc-tests|: test$|\d+ tests?, ', l)) + '\n')
h, n = names(open(E, encoding='utf-8').read()), names(t)
print('H', sum(h.values()), 'N3', sum(n.values())); print('missing at N3', sorted((h - n).elements())); print('new at N3', sorted((n - h).elements()))
h2 = h.copy(); h2[('tests/x.rs', 'planted')] += 1; print('control, a name added to H is reported missing:', sorted((h2 - n).elements()))

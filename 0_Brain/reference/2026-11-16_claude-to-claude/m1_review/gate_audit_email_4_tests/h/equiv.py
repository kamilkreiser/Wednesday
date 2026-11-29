# ui_late / ui_early equivalence check with my oracle: the user-info end moved one byte late / early, all inputs
import sys, json
sys.path.insert(0, '/private/tmp/claude-501/qae4/h')
from qa4_lib import *
def parts_shift(b, d, toks):
    out = []
    for st, ui, en in parts(b, 'new', toks):
        if ui == en: out.append((st, ui, en)); continue          # no end byte found: map_or(end, ...) unchanged
        k = ui - st
        out.append((st, min(ui + 1, en) if d > 0 else (ui - 1 if k > 0 else ui), en))
    return out
tot = 0; diff = {1: 0, -1: 0}
for c in sys.argv[1:]:
    for l in open(f'/private/tmp/claude-501/qae4/corp/{c}.hex'):
        t = strip(bytes.fromhex(l.strip()).decode()).encode()
        if b'@' not in t or b'://' not in t: tot += 1; continue
        tk = tokens(t); base = oracle(t, pl=parts(t, 'new', tk))
        for d in (1, -1):
            if oracle(t, pl=parts_shift(t, d, tk)) != base: diff[d] += 1
        tot += 1
print('inputs', tot, 'late differs', diff[1], 'early differs', diff[-1])

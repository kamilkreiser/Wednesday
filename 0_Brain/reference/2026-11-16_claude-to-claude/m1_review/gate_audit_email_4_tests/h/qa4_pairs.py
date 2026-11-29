# QA-AUDIT-EMAIL-4 (b)(iv): every string literal of the BASE test files that assert on preview( or patterns::, each
# alone (the input of a pair), so its preview / emails / find can be compared at base and head. An assertion that is
# a function of preview(text) and emails(text) of a literal text can only change where these differ.
# Usage: python3 -B qa4_pairs.py <out prefix> [--tamper] <files...>
import sys, json
src = open('/private/tmp/claude-501/qae4/h/qa2_lits.py').read().split('seen = set()')[0]
sys_argv = sys.argv; sys.argv = ['x', 'x']; exec(src); sys.argv = sys_argv
OUT = sys.argv[1]; TAMPER = '--tamper' in sys.argv; files = [f for f in sys.argv[2:] if f != '--tamper']
items = []; seen = set()
for f in files:
    s = open(f, encoding='utf-8').read()
    for v in lits(s):
        if TAMPER and v == 'https://x.example.com,alice@example.org': v = 'https://x.example.com~alice@example.org'   # control: one byte
        key = (f, v)
        if key in seen: continue
        seen.add(key); items.append({'sec': 'pair', 'tpl': f.split('/')[-1], 'text': v, 'planted': []})
with open(OUT + '.hex', 'w') as h, open(OUT + '.meta.jsonl', 'w') as m:
    for it in items:
        h.write(it['text'].encode().hex() + '\n'); x = dict(it); x.pop('text'); m.write(json.dumps(x) + '\n')
from collections import Counter
print('literals per file:', dict(Counter(i['tpl'] for i in items)), 'total', len(items))

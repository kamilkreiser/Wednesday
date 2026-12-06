"""QA-APP-FIX cell (P): scan every request line the relay forwarded (python3 -I)."""
import json, re, sys, glob
CLIENT = re.compile(r'^\{"v":1,"id":\d+,"cmd":"activity","args":\{"after":\d+\}\}\n$')
WATCH = re.compile(r'^\{"args":\{"after":\d+\},"cmd":"activity","id":1,"v":1\}\n$')
tot = {'rw': 0, 'rv': 0}; bad = []; starts = set(); reqs = []; ans_lines = []
for f in sorted(glob.glob(sys.argv[1] + '/*/relay.jsonl')):
    for l in open(f):
        r = json.loads(l)
        if r['kind'] == 'req':
            tot[r['sock']] += 1; reqs.append(r['line'])
            if not (CLIENT if r['sock'] == 'rw' else WATCH).match(r['line']): bad.append((f, r['sock'], r['line']))
        elif r['kind'] == 'ans':
            ans_lines.append(r['line'])
            for m in re.findall(r'"start":"([^"]*)"', r['line']): starts.add(m)
            if r.get('raw_start'): starts.add(r['raw_start'])
blob = ''.join(reqs)
hits = sorted(s for s in starts if s in blob)
print(json.dumps({'requests': tot, 'bad_shape': bad, 'start_values': len(starts),
    'start_values_t_form': sorted(s for s in starts if s.startswith('t')),
    'start_values_found_in_requests': hits,
    'control_answer_holds_start': any(s in a for s in starts for a in ans_lines[:1]),
    'control_planted_request_found': (lambda s: s in blob + '{"after":0,"start":"%s"}' % s)(sorted(starts)[0])}, indent=1))

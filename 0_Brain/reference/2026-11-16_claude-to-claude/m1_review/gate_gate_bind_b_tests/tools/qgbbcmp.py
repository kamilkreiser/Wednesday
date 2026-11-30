"""QA-GATE-BIND-B comparer (seat bd53c1), written from the check brief P11 and docs/DAEMON.md section 8.

usage: python3 -B -I qgbbcmp.py cmp <base.json> <head.json> [--allow none|a]
       python3 -B -I qgbbcmp.py controls <base.json> <head.json>
       python3 -B -I qgbbcmp.py p6 <base.json> <head.json>

Rules (each cell compared after naming the run's own root path <ROOT> and peer key id <PEER>;
activity `at_ms` dropped, it is a clock):
  R0  the two runs hold the same cell keys in the same order.
  R1  a cell equal after naming: EQUAL.
  RA  allowed class (closed): an `ask` cell's hook stdout, activity `reason`, or IPC `gate`
      `result.reason`, where head = base with exactly ONE substring "; requested by peer key <PEER>"
      removed, base holding it exactly once, and every other byte and field of the cell equal
      (hook: exit code and stderr; activity: every other field; IPC: every other field).
  R2  anything else: DIFFERENCE.
Activity lines are tied to the session of the call that made them by order (every hook or IPC
`gate` cell before STOPPED makes one line).
"""
import copy, json, sys

def load(p):
    return json.load(open(p))

def name(run):
    """The run's cells with root and peer named."""
    s = json.dumps(run['cells'], sort_keys=True)
    s = s.replace(run['root'], '<ROOT>').replace(run['peer'], '<PEER>')
    cells = json.loads(s)
    for c in cells:
        if c['kind'] == 'activity':
            c['data'].pop('at_ms', None)
    return cells

CLAUSE = '; requested by peer key <PEER>'

def owner_of_activity(cells):
    """seq -> the key of the cell that made the line."""
    makers = [c['key'] for c in cells if not c['key'].startswith(('STOPPED/', 'ACTIVITY/'))
              and (c['kind'] == 'hook' or c['key'].endswith('ipc_gate_bash_ls'))]
    return {i + 1: k for i, k in enumerate(makers)}

def hook_decision(stdout):
    try:
        j = json.loads(stdout)
    except Exception:
        return None
    return (j.get('hookSpecificOutput') or {}).get('permissionDecision') or j.get('decision')

def removed_once(b, h):
    return isinstance(b, str) and isinstance(h, str) and b.count(CLAUSE) == 1 and h == b.replace(CLAUSE, '', 1)

def allowed(kind, key, b, h):
    if kind == 'hook':
        return (b['exit'] == h['exit'] and b['stderr'] == h['stderr'] and hook_decision(b['stdout']) == 'ask'
                and hook_decision(h['stdout']) == 'ask' and removed_once(b['stdout'], h['stdout']))
    if kind == 'activity':
        bo = {k: v for k, v in b.items() if k != 'reason'}; ho = {k: v for k, v in h.items() if k != 'reason'}
        return bo == ho and b.get('decision') == 'ask' and removed_once(b.get('reason'), h.get('reason'))
    if kind == 'ipc' and key.endswith('ipc_gate_bash_ls') and isinstance(b, dict) and isinstance(h, dict):
        br, hr = copy.deepcopy(b), copy.deepcopy(h)
        rb = (br.get('result') or {}).pop('reason', None); rh = (hr.get('result') or {}).pop('reason', None)
        return br == hr and (b.get('result') or {}).get('decision') == 'ask' and removed_once(rb, rh)
    return False

def compare(bc, hc, allow='a', owners=None):
    owners = owners or owner_of_activity(bc)
    out = {'cells': len(bc), 'equal': 0, 'allowed': {'hook': 0, 'activity': 0, 'ipc': 0},
           'allowed_S2': 0, 'diff': [], 'diff_S2': 0}
    if [c['key'] for c in bc] != [c['key'] for c in hc]:
        bk, hk = [c['key'] for c in bc], [c['key'] for c in hc]
        out['diff'].append(('R0', 'keys differ: only base %s; only head %s; order equal: %s' % (
            sorted(set(bk) - set(hk))[:5], sorted(set(hk) - set(bk))[:5], bk == hk)))
        hm = {c['key']: c for c in hc}
    else:
        hm = {c['key']: c for c in hc}
    for b in bc:
        h = hm.get(b['key'])
        sess = owners.get(int(b['key'].split('/')[1])) if b['kind'] == 'activity' else b['key']
        is_s2 = '/S2/' in (sess or '')
        if h is None:
            continue
        if b == h:
            out['equal'] += 1
        elif allow == 'a' and b['kind'] == h['kind'] and allowed(b['kind'], b['key'], b['data'], h['data']):
            out['allowed'][b['kind']] += 1
            out['allowed_S2'] += is_s2
        else:
            out['diff'].append((b['key'], sess, json.dumps(b['data'], sort_keys=True)[:300], json.dumps(h['data'], sort_keys=True)[:300]))
            out['diff_S2'] += is_s2
    return out

def show(o, label):
    print('%s: cells %d, equal %d, allowed hook/activity/ipc %d/%d/%d (of them S2 %d), DIFFERENCES %d (S2 %d)' % (
        label, o['cells'], o['equal'], o['allowed']['hook'], o['allowed']['activity'], o['allowed']['ipc'],
        o['allowed_S2'], len(o['diff']), o['diff_S2']))
    for d in o['diff'][:8]:
        print('   DIFF', d)

def find(cells, key):
    return [c for c in cells if c['key'] == key][0]

def controls(bp, hp):
    base, head = load(bp), load(hp)
    bc, hc = name(base), name(head)
    owners = owner_of_activity(bc)
    ok = True
    # C1: the allowed rule finds cells of its kind at base (count them).
    n = {'hook': 0, 'activity': 0, 'ipc': 0}
    for c in bc:
        d = c['data']
        if c['kind'] == 'hook' and CLAUSE in d['stdout']: n['hook'] += 1
        if c['kind'] == 'activity' and CLAUSE in (d.get('reason') or ''): n['activity'] += 1
        if c['kind'] == 'ipc' and isinstance(d, dict) and CLAUSE in ((d.get('result') or {}).get('reason') or ''): n['ipc'] += 1
    print('C1 base cells holding the clause, by kind:', n, '->', 'FIRES' if all(n.values()) else 'DOES NOT FIRE')
    ok &= all(n.values())
    base_o = compare(bc, hc)
    # C2: one byte added after an allowed removal (hook, activity, ipc, each in its own copy).
    for kind, key in (('hook', 'ACTIVE_PRE/S2/bash_ls/default'), ('ipc', 'ACTIVE_PRE/S2/ipc_gate_bash_ls')):
        h2 = copy.deepcopy(hc); c = find(h2, key)
        if kind == 'hook': c['data']['stdout'] = c['data']['stdout'].replace('targets:', 'targets:x', 1)
        else: c['data']['result']['reason'] += 'x'
        o = compare(bc, h2, owners=owners)
        f = len(o['diff']) == len(base_o['diff']) + 1
        print('C2 one byte added after the allowed removal (%s %s): differences %d -> %d -> %s' % (kind, key, len(base_o['diff']), len(o['diff']), 'FIRES' if f else 'DOES NOT FIRE'))
        ok &= f
    h2 = copy.deepcopy(hc)
    acts = [c for c in h2 if c['kind'] == 'activity' and c['data'].get('decision') == 'ask' and owners.get(int(c['key'].split('/')[1]), '').startswith('ACTIVE_PRE/S2/bash_ls/default')]
    acts[0]['data']['reason'] += 'x'
    o = compare(bc, h2, owners=owners); f = len(o['diff']) == len(base_o['diff']) + 1
    print('C2 one byte added after the allowed removal (activity %s): differences %d -> %d -> %s' % (acts[0]['key'], len(base_o['diff']), len(o['diff']), 'FIRES' if f else 'DOES NOT FIRE'))
    ok &= f
    # C3: S2's decision ask -> allow planted (hook stdout and the matching activity decision).
    h2 = copy.deepcopy(hc); c = find(h2, 'ACTIVE_POST/S2/bash_ls/default')
    c['data']['stdout'] = c['data']['stdout'].replace('"permissionDecision":"ask"', '"permissionDecision":"allow"', 1)
    o = compare(bc, h2, owners=owners); f = len(o['diff']) == len(base_o['diff']) + 1 and o['diff_S2'] == base_o['diff_S2'] + 1
    print('C3 S2 decision ask->allow planted (ACTIVE_POST/S2/bash_ls/default): differences %d -> %d, S2 %d -> %d -> %s' % (len(base_o['diff']), len(o['diff']), base_o['diff_S2'], o['diff_S2'], 'FIRES' if f else 'DOES NOT FIRE'))
    ok &= f
    # C4: exit code changed in an S2 STOPPED cell.
    h2 = copy.deepcopy(hc); c = find(h2, 'STOPPED/S2/write_ws/default'); c['data']['exit'] = 0
    o = compare(bc, h2, owners=owners); f = len(o['diff']) == len(base_o['diff']) + 1
    print('C4 S2 exit code 2->0 planted (STOPPED/S2/write_ws/default): -> %s' % ('FIRES' if f else 'DOES NOT FIRE')); ok &= f
    # C5: gate.json changed.
    h2 = copy.deepcopy(hc); c = find(h2, 'ENDED/gate.json'); c['data'] = c['data'].replace('"v":1', '"v":2')
    o = compare(bc, h2, owners=owners); f = len(o['diff']) == len(base_o['diff']) + 1
    print('C5 gate.json changed (ENDED): -> %s' % ('FIRES' if f else 'DOES NOT FIRE')); ok &= f
    # C6: one cell removed -> R0.
    h2 = copy.deepcopy(hc); del h2[3]
    o = compare(bc, h2, owners=owners); f = any(d[0] == 'R0' for d in o['diff'])
    print('C6 one cell removed: R0 -> %s' % ('FIRES' if f else 'DOES NOT FIRE')); ok &= f
    # C7: the peer-text clause dropped in a tainted cell.
    h2 = copy.deepcopy(hc); c = find(h2, 'ACTIVE_POST/S1/write_ws/default')
    c['data']['stdout'] = c['data']['stdout'].replace('; peer text in this session from: <PEER>', '', 1)
    o = compare(bc, h2, owners=owners); f = len(o['diff']) == len(base_o['diff']) + 1
    print('C7 peer-text clause dropped (ACTIVE_POST/S1/write_ws/default): -> %s' % ('FIRES' if f else 'DOES NOT FIRE')); ok &= f
    print('CONTROLS', 'ALL FIRE' if ok else 'NOT ALL FIRE')

def p6(bp, hp):
    base, head = load(bp), load(hp)
    bc, hc = name(base), name(head)
    owners = owner_of_activity(bc)
    def reason_of(cells, key, kind):
        c = find(cells, key)
        if kind == 'hook': return c['data']['stdout']
        return c['data']['result']['reason']
    def act(cells, key):
        seq = [s for s, k in owners.items() if k == key][0]
        return find(cells, 'ACTIVITY/%04d' % seq)['data']['reason']
    pt = '; peer text in this session from: <PEER>'
    for label, key in (('(a) K1: S2 never reads, Bash ls, session active', 'ACTIVE_PRE/S2/bash_ls/default'),
                       ('(b) S1 after its named read, Bash ls', 'ACTIVE_POST/S1/bash_ls/default'),
                       ('(b) S1 after its named read, Write ws', 'ACTIVE_POST/S1/write_ws/default')):
        for kind, b, h in (('hook stdout', reason_of(bc, key, 'hook'), reason_of(hc, key, 'hook')),
                           ('activity reason', act(bc, key), act(hc, key))):
            print('%s [%s] %s: head "requested by" %d; base clause %d; head peer-text %d; base peer-text %d; head == base minus clause: %s; base ends with clause: %s' % (
                label, key, kind, h.count('requested by'), b.count(CLAUSE), h.count(pt), b.count(pt),
                h == b.replace(CLAUSE, '', 1), b.rstrip('"}\n').endswith(CLAUSE)))
    for key in ('ACTIVE_PRE/S2/ipc_gate_bash_ls', 'ACTIVE_POST/S1/ipc_gate_bash_ls'):
        b, h = reason_of(bc, key, 'ipc'), reason_of(hc, key, 'ipc')
        print('(c) IPC gate result.reason [%s]: head "requested by" %d; base clause %d; head peer-text %d; base peer-text %d; head == base minus clause: %s' % (
            key, h.count('requested by'), b.count(CLAUSE), h.count(pt), b.count(pt), h == b.replace(CLAUSE, '', 1)))
        print('     base: %s' % b); print('     head: %s' % h)

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'cmp':
        allow = 'a'
        if '--allow' in sys.argv: allow = sys.argv[sys.argv.index('--allow') + 1]
        b, h = load(sys.argv[2]), load(sys.argv[3])
        o = compare(name(b), name(h), allow)
        show(o, 'cmp %s vs %s (--allow %s)' % (sys.argv[2].split('/')[-1], sys.argv[3].split('/')[-1], allow))
        sys.exit(1 if o['diff'] else 0)
    elif mode == 'controls':
        controls(sys.argv[2], sys.argv[3])
    elif mode == 'p6':
        p6(sys.argv[2], sys.argv[3])

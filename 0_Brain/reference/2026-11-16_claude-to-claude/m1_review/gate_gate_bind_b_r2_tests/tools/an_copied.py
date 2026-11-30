# W-1, W-5, W-7 read from the copied harness's outputs (both seeds). My analysis, with its controls.
import collections, copy, json, sys

W = '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qgbbr2/b4af4a'
seeds = open(W + '/out/seeds.txt').read().split()
CL = '; requested by peer key <PEER>'
PT = '; peer text in this session from: <PEER>'


def named(run):
    s = json.dumps(run['cells']).replace(run['root'], '<ROOT>').replace(run['peer'], '<PEER>')
    c = json.loads(s)
    for x in c:
        if x['kind'] == 'activity':
            x['data'].pop('at_ms', None)
    return c


def answer(c):
    """(decision, reason, exit) of a hook, ipc-gate or activity cell."""
    d = c['data']
    if c['kind'] == 'hook':
        if not d['stdout']:
            return ('stopped-block(exit %d)' % d['exit'], '', d['exit'])
        j = json.loads(d['stdout'])
        h = j.get('hookSpecificOutput')
        return (h['permissionDecision'], h['permissionDecisionReason'], d['exit']) if h else (j['decision'], j['reason'], d['exit'])
    if c['kind'] == 'activity':
        return (d['decision'], d['reason'], None)
    if d is None:
        return ('stopped-ipc-no-answer', '', None)
    r = d.get('result') or {}
    if 'decision' in r:
        return (r['decision'], r['reason'], None)
    return ('no answer', json.dumps(d)[:80], None)


def owners(cells):
    mk = [c['key'] for c in cells if not c['key'].startswith(('STOPPED/', 'ACTIVITY/'))
          and (c['kind'] == 'hook' or c['key'].endswith('ipc_gate_bash_ls'))]
    return {i + 1: k for i, k in enumerate(mk)}


for s in seeds:
    base, head = (json.load(open(W + '/out/%s-%s.json' % (k, s))) for k in ('base', 'head'))
    bc, hc = named(base), named(head)
    own = owners(bc)
    hm = {c['key']: c for c in hc}
    print('##### seed', s)
    # ---- W-1
    cnt = {'base': collections.Counter(), 'head': collections.Counter()}
    s2 = dec_diff = text_changed = other_change = 0
    for c in bc:
        key = c['key']
        who = own.get(int(key.split('/')[1])) if c['kind'] == 'activity' else key
        if c['kind'] == 'gatejson' or '/S2/' not in (who or ''):
            continue
        h = hm[key]
        a, b = answer(c), answer(h)
        s2 += 1
        cnt['base'][(c['kind'], a[0])] += 1
        cnt['head'][(c['kind'], b[0])] += 1
        dec_diff += (a[0], a[2]) != (b[0], b[2])
        if c['data'] != h['data']:
            text_changed += 1
            other_change += not (a[1].count(CL) == 1 and b[1] == a[1].replace(CL, '', 1))
    print('W-1 S2 cells %d; decision/exit differences %d; text-changed cells %d, of them NOT exactly the clause removed %d' % (
        s2, dec_diff, text_changed, other_change))
    for k in ('base', 'head'):
        tot = collections.Counter()
        for (kind, d), n in cnt[k].items():
            tot[d] += n
        print('   S2 %s by decision: %s' % (k, dict(sorted(tot.items()))))
        print('   S2 %s hook cells only: %s' % (k, dict(sorted((d, n) for (kind, d), n in cnt[k].items() if kind == 'hook'))))
    print('   "allow" for S2: base %d, head %d' % (sum(n for (_, d), n in cnt['base'].items() if d == 'allow'),
                                              sum(n for (_, d), n in cnt['head'].items() if d == 'allow')))
    alld = collections.Counter(answer(c)[0] for c in hc if c['kind'] in ('hook', 'activity') or c['key'].endswith('ipc_gate_bash_ls'))
    print('   every session, head, all decision cells: %s' % dict(alld))
    print('   gate.json at head names S2: %d cells' % sum(
        head['sessions']['S2'] in (c['data'] or '') for c in head['cells'] if c['kind'] == 'gatejson'))
    print('   head cells (any) holding "requested by": %d' % sum('requested by' in json.dumps(c['data']) for c in hc))
    # wrong-reading control: a planted decision change in a copy of my outputs
    h2 = copy.deepcopy(hm)
    k = 'ACTIVE_POST/S2/bash_ls/default'
    h2[k]['data']['stdout'] = h2[k]['data']['stdout'].replace('"permissionDecision":"ask"', '"permissionDecision":"allow"')
    n = sum((answer(c)[0], answer(c)[2]) != (answer(h2[c['key']])[0], answer(h2[c['key']])[2]) for c in bc
            if c['kind'] == 'hook' and '/S2/' in c['key'])
    print('   control (S2 ask->allow planted in a copy): decision differences %d' % n)
    # ---- W-7: every base ask while a session is active
    tally = collections.Counter()
    bad = []
    outside = 0
    for c in bc:
        if c['kind'] == 'gatejson':
            continue
        who = own.get(int(c['key'].split('/')[1])) if c['kind'] == 'activity' else c['key']
        if c['kind'] == 'ipc' and not c['key'].endswith('ipc_gate_bash_ls'):
            continue
        d, reason, _ = answer(c)
        active = (who or '').split('/')[0] in ('ACTIVE_PRE', 'ACTIVE_POST', 'TAINT')
        if d != 'ask':
            continue
        if not active:
            outside += CL in reason
            continue
        n = reason.count(CL)
        end = reason.endswith(CL)
        before = (CL + PT) in reason and reason.endswith(CL + PT)
        pos = 'end' if end and not before else 'before-peer-text' if before and not end else 'other'
        tally[(c['kind'], n, pos)] += 1
        if n != 1 or pos == 'other':
            bad.append(c['key'])
    print('W-7 base asks while active by (kind, clause count, position):', dict(sorted(tally.items())))
    print('   total %d; against %d %s; asks outside an active session holding the clause: %d' % (
        sum(tally.values()), len(bad), bad[:3], outside))
    c = [c for c in bc if c['key'] == 'ACTIVE_PRE/S2/bash_ls/default'][0]
    r = answer(c)[1]
    moved = r.replace(CL, '').replace('; targets', CL + '; targets', 1)
    print('   control (clause moved to the middle of a copy): count %d, ends %s, before-peer-text %s' % (
        moved.count(CL), moved.endswith(CL), moved.endswith(CL + PT)))
    # ---- W-5
    k = 'ACTIVE_POST/ipc_inbox_read_call_id_plus_x'
    b = [c for c in bc if c['key'] == k][0]['data']
    print('W-5 inbox_read {call_id, x}: base %s | head %s | equal %s' % (json.dumps(b), json.dumps(hm[k]['data']), b == hm[k]['data']))
    ipc = collections.Counter()
    for c in bc:
        if c['key'].endswith('ipc_gate_bash_ls') and not c['key'].startswith('STOPPED'):
            a, h = answer(c), answer(hm[c['key']])
            ipc[(c['key'].split('/')[0], a[0], 'base has clause %d' % a[1].count(CL), 'head %d' % h[1].count(CL),
                 'head==base minus clause %s' % (h[1] == a[1].replace(CL, '', 1)))] += 1
    for k_, n in sorted(ipc.items()):
        print('   IPC gate', k_, 'x%d' % n)

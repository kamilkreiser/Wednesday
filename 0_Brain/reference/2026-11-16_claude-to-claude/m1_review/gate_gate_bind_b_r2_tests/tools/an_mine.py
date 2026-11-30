# Analysis of my supplemental cells (W-1, W-5, W-7), with a planted-change control.
import collections, copy, json

W = '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qgbbr2/b4af4a'
for s in open(W + '/out/seeds.txt').read().split():
    base, head = (json.load(open(W + '/out/mine-%s-%s.json' % (k, s))) for k in ('base', 'head'))

    def named(run, text):
        t = text.replace(run['root'], '<ROOT>').replace(run['peer'], '<H-PEER>').replace(run['peer_of_g'], '<G-PEER>')
        return t

    bc, hc = base['cells'], head['cells']
    assert [c['key'] for c in bc] == [c['key'] for c in hc]
    print('######## seed', s, 'cells', len(bc))
    m = base['meta']
    print('E: unread before/after %s/%s; wait hook decision %s; IPC wait answer %s' % (
        m['unread_before_E'], m['unread_after_E'], m['E_wait_hook']['decision'], json.dumps(m['E_wait_ipc'])))
    print('   head IPC wait answer %s' % json.dumps(head['meta']['E_wait_ipc']))
    print('gate.json names (base):', m['taint'], '| head:', head['meta']['taint'])

    def sess(key):
        p = key.split('/')
        return p[2]

    def clause(run, key):
        host = key.split('/')[1]
        k = run['peer'] if host != 'g' else run['peer_of_g']
        return '; requested by peer key ' + k, '; peer text in this session from: ' + k

    def delta(bc_, hc_):
        out = collections.Counter(); bad = []
        for b, h in zip(bc_, hc_):
            br, hr = named(base, b['reason']), named(head, h['reason'])
            if (b['decision'], b['exit']) != (h['decision'], h['exit']):
                out['decision-or-exit differs'] += 1; bad.append(b['key'])
            elif br == hr:
                out['equal'] += 1
            else:
                cl = '; requested by peer key <H-PEER>' if '/g/' not in b['key'] else '; requested by peer key <G-PEER>'
                if b['decision'] == 'ask' and br.count(cl) == 1 and hr == br.replace(cl, '', 1):
                    out['clause removed'] += 1
                else:
                    out['other text change'] += 1; bad.append(b['key'])
        return out, bad

    out, bad = delta(bc, hc)
    print('base vs head, all cells: %s; first other: %s' % (dict(out), bad[:4]))
    h2 = copy.deepcopy(hc)
    i = next(i for i, c in enumerate(h2) if c['key'] == 'ENDED/h/N/00-Bash/default')
    h2[i]['decision'] = 'allow'
    print('   control (N ask->allow planted at %s in a copy): %s' % (h2[i]['key'], delta(bc, h2)[0]['decision-or-exit differs']))

    # W-1: decisions by session, over base and head.
    for run, cells in (('base', bc), ('head', hc)):
        t = collections.defaultdict(collections.Counter)
        for c in cells:
            if '/ipc/' in c['key']:
                continue
            t[sess(c['key'])][c['decision']] += 1
        for k in 'NERG':
            print('W-1 %s session %s: %s' % (run, k, dict(sorted(t[k].items()))))
    al = [c['key'] for c in hc if c['decision'] == 'allow']
    byk = collections.Counter((a.split('/')[0], a.split('/')[2], a.split('/')[3].split('-', 1)[1]) for a in al)
    print('W-1 every head allow cell, by (phase, session, tool):', dict(sorted(byk.items())))
    n_cells = [c for c in hc if '/N/' in c['key']]
    print('W-1 session N (never calls a read tool): %d cells, phases %s, modes 6, tool shapes %d; allow %d' % (
        len(n_cells), sorted({c['key'].split('/')[0] for c in n_cells}), len({c['key'].split('/')[3] for c in n_cells if len(c['key'].split('/')) > 4}),
        sum(c['decision'] == 'allow' for c in n_cells)))
    e_allow = [c for c in hc if '/E/' in c['key'] and c['decision'] == 'allow']
    if e_allow:
        print('   an E allow: %s -> %s' % (e_allow[0]['key'], named(head, e_allow[0]['reason'])[:200]))
    print('   head cells holding "requested by": %d' % sum('requested by' in c['reason'] for c in hc))

    # W-7: base asks while active (host h and guest g).
    tally = collections.Counter(); bad = []
    for c in bc:
        ph = c['key'].split('/')[0]
        if c['decision'] != 'ask' or not ph.startswith('ACTIVE'):
            continue
        if '/ipc/' in c['key']:
            se, host = c['key'].split('/')[2], 'h'
        else:
            se, host = c['key'].split('/')[2], c['key'].split('/')[1]
        k = base['peer'] if host == 'h' else base['peer_of_g']
        cl, pt = '; requested by peer key ' + k, '; peer text in this session from: ' + k
        r = c['reason']
        pos = 'end' if r.endswith(cl) else 'before-peer-text' if r.endswith(cl + pt) else 'other'
        had_text = se == 'R'
        ok = r.count(cl) == 1 and (pos == 'end' or (pos == 'before-peer-text' and had_text))
        tally[(host, se, 'had peer text' if had_text else 'no peer text', r.count(cl), pos, 'fits' if ok else 'AGAINST')] += 1
        if not ok:
            bad.append((c['key'], named(base, r)))
    for k, n in sorted(tally.items()):
        print('W-7', k, n)
    print('W-7 against: %d' % len(bad))
    for key, r in bad[:2]:
        print('   input:', key, '\n   base reason:', r[:400])
    print('W-7 long command, base hook :', {k: v for k, v in m['long_hook'].items() if k != 'tail'})
    print('   hook tail      :', named(base, m['long_hook']['tail'])[-90:])
    print('W-7 long command, base activity:', {k: v for k, v in m['long_activity'].items() if k != 'tail'})
    print('   activity tail  :', m['long_activity']['tail'][-90:])
    print('   head hook/activity:', {k: v for k, v in head['meta']['long_hook'].items() if k != 'tail'},
          {k: v for k, v in head['meta']['long_activity'].items() if k != 'tail'})
    # W-5
    for (c, a, rb), (_, _, rh) in zip(m['refusals'], head['meta']['refusals']):
        print('W-5 %s %s: base %s | equal base=head %s' % (c, json.dumps(a), (rb.get('error') or rb), rb == rh))
    print('W-5 gate bad args equal:', m['gate_bad_args'] == head['meta']['gate_bad_args'], m['gate_bad_args'][0].get('error'))
    for b, h in zip(bc, hc):
        if '/ipc/' in b['key']:
            cl = '; requested by peer key ' + base['peer']
            print('W-5 IPC gate %s: %s base clause %d, head clause %d' % (
                b['key'].rsplit('-', 1)[0], b['decision'], b['reason'].count(cl), h['reason'].count('requested by')))

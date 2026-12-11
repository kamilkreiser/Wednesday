# QA-DAEMON-LEFTOVERS comparer (the check's own; from <lb> §8, FROZEN, docs/DAEMON.md §3; not ported).
# usage: python3 -B -I compare.py BASE.jsonl HEAD.jsonl [--v off|on] [--noise noise.json] [--raw] [--plant NAME]
#  --raw : same-tree mode (only per-run values masked; no allowed class) -> prints differing cells as JSON list
import json, re, sys

args = sys.argv[1:]
B, Hh = args[0], args[1]
V = 'on' if '--v' in args and args[args.index('--v') + 1] == 'on' else 'off'
RAW = '--raw' in args
NOISE = set()
if '--noise' in args:
    NOISE = {tuple(x) for x in json.load(open(args[args.index('--noise') + 1]))}
PLANT = args[args.index('--plant') + 1] if '--plant' in args else None

# per-run values: compared by JSON type only (they differ at every run by construction)
PER_RUN = [r'(^|\.)key_id$', r'^result\.pid$', r'(^|\.)session_id$', r'(^|\.)peer_key_id$', r'(^|\.)relay_pid$',
           r'(^|\.)guard_pid$', r'(^|\.)url$', r'(^|\.)relay_url$', r'^result\.line$', r'^result\.link$', r'^result\.code$',
           r'(^|\.)expires_in_s$', r'^result\.start$', r'(^|\.)shown_words(\[\])*$', r'(^|\.)words(\[\])*$', r'^result\.session\.peer_nickname$',
           r'^result\.session\.relays(\[\].*)?$', r'^result\.relay_moved_line$', r'(^|\.)retry_in_s$', r'^result\.audit\.(path|file|log|head)',
           r'(^|\.)fingerprint$', r'(^|\.)pin$', r'^result\.contacts\[\]\.(key_id|added|nickname)$', r'(^|\.)(epoch|label)$',
           r'(^|\.)(since|at|age_s|uptime_s)$']
TIMING = [r'(^|\.)not_connected_since$', r'(^|\.)reconnects$']  # class (iii)
V_PATHS = [r'^result\.session\.attached$', r'^result\.session\.exchange_in_flight$', r'^result\.session\.peer_present$']


def m(path, pats):
    return any(re.search(p, path) for p in pats)


def flat(v, pre='', out=None):
    if out is None:
        out = {}
    if isinstance(v, dict):
        if pre:
            out[pre] = '{}'
        for k, x in v.items():
            flat(x, f'{pre}.{k}' if pre else k, out)
    elif isinstance(v, list):
        out[pre] = f'[]len'
        for i, x in enumerate(v):
            flat(x, f'{pre}[]', out) if not isinstance(x, (dict, list)) else flat(x, f'{pre}[]', out)
    else:
        out[pre] = v
    return out


def load(p):
    rows, seen = {}, {}
    for l in open(p):
        r = json.loads(l)
        k = (r['sc'], r['state'], r['side'], r['cmd'])
        n = seen.get(k, 0); seen[k] = n + 1
        rows[k + (n,)] = r['raw']
    return rows


base, head = load(B), load(Hh)
if PLANT:
    import copy
    def setp(rows, key, fn):
        if key in rows:
            v = json.loads(rows[key]); fn(v); rows[key] = json.dumps(v, separators=(',', ':'))
    if PLANT == 'c_i':   # pairing_ended on a live end (outside class (i) states)
        setp(head, ('U', 'end_live', 'a', 'end', 0), lambda v: v['result'].__setitem__('pairing_ended', True))
    if PLANT == 'c_ii':  # restored on the side never restarted
        setp(head, ('U', 'ended_b', 'b', 'status', 0), lambda v: v['result']['session'].__setitem__('restored', True))
    if PLANT == 'c_iii': # connected flipped (not a timing path)
        setp(head, ('U', 'ended_b', 'b', 'status', 0), lambda v: v['result']['session'].__setitem__('ended', False))
    if PLANT == 'c_iv':  # confirming on a connected live reply
        for k in [k for k in head if k[1] == 'live' and k[3] == 'status'][:1]:
            setp(head, k, lambda v: v['result']['pairing'].__setitem__('state', 'confirming'))
    if PLANT == 'c4':    # (v) path changed in a settled state
        for k in [k for k in head if k[1] == 'live' and k[3] == 'status'][:1]:
            setp(head, k, lambda v: v['result']['session'].__setitem__('attached', not v['result']['session']['attached']))
    if PLANT == 'c5':
        setp(head, ('U', 'ended_b', 'b', 'status', 0), lambda v: v['result']['session'].__setitem__('peer_present', not v['result']['session'].get('peer_present')))
    if PLANT == 'c6':
        for k in [k for k in head if k[0] == 'U' and k[1].endswith('after_restart_live') and k[3] == 'status' and k[2] == 'a'][:1]:
            setp(head, k, lambda v: v['result']['session'].setdefault('resyncs', {}).__setitem__('T-PLANTED', 1))
    if PLANT == 'c7':
        for k in [k for k in head if k[1] == 'live' and k[3] == 'status'][:1]:
            setp(head, k, lambda v: v['result']['session'].setdefault('resyncs', {}).__setitem__('T-BLIND', 1))
    if PLANT == 'c9':
        for k in [k for k in head if k[0] == 'U' and k[1] == 'after_restart_live' and k[3] == 'status' and k[2] == 'a'][:1]:
            setp(head, k, lambda v: v['result']['session'].__setitem__('connected', False))
    if PLANT == 'c_pr':  # must-fire control for the corrected per-run rule: a per-run path whose TYPE changes
        for k in [k for k in head if k[1] == 'live' and k[3] == 'status'][:1]:
            setp(head, k, lambda v: v['result']['session'].__setitem__('peer_nickname', None))
    if PLANT == 'c_pr2':  # and one dropped
        for k in [k for k in head if k[1] == 'live' and k[3] == 'status'][:1]:
            setp(head, k, lambda v: v['result']['session'].pop('peer_nickname'))
    if PLANT == 'c_fresh':
        setp(head, ('U', 'end_none', 'a', 'end', 0), lambda v: v['result'].__setitem__('pairing_ended', False))

END_I_PAIRING = {'end_waiting_invite', 'end_waiting_code'}
END_I_ALREADY = {'end_already', 'end_already_b', 'end_peer_ended_b', 'end_peer_ended_a', 'end_after_restart_ended'}
FRESH_END = {'end_none', 'end_none_again'}
restart_states = {'U': ['after_restart_a', 'after_restart_live', 'end_live', 'end_already', 'ended_a', 'after_restart_ended_a',
                        'end_after_restart_ended', 'shutdown'],
                  'G': ['after_restart_a', 'after_restart_live', 'end_live', 'end_already', 'ended_a', 'shutdown']}
base_resync_names = set()
for k, raw in base.items():
    try:
        rs = (json.loads(raw).get('result') or {}).get('session') or {}
        base_resync_names |= set((rs.get('resyncs') or {}).keys())
    except Exception:
        pass

fails, classes, cells = [], {c: [] for c in ['i', 'ii', 'iii', 'iv', 'v', 'per-run']}, []
for k in sorted(set(base) | set(head), key=str):
    sc, state, side, cmd, n = k
    if k not in base or k not in head:
        fails.append((k, 'MISSING in ' + ('base' if k not in base else 'head'))); continue
    rb, rh = base[k], head[k]
    if cmd == 'end' and state in FRESH_END:
        if rb != rh:
            fails.append((k, f'FRESH-DAEMON END BYTES differ: {rb} -> {rh}'))
        continue
    try:
        vb, vh = json.loads(rb), json.loads(rh)
    except Exception:
        if rb != rh:
            fails.append((k, 'unparsable and different'))
        continue
    fb, fh = flat(vb), flat(vh)
    connected_h = (vh.get('result') or {}).get('session', {}) if isinstance((vh.get('result') or {}).get('session'), dict) else {}
    for p in sorted(set(fb) | set(fh)):
        a_, b_ = fb.get(p, '<absent>'), fh.get(p, '<absent>')
        if a_ == b_:
            continue
        if m(p, PER_RUN) and a_ != '<absent>' and b_ != '<absent>' and type(a_) == type(b_):
            classes['per-run'].append((k, p)); continue
        if m(p, PER_RUN) and a_ != '<absent>' and b_ != '<absent>' and {type(a_), type(b_)} <= {int, float}:
            classes['per-run'].append((k, p)); continue
        cell = (sc, state, side, p)
        if RAW:
            if m(p, TIMING) or (m(p, PER_RUN) and (a_ == '<absent>') == (b_ == '<absent>')):
                pass
            cells.append(cell); continue
        # class (i)
        if cmd == 'end' and p == 'result.pairing_ended' and a_ == '<absent>' and b_ is True and state in END_I_PAIRING:
            classes['i'].append((k, p)); continue
        if cmd == 'end' and p == 'result.already_ended' and a_ == '<absent>' and b_ is True and state in END_I_ALREADY:
            classes['i'].append((k, p)); continue
        # class (ii)
        if cmd == 'status' and p == 'result.session.restored' and a_ == '<absent>' and b_ is True and side == 'a' and \
                state in restart_states.get(sc, []):
            classes['ii'].append((k, p)); continue
        # class (iii)
        if m(p, TIMING):
            classes['iii'].append((k, p)); continue
        # class (iv)
        if cmd == 'status' and p == 'result.pairing.state' and a_ == 'done' and b_ == 'confirming' and connected_h.get('connected') is not True:
            classes['iv'].append((k, p)); continue
        # class (v) (ADDENDUM-3 as the check's RULED 3 binds it): only cells in the check's own same-tree set
        if V == 'on':
            vstate = state.startswith('just_paired') or state.startswith('after_restart')
            if cmd == 'status' and vstate and m(p, V_PATHS) and sc in ('U', 'C', 'G'):
                if cell in NOISE:
                    classes['v'].append((k, p)); continue
                fails.append((k, f'(v)-shaped but NOT in the same-tree set: {p}: {a_!r} -> {b_!r}')); continue
            if cmd == 'status' and sc == 'U' and (state, side) in (('after_restart_live', 'a'), ('ended_a', 'a')) and \
                    p.startswith('result.session.resyncs.'):
                name = p.split('result.session.resyncs.', 1)[1]
                if name in base_resync_names and (a_ == '<absent>' or b_ == '<absent>') and cell in NOISE:
                    classes['v'].append((k, p)); continue
        fails.append((k, f'{p}: {a_!r} -> {b_!r}'))

if RAW:
    print(json.dumps(sorted(set(cells))))
    sys.exit(0)
print(f'compare {B} vs {Hh} (v={V}, plant={PLANT})')
for c in ['i', 'ii', 'iii', 'iv', 'v']:
    print(f'  class ({c}): {len(classes[c])} cells', sorted({(k[0], k[1], k[2], p) for k, p in classes[c]})[:40])
print(f'  per-run masked: {len(classes["per-run"])}')
print(f'  base resyncs names: {sorted(base_resync_names)}')
print(f'FAILURES: {len(fails)}')
for k, why in fails:
    print('   FAIL', k[:4], why[:300])

# QA-DAEMON-LEFTOVERS IPC differential harness (the check's own). usage:
#   python3 -B harness.py <bindir> <tag> <seed> <out.jsonl>
# Records every reply (raw line) with (scenario, state, side, cmd). The same file is copied byte-identical per tree.
import json, os, random, sys, time
sys.path.insert(0, '/private/tmp/qdl-cf0e2be/probe')
from lib import *

BIN, TAG, SEED, OUT = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
rng = random.Random(SEED)
out = open(OUT, 'w')
print(f'HARNESS seed {SEED} bin {BIN}', flush=True)


def rec(sc, state, side, cmd, d, args=None, timeout=60):
    line, _ = d.ctl(cmd, args, timeout=timeout)
    out.write(json.dumps({'sc': sc, 'state': state, 'side': side, 'cmd': cmd, 'raw': line}) + '\n'); out.flush()
    return line


def app_reads(sc, state, pairs):
    """status (and the other read commands the app sends) on each side, in a seed-shuffled order."""
    ops = []
    for side, d in pairs:
        ops += [(side, d, 'status', None), (side, d, 'audit_seal', {}), (side, d, 'verify_start', None)]
    rng.shuffle(ops)
    for side, d, cmd, args in ops:
        if cmd == 'verify_start' and not state.startswith('live'):
            continue
        rec(sc, state, side, cmd, d, args)


def settle(a, b, secs=40):
    w = wait_until(lambda: connected(a) and connected(b), secs)
    return w is not None


def scenario_U():
    e = Env(BIN, TAG + 'U')
    try:
        a = e.daemon('a', ['--keep-relay-identity']); b = e.daemon('b')
        rec('U', 'fresh', 'a', 'status', a)
        rec('U', 'end_none', 'a', 'end', a); rec('U', 'end_none_again', 'a', 'end', a)
        rec('U', 'idle_after_end_none', 'a', 'status', a)
        inv = rec('U', 'invite', 'a', 'invite', a, {})
        rec('U', 'waiting_invite', 'a', 'status', a)
        rec('U', 'end_waiting_invite', 'a', 'end', a); rec('U', 'after_end_waiting_invite', 'a', 'status', a)
        rec('U', 'invite_code', 'a', 'invite_code', a, {})
        rec('U', 'waiting_code', 'a', 'status', a)
        rec('U', 'end_waiting_code', 'a', 'end', a); rec('U', 'after_end_waiting_code', 'a', 'status', a)
        line = rec('U', 'invite2', 'a', 'invite', a, {})
        blob = json.loads(line)['result']['line']
        rec('U', 'join', 'b', 'join', b, {'blob': blob})
        for side, d in [('a', a), ('b', b)]:
            rec('U', 'just_paired_' + side, side, 'status', d)
        live = settle(a, b)
        app_reads('U', 'live' if live else 'NOT_SETTLED_live', [('a', a), ('b', b)])
        rec('U', 'invite_in_session', 'a', 'invite', a, {})
        a.term(); a.start()
        rec('U', 'after_restart_a', 'a', 'status', a)
        live = settle(a, b, 60)
        app_reads('U', 'after_restart_live' if live else 'NOT_SETTLED_after_restart_live', [('a', a), ('b', b)])
        rec('U', 'end_live', 'a', 'end', a)
        rec('U', 'end_already', 'a', 'end', a)
        rec('U', 'ended_a', 'a', 'status', a)
        wait_until(lambda: (b.status().get('session') or {}).get('ended') is True, 30)
        rec('U', 'ended_b', 'b', 'status', b)
        rec('U', 'end_peer_ended_b', 'b', 'end', b)
        a.term(); a.start()
        rec('U', 'after_restart_ended_a', 'a', 'status', a)
        rec('U', 'end_after_restart_ended', 'a', 'end', a)
        rec('U', 'shutdown', 'a', 'shutdown', a)
        a.wait_exit(now(), 15)
    finally:
        e.cleanup()


def scenario_C():
    e = Env(BIN, TAG + 'C')
    try:
        a = e.daemon('a'); b = e.daemon('b')
        line = rec('C', 'invite_code', 'a', 'invite_code', a, {})
        r = json.loads(line)['result']
        rec('C', 'join_code', 'b', 'join_code', b, {'code': r['code'], 'relay_url': r['relay_url']})
        for side, d in [('a', a), ('b', b)]:
            rec('C', 'just_paired_' + side, side, 'status', d)
        live = settle(a, b)
        app_reads('C', 'live' if live else 'NOT_SETTLED_live', [('a', a), ('b', b)])
        rec('C', 'end_b', 'b', 'end', b); rec('C', 'end_already_b', 'b', 'end', b)
        wait_until(lambda: (a.status().get('session') or {}).get('ended') is True, 30)
        rec('C', 'ended_a', 'a', 'status', a); rec('C', 'end_peer_ended_a', 'a', 'end', a)
    finally:
        e.cleanup()


def scenario_G():
    e = Env(BIN, TAG + 'G')
    try:
        idd = os.path.join(e.root, 'rid'); os.makedirs(idd, mode=0o700); os.chmod(idd, 0o700)
        idf = os.path.join(idd, 'relay.id')
        rl = e.relay(0, idf); port = port_of(rl.url)
        ws = os.path.join(e.root, 'ws'); gd = os.path.join(e.root, 'gd'); os.makedirs(ws); os.makedirs(gd)
        flags = ['--appflags', '--gate', '--workspace', ws, '--gate-dir', gd, '--gate-dir', BIN, '--audit',
                 '--idle-exit-secs', 'never', '--relay-url', rl.url, '--relay-pin', rl.pin]
        a = e.daemon('a', flags)
        b = e.daemon('b', ['--appflags', '--gate', '--workspace', ws, '--gate-dir', gd, '--gate-dir', BIN, '--audit', '--idle-exit-secs', 'never'])
        rec('G', 'fresh', 'a', 'status', a); rec('G', 'end_none', 'a', 'end', a)
        rec('G', 'audit_seal_none', 'a', 'audit_seal', a, {})
        rec('G', 'invite', 'a', 'invite', a, {}); rec('G', 'waiting_invite', 'a', 'status', a)
        rec('G', 'end_waiting_invite', 'a', 'end', a)
        line = rec('G', 'invite2', 'a', 'invite', a, {})
        rec('G', 'join', 'b', 'join', b, {'blob': json.loads(line)['result']['line']})
        for side, d in [('a', a), ('b', b)]:
            rec('G', 'just_paired_' + side, side, 'status', d)
        live = settle(a, b)
        app_reads('G', 'live' if live else 'NOT_SETTLED_live', [('a', a), ('b', b)])
        rl.kill()
        wait_until(lambda: not connected(a) and not connected(b), 30)
        for side, d in [('a', a), ('b', b)]:
            rec('G', 'outage_' + side, side, 'status', d)
        time.sleep(3)
        rl2 = e.relay(port, idf)
        live = settle(a, b, 60)
        app_reads('G', 'after_outage_live' if live else 'NOT_SETTLED_after_outage_live', [('a', a), ('b', b)])
        a.term(); a.start()
        rec('G', 'after_restart_a', 'a', 'status', a)
        live = settle(a, b, 60)
        app_reads('G', 'after_restart_live' if live else 'NOT_SETTLED_after_restart_live', [('a', a), ('b', b)])
        rec('G', 'end_live', 'a', 'end', a); rec('G', 'end_already', 'a', 'end', a)
        rec('G', 'ended_a', 'a', 'status', a)
        rec('G', 'shutdown', 'a', 'shutdown', a); a.wait_exit(now(), 15)
    finally:
        e.cleanup()


order = ['U', 'C', 'G']
rng.shuffle(order)
print('order', order, flush=True)
for sc in order:
    t0 = now(); globals()['scenario_' + sc](); print(f'scenario {sc} {now() - t0:.1f}s', flush=True)
out.close()
print('HARNESS done', flush=True)

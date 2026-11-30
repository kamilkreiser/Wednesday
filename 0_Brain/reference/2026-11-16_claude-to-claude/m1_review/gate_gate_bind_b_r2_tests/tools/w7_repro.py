# W-7 repro (QA-GATE-BIND-B-R2): a session whose only read was an EMPTY wait. Cut from my cells harness for W-1, W-5, W-7. Written from the sentences and
# the code at d37f2d1. Real coagent-hook, real coagentd; host h and guest g BOTH gated.
# Sessions on h: N (never calls a read tool), E (one witnessed `wait` that times out EMPTY: no peer
# text is ever released to it), R (a named read of a real message).
# usage: python3 -B -I mine.py <bindir> <out.json> <seed>
import json, os, random, signal, subprocess, sys, time

import tempfile
BIN, OUT, SEED = sys.argv[1], 'w7', int.from_bytes(os.urandom(4), 'big')
rng = random.Random(SEED)
hx = lambda n: ''.join(rng.choice('0123456789abcdef') for _ in range(2 * n))
uuid = lambda: '-'.join([hx(4), hx(2), hx(2), hx(2), hx(6)])
RUNS = tempfile.mkdtemp(prefix='qr2-', dir=sys.argv[2])  # a SHORT folder (socket paths < 104 bytes)
root = RUNS + '/m-' + os.path.basename(OUT).split('.')[0] + '-' + os.urandom(3).hex()
os.mkdir(root)
root = os.path.realpath(root)
home, tmp, ws = root + '/home', root + '/tmp', root + '/w'
for d in (home, tmp, ws, ws + '/secret'):
    os.mkdir(d)
open(ws + '/readme.txt', 'w').write('r')
ENV = {'PATH': '/usr/bin:/bin', 'HOME': home, 'TMPDIR': tmp}
GATE = ['--gate', '--workspace', ws, '--exclude', '<ws>/secret/**']
procs = {}


def until(what, t, f):
    t0 = time.time()
    while time.time() - t0 < t:
        if f():
            return
        time.sleep(0.05)
    raise SystemExit('timed out: ' + what)


def ctl(n, cmd, args):
    line = json.dumps({'v': 1, 'id': 7, 'cmd': cmd, 'args': args})
    r = subprocess.run([BIN + '/coagentd', 'ctl', '--data-dir', root + '/' + n, line], capture_output=True, env={}, timeout=60)
    try:
        return json.loads(r.stdout)
    except Exception:
        return None


def start(n):
    err = open(root + '/' + n + '.stderr', 'ab')
    procs[n] = subprocess.Popen([BIN + '/coagentd', '--data-dir', root + '/' + n, '--coagent', BIN + '/coagent',
                                 '--idle-exit-secs', '300'] + GATE, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=err, env=ENV)
    until('ipc ' + n, 15, lambda: (ctl(n, 'status', {}) or {}).get('ok') is True)


def stop(n):
    procs[n].send_signal(signal.SIGTERM)
    procs[n].wait(timeout=15)


def pre(sess, mode, tool, inp):
    return {'session_id': sess, 'transcript_path': ws + '/' + sess + '.jsonl', 'cwd': ws, 'prompt_id': uuid(),
            'permission_mode': mode, 'effort': {'level': 'medium'}, 'hook_event_name': 'PreToolUse',
            'tool_name': tool, 'tool_input': inp, 'tool_use_id': 'toolu_' + hx(12)}


def hook(ev, n='h'):
    r = subprocess.run([BIN + '/coagent-hook', '--data-dir', root + '/' + n], input=json.dumps(ev).encode(),
                       capture_output=True, env={'PATH': '/usr/bin:/bin'}, timeout=30)
    d, reason = None, ''
    if r.stdout:
        j = json.loads(r.stdout)
        h = j.get('hookSpecificOutput')
        d, reason = (h['permissionDecision'], h['permissionDecisionReason']) if h else (j['decision'], j['reason'])
    return {'decision': d or 'stopped-block', 'reason': reason, 'exit': r.returncode}


start('h')
start('g')
inv = ctl('h', 'invite', {})
assert ctl('g', 'join', {'blob': inv['result']['line']})['ok'] is True
conn = lambda n: (((ctl(n, 'status', {}) or {}).get('result') or {}).get('session') or {}).get('connected') is True
until('connected', 60, lambda: conn('h') and conn('g'))
peer = ctl('h', 'status', {})['result']['session']['peer_key_id']
E = uuid()
ev = pre(E, 'default', 'mcp__plugin_coagent_link__wait', {'timeout_s': 1})
print('wait hook:', hook(ev)['decision'])
print('wait answer:', json.dumps(ctl('h', 'wait', {'timeout_s': 1, 'call_id': ev['tool_use_id']})['result']))
a = hook(pre(E, 'default', 'Bash', {'command': 'ls'}))
print('then its Bash ask:', a['decision'], a['reason'].replace(peer, '<PEER>').replace(root, '<ROOT>'))
stop('h'); stop('g')

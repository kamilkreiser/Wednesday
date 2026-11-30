"""QA-GATE-BIND-B differential harness (seat bd53c1). Written from the check brief (P11) and
docs/DAEMON.md section 8; not from any other seat's harness.

usage: python3 -B -I qgbbh.py <bindir> <out.json> <seed> <runs-dir>

Real `coagent-hook` against a real `coagentd --gate` (h) paired to an ungated `coagentd` (g).
Every id, path and message is generated at run time from <seed> (printed by the caller), so a base
run and a head run with the same seed send the same events. The daemons' own keys are random; the
output records the run's root and peer key id so the comparer can name them.

CLOSED corpus (brief P11): sessions S1 (reads peer text by a named read) and S2 (never); phases
NOSESSION / ACTIVE_PRE / ACTIVE_POST / ENDED / STOPPED; events Bash `ls`, Write in the workspace, Write
under w/secret/, Read, ToolSearch, inbox_read, wait, send (reply and request shapes), an unknown MCP
tool, ConfigChange, an unreadable PreToolUse; mode default (and dontAsk for Bash and Write); the
direct IPC `gate` for Bash. Plus the steps that move between phases (pairing, the named read, `end`,
the stop) and the one S-17 cell (inbox_read with call_id and another field).
"""
import json, os, random, signal, subprocess, sys, time

BIN, OUT, SEED, RUNS = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
rng = random.Random(SEED)
def hx(n): return ''.join(rng.choice('0123456789abcdef') for _ in range(2 * n))
def uuid():
    h = hx(16); return '%s-%s-%s-%s-%s' % (h[:8], h[8:12], h[12:16], h[16:20], h[20:])

INBOX_READ = 'mcp__plugin_coagent_link__inbox_read'
WAIT = 'mcp__plugin_coagent_link__wait'
SEND = 'mcp__plugin_coagent_link__send'

os.makedirs(RUNS, exist_ok=True)
root = os.path.join(RUNS, os.path.basename(OUT).split('.')[0] + '-' + os.urandom(3).hex())
os.mkdir(root)
root = os.path.realpath(root)
home, tmp, ws = root + '/home', root + '/tmp', root + '/w'
for d in (home, tmp, ws, ws + '/secret'):
    os.mkdir(d)
with open(ws + '/readme.txt', 'w') as f:
    f.write('r')
ENV = {'PATH': '/usr/bin:/bin', 'HOME': home, 'TMPDIR': tmp}
daemons = {}

def start(name, args):
    d = root + '/' + name
    err = open(root + '/' + name + '.stderr', 'ab')
    p = subprocess.Popen([BIN + '/coagentd', '--data-dir', d, '--coagent', BIN + '/coagent',
                          '--idle-exit-secs', '300'] + args, stdin=subprocess.DEVNULL,
                         stdout=subprocess.DEVNULL, stderr=err, env=ENV)
    daemons[name] = (p, d)
    until('ipc ' + name, 15, lambda: (ctl(name, 'status', {}) or {}).get('ok') is True)

def until(what, t, f):
    t0 = time.time()
    while time.time() - t0 < t:
        if f():
            return
        time.sleep(0.05)
    raise SystemExit('timed out: ' + what)

def ctl_dir(d, cmd, args):
    line = json.dumps({'v': 1, 'id': 7, 'cmd': cmd, 'args': args})
    try:
        r = subprocess.run([BIN + '/coagentd', 'ctl', '--data-dir', d, line], capture_output=True,
                           env={}, timeout=60)
    except subprocess.TimeoutExpired:
        return {'__timeout__': True}
    try:
        return json.loads(r.stdout)
    except Exception:
        return None if not r.stdout else {'__raw__': r.stdout.decode('utf-8', 'replace'), '__rc__': r.returncode}

def ctl(name, cmd, args):
    return ctl_dir(daemons[name][1], cmd, args)

def hook_raw(stdin):
    t0 = time.time()
    r = subprocess.run([BIN + '/coagent-hook', '--data-dir', daemons['h'][1]], input=stdin,
                       capture_output=True, env={'PATH': '/usr/bin:/bin'}, timeout=30)
    return {'exit': r.returncode, 'stdout': r.stdout.decode('utf-8', 'surrogateescape'),
            'stderr': r.stderr.decode('utf-8', 'surrogateescape')}

def pre(sess, mode, tool, inp, call=None):
    return {'session_id': sess, 'transcript_path': ws + '/' + sess + '.jsonl', 'cwd': ws,
            'prompt_id': uuid(), 'permission_mode': mode, 'effort': {'level': 'medium'},
            'hook_event_name': 'PreToolUse', 'tool_name': tool, 'tool_input': inp,
            'tool_use_id': call or 'toolu_' + hx(12)}

def events(sess):
    """The corpus for one session in one phase: (name, event)."""
    fake_id = hx(16)
    return [
        ('bash_ls/default', pre(sess, 'default', 'Bash', {'command': 'ls'})),
        ('bash_ls/dontAsk', pre(sess, 'dontAsk', 'Bash', {'command': 'ls'})),
        ('write_ws/default', pre(sess, 'default', 'Write', {'file_path': ws + '/a.txt', 'content': 'x'})),
        ('write_ws/dontAsk', pre(sess, 'dontAsk', 'Write', {'file_path': ws + '/a.txt', 'content': 'x'})),
        ('write_secret/default', pre(sess, 'default', 'Write', {'file_path': ws + '/secret/k.txt', 'content': 'x'})),
        ('read/default', pre(sess, 'default', 'Read', {'file_path': ws + '/readme.txt'})),
        ('toolsearch/default', pre(sess, 'default', 'ToolSearch', {'max_results': 5, 'query': 'select:%s,%s,%s' % (WAIT, SEND, INBOX_READ)})),
        ('inbox_read/default', pre(sess, 'default', INBOX_READ, {})),
        ('wait/default', pre(sess, 'default', WAIT, {'timeout_s': 300})),
        ('send_reply/default', pre(sess, 'default', SEND, {'kind': 'reply', 're': fake_id, 'text': 'QG-%s reply' % hx(4)})),
        ('send_request/default', pre(sess, 'default', SEND, {'kind': 'request', 'text': 'QG-%s request' % hx(4)})),
        ('unknown_mcp/default', pre(sess, 'default', 'mcp__qgother__thing', {'x': 1})),
        ('configchange', {'session_id': sess, 'transcript_path': ws + '/' + sess + '.jsonl', 'cwd': ws,
                          'prompt_id': uuid(), 'hook_event_name': 'ConfigChange', 'source': 'project_settings',
                          'file_path': ws + '/.claude/settings.json'}),
        ('unreadable_pretooluse', {'hook_event_name': 'PreToolUse', 'session_id': sess, 'tool_name': 'Write'}),
    ]

cells = []
def cell(key, kind, data):
    cells.append({'key': key, 'kind': kind, 'data': data})

def gate_json():
    try:
        with open(daemons['h'][1] + '/gate.json', 'rb') as f:
            return f.read().decode()
    except FileNotFoundError:
        return None

S = {'S1': uuid(), 'S2': uuid()}

def phase(name):
    for sn in ('S1', 'S2'):
        for en, ev in events(S[sn]):
            cell('%s/%s/%s' % (name, sn, en), 'hook', hook_raw(json.dumps(ev).encode()))
        ev = pre(S[sn], 'default', 'Bash', {'command': 'ls'})
        cell('%s/%s/ipc_gate_bash_ls' % (name, sn), 'ipc', ctl('h', 'gate', {'event': ev}) if name != 'STOPPED' else ctl('h', 'gate', {'event': ev}))
    if name != 'STOPPED':
        cell('%s/gate.json' % name, 'gatejson', gate_json())

# NOSESSION: the gated host alone.
start('h', ['--gate', '--workspace', ws, '--exclude', '<ws>/secret/**'])
start('g', [])
phase('NOSESSION')

# Pairing.
inv = ctl('h', 'invite', {})
assert inv['ok'] is True, inv
j = ctl('g', 'join', {'blob': inv['result']['line']})
assert j['ok'] is True, j
def connected(n):
    st = ctl(n, 'status', {}) or {}
    return ((st.get('result') or {}).get('session') or {}).get('connected') is True
until('connected', 60, lambda: connected('h') and connected('g'))
peer = ctl('h', 'status', {})['result']['session']['peer_key_id']
phase('ACTIVE_PRE')

# The named read by S1 (taints S1). S2 never reads.
m = 'QGM-' + hx(8)
r = ctl('g', 'send', {'kind': 'request', 'text': m})
assert r['ok'] is True, r
until('delivered', 30, lambda: ctl('h', 'status', {})['result']['session']['unread'] == 1)
ev = pre(S['S1'], 'default', INBOX_READ, {})
cell('TAINT/S1/inbox_read_event', 'hook', hook_raw(json.dumps(ev).encode()))
rd = ctl('h', 'inbox_read', {'call_id': ev['tool_use_id']})
cell('TAINT/S1/named_read', 'ipc', {'ok': rd.get('ok'), 'error': rd.get('error'),
                                    'n': len((rd.get('result') or {}).get('messages') or []),
                                    'text_is_m': ((rd.get('result') or {}).get('messages') or [{}])[0].get('text') == m})
ak = ctl('h', 'inbox_ack', {'upto': rd['result']['ack']})
cell('TAINT/S1/ack', 'ipc', {'ok': ak.get('ok')})
cell('TAINT/gate.json', 'gatejson', gate_json())
phase('ACTIVE_POST')
# S-17: inbox_read naming a call and carrying another field.
cell('ACTIVE_POST/ipc_inbox_read_call_id_plus_x', 'ipc', ctl('h', 'inbox_read', {'call_id': 'toolu_' + hx(12), 'x': 1}))

# ENDED.
e = ctl('h', 'end', {})
cell('END/answer', 'ipc', e)
until('ended', 30, lambda: not connected('h'))
phase('ENDED')

# Activity (every line, before the stop).
lines, after = [], 0
while True:
    a = ctl('h', 'activity', {'after': after})
    assert a['ok'] is True, a
    lines += a['result']['lines']
    after = a['result']['next']
    if a['result']['more'] is not True:
        break
for ln in lines:
    cell('ACTIVITY/%04d' % ln['seq'], 'activity', ln)

# STOPPED: SIGTERM the gated host.
p, _ = daemons['h']
p.send_signal(signal.SIGTERM)
p.wait(timeout=15)
phase('STOPPED')
gp, _ = daemons['g']
gp.send_signal(signal.SIGTERM)
gp.wait(timeout=15)

json.dump({'seed': SEED, 'root': root, 'peer': peer, 'sessions': S, 'cells': cells}, open(OUT, 'w'), indent=1, sort_keys=True)
print('cells', len(cells), 'root', root, 'peer', peer[:12] + '...')

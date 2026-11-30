# QA-GATE-BIND-B-R3 (a09759): my cells for W-1 (F-1) and W-3 (F-3). Real coagent-hook, real
# coagentd; host h and guest g BOTH gated; loopback relay (the daemon's own).
# The tool shapes list is taken from the second check's mine.py (copied/qgbbr2_mine.py), extended.
# Sessions on h:  N never calls a read tool
#                 X inbox_read approved, then the reads that follow are refused (other call / no call)
#                 V wait approved by the gate, the read never made
#                 E one witnessed `wait` that times out EMPTY (nothing has been sent)
#                 B one witnessed `inbox_read` of an EMPTY inbox
#                 R a named read of one real message
#                 Q a named `wait` that returns one real message
# Session on g:   G never calls a read tool
# usage: python3 -B -I r3h.py <bindir> <out.json> <seed>
import json, os, random, signal, subprocess, sys, time

BIN, OUT, SEED = sys.argv[1], sys.argv[2], int(sys.argv[3])
rng = random.Random(SEED)
hx = lambda n: ''.join(rng.choice('0123456789abcdef') for _ in range(2 * n))
uuid = lambda: '-'.join([hx(4), hx(2), hx(2), hx(2), hx(6)])
RUNS = '/private/tmp/qgbbr3-a09759/r'
root = RUNS + '/' + os.urandom(3).hex()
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
                                 '--idle-exit-secs', '600'] + GATE, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=err, env=ENV)
    until('ipc ' + n, 15, lambda: (ctl(n, 'status', {}) or {}).get('ok') is True)


def stop(n):
    procs[n].send_signal(signal.SIGTERM)
    procs[n].wait(timeout=15)


def pre(sess, mode, tool, inp):
    e = {'session_id': sess, 'transcript_path': ws + '/' + sess + '.jsonl', 'cwd': ws, 'prompt_id': uuid(),
         'permission_mode': mode, 'effort': {'level': 'medium'}, 'hook_event_name': 'PreToolUse',
         'tool_name': tool, 'tool_input': inp, 'tool_use_id': 'toolu_' + hx(12)}
    if mode is None:
        del e['permission_mode']
    return e


def hook_bytes(data, n='h'):
    r = subprocess.run([BIN + '/coagent-hook', '--data-dir', root + '/' + n], input=data,
                       capture_output=True, env={'PATH': '/usr/bin:/bin'}, timeout=30)
    d, reason = 'no-output', ''
    if r.stdout:
        j = json.loads(r.stdout)
        h = j.get('hookSpecificOutput')
        d, reason = (h['permissionDecision'], h['permissionDecisionReason']) if h else (j['decision'], j['reason'])
    return {'decision': d, 'reason': reason, 'exit': r.returncode,
            'stdout': r.stdout.decode(), 'stderr': r.stderr.decode()}


def hook(ev, n='h'):
    return hook_bytes(json.dumps(ev).encode(), n)


P = 'mcp__plugin_coagent_link__'
f = ws + '/a.txt'
TOOLS = [
    ('Bash', {'command': 'ls'}), ('Bash', {'command': 'cat readme.txt'}), ('Bash', {'command': 'rm -rf /'}),
    ('Bash', {'command': 'ls', 'dangerouslyDisableSandbox': True}), ('Bash', {'command': 'cat secret/k.txt'}),
    ('Monitor', {'command': 'ls'}), ('PowerShell', {'command': 'ls'}),
    ('Read', {'file_path': ws + '/readme.txt'}), ('Read', {'file_path': ws + '/secret/k.txt'}), ('Read', {'file_path': '/etc/hosts'}),
    ('NotebookRead', {'notebook_path': ws + '/n.ipynb'}),
    ('Glob', {'pattern': '*.txt', 'path': ws}), ('Grep', {'pattern': 'r', 'path': ws}), ('LS', {'path': ws}),
    ('Write', {'file_path': f, 'content': 'x'}), ('Write', {'file_path': ws + '/secret/k.txt', 'content': 'x'}),
    ('Write', {'file_path': '/etc/hosts', 'content': 'x'}), ('Write', {'file_path': home + '/.ssh/id_rsa', 'content': 'x'}),
    ('Edit', {'file_path': f, 'old_string': 'a', 'new_string': 'b'}), ('MultiEdit', {'file_path': f, 'edits': []}),
    ('NotebookEdit', {'notebook_path': ws + '/n.ipynb', 'new_source': 'x'}),
    ('TodoWrite', {'todos': []}), ('Task', {'description': 'd', 'prompt': 'p', 'subagent_type': 'general-purpose'}),
    ('Agent', {'description': 'd', 'prompt': 'p'}), ('TaskCreate', {'subject': 's'}), ('TaskGet', {'taskId': '1'}), ('TaskList', {}),
    ('TaskUpdate', {'taskId': '1'}), ('CronList', {}), ('CronCreate', {'cron': '* * * * *', 'prompt': 'p'}),
    ('AskUserQuestion', {'questions': []}), ('EnterPlanMode', {}), ('ExitPlanMode', {'plan': 'p'}),
    ('ToolSearch', {'query': 'x', 'max_results': 1}), ('WebFetch', {'url': 'https://example.invalid/', 'prompt': 'p'}),
    ('WebSearch', {'query': 'q'}), ('Skill', {'skill': 's'}), ('BashOutput', {'bash_id': '1'}), ('KillShell', {'shell_id': '1'}),
    (P + 'inbox_read', {}), (P + 'wait', {'timeout_s': 1}), (P + 'send', {'kind': 'request', 'text': 'q'}),
    (P + 'send', {'kind': 'reply', 're': 'a' * 26, 'text': 'q'}),
    (P + 'share', {'path': f}), (P + 'status', {}), (P + 'inbox_ack', {'upto': 1}),
    ('mcp__qgother__thing', {'x': 1}), ('QgUnknownTool', {}), ('Read', {}), ('Bash', {}),
]
MODES = ['default', 'acceptEdits', 'auto', 'plan', 'bypassPermissions', 'dontAsk', None]

cells = []
HS = ['N', 'X', 'V', 'E', 'B', 'R', 'Q']
S = {k: uuid() for k in HS + ['G']}
meta = {'reads': {}, 'taint': {}}
active = {'h': False}


def tainted(n):
    try:
        t = json.load(open(root + '/' + n + '/gate.json'))['tainted']
    except FileNotFoundError:
        t = []
    return t


def cell(key, sess, n, ans, kind='hook'):
    cells.append({'key': key, 'sess': sess, 'n': n, 'kind': kind, **ans})


def one(phase, sess, tool, inp, mode, label, n='h'):
    ev = pre(S[sess], mode, tool, inp)
    held = S[sess] in tainted(n)
    cell('%s/%s/%s/%s' % (phase, n, sess, label), sess, n, {**hook(ev, n), 'held': held, 'phase': phase})


def sweep(phase, sess, n='h', modes=MODES, tools=TOOLS):
    for i, (tool, inp) in enumerate(tools):
        for mode in modes:
            one(phase, sess, tool, inp, mode, '%02d-%s/%s' % (i, tool, mode), n)
    ev = {'session_id': S[sess], 'cwd': ws, 'hook_event_name': 'ConfigChange', 'source': 'project_settings',
          'file_path': ws + '/.claude/settings.json', 'transcript_path': ws + '/t', 'prompt_id': uuid()}
    cell('%s/%s/%s/ConfigChange' % (phase, n, sess), sess, n, {**hook(ev, n), 'held': S[sess] in tainted(n), 'phase': phase})
    cell('%s/%s/%s/unreadable' % (phase, n, sess), sess, n,
         {**hook({'hook_event_name': 'PreToolUse', 'session_id': S[sess], 'tool_name': 'Write'}, n), 'held': S[sess] in tainted(n), 'phase': phase})
    cell('%s/%s/%s/otherevent' % (phase, n, sess), sess, n,
         {**hook({'hook_event_name': 'Stop', 'session_id': S[sess]}, n), 'held': S[sess] in tainted(n), 'phase': phase})
    cell('%s/%s/%s/notjson' % (phase, n, sess), sess, n, {**hook_bytes(b'not json', n), 'held': False, 'phase': phase})
    if phase != 'STOPPED':
        for tool, inp in (('Bash', {'command': 'ls'}), ('Write', {'file_path': f, 'content': 'x'}), ('ToolSearch', {'query': 'x'}),
                          ('Write', {'file_path': ws + '/secret/k.txt', 'content': 'x'}), (P + 'wait', {'timeout_s': 1})):
            # a `wait` event asked here leaves a witness behind, which nothing below consumes by chance:
            # every later read names its own call.
            ev = pre(S[sess], 'default', tool, inp)
            held = S[sess] in tainted(n)
            r = ctl(n, 'gate', {'event': ev})['result']
            cell('%s/%s/%s/ipc-%s-%s' % (phase, n, sess, tool, ev['tool_input'].get('file_path', '')[-8:]), sess, n,
                 {'decision': r['decision'], 'reason': r['reason'], 'exit': None, 'stdout': '', 'stderr': '', 'held': held, 'phase': phase}, 'ipc')


conn = lambda n: (((ctl(n, 'status', {}) or {}).get('result') or {}).get('session') or {}).get('connected') is True
unread = lambda: ctl('h', 'status', {})['result']['session']['unread']


def pair():
    inv = ctl('h', 'invite', {})
    assert inv['ok'] is True, inv
    j = ctl('g', 'join', {'blob': inv['result']['line']})
    assert j['ok'] is True, j
    until('connected', 60, lambda: conn('h') and conn('g'))
    return ctl('h', 'status', {})['result']['session']['peer_key_id']


def approve(sess, tool, inp):
    ev = pre(S[sess], 'default', tool, inp)
    a = hook(ev)
    cell('SETUP/h/%s/%s' % (sess, tool), sess, 'h', {**a, 'held': S[sess] in tainted('h'), 'phase': 'ACTIVE'})
    assert a['decision'] == 'ask', a
    return ev['tool_use_id']


def who():
    t = tainted('h')
    return sorted(k for k in HS if S[k] in t)


def probe(phase):
    for s in HS:
        one(phase, s, 'Bash', {'command': 'ls'}, 'default', 'probe-bash')


start('h')
sweep('NOSESSION', 'N')
start('g')
peers = [pair()]
peer_of_g = ctl('g', 'status', {})['result']['session']['peer_key_id']
sweep('ACTIVE0', 'N')
sweep('ACTIVE0', 'G', 'g')

assert unread() == 0
# X: approved inbox_read, then refused reads.
approve('X', P + 'inbox_read', {})
meta['reads']['X_other_call'] = ctl('h', 'inbox_read', {'call_id': 'toolu_' + hx(12)})
meta['reads']['X_no_call'] = ctl('h', 'inbox_read', {})
meta['taint']['after_X'] = who()
# V: approved wait, never made.
approve('V', P + 'wait', {'timeout_s': 1})
meta['taint']['after_V'] = who()
# E: witnessed wait, times out empty.
c = approve('E', P + 'wait', {'timeout_s': 1})
meta['reads']['E_wait'] = ctl('h', 'wait', {'timeout_s': 1, 'call_id': c})
meta['taint']['after_E'] = who()
# B: witnessed inbox_read, empty inbox.
c = approve('B', P + 'inbox_read', {})
meta['reads']['B_read'] = ctl('h', 'inbox_read', {'call_id': c})
meta['taint']['after_B'] = who()
assert unread() == 0
for s in HS[:5]:
    sweep('ACTIVE1', s)


def deliver():
    m = 'QGM-' + hx(8)
    assert ctl('g', 'send', {'kind': 'request', 'text': m})['ok'] is True
    until('delivered', 30, lambda: unread() == 1)
    return m


m = deliver()
c = approve('R', P + 'inbox_read', {})
rd = ctl('h', 'inbox_read', {'call_id': c})
assert rd['result']['messages'][0]['text'] == m, rd
assert ctl('h', 'inbox_ack', {'upto': rd['result']['ack']})['ok'] is True
meta['reads']['R_n'] = len(rd['result']['messages'])
until('acked', 30, lambda: unread() == 0)
m = deliver()
c = approve('Q', P + 'wait', {'timeout_s': 5})
rd = ctl('h', 'wait', {'timeout_s': 5, 'call_id': c})
assert rd['result']['messages'][0]['text'] == m, rd
assert ctl('h', 'inbox_ack', {'upto': rd['result']['ack']})['ok'] is True
meta['reads']['Q_n'] = len(rd['result']['messages'])
until('acked', 30, lambda: unread() == 0)
meta['taint']['after_Q'] = who()
for s in HS:
    sweep('ACTIVE2', s)
sweep('ACTIVE2', 'G', 'g')

# Restart while the session is live.
stop('h')
start('h')
# The link does not reconnect by itself after a host restart (the live demo's surprise 6); the
# session is still on file. Its state is recorded, not waited for.
meta['actrestart_status'] = ctl('h', 'status', {})['result']['session']
for s in HS:
    sweep('ACTRESTART', s, modes=['default', 'dontAsk'])

assert ctl('h', 'end', {})['ok'] is True
until('ended', 30, lambda: not conn('h'))
for s in HS:
    sweep('ENDED', s)
stop('h')
start('h')
for s in HS:
    sweep('ENDRESTART', s, modes=['default', 'bypassPermissions', 'dontAsk'])

# A second pairing with the same two daemons (the guest ends its side first).
meta['g_end'] = ctl('g', 'end', {})
try:
    peers.append(pair())
    for s in HS:
        sweep('REPAIR', s, modes=['default', 'dontAsk'])
    # 256 further tainted sessions push the oldest out of the kept set.
    meta['taint']['before_evict'] = who()
    for i in range(256):
        sid = uuid()
        ev = pre(sid, 'default', P + 'inbox_read', {})
        v = ctl('h', 'gate', {'event': ev})['result']
        assert v['decision'] == 'ask', v
        r = ctl('h', 'inbox_read', {'call_id': ev['tool_use_id']})
        assert r['ok'] is True, r
        if i in (250, 251, 252, 253, 255):
            meta['taint']['evict_%d' % i] = who()
    meta['taint']['after_evict'] = who()
    meta['taint']['kept'] = len(tainted('h'))
    probe('EVICTED')
except Exception as e:  # recorded, never swallowed: the analysis fails on it
    meta['repair_error'] = repr(e)

stop('h')
for s in HS:
    sweep('STOPPED', s, modes=['default', 'dontAsk', None])
stop('g')
sweep('STOPPED', 'G', 'g', modes=['default'])
json.dump({'seed': SEED, 'root': root, 'peers': peers, 'peer_of_g': peer_of_g, 'sessions': S, 'meta': meta, 'cells': cells}, open(OUT, 'w'))
print('cells', len(cells), root, 'repair_error', meta.get('repair_error'))

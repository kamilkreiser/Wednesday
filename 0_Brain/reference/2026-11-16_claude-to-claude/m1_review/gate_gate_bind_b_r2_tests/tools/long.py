# QA-GATE-BIND-B-R2 (b4af4a): my supplemental cells for W-1, W-5, W-7. Written from the sentences and
# the code at d37f2d1. Real coagent-hook, real coagentd; host h and guest g BOTH gated.
# Sessions on h: N (never calls a read tool), E (one witnessed `wait` that times out EMPTY: no peer
# text is ever released to it), R (a named read of a real message).
# usage: python3 -B -I mine.py <bindir> <out.json> <seed>
import json, os, random, signal, subprocess, sys, time

BIN, OUT, SEED = sys.argv[1], sys.argv[2], int(sys.argv[3])
rng = random.Random(SEED)
hx = lambda n: ''.join(rng.choice('0123456789abcdef') for _ in range(2 * n))
uuid = lambda: '-'.join([hx(4), hx(2), hx(2), hx(2), hx(6)])
RUNS = '/private/tmp/qgbbr2-b4af4a/r'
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


P = 'mcp__plugin_coagent_link__'
f = ws + '/a.txt'
TOOLS = [
    ('Bash', {'command': 'ls'}), ('Bash', {'command': 'cat readme.txt'}), ('Monitor', {'command': 'ls'}), ('PowerShell', {'command': 'ls'}),
    ('Read', {'file_path': ws + '/readme.txt'}), ('Read', {'file_path': ws + '/secret/k.txt'}), ('NotebookRead', {'notebook_path': ws + '/n.ipynb'}),
    ('Glob', {'pattern': '*.txt', 'path': ws}), ('Grep', {'pattern': 'r', 'path': ws}), ('LS', {'path': ws}),
    ('Write', {'file_path': f, 'content': 'x'}), ('Write', {'file_path': ws + '/secret/k.txt', 'content': 'x'}),
    ('Edit', {'file_path': f, 'old_string': 'a', 'new_string': 'b'}), ('MultiEdit', {'file_path': f, 'edits': []}),
    ('NotebookEdit', {'notebook_path': ws + '/n.ipynb', 'new_source': 'x'}),
    ('TodoWrite', {'todos': []}), ('Task', {'description': 'd', 'prompt': 'p', 'subagent_type': 'general-purpose'}),
    ('Agent', {'description': 'd', 'prompt': 'p'}), ('TaskCreate', {'subject': 's'}), ('TaskGet', {'taskId': '1'}), ('TaskList', {}),
    ('TaskUpdate', {'taskId': '1'}), ('CronList', {}), ('AskUserQuestion', {'questions': []}), ('EnterPlanMode', {}), ('ExitPlanMode', {'plan': 'p'}),
    ('ToolSearch', {'query': 'x', 'max_results': 1}), ('WebFetch', {'url': 'https://example.invalid/', 'prompt': 'p'}),
    ('WebSearch', {'query': 'q'}), ('Skill', {'skill': 's'}), ('BashOutput', {'bash_id': '1'}), ('KillShell', {'shell_id': '1'}),
    (P + 'inbox_read', {}), (P + 'wait', {'timeout_s': 1}), (P + 'send', {'kind': 'request', 'text': 'q'}),
    (P + 'share', {'path': f}), (P + 'status', {}), (P + 'inbox_ack', {'upto': 1}),
    ('mcp__qgother__thing', {'x': 1}), ('QgUnknownTool', {}), ('Read', {}), ('Bash', {}),
]
MODES = ['default', 'acceptEdits', 'auto', 'plan', 'bypassPermissions', 'dontAsk']

cells = []
S = {k: uuid() for k in ('N', 'E', 'R', 'G')}
meta = {'taint': {}}


def sweep(phase, sess, n='h'):
    for i, (tool, inp) in enumerate(TOOLS):
        for mode in MODES:
            a = hook(pre(S[sess], mode, tool, inp), n)
            cells.append({'key': '%s/%s/%s/%02d-%s/%s' % (phase, n, sess, i, tool, mode), **a})
    ev = {'session_id': S[sess], 'cwd': ws, 'hook_event_name': 'ConfigChange', 'source': 'project_settings',
          'file_path': ws + '/.claude/settings.json', 'transcript_path': ws + '/t', 'prompt_id': uuid()}
    cells.append({'key': '%s/%s/%s/ConfigChange' % (phase, n, sess), **hook(ev, n)})


def gatejson():
    try:
        return open(root + '/h/gate.json').read()
    except FileNotFoundError:
        return ''


def activity():
    lines, after = [], 0
    while True:
        a = ctl('h', 'activity', {'after': after})
        lines += a['result']['lines']
        after = a['result']['next']
        if a['result']['more'] is not True:
            return lines


start('h')
start('g')
inv = ctl('h', 'invite', {})
assert ctl('g', 'join', {'blob': inv['result']['line']})['ok'] is True
conn = lambda n: (((ctl(n, 'status', {}) or {}).get('result') or {}).get('session') or {}).get('connected') is True
until('connected', 60, lambda: conn('h') and conn('g'))
peer = ctl('h', 'status', {})['result']['session']['peer_key_id']
CL = '; requested by peer key ' + peer
shapes = [('newlines', 'ls' + '\n' * 60000), ('del-words', 'echo ' + ' '.join(['\x7f' * 100] * 495)),
          ('del-quoted', 'echo "' + '\x7f' * 50000 + '"'), ('comment-del', 'ls #' + '\x7f' * 60000),
          ('zwsp-comment', 'ls #' + '​' * 20000), ('newlines-short', 'ls' + '\n' * 1000)]
for name, cmd in shapes:
    a = hook(pre(S['N'], 'default', 'Bash', {'command': cmd}))
    r = ctl('h', 'activity', {'after': 0})
    lines, after = [], 0
    while True:
        r = ctl('h', 'activity', {'after': after})
        lines += r['result']['lines']; after = r['result']['next']
        if r['result']['more'] is not True:
            break
    ln = lines[-1]
    print('%-15s command bytes %6d | hook %s len %7d clause %d ends %s | activity %s len %7d clause %d ends %s tail %r' % (
        name, len(cmd.encode()), a['decision'], len(a['reason'].encode()), a['reason'].count(CL), a['reason'].endswith(CL),
        ln['decision'], len(ln['reason'].encode()), ln['reason'].count(CL), ln['reason'].endswith(CL), ln['reason'][-55:].replace(peer, '<PEER>')))
stop('h'); stop('g')

# r_observe.py <launch_epoch>: R4-R6 from outside. Writes Q/L/r_observe.json.
# Records only pids, argv of the new claude (no environment values), its cwd, the NAMES of its
# variables, whether a listed name is among them, the parent chain (pid, ppid, command name),
# the launch file's sha256/size/mode. Sends SIGTERM once to that one pid at most 60 s after LAUNCH NOW.
import os, sys, json, time, subprocess, hashlib, re, signal
Q = '/private/tmp/ql3-2f27833'
L = Q + '/L'
t_launch = float(sys.argv[1])
r2 = json.load(open(L + '/r_record_R2.json'))
before = set(r2['pids_plugin_dir']) | set(r2['pids_named_claude'])
out = {'launch_epoch': t_launch, 'events': []}
def ev(k, v): out['events'].append([round(time.time() - t_launch, 2), k, v]); print(k, v, flush=True)
def run(a): return subprocess.run(a, capture_output=True, text=True).stdout
# R4: the harness's answer
while not os.path.exists(L + '/result.json') and time.time() - t_launch < 30: time.sleep(0.2)
if os.path.exists(L + '/result.json'):
    r = json.load(open(L + '/result.json')); ev('start_answer', r.get('start')); ev('start_secs', r.get('start_secs'))
F = L + '/h/Library/Application Support/CoAgent/launch/start-claude.command'
if os.path.exists(F):
    b = open(F, 'rb').read(); ev('launch_file', {'sha256': hashlib.sha256(b).hexdigest(), 'size': len(b), 'mode': oct(os.stat(F).st_mode & 0o7777)})
# R5: the one new claude, within 60 s; the window not open within 30 s is recorded
new = []
while time.time() - t_launch < 30:
    new = sorted(set(int(x) for x in run(['pgrep', '-f', 'plugin-dir']).split()) - before)
    if new: break
    time.sleep(0.5)
ev('new_plugin_dir_pids', new)
time.sleep(3)
new = sorted(set(int(x) for x in run(['pgrep', '-f', 'plugin-dir']).split()) - before)
ev('new_plugin_dir_pids_after_3s', new)
ev('new_claude_named_pids', sorted(set(int(x) for x in run(['pgrep', '-x', 'claude']).split()) - before))
if len(new) >= 1:
    pid = new[0]
    ev('args', run(['ps', '-ww', '-o', 'args=', '-p', str(pid)]).strip())
    ev('cwd', [l[1:] for l in run(['lsof', '-a', '-p', str(pid), '-d', 'cwd', '-Fn']).splitlines() if l.startswith('n')])
    plain = run(['ps', '-ww', '-o', 'command=', '-p', str(pid)]).rstrip('\n')
    withenv = run(['ps', '-wwE', '-o', 'command=', '-p', str(pid)]).rstrip('\n')
    rest = withenv[len(plain):] if withenv.startswith(plain) else withenv
    names = sorted(set(m.group(1) for m in re.finditer(r'(?:^| )([A-Za-z_][A-Za-z0-9_]*)=', rest)))
    del withenv, rest  # values are never written
    listed = [n for n in names if n in ('CLAUDE_CONFIG_DIR', 'CLAUDECODE', 'CLAUDE_CODE_ENTRYPOINT') or n.startswith('ANTHROPIC_')]
    ev('variable_names', names); ev('listed_names_present', listed)
    chain = []; p = pid
    for _ in range(12):
        line = run(['ps', '-o', 'pid=,ppid=,comm=', '-p', str(p)]).strip()
        if not line: break
        a, b2, c = line.split(None, 2); chain.append([int(a), int(b2), c])
        if 'Terminal' in c or int(b2) <= 1: break
        p = int(b2)
    ev('parent_chain', chain)
    # R6: SIGTERM once, at most 60 s after LAUNCH NOW (here: about 20 s after the window appeared)
    time.sleep(max(0, min(20 - (time.time() - t_launch), 40)))
    assert time.time() - t_launch < 60
    os.kill(pid, signal.SIGTERM); ev('sigterm_sent', pid)
    t = time.time()
    while time.time() - t < 10 and run(['ps', '-o', 'pid=', '-p', str(pid)]).strip(): time.sleep(0.2)
    ev('gone_after_secs', None if run(['ps', '-o', 'pid=', '-p', str(pid)]).strip() else round(time.time() - t, 2))
    open(L + '/stop', 'w').write('stop')  # QA-LAUNCH-3: let the harness Quit its Service now
    ev('plugin_dir_pids_left', sorted(set(int(x) for x in run(['pgrep', '-f', 'plugin-dir']).split()) - before))
json.dump(out, open(L + '/r_observe.json', 'w'), indent=1)

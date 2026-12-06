# (A) gate-folder coverage. python3 -I coverage.py main|control <home> <ws>
import json, os, subprocess, sys, secrets, time
Q = '/private/tmp/qa-sv-4d3cea'
mode, home, ws = sys.argv[1], sys.argv[2], sys.argv[3]
C = home + '/Library/Application Support/CoAgent'; D = C + '/data'; P = C + '/plugin'; L = C + '/launch'
env = {'PATH': '/usr/bin:/bin', 'HOME': home}
def ev(path):
    s = secrets.token_hex(8)
    return {"session_id": s, "transcript_path": ws + '/' + s + '.jsonl', "cwd": ws,
            "prompt_id": secrets.token_hex(8), "permission_mode": "default", "effort": {"level": "medium"},
            "hook_event_name": "PreToolUse", "tool_name": "Write",
            "tool_input": {"file_path": path, "content": "x"}, "tool_use_id": "toolu_" + secrets.token_hex(12)}
def ask(data, n, path):
    line = json.dumps({"v": 1, "id": n, "cmd": "gate", "args": {"event": ev(path)}})
    o = subprocess.run([Q + '/tr/debug/coagentd', 'ctl', '--data-dir', data, line], env=env, capture_output=True, text=True, timeout=30)
    return o.returncode, o.stdout.strip()
def table(data, paths, tag):
    for n, p in enumerate(paths, 1):
        rc, out = ask(data, n, p)
        try:
            r = json.loads(out); res = r.get('result', r.get('error'))
        except Exception:
            res = out
        txt = json.dumps(res, ensure_ascii=False)
        named = 'gate configuration directory' in txt
        print(f'COVER {tag} {n:02d} exit={rc} gatedir_reason={named} path={p} -> {txt[:400]}', flush=True)
print('COVER exists: plugin', os.path.isdir(P), 'launch', os.path.isdir(L))
if mode == 'main':
    table(D, [P + '/hooks/hooks.json', P + '/.mcp.json', L + '/start-claude.command', C + '/settings.json',
              C + '/relay/relay.id', C + '/service/daemon.json', D + '/x', Q + '/sb/coagentd', Q + '/sb/coagent-hook',
              ws + '/ok.txt', home + '/Library/Application Support/CoAgentX/f'], 'main')
else:
    err = open(Q + '/s/a1/control.err', 'w')
    args = [Q + '/tr/debug/coagentd', '--data-dir', D, '--gate', '--workspace', ws, '--audit', '--idle-exit-secs', 'never']
    print('COVER control argv', args[1:])
    p = subprocess.Popen(args, env=env, cwd='/', stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=err)
    for _ in range(150):
        rc, out = subprocess.run([Q + '/tr/debug/coagentd', 'ctl', '--data-dir', D, '{"v":1,"id":1,"cmd":"status"}'], env=env, capture_output=True, text=True).returncode, ''
        if rc == 0: break
        time.sleep(0.1)
    table(D, [L + '/start-claude.command', D + '/x'], 'control')
    subprocess.run([Q + '/tr/debug/coagentd', 'ctl', '--data-dir', D, '{"v":1,"id":9,"cmd":"shutdown"}'], env=env, capture_output=True)
    try: p.wait(15)
    except subprocess.TimeoutExpired: p.terminate(); p.wait()
    print('COVER control daemon exit', p.returncode)

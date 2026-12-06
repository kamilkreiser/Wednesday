# Item 1 steps 0-5 of the lane brief, repeated once. python3 -I item1.py
import json, os, socket, subprocess, time, collections
import sys
Q = '/private/tmp/qa-s2-f3efdf'; K = sys.argv[1]; M = Q + '/m' + K; BIN = Q + '/tr/debug'
ENV = {'PATH': '/usr/bin:/bin', 'HOME': M + '/home'}
R = open(Q + f'/logs/step5_{K}.txt', 'a')
def log(s):
    line = f'{time.strftime("%H:%M:%S")} {s}'; print(line, flush=True); R.write(line + '\n'); R.flush()
def run(cmd, timeout=30):
    t0 = time.time(); p = subprocess.run(cmd, env=ENV, capture_output=True, text=True, timeout=timeout)
    return p.returncode, p.stdout.strip(), time.time() - t0
def ctl(d, obj):
    rc, out, dt = run([BIN + '/coagentd', 'ctl', '--data-dir', d, json.dumps(obj)])
    return rc, out, dt
def short(out):
    try:
        r = json.loads(out)
        if r.get('ok') and isinstance(r.get('result'), dict):
            res = dict(r['result'])
            for k in ('line', 'link'):
                if k in res: res[k] = '<line>'
            return json.dumps({'ok': True, 'result': res})[:300]
        return out[:300]
    except Exception: return out[:300]
def lsof(P): rc, out, _ = run(['/usr/sbin/lsof', '-nP', f'-iTCP:{P}']); return rc, out
def relay(P, tag):
    out = open(f'{M}/{tag}.out', 'w'); err = open(f'{M}/{tag}.err', 'w')
    p = subprocess.Popen([BIN + '/coagent', 'relay', '--listen', f'127.0.0.1:{P}', '--allow-non-loopback', '--status-secs', '0', '--identity-file', M + '/r/relay.id'], env=ENV, stdout=out, stderr=err, cwd='/')
    t0 = time.time(); U = F = None
    while time.time() - t0 < 10:
        t = open(f'{M}/{tag}.out').read()
        for l in t.splitlines():
            if l.startswith('url: '): U = l[5:].strip()
            if l.startswith('fingerprint: '): F = l[13:].strip()
        if U and F: break
        time.sleep(0.05)
    log(f'$ coagent relay --listen 127.0.0.1:{P} --allow-non-loopback --status-secs 0 --identity-file M/r/relay.id > M/{tag}.out  -> pid {p.pid}; banner in {time.time()-t0:.2f}s; url={U} fingerprint={F}')
    return p, U, F
def stop_relay(p, tag):
    p.terminate(); rc = p.wait(15)
    log(f'$ kill -TERM {p.pid} -> exit {rc}; "coagent relay: stopped" in stdout: {"coagent relay: stopped" in open(f"{M}/{tag}.out").read()}')
def daemon(d, extra, errname):
    e = open(f'{M}/{errname}', 'a')
    p = subprocess.Popen([BIN + '/coagentd', '--data-dir', d] + extra, env=ENV, stdout=subprocess.DEVNULL, stderr=e, cwd='/')
    t0 = time.time()
    while time.time() - t0 < 15:
        rc, out, _ = ctl(d, {"v": 1, "id": 1, "cmd": "status"})
        if rc == 0: break
        time.sleep(0.05)
    log(f'  daemon pid {p.pid}: first status ok after {time.time()-t0:.2f}s (rc {rc})')
    return p
def poll(d, secs, pid, tag):
    ok = 0; slow = 0; ps = []
    for i in range(secs):
        t0 = time.time(); rc, out, dt = ctl(d, {"v": 1, "id": 1, "cmd": "status"})
        if rc == 0 and dt < 5: ok += 1
        slow = max(slow, dt)
        if i in (0, secs // 2, secs - 1) and secs >= 30:
            ps.append(run(['/bin/ps', '-o', '%cpu=,rss=', '-p', str(pid)])[1])
        time.sleep(max(0, 1 - (time.time() - t0)))
    log(f'  [{tag}] status once a second for {secs}s: {ok} of {secs} ok within 5s; slowest {slow:.3f}s; ps %cpu,rss {ps}')
def repeats(path):
    lines = open(path).read().splitlines(); c = collections.Counter(lines)
    return len(lines), {k: v for k, v in c.items() if v > 1}
def sess(d):
    rc, out, _ = ctl(d, {"v": 1, "id": 1, "cmd": "status"})
    try: s = json.loads(out)['result']['session']; return (s.get('connected'), s.get('ended')) if s else None
    except Exception: return out[:100]
log(f'## repeat {K}: step 0 (M = {M})')
for x in ['', '/home', '/ws', '/p', '/r']: os.mkdir(M + x, 0o700)
s = socket.socket(); s.bind(('127.0.0.1', 0)); P = s.getsockname()[1]; s.close()
log(f'P={P}; lsof -iTCP:{P} -> {lsof(P)}')
r0, U, F = relay(P, 'r0'); stop_relay(r0, 'r0'); log(f'lsof -iTCP:{P} -> {lsof(P)}')
DF = ['--gate', '--workspace', M + '/ws', '--gate-dir', M + '/p', '--gate-dir', BIN, '--audit', '--idle-exit-secs', 'never', '--relay-url', U, '--relay-pin', F]
log('## step 5: a session on record, relay down (first check item1.py:89-111; one change: separate first-connected times, bound 300 s)')
j = daemon(M + '/j', ['--idle-exit-secs', 'never'], 'j.err')
d = daemon(M + '/d', DF, 'd.err')
r2, U2, F2 = relay(P, 'r2')
rc, out, dt = ctl(M + '/d', {"v": 1, "id": 10, "cmd": "invite"}); line = json.loads(out)['result']['line']; log(f'$ ctl invite on M/d -> exit {rc} (line present: {bool(line)})')
jp = subprocess.Popen([BIN + '/coagentd', 'ctl', '--data-dir', M + '/j', json.dumps({"v": 1, "id": 11, "cmd": "join", "args": {"blob": line}})], env=ENV, stdout=subprocess.PIPE, text=True)
t0 = time.time()
while time.time() - t0 < 60:
    a, b = sess(M + '/d'), sess(M + '/j')
    if isinstance(a, tuple) and isinstance(b, tuple) and a[0] and b[0]: break
    time.sleep(0.2)
jo = jp.communicate(timeout=30)[0]
log(f'  both connected: d={sess(M + "/d")} j={sess(M + "/j")} after {time.time()-t0:.1f}s; join ok={json.loads(jo).get("ok")}')
td = time.time()
stop_relay(r2, 'r2')
rc, out, dt = ctl(M + '/d', {"v": 1, "id": 12, "cmd": "shutdown"}); log(f'$ shutdown on M/d -> {short(out)}; exit {d.wait(10)}')
d = daemon(M + '/d', DF, 'd.err'); log(f'  after restart: d session (connected, ended) = {sess(M + "/d")}')
poll(M + '/d', 60, d.pid, 'step5-relay-down'); log(f'  after 60s: d session = {sess(M + "/d")}')
r3, U3, F3 = relay(P, 'r3'); t0 = time.time()
log(f'  RELAY DOWN for {t0 - td:.1f}s (relay stop to relay banner)')
fd = fj = None
while time.time() - t0 < 300 and (fd is None or fj is None):
    a, b = sess(M + '/d'), sess(M + '/j')
    now = time.time() - t0
    if fd is None and isinstance(a, tuple) and a[0] is True and not a[1]: fd = now
    if fj is None and isinstance(b, tuple) and b[0] is True and not b[1]: fj = now
    time.sleep(0.2)
fmt = lambda x: f'{x:.1f}' if x is not None else '>300'
log(f'  RESULT repeat {K}: M/d connected after {fmt(fd)} s; M/j connected after {fmt(fj)} s (from the relay banner)')
for x in ('d', 'j'):
    rc, out, _ = ctl(M + '/' + x, {"v": 1, "id": 20, "cmd": "end"}); log(f'$ end on M/{x} -> {short(out)}')
for x, p in (('d', d), ('j', j)):
    rc, out, _ = ctl(M + '/' + x, {"v": 1, "id": 21, "cmd": "shutdown"}); log(f'$ shutdown on M/{x} -> {short(out)}; exit {p.wait(10)}')
stop_relay(r3, 'r3')
log(f'pgrep -fl {M}/ -> {subprocess.run(["/usr/bin/pgrep","-fl",M+"/"],capture_output=True,text=True).stdout.strip() or "(none)"}')
log(f'M/d.err: lines, repeated: {repeats(M + "/d.err")}; reconnecting lines: {open(M + "/d.err").read().count("reconnecting")}')

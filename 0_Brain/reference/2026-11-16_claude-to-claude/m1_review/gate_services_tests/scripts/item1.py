# Item 1 steps 0-5 of the lane brief, repeated once. python3 -I item1.py
import json, os, socket, subprocess, time, collections
Q = '/private/tmp/qa-sv-4d3cea'; M = Q + '/m'; BIN = Q + '/tr/debug'
ENV = {'PATH': '/usr/bin:/bin', 'HOME': M + '/home'}
R = open(Q + '/logs/item1_record.txt', 'a')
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
log('## step 0')
for x in ['', '/home', '/ws', '/p', '/r']: os.mkdir(M + x, 0o700)
s = socket.socket(); s.bind(('127.0.0.1', 0)); P = s.getsockname()[1]; s.close()
log(f'P={P}; lsof -iTCP:{P} -> {lsof(P)}')
r0, U, F = relay(P, 'r0'); stop_relay(r0, 'r0'); log(f'lsof -iTCP:{P} -> {lsof(P)}')
log('## step 1: relay down, daemon up')
DF = ['--gate', '--workspace', M + '/ws', '--gate-dir', M + '/p', '--gate-dir', BIN, '--audit', '--idle-exit-secs', 'never', '--relay-url', U, '--relay-pin', F]
d = daemon(M + '/d', DF, 'd.err')
rc, out, dt = ctl(M + '/d', {"v": 1, "id": 1, "cmd": "status"}); log(f'$ ctl status -> exit {rc} in {dt:.3f}s: {short(out)}')
poll(M + '/d', 60, d.pid, 'step1'); log(f'  M/d.err lines, repeated: {repeats(M + "/d.err")}')
log('## step 2')
rc, out, dt = ctl(M + '/d', {"v": 1, "id": 2, "cmd": "invite"}); log(f'$ ctl invite -> exit {rc} in {dt:.3f}s: {short(out)}')
rc, out, dt = ctl(M + '/d', {"v": 1, "id": 1, "cmd": "status"}); log(f'$ ctl status -> exit {rc} in {dt:.3f}s')
log('## step 3: relay up again, same identity, same port')
r1, U1, F1 = relay(P, 'r1'); log(f'  fingerprint equals F: {F1 == F}; url equals U: {U1 == U}')
rc, out, dt = ctl(M + '/d', {"v": 1, "id": 3, "cmd": "invite"}); log(f'$ ctl invite -> exit {rc} in {dt:.3f}s: {short(out)}')
rc, out, dt = ctl(M + '/d', {"v": 1, "id": 3, "cmd": "end"}); log(f'$ ctl end -> exit {rc} in {dt:.3f}s: {short(out)}')
log('## step 4: relay down again')
stop_relay(r1, 'r1'); poll(M + '/d', 10, d.pid, 'step4')
rc, out, dt = ctl(M + '/d', {"v": 1, "id": 4, "cmd": "invite"}); log(f'$ ctl invite -> exit {rc} in {dt:.3f}s: {short(out)}')
t0 = time.time(); rc, out, dt = ctl(M + '/d', {"v": 1, "id": 4, "cmd": "shutdown"}); ex = d.wait(5); log(f'$ ctl shutdown -> {short(out)}; daemon exit {ex} {time.time()-t0:.2f}s after')
log('## step 5: a session on record, relay down')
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
log(f'  both connected: d={sess(M + "/d")} j={sess(M + "/j")} after {time.time()-t0:.1f}s; join ok={json.loads(jo).get("ok")} keys={sorted(json.loads(jo).get("result", {}).keys())}')
stop_relay(r2, 'r2')
rc, out, dt = ctl(M + '/d', {"v": 1, "id": 12, "cmd": "shutdown"}); log(f'$ shutdown on M/d -> {short(out)}; exit {d.wait(10)}')
d = daemon(M + '/d', DF, 'd.err'); log(f'  after restart: d session (connected, ended) = {sess(M + "/d")}')
poll(M + '/d', 60, d.pid, 'step5-relay-down'); log(f'  after 60s: d session = {sess(M + "/d")}')
r3, U3, F3 = relay(P, 'r3'); t0 = time.time()
while time.time() - t0 < 60:
    a, b = sess(M + '/d'), sess(M + '/j')
    if isinstance(a, tuple) and isinstance(b, tuple) and a[0] and b[0]: break
    time.sleep(0.2)
log(f'  relay up again: d={sess(M + "/d")} j={sess(M + "/j")} after {time.time()-t0:.1f}s')
for x in ('d', 'j'):
    rc, out, _ = ctl(M + '/' + x, {"v": 1, "id": 20, "cmd": "end"}); log(f'$ end on M/{x} -> {short(out)}')
for x, p in (('d', d), ('j', j)):
    rc, out, _ = ctl(M + '/' + x, {"v": 1, "id": 21, "cmd": "shutdown"}); log(f'$ shutdown on M/{x} -> {short(out)}; exit {p.wait(10)}')
stop_relay(r3, 'r3')
log(f'pgrep -fl qa-sv-4d3cea/m/ -> {subprocess.run(["/usr/bin/pgrep","-fl",Q+"/m/"],capture_output=True,text=True).stdout.strip() or "(none)"}')
log(f'M/d.err (whole run): lines, repeated: {repeats(M + "/d.err")}')

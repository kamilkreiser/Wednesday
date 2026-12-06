"""QA-APP-FIX cell (A): relay + scenario orchestrator (check seat's own tool).
usage: python3 -B relay_run.py <scenario: s1|s3|s4|s5|s6> <name> [--only-s1] [--driver-target <dir> --driver-tree <dir>]
Everything it makes is under /private/tmp/qa-af-4ae4e3/x/<name>/.
The relay forwards ONE request line and ONE answer line per connection, unchanged except the
`start` string when REWRITE-START is on; it never changes lines/next/last/dropped/more."""
import asyncio, json, os, re, secrets, signal, subprocess, sys, time

Q = '/private/tmp/qa-af-4ae4e3'
TR = f'{Q}/tr/debug'
T0 = time.time()
def now(): return round(time.time() - T0, 4)

scen = sys.argv[1]; name = sys.argv[2]
only_s1 = '--only-s1' in sys.argv
def arg(k, d):
    return sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
DTGT = arg('--driver-target', f'{Q}/thw'); DTREE = arg('--driver-tree', f'{Q}/hw')
X = f'{Q}/x/{name}'
os.makedirs(X)  # must be new
for d in ['rw/ipc', 'rv/ipc', 'ws', 'home', 'tmp']:
    os.makedirs(f'{X}/{d}', mode=0o700)
os.chmod(f'{X}/rw', 0o700); os.chmod(f'{X}/rv', 0o700)
WS = os.path.realpath(f'{X}/ws')
G = f'{X}/g'; GSOCK = f'{G}/ipc/daemon.sock'
SOCKS = {'rw': f'{X}/rw/ipc/daemon.sock', 'rv': f'{X}/rv/ipc/daemon.sock'}
REC = open(f'{X}/relay.jsonl', 'w')
LOG = open(f'{X}/orchestrator.log', 'w')
def log(*a):
    s = f'[{now():9.3f}] ' + ' '.join(str(x) for x in a)
    print(s, flush=True); LOG.write(s + '\n'); LOG.flush()
def rec(**k):
    k['t'] = now(); REC.write(json.dumps(k) + '\n'); REC.flush()

class State:
    hold_all = False
    hold_from = None          # k: hold from the k-th request of each socket
    release = None            # asyncio.Event
    held = {'rw': 0, 'rv': 0} # currently held per socket
    held_log = []             # (sock, conn, seconds held)
    count = {'rw': 0, 'rv': 0}
    rewrite = None            # None or new start string
    quiet = {'rw': 0, 'rv': 0}
    starts_seen = set(); starts_raw = set()
    conn = 0
    ans_since = {'rw': 0, 'rv': 0}
S = State()
START_RE = re.compile(rb'"start":"([^"\\]*)"')

async def handle(sock, reader, writer):
    S.conn += 1; cid = S.conn
    S.count[sock] += 1; k = S.count[sock]
    t_acc = time.time()
    req = await reader.readline()
    rec(kind='req', sock=sock, conn=cid, k=k, line=req.decode('utf-8', 'replace'))
    if S.hold_all or (S.hold_from is not None and k >= S.hold_from):
        S.held[sock] += 1
        rel = S.release
        log(f'HOLD {sock} conn {cid} (request {k} of {sock})')
        await rel.wait()
        S.held[sock] -= 1
        h = round(time.time() - t_acc, 3)
        S.held_log.append((sock, cid, h)); rec(kind='held', sock=sock, conn=cid, seconds=h)
    try:
        r, w = await asyncio.open_unix_connection(GSOCK, limit=64 * 1024 * 1024)
        w.write(req); await w.drain()
        ans = await r.readline()
        w.close()
    except Exception as e:
        log(f'!! relay could not reach the daemon for {sock} conn {cid}: {e!r}')
        rec(kind='relay_error', sock=sock, conn=cid, error=repr(e))
        writer.close(); return
    raw = ans
    ms = START_RE.findall(ans)
    if ms: S.starts_raw.add(ms[-1].decode())
    if S.rewrite is not None:
        if len(ms) != 1:
            log(f'!! rewrite: {len(ms)} start matches in answer; VOID'); rec(kind='void', why='start matches', n=len(ms))
        else:
            ans = START_RE.sub(b'"start":"' + S.rewrite.encode() + b'"', ans, count=1)
            j0, j1 = json.loads(raw), json.loads(ans)
            j0['result'].pop('start', None); j1['result'].pop('start', None)
            assert j0 == j1, 'rewrite changed more than start'
    try:
        j = json.loads(ans); res = j.get('result') or {}
    except Exception:
        res = {}
    if 'start' in res: S.starts_seen.add(res['start'])
    try:
        after = json.loads(req)['args']['after']
    except Exception:
        after = None
    q = (res.get('lines') == [] and res.get('more') is False and after is not None and after == res.get('last'))
    S.quiet[sock] = S.quiet[sock] + 1 if q else 0
    S.ans_since[sock] += 1
    rec(kind='ans', sock=sock, conn=cid, line=ans.decode('utf-8', 'replace'), rewritten=(ans != raw),
        raw_start=(ms[-1].decode() if ms else None))
    writer.write(ans); await writer.drain(); writer.close()

async def ctl(line):
    p = await asyncio.create_subprocess_exec(f'{TR}/coagentd', 'ctl', '--data-dir', G, line,
        env={'PATH': '/usr/bin:/bin'}, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    o, e = await p.communicate()
    try: return json.loads(o)
    except Exception: return {'_raw': o.decode(errors='replace'), '_err': e.decode(errors='replace')}

class Daemon:
    n = 0
    def __init__(self): self.p = None
    async def start(self):
        Daemon.n += 1
        self.err = open(f'{X}/g.{Daemon.n}.stderr', 'wb')
        self.p = subprocess.Popen([f'{TR}/coagentd', '--data-dir', G, '--coagent', f'{TR}/coagent',
            '--idle-exit-secs', '300', '--gate', '--workspace', WS],
            env={'PATH': '/usr/bin:/bin', 'HOME': f'{X}/home', 'TMPDIR': f'{X}/tmp'},
            stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=self.err)
        t = time.time()
        while time.time() - t < 15:
            r = await ctl('{"v":1,"id":1,"cmd":"status"}')
            if 'ok' in r: break
            await asyncio.sleep(0.05)
        else: raise SystemExit('daemon did not answer')
        log(f'daemon {Daemon.n} pid {self.p.pid} answers after {time.time()-t:.2f}s')
    async def stop(self):
        self.p.send_signal(signal.SIGTERM); t = time.time()
        while self.p.poll() is None:
            if time.time() - t > 15: raise SystemExit('daemon did not stop')
            await asyncio.sleep(0.02)
        log(f'daemon {Daemon.n} exited code {self.p.returncode} after {time.time()-t:.2f}s')

EV = 0
async def events(n):
    global EV
    t = time.time()
    for _ in range(n):
        EV += 1
        line = json.dumps({"v": 1, "id": EV, "cmd": "gate", "args": {"event": {
            "hook_event_name": "PreToolUse", "session_id": "qa-s1", "tool_name": "Write"}}}, separators=(',', ':'))
        r = await ctl(line)
        if r.get('ok') is not True: raise SystemExit(f'gate event failed: {r}')
    log(f'{n} gate events in {time.time()-t:.2f}s (total {EV})')

async def wait_until(what, f, limit=60):
    t = time.time()
    while not f():
        if time.time() - t > limit: raise SystemExit(f'timeout: {what}')
        await asyncio.sleep(0.02)

async def wait_quiet(n=2):
    S.quiet = {'rw': 0, 'rv': 0}
    if '--soft' in sys.argv:  # F-1 driver run only: a mutant may never catch up; give it 8 s, then go on
        try:
            await wait_until('both consumers caught up', lambda: S.quiet['rw'] >= n and S.quiet['rv'] >= n, 8)
        except SystemExit as e:
            log(f'SOFT: {e}; going on after 8 s (quiet rw={S.quiet["rw"]} rv={S.quiet["rv"]})')
        return
    await wait_until('both consumers caught up', lambda: S.quiet['rw'] >= n and S.quiet['rv'] >= n, 120)
    log(f'caught up: requests rw={S.count["rw"]} rv={S.count["rv"]}')

def counts():
    w = sum(1 for l in open(f'{X}/window.jsonl') if '"type":"row"' in l) if os.path.exists(f'{X}/window.jsonl') else 0
    v = sum(1 for _ in open(f'{X}/watch.out'))
    return {'window_rows': w, 'watch_lines': v}

async def hold_restart(d, nev, rewrite_after=None):
    S.release = asyncio.Event(); S.hold_all = True
    log('HOLD on')
    await wait_until('both sockets held', lambda: S.held['rw'] >= 1 and S.held['rv'] >= 1, 10)
    th = time.time()
    await d.stop(); await d.start()
    if rewrite_after is not None:
        S.rewrite = rewrite_after; log(f'REWRITE-START -> {rewrite_after}')
    if nev: await events(nev)
    S.hold_all = False; S.hold_from = None; S.release.set()
    log(f'released ({time.time()-th:.2f}s after both held)')

async def main():
    srv = []
    for s, p in SOCKS.items():
        srv.append(await asyncio.start_unix_server(lambda r, w, s=s: handle(s, r, w), path=p))
    log(f'relay listening: {SOCKS}')
    S.release = asyncio.Event()
    d = Daemon(); snaps = {}
    if scen == 's5': S.rewrite = 't18f0000000a'; log('REWRITE-START -> t18f0000000a (from the start)')
    await d.start()
    pre = {'s1': 5, 's3': 7, 's4': 150, 's5': 5, 's6': 1010}[scen]
    await events(pre)
    if scen == 's4': S.hold_from = 2; S.release = asyncio.Event(); log('HOLD from the 2nd request of each socket')
    # consumers
    wout = open(f'{X}/watch.out', 'wb'); werr = open(f'{X}/watch.err', 'wb')
    watcher = subprocess.Popen([f'{TR}/coagentd', 'watch', '--data-dir', f'{X}/rv'], env={'PATH': '/usr/bin:/bin'},
                               stdin=subprocess.DEVNULL, stdout=wout, stderr=werr)
    denv = dict(os.environ, COAGENT_TOOLS=f'{Q}/tools', RUSTUP_TOOLCHAIN='1.100.0', TMPDIR=f'{Q}/tools/tmp',
                CARGO_TARGET_DIR=DTGT, QA_AF_DIR=f'{X}/rw', QA_AF_REC=f'{X}/window.jsonl', QA_AF_STOP=f'{X}/STOP',
                CARGO_HOME=f'{Q}/tools/cargo', RUSTUP_HOME=f'{Q}/tools/rustup',
                PATH=f'{Q}/tools/cargo/bin:/usr/bin:/bin')
    dout = open(f'{X}/window.stdout', 'wb')
    driver = subprocess.Popen(['cargo', 'test', '--manifest-path', f'{DTREE}/apps/desktop/Cargo.toml', '--locked',
                               '--test', 'qa_af_window', '--', '--test-threads=1', '--nocapture'],
                              cwd=DTREE, env=denv, stdin=subprocess.DEVNULL, stdout=dout, stderr=subprocess.STDOUT)
    log(f'watcher pid {watcher.pid}, driver pid {driver.pid}')
    if scen == 's4':
        await wait_until('both sockets held at their 2nd request', lambda: S.held['rw'] >= 1 and S.held['rv'] >= 1, 60)
        th = time.time(); await d.stop(); await d.start(); await events(3)
        S.hold_from = None; S.release.set(); log(f'released ({time.time()-th:.2f}s after both held)')
        await wait_quiet()
    else:
        await wait_quiet()
        if scen == 's1':
            await hold_restart(d, 2); await wait_quiet(); snaps['S1'] = counts(); log('snapshot S1', snaps['S1'])
            if not only_s1:
                await hold_restart(d, 6); await wait_quiet(); snaps['S2'] = counts(); log('snapshot S2', snaps['S2'])
        elif scen == 's3':
            new = secrets.token_hex(16)
            S.release = asyncio.Event(); S.hold_all = True; log('HOLD on')
            await wait_until('both sockets held', lambda: S.held['rw'] >= 1 and S.held['rv'] >= 1, 10)
            th = time.time(); S.rewrite = new; log(f'REWRITE-START -> {new} (no restart)')
            S.hold_all = False; S.release.set(); log(f'released ({time.time()-th:.2f}s after both held)')
            await wait_quiet()
        elif scen == 's5':
            await hold_restart(d, 6, rewrite_after='t18f0000000b'); await wait_quiet()
    snaps['end'] = counts()
    # stop consumers first (no STOPPED line expected), then the daemon
    open(f'{X}/STOP', 'w').close()
    watcher.send_signal(signal.SIGTERM)
    try: driver.wait(timeout=20)
    except subprocess.TimeoutExpired: log('!! driver did not stop'); driver.kill()
    watcher.wait(timeout=10)
    log(f'watcher exit {watcher.returncode}, driver exit {driver.returncode}')
    await d.stop()
    for s in srv: s.close()
    summ = {'scenario': scen, 'name': name, 'seconds': now(), 'requests': S.count, 'held': S.held_log,
            'max_held': max([h for _, _, h in S.held_log], default=0), 'starts_seen_by_consumers': sorted(S.starts_seen),
            'starts_from_daemons': sorted(S.starts_raw), 'snapshots': snaps, 'events': EV,
            'watcher_exit': watcher.returncode, 'driver_exit': driver.returncode}
    json.dump(summ, open(f'{X}/summary.json', 'w'), indent=1)
    log('summary', json.dumps(summ))

asyncio.run(main())

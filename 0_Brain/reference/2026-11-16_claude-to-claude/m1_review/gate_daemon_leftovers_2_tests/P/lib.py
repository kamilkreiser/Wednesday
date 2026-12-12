# QA-DAEMON-LEFTOVERS probe library (written by the check, from <lb>, docs/DAEMON.md §3 and the code at D/H).
# Drives coagentd/coagent binaries of ONE target (bin dir given), data folders short under Q/v/<tag>/<name>.
import json, os, re, signal, socket, subprocess, threading, time

Q = '/private/tmp/qdl2-58ef160'
ENVBASE = {'PATH': '/usr/bin:/bin'}


def now():
    return time.monotonic()


def alive(pid):
    r = subprocess.run(['/bin/kill', '-0', str(pid)], capture_output=True)
    return r.returncode == 0


def sig(pid, s):
    subprocess.run(['/bin/kill', s, str(pid)], capture_output=True)


def pstat(pid):
    r = subprocess.run(['/bin/ps', '-o', 'stat=', '-p', str(pid)], capture_output=True, text=True)
    return r.stdout.strip() or '-'


class Env:
    def __init__(self, bindir, tag):
        self.bindir = bindir
        self.root = os.path.join(Q, 'v', tag)
        os.makedirs(self.root, exist_ok=False)
        self.home = os.path.join(self.root, 'h')
        self.tmp = os.path.join(self.root, 't')
        os.makedirs(self.home)
        os.makedirs(self.tmp)
        self.daemons = []
        self.relays = []
        self.pids = set()  # every pid we learned (relay/guard) for cleanup

    def env(self):
        e = dict(ENVBASE)
        e['HOME'] = self.home
        e['TMPDIR'] = self.tmp
        return e

    def bin(self, n):
        return os.path.join(self.bindir, n)

    def daemon(self, name, extra=(), start=True):
        d = Daemon(self, name, list(extra))
        self.daemons.append(d)
        if start:
            d.start()
        return d

    def relay(self, port=0, idfile=None):
        r = Relay(self, port, idfile)
        self.relays.append(r)
        return r

    def cleanup(self):
        for d in self.daemons:
            d.kill()
        for r in self.relays:
            r.kill()
        for p in list(self.pids):
            if alive(p):
                sig(p, '-CONT')
                sig(p, '-KILL')


class Daemon:
    def __init__(self, env, name, extra):
        self.env, self.name, self.extra = env, name, extra
        self.dir = os.path.join(env.root, name)
        self.stderr = os.path.join(env.root, name + '.err')
        self.p = None

    def spawn(self):
        err = open(self.stderr, 'a')
        cmd = [self.env.bin('coagentd'), '--data-dir', self.dir]
        if '--appflags' in self.extra:
            extra = [x for x in self.extra if x != '--appflags']
        else:
            cmd += ['--coagent', self.env.bin('coagent')]
            extra = self.extra
        if '--idle-exit-secs' not in extra:
            cmd += ['--idle-exit-secs', '300']
        cmd += extra
        self.p = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=err,
                                  env=self.env.env(), cwd='/')
        err.close()
        return now()

    def start(self, timeout=20):
        t0 = self.spawn()
        while now() - t0 < timeout:
            try:
                line, v = self.ctl_raw({'v': 1, 'id': 1, 'cmd': 'status'}, timeout=5)
                if v and v.get('ok') is True:
                    return now() - t0
            except Exception:
                pass
            time.sleep(0.05)
        raise RuntimeError(f'daemon {self.name} IPC not ready in {timeout}s')

    def ctl_raw(self, req, timeout=60):
        line = req if isinstance(req, str) else json.dumps(req, separators=(',', ':'))
        r = subprocess.run([self.env.bin('coagentd'), 'ctl', '--data-dir', self.dir, line], capture_output=True,
                           env={}, timeout=timeout)
        out = r.stdout.decode('utf-8', 'replace').rstrip('\n')
        try:
            v = json.loads(out)
        except Exception:
            v = None
        return out, v

    def ctl(self, cmd, args=None, timeout=60):
        req = {'v': 1, 'id': 7, 'cmd': cmd}
        if args is not None:
            req['args'] = args
        return self.ctl_raw(req, timeout)

    def status(self):
        _, v = self.ctl('status')
        r = (v or {}).get('result') or {}
        rel = r.get('relay') or {}
        for k in ('relay_pid', 'guard_pid'):
            if isinstance(rel.get(k), int):
                self.env.pids.add(rel[k])
        return r

    def log(self):
        try:
            return open(self.stderr, errors='replace').read()
        except FileNotFoundError:
            return ''

    def kill(self):
        if self.p and self.p.poll() is None:
            self.p.kill()
            self.p.wait()

    def crash(self):
        self.kill()

    def term(self, timeout=15):
        t0 = now()
        self.p.send_signal(signal.SIGTERM)
        while self.p.poll() is None and now() - t0 < timeout:
            time.sleep(0.01)
        return now() - t0 if self.p.poll() is not None else None

    def wait_exit(self, t0, timeout=15):
        while self.p.poll() is None and now() - t0 < timeout:
            time.sleep(0.01)
        return now() - t0 if self.p.poll() is not None else None


class Relay:
    def __init__(self, env, port=0, idfile=None):
        self.env = env
        cmd = [env.bin('coagent'), 'relay', '--listen', f'127.0.0.1:{port}', '--status-secs', '0']
        if idfile:
            cmd += ['--identity-file', idfile]
        err = open(os.path.join(env.root, f'relay{len(env.relays)}.err'), 'a')
        self.p = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=err,
                                  env={'HOME': env.home}, cwd='/')
        err.close()
        self.url = self.pin = None
        t0 = now()
        while (self.url is None or self.pin is None) and now() - t0 < 10:
            l = self.p.stdout.readline().decode()
            if not l:
                break
            if l.startswith('url: '):
                self.url = l[5:].strip()
            elif l.startswith('fingerprint: '):
                self.pin = l[13:].strip()
        threading.Thread(target=lambda: [None for _ in iter(self.p.stdout.readline, b'')], daemon=True).start()

    def kill(self):
        if self.p.poll() is None:
            self.p.kill()
            self.p.wait()


def wait_until(f, timeout, step=0.1):
    t0 = now()
    while now() - t0 < timeout:
        try:
            if f():
                return now() - t0
        except Exception:
            pass
        time.sleep(step)
    return None


def connected(d):
    return ((d.status().get('session') or {}).get('connected')) is True


def pair(a, b, code=False):
    if code:
        _, inv = a.ctl('invite_code', {})
        r = inv['result']
        _, j = b.ctl('join_code', {'code': r['code'], 'relay_url': r['relay_url']})
    else:
        _, inv = a.ctl('invite', {})
        _, j = b.ctl('join', {'blob': inv['result']['line']})
    return inv, j


def key_paths(v, pre=''):
    out = []
    if isinstance(v, dict):
        for k, x in v.items():
            p = k if not pre else f'{pre}.{k}'
            out.append(p)
            out += key_paths(x, p)
    elif isinstance(v, list):
        for x in v:
            out += key_paths(x, pre + '[]')
    return out


def kp(v):
    return sorted(set(key_paths(v)))


def port_of(url):
    m = re.search(r':(\d+)(/|$)', url or '')
    return int(m.group(1)) if m else None


def aw_off_lists(path):
    src = open(path).read()
    def arr(name):
        m = re.search(r'const ' + name + r': \[&str; \d+\] = \[(.*?)\];', src, re.S)
        return re.findall(r'"([^"]+)"', m.group(1))
    return arr('BASE_IDLE'), arr('BASE_SESSION'), arr('BASE_CONVENER_RELAY')


def leftovers():
    r = subprocess.run(['/usr/bin/pgrep', '-fl', '/private/tmp/qdl2-58ef16[0]/v/'], capture_output=True, text=True)
    return [l for l in r.stdout.splitlines() if l.strip()]

"""QA-PAIR-CODE scenario harness (checker's own; lives in Q/src). Starts real programs, never `cd`s."""
import json, os, re, signal, socket, subprocess, threading, time, pathlib, hashlib

Q = '/private/tmp/qa-pc-6eef74'
BIN = os.environ.get('QA_BIN', f'{Q}/trh/release')
FWD = os.environ.get('QA_FWD_BIN', '')  # the qa_pc_fwd test binary
MAX_SOCK = 103
LONGEST = [0, '']


def free_port():
    s = socket.socket(); s.bind(('127.0.0.1', 0)); p = s.getsockname()[1]; s.close(); return p


class Scen:
    def __init__(self, name):
        self.name = name
        self.root = pathlib.Path(f'{Q}/s/{name}')
        self.root.mkdir(parents=True, exist_ok=False)
        (self.root / 'home').mkdir(); (self.root / 'tmp').mkdir()
        self.log = open(self.root / 'events.jsonl', 'a')
        self.procs = []
        self.daemons = {}
        self.relays = {}
        self.statuses = []  # (label, daemon, raw reply text)
        self.secrets = []   # code strings (kept only under Q)
        self.t0 = time.time()

    def ev(self, **kw):
        kw['t'] = round(time.time() - self.t0, 2)
        self.log.write(json.dumps(kw) + '\n'); self.log.flush()
        return kw

    def env(self):
        return {'PATH': '/usr/bin:/bin', 'HOME': str(self.root / 'home'), 'TMPDIR': str(self.root / 'tmp')}

    # ---- relays ----
    def relay(self, key, port=None, host='127.0.0.1'):
        port = port or free_port()
        out = open(self.root / f'relay_{key}.out', 'w')
        err = open(self.root / f'relay_{key}.stderr', 'w')
        p = subprocess.Popen([f'{BIN}/coagent', 'relay', '--listen', f'{host}:{port}'], stdout=subprocess.PIPE,
                             stderr=err, env=self.env(), cwd=str(self.root), text=True)
        self.procs.append(p)
        url = fp = None
        t = time.time()
        while time.time() - t < 15 and (url is None or fp is None):
            line = p.stdout.readline()
            if not line: break
            out.write(line); out.flush()
            if line.startswith('url: '): url = line[5:].strip()
            if line.startswith('fingerprint: '): fp = line[13:].strip()
        threading.Thread(target=lambda: [out.write(l) or out.flush() for l in p.stdout], daemon=True).start()
        assert url and fp, f'relay {key} did not print url/fingerprint'
        self.relays[key] = dict(url=url, fp=fp, hex=fp.split(':', 1)[1], proc=p, port=port)
        self.ev(ev='relay', key=key, url=url, fp=fp)
        return self.relays[key]

    def stop_proc(self, p, sig=signal.SIGTERM, wait=15):
        if p.poll() is None:
            p.send_signal(sig)
            try: p.wait(wait)
            except subprocess.TimeoutExpired: p.kill(); p.wait()
        return p.returncode

    # ---- daemons ----
    def daemon(self, key, extra=(), bindir=None):
        d = self.root / key
        sock = str(d / 'ipc' / 'daemon.sock')
        n = len(sock.encode())
        if n > MAX_SOCK: raise RuntimeError(f'socket path {n} > {MAX_SOCK}: {sock}')
        if n > LONGEST[0]: LONGEST[0], LONGEST[1] = n, sock
        bd = bindir or BIN
        err = open(self.root / f'{key}.stderr', 'ab')
        args = [f'{bd}/coagentd', '--data-dir', str(d), '--coagent', f'{bd}/coagent', '--idle-exit-secs', '900', *extra]
        p = subprocess.Popen(args, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=err, env=self.env(), cwd=str(self.root))
        self.procs.append(p)
        self.daemons[key] = dict(dir=d, proc=p, bindir=bd, args=args)
        t = time.time()
        while time.time() - t < 15:
            r = self.ctl_raw(key, {"v": 1, "id": 1, "cmd": "status"}, record=False)
            if r.get('ok') is True: break
            time.sleep(0.1)
        else:
            raise RuntimeError(f'daemon {key} not ready')
        self.ev(ev='daemon', key=key, args=[a for a in args[1:]], sock_len=n)
        return d

    def ctl_raw(self, key, obj, record=True, timeout=700, raw_line=None):
        d = self.daemons[key]
        line = raw_line if raw_line is not None else json.dumps(obj)
        r = subprocess.run([f'{d["bindir"]}/coagentd', 'ctl', '--data-dir', str(d['dir']), line], capture_output=True,
                           env={}, timeout=timeout, cwd=str(self.root))
        out = r.stdout.decode(errors='replace').strip()
        try: v = json.loads(out) if out else {}
        except Exception: v = {'_unparsed': out}
        if record:
            self.ev(ev='ctl', key=key, req=line if len(line) < 400 else line[:200] + f'...<{len(line)} bytes>', rc=r.returncode, reply=out, stderr=r.stderr.decode(errors='replace')[:300])
        return v

    def ctl(self, key, cmd, args=None, id=7, **kw):
        o = {"v": 1, "id": id, "cmd": cmd}
        if args is not None: o['args'] = args
        return self.ctl_raw(key, o, **kw)

    def status(self, key, label=''):
        r = self.ctl_raw(key, {"v": 1, "id": 9, "cmd": "status"})
        self.statuses.append((label, key, json.dumps(r)))
        return r.get('result', {})

    def bg(self, key, cmd, args):
        box = {}
        def run():
            box['reply'] = self.ctl(key, cmd, args, id=11)
            box['done'] = time.time()
        th = threading.Thread(target=run, daemon=True); th.start()
        box['thread'] = th
        return box

    def stop_daemon(self, key):
        rc = self.stop_proc(self.daemons[key]['proc'])
        self.ev(ev='daemon_stopped', key=key, rc=rc)
        return rc

    def listing(self, key):
        out = []
        for p in sorted(self.daemons[key]['dir'].rglob('*')):
            st = p.lstat()
            kind = 'dir' if p.is_dir() and not p.is_symlink() else ('link' if p.is_symlink() else ('sock' if p.is_socket() else 'file'))
            out.append((kind, oct(st.st_mode & 0o7777), str(p.relative_to(self.root)), st.st_size if kind == 'file' else None))
        self.ev(ev='listing', key=key, files=out)
        return out

    # ---- scans ----
    def word_needles(self, code):
        parts = code.split('-')
        words = parts[1:]
        forms = {}
        for w in words + ['-'.join(words)]:
            for v in {w, w.upper()}:
                forms[f'{v}'] = v.encode()
                forms[f'{v}/utf16le'] = v.encode('utf-16-le')
                forms[f'{v}/hex'] = v.encode().hex().encode()
        return forms

    def fp_needles(self, hexfp, label):
        h = hexfp.lower()
        u = h.upper()
        return {f'{label}/lower': h.encode(), f'{label}/upper': u.encode(),
                f'{label}/colon': ':'.join(u[i:i + 2] for i in range(0, 64, 2)).encode(),
                f'{label}/sha256:': ('sha256:' + h).encode()}

    def scan(self, needles, keys, extra_files=()):
        """needles: {label: bytes}. Searches every file under each daemon dir, each daemon's stderr,
        every status reply recorded so far. Returns {label: [where,...]}."""
        hits = {}
        targets = []
        for k in keys:
            d = self.daemons[k]['dir']
            if d.exists():
                targets += [p for p in d.rglob('*') if p.is_file() and not p.is_symlink()]
            targets.append(self.root / f'{k}.stderr')
        targets += [pathlib.Path(x) for x in extra_files]
        for p in targets:
            try: b = p.read_bytes()
            except Exception: continue
            low = b.lower()
            for lab, n in needles.items():
                if n in b or (n.lower() in low and not lab.endswith('hex')):
                    hits.setdefault(lab, []).append(str(p.relative_to(self.root)) if str(p).startswith(str(self.root)) else str(p))
        for (label, k, txt) in self.statuses:
            if k not in keys: continue
            b = txt.encode()
            for lab, n in needles.items():
                if n in b or n.lower() in b.lower():
                    hits.setdefault(lab, []).append(f'status[{k}:{label}]')
        return hits

    def finish(self):
        for p in self.procs:
            if p.poll() is None:
                self.stop_proc(p)
        self.ev(ev='finished', longest_socket=LONGEST)
        self.log.close()


class Listener:
    """L: a TCP listener on 127.0.0.1 that counts accepts and never answers TLS."""
    def __init__(self):
        self.s = socket.socket(); self.s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.s.bind(('127.0.0.1', 0)); self.s.listen(64); self.port = self.s.getsockname()[1]
        self.accepts = 0; self.conns = []; self.stop = False
        threading.Thread(target=self.loop, daemon=True).start()

    def loop(self):
        self.s.settimeout(0.2)
        while not self.stop:
            try:
                c, _ = self.s.accept(); self.accepts += 1; self.conns.append(c)
            except socket.timeout:
                continue
            except OSError:
                return

    def close(self):
        self.stop = True; time.sleep(0.3)
        for c in self.conns:
            try: c.close()
            except Exception: pass
        self.s.close()


class Tool:
    """The qa_pc_fwd test binary in one mode; env-driven."""
    def __init__(self, sc, key, mode, **env):
        self.sc = sc; self.key = key
        self.rec = sc.root / f'{key}.rec.jsonl'; self.ready = sc.root / f'{key}.ready'; self.stopf = sc.root / f'{key}.stop'
        e = dict(sc.env(), QA_MODE=mode, QA_REC=str(self.rec), QA_READY=str(self.ready), QA_STOP=str(self.stopf))
        e.update({k: str(v) for k, v in env.items()})
        err = open(sc.root / f'{key}.tool.out', 'w')
        self.p = subprocess.Popen([FWD, '--exact', 'qa_tool', '--nocapture', '--test-threads=1'], env=e, stdout=err, stderr=subprocess.STDOUT, cwd=str(sc.root))
        sc.procs.append(self.p)
        t = time.time()
        while not self.ready.exists() and time.time() - t < 20:
            if self.p.poll() is not None: break
            time.sleep(0.05)
        self.ready_text = self.ready.read_text() if self.ready.exists() else None
        sc.ev(ev='tool', key=key, mode=mode, ready=self.ready_text)

    def stop(self):
        self.stopf.write_text('stop')
        try: self.p.wait(15)
        except subprocess.TimeoutExpired: self.p.kill(); self.p.wait()

    def records(self):
        if not self.rec.exists(): return []
        return [json.loads(l) for l in self.rec.read_text().splitlines() if l.strip()]

#!/usr/bin/env python3
"""PAIR-CODE section 5: the differential harness (one file; copied cmp-silent beside each build).

Usage: python3 -B harness.py <bindir> <root> <out.json> <seed>

<bindir> holds `coagentd` and `coagent` (a release build). <root> is a fresh, short directory
(every data folder, HOME and TMPDIR live under it). It runs the closed corpus below against that
build and writes RAW records (replies, exit codes, stderr lines, data-folder files after stop) to
<out.json>; masking and comparing are compare.py's. The records hold secrets of throwaway
identities made under <root>: they stay under the scratch folder and are never printed.

Corpus (the brief's section 5):
  C-<mode>  every base command (14) and the unknown name, valid and invalid arguments, plus the raw
            protocol refusals, on a fresh daemon, for 4 modes: plain, gate, audit, gate+audit;
            ended by `shutdown` (its refusal first).
  A1        `invite_code` and `join_code`, valid and invalid, on their own daemon (class A1).
  P-full    a long-line pairing (`invite` / `join` exactly as today), a message each way, SIGTERM
            of both, restore of the line-paired session, a message, `shutdown` / SIGTERM.
  P-wrong   a long-line pairing with a wrong secret (one character of the blob's secret changed).
  P-end     a long-line pairing, then `end` on the convener.
"""
import base64
import json
import os
import random
import signal
import subprocess
import sys
import time

BIN, ROOT, OUT, SEED = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
rng = random.Random(SEED)
os.makedirs(ROOT, exist_ok=False)
RECORDS = {"seed": SEED, "root": ROOT, "scenarios": {}}


def env_for(scen):
    home = os.path.join(ROOT, scen, "home")
    tmp = os.path.join(ROOT, scen, "tmp")
    os.makedirs(home, exist_ok=True)
    os.makedirs(tmp, exist_ok=True)
    return {"PATH": "/usr/bin:/bin", "HOME": home, "TMPDIR": tmp}


class Daemon:
    def __init__(self, scen, name, extra):
        self.scen, self.name, self.extra = scen, name, extra
        self.dir = os.path.join(ROOT, scen, name)
        self.err_path = os.path.join(ROOT, scen, name + ".stderr")
        self.env = env_for(scen)
        self.proc = None
        self.exits = []

    def start(self):
        err = open(self.err_path, "ab")
        args = [os.path.join(BIN, "coagentd"), "--data-dir", self.dir,
                "--coagent", os.path.join(BIN, "coagent"), "--idle-exit-secs", "300"] + self.extra
        self.proc = subprocess.Popen(args, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                     stderr=err, env=self.env)
        err.close()
        t0 = time.time()
        while time.time() - t0 < 15:
            r = self.ctl_line(json.dumps({"v": 1, "id": 1, "cmd": "status"}), timeout=5)
            if r[0] == 0:
                return
            if self.proc.poll() is not None:
                raise SystemExit(f"{self.scen}/{self.name}: daemon exited at start")
            time.sleep(0.1)
        raise SystemExit(f"{self.scen}/{self.name}: IPC not ready")

    def ctl_line(self, line, timeout=60):
        p = subprocess.run([os.path.join(BIN, "coagentd"), "ctl", "--data-dir", self.dir, line],
                           capture_output=True, env=self.env, timeout=timeout)
        return p.returncode, p.stdout.decode("utf-8", "replace"), p.stderr.decode("utf-8", "replace")

    def ctl(self, cmd, args, timeout=60):
        req = {"v": 1, "id": 7, "cmd": cmd}
        if args is not ABSENT:
            req["args"] = args
        rc, out, _ = self.ctl_line(json.dumps(req), timeout)
        try:
            return rc, json.loads(out)
        except ValueError:
            return rc, None

    def wait_exit(self, timeout=20):
        try:
            code = self.proc.wait(timeout)
        except subprocess.TimeoutExpired:
            self.proc.kill()
            code = "KILLED-after-timeout"
        self.exits.append(code)
        return code

    def sigterm(self):
        self.proc.send_signal(signal.SIGTERM)
        return self.wait_exit()


ABSENT = object()


class Scenario:
    def __init__(self, name):
        self.name = name
        self.steps = []
        self.daemons = []
        os.makedirs(os.path.join(ROOT, name), exist_ok=True)

    def daemon(self, name, extra):
        d = Daemon(self.name, name, extra)
        d.start()
        self.daemons.append(d)
        return d

    def step(self, label, d, cmd, args=ABSENT, timeout=60):
        rc, out, err = d.ctl_line(self.req(cmd, args), timeout)
        self.steps.append({"label": label, "daemon": d.name, "req": self.req(cmd, args),
                           "rc": rc, "reply": out, "ctl_stderr": err})
        try:
            return json.loads(out)
        except ValueError:
            return None

    def raw(self, label, d, line):
        rc, out, err = d.ctl_line(line)
        self.steps.append({"label": label, "daemon": d.name, "req": line[:200] + ("…" if len(line) > 200 else ""),
                           "rc": rc, "reply": out, "ctl_stderr": err})

    @staticmethod
    def req(cmd, args):
        r = {"v": 1, "id": 7, "cmd": cmd}
        if args is not ABSENT:
            r["args"] = args
        return json.dumps(r)

    def note(self, label, value):
        self.steps.append({"label": label, "note": value})

    def snapshot(self, label):
        snap = {}
        for d in self.daemons:
            files = {}
            for dp, dns, fns in os.walk(d.dir):
                dns.sort()
                for fn in sorted(fns):
                    p = os.path.join(dp, fn)
                    rel = os.path.relpath(p, d.dir)
                    if os.path.islink(p) or not os.path.isfile(p):
                        files[rel] = {"kind": "not-a-file"}
                        continue
                    b = open(p, "rb").read()
                    try:
                        files[rel] = {"kind": "text", "text": b.decode("utf-8")}
                    except UnicodeDecodeError:
                        files[rel] = {"kind": "binary", "size": len(b)}
                for dn in dns:
                    files[os.path.relpath(os.path.join(dp, dn), d.dir) + "/"] = {"kind": "dir"}
            snap[d.name] = files
        self.steps.append({"label": label, "files": snap})

    def finish(self):
        RECORDS["scenarios"][self.name] = {
            "steps": self.steps,
            "exits": {d.name: d.exits for d in self.daemons},
            "stderr": {d.name: open(d.err_path, "rb").read().decode("utf-8", "replace").splitlines()
                       for d in self.daemons},
        }


def poll(d, pred, secs):
    t0 = time.time()
    while time.time() - t0 < secs:
        rc, v = d.ctl("status", ABSENT, timeout=10)
        if v is not None and pred(v.get("result") or {}):
            return True
        time.sleep(0.2)
    return False


# --- C-<mode>: every base command, valid and invalid -------------------------------------------
NOARG = ["status", "invite", "verify_start", "end"]
BAD = [{"x": 1}, [1], "s", 7, True]


def command_corpus(mode, extra):
    s = Scenario("C-" + mode)
    ws = os.path.join(ROOT, s.name, "ws")
    os.makedirs(ws, exist_ok=True)
    extra = [a if a != "<WS>" else ws for a in extra]
    d = s.daemon("d", extra)
    for c in NOARG:
        if c == "invite":
            continue  # valid `invite` is in the P-* scenarios (it starts a pairing)
        s.step(f"{c} valid (args absent)", d, c)
        s.step(f"{c} valid (args null)", d, c, None)
        s.step(f"{c} valid (args {{}})", d, c, {})
    for c in NOARG + ["shutdown"]:
        for i, b in enumerate(BAD):
            s.step(f"{c} invalid {i}", d, c, b)
    s.step("join valid shape, unreadable blob", d, "join", {"blob": "x" * rng.randint(1, 40)})
    s.step("join valid shape, too long", d, "join", {"blob": "a" * 5000})
    s.step("join line form, unreadable", d, "join", {"blob": "coagent join !!!"})
    for i, b in enumerate(BAD + [{}, {"blob": 5}, {"blob": "x", "y": 1}]):
        s.step(f"join invalid {i}", d, "join", b)
    text = "".join(rng.choice("abcdefghij ") for _ in range(rng.randint(1, 60)))
    s.step("send valid (no session)", d, "send", {"kind": "chat", "text": text})
    s.step("send valid request", d, "send", {"kind": "request", "text": text})
    s.step("send valid reply", d, "send", {"kind": "reply", "text": text, "re": "m1"})
    for i, b in enumerate(BAD + [{}, {"kind": "nope", "text": "t"}, {"kind": "chat"},
                                 {"kind": "chat", "text": "t", "audience": "x"},
                                 {"kind": "chat", "text": "x" * 70000}]):
        s.step(f"send invalid {i}", d, "send", b)
    s.step("inbox_read valid absent", d, "inbox_read")
    s.step("inbox_read valid call_id", d, "inbox_read", {"call_id": "toolu_1"})
    for i, b in enumerate(BAD + [{"call_id": 5}]):
        s.step(f"inbox_read invalid {i}", d, "inbox_read", b)
    s.step("inbox_ack valid", d, "inbox_ack", {"upto": 0})
    for i, b in enumerate(BAD + [{}, {"upto": -1}, {"upto": "1"}]):
        s.step(f"inbox_ack invalid {i}", d, "inbox_ack", b)
    s.step("wait valid 0", d, "wait", {"timeout_s": 0})
    s.step("wait valid 1 call_id", d, "wait", {"timeout_s": 1, "call_id": "toolu_2"})
    for i, b in enumerate(BAD + [{}, {"timeout_s": -1}]):
        s.step(f"wait invalid {i}", d, "wait", b)
    s.step("verify_confirm valid", d, "verify_confirm", {"words": ["a", "b", "c"], "match": True})
    for i, b in enumerate(BAD + [{}, {"words": ["a"], "match": True}, {"words": ["a", "b", "c"]}]):
        s.step(f"verify_confirm invalid {i}", d, "verify_confirm", b)
    ev = {"hook_event_name": "PreToolUse", "tool_name": "Read", "session_id": "s1",
          "tool_use_id": "toolu_3", "cwd": ws, "permission_mode": "default",
          "tool_input": {"file_path": os.path.join(ws, "x.txt")}}
    s.step("gate valid", d, "gate", {"event": ev})
    for i, b in enumerate(BAD + [{}, {"event": 5}, {"event": [1]}]):
        s.step(f"gate invalid {i}", d, "gate", b)
    s.step("activity valid", d, "activity", {"after": 0})
    for i, b in enumerate(BAD + [{}, {"after": -1}]):
        s.step(f"activity invalid {i}", d, "activity", b)
    s.step("audit_seal valid", d, "audit_seal")
    s.step("audit_seal with args", d, "audit_seal", {"x": 1})
    s.step("unknown command", d, "nope")
    s.raw("malformed line", d, "{not json")
    s.raw("unsupported version", d, json.dumps({"v": 2, "id": 3, "cmd": "status"}))
    s.raw("unknown field", d, json.dumps({"v": 1, "id": 3, "cmd": "status", "zz": 1}))
    s.raw("too large", d, json.dumps({"v": 1, "id": 3, "cmd": "send",
                                      "args": {"kind": "chat", "text": "y" * (130 * 1024)}}))
    s.step("status after the corpus", d, "status")
    s.step("shutdown valid", d, "shutdown")
    s.note("daemon exit after shutdown", d.wait_exit())
    s.snapshot("files after stop")
    s.finish()


# --- A1: invite_code / join_code on their own daemon -------------------------------------------
def a1():
    s = Scenario("A1")
    d = s.daemon("d", [])
    s.step("invite_code invalid args", d, "invite_code", {"x": 1})
    s.step("join_code invalid args", d, "join_code", {"code": "1-a-b-c"})
    s.step("join_code unreadable", d, "join_code", {"code": "zz", "relay_url": "wss://127.0.0.1:1/v1"})
    s.step("invite_code valid", d, "invite_code")
    s.step("status", d, "status")
    s.step("end", d, "end")
    s.step("shutdown", d, "shutdown")
    s.note("daemon exit after shutdown", d.wait_exit())
    s.snapshot("files after stop")
    s.finish()


# --- P-*: long-line pairings -------------------------------------------------------------------
def wrong_secret(line):
    blob = line.split()[-1]
    raw = base64.urlsafe_b64decode(blob + "=" * (-len(blob) % 4))
    w = json.loads(raw)
    sec = w["secret"]
    w["secret"] = ("a" if sec[0] != "a" else "b") + sec[1:]
    nb = base64.urlsafe_b64encode(json.dumps(w, separators=(",", ":")).encode()).decode().rstrip("=")
    return "coagent join " + nb


def pair(s, a, b, secret_ok=True):
    inv = s.step("invite", a, "invite")
    line = inv["result"]["line"]
    if not secret_ok:
        line = wrong_secret(line)
    j = s.step("join (line)", b, "join", {"blob": line}, timeout=90)
    return j


def connected(r):
    return (r.get("session") or {}).get("connected") is True


def p_full():
    s = Scenario("P-full")
    # The convener keeps its relay identity, so the restored session reconnects without a
    # `relay.moved` line (a restart without it gives the relay a new certificate).
    a, b = s.daemon("a", ["--keep-relay-identity"]), s.daemon("b", [])
    pair(s, a, b)
    s.note("both connected", poll(a, connected, 30) and poll(b, connected, 30))
    t1 = "".join(rng.choice("klmnop ") for _ in range(rng.randint(5, 50)))
    s.step("a send chat", a, "send", {"kind": "chat", "text": t1})
    pg = s.step("b wait", b, "wait", {"timeout_s": 10})
    if pg and pg.get("ok"):
        s.step("b inbox_ack", b, "inbox_ack", {"upto": pg["result"].get("ack", 0)})
    s.step("b send reply", b, "send", {"kind": "chat", "text": t1[::-1], "audience": "both"})
    s.step("a wait", a, "wait", {"timeout_s": 10})
    s.step("a status", a, "status")
    s.step("b status", b, "status")
    s.note("a SIGTERM exit", a.sigterm())
    s.note("b SIGTERM exit", b.sigterm())
    s.snapshot("files after SIGTERM")
    a.start()
    b.start()
    s.note("both connected after restore", poll(a, connected, 30) and poll(b, connected, 30))
    s.step("a status restored", a, "status")
    s.step("b status restored", b, "status")
    s.step("a send after restore", a, "send", {"kind": "chat", "text": t1 + "!"})
    s.step("b wait after restore", b, "wait", {"timeout_s": 10})
    s.step("a shutdown", a, "shutdown")
    s.note("a exit after shutdown", a.wait_exit())
    s.note("b SIGTERM exit", b.sigterm())
    s.snapshot("files after the final stop")
    s.finish()


def p_wrong():
    s = Scenario("P-wrong")
    a, b = s.daemon("a", []), s.daemon("b", [])
    pair(s, a, b, secret_ok=False)
    s.note("convener's pairing ended",
           poll(a, lambda r: (r.get("pairing") or {}).get("state") not in (None, "waiting"), 30))
    s.step("a status", a, "status")
    s.step("b status", b, "status")
    s.note("a SIGTERM exit", a.sigterm())
    s.note("b SIGTERM exit", b.sigterm())
    s.snapshot("files after stop")
    s.finish()


def p_end():
    s = Scenario("P-end")
    a, b = s.daemon("a", []), s.daemon("b", [])
    pair(s, a, b)
    s.note("both connected", poll(a, connected, 30) and poll(b, connected, 30))
    s.step("a end", a, "end")
    s.note("b sees the end",
           poll(b, lambda r: (r.get("session") or {}).get("ended") is True, 20))
    s.step("a status", a, "status")
    s.step("b status", b, "status")
    s.step("a end again", a, "end")
    s.note("a SIGTERM exit", a.sigterm())
    s.note("b SIGTERM exit", b.sigterm())
    s.snapshot("files after stop")
    s.finish()


print(f"harness seed {SEED}", flush=True)
for mode, extra in [("plain", []), ("gate", ["--gate", "--workspace", "<WS>"]),
                    ("audit", ["--audit"]), ("gate-audit", ["--gate", "--workspace", "<WS>", "--audit"])]:
    command_corpus(mode, extra)
a1()
p_full()
p_wrong()
p_end()
json.dump(RECORDS, open(OUT, "w"), indent=1, sort_keys=True)
print(f"harness done: {len(RECORDS['scenarios'])} scenarios, "
      f"{sum(len(v['steps']) for v in RECORDS['scenarios'].values())} steps", flush=True)

#!/usr/bin/env python3
"""QA-DAEMON-SERVICE (X): within-head stop differential, `shutdown` against SIGTERM.
usage: xh.py <bin dir> <out root> <scenario> <twin: term|sd>
Writes <out root>/<scenario>/<twin>/record.json. Starts and stops its own daemons only."""
import json, os, signal, socket, stat, subprocess, sys, threading, time, uuid, secrets

BIN, ROOT, SC, TWIN = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
RUN = os.path.join(ROOT, SC, TWIN)
os.makedirs(RUN)
HOME = os.path.join(RUN, "home")
TMP = os.path.join(RUN, "tmp")
WS = os.path.join(RUN, "ws")
for d in (HOME, TMP, WS):
    os.makedirs(d)
ENV = {"PATH": "/usr/bin:/bin", "HOME": HOME, "TMPDIR": TMP}
REC = {"scenario": SC, "twin": TWIN, "steps": []}
PROCS = {}


def step(name, **kw):
    kw["step"] = name
    kw["t"] = round(time.time(), 3)
    REC["steps"].append(kw)
    return kw


def ddir(n):
    return os.path.join(RUN, n)


def start(n, extra=(), tag="1"):
    errp = os.path.join(RUN, "%s.start%s.stderr" % (n, tag))
    f = open(errp, "wb")
    p = subprocess.Popen([os.path.join(BIN, "coagentd"), "--data-dir", ddir(n), "--coagent",
                          os.path.join(BIN, "coagent"), "--idle-exit-secs", "300", *extra],
                         env=ENV, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=f, cwd=RUN)
    PROCS[n] = (p, errp, list(extra))
    t0 = time.time()
    while time.time() - t0 < 15:
        if p.poll() is not None:
            break
        if os.path.exists(os.path.join(ddir(n), "ipc", "daemon.sock")):
            c, o = ctl(n, {"v": 1, "id": 1, "cmd": "status"})
            if c == 0:
                break
        time.sleep(0.05)
    return p


def ctl(n, obj, timeout=90):
    line = obj if isinstance(obj, str) else json.dumps(obj)
    p = subprocess.run([os.path.join(BIN, "coagentd"), "ctl", "--data-dir", ddir(n), line],
                       env=ENV, capture_output=True, timeout=timeout, cwd=RUN)
    return p.returncode, p.stdout.decode(errors="replace").strip()


def req(n, cmd, args=None, rid=1, record=True):
    o = {"v": 1, "id": rid, "cmd": cmd}
    if args is not None:
        o["args"] = args
    c, out = ctl(n, o)
    try:
        v = json.loads(out)
    except Exception:
        v = None
    if record:
        step("req", daemon=n, cmd=cmd, args=args, ctl_exit=c, reply=out)
    return c, v


def status(n, record=True):
    c, v = req(n, "status", record=False)
    if record:
        step("status", daemon=n, ctl_exit=c, reply=v)
    return v


def alive(pid):
    if not pid or pid <= 1:
        return None
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    # a zombie child of ours counts as gone
    try:
        r = subprocess.run(["ps", "-o", "stat=", "-p", str(pid)], capture_output=True)
        s = r.stdout.decode().strip()
        if s.startswith("Z") or s == "":
            return False
    except Exception:
        pass
    return True


def wait_until(what, fn, t=30):
    t0 = time.time()
    while time.time() - t0 < t:
        try:
            if fn():
                return True
        except Exception:
            pass
        time.sleep(0.1)
    step("wait_timeout", what=what)
    return False


def connected(a, b):
    return wait_until("connected %s %s" % (a, b), lambda: (status(a, False) or {}).get("result", {}).get("session", {}).get("connected") is True and (status(b, False) or {}).get("result", {}).get("session", {}).get("connected") is True)


def pair(conv, joiner):
    c, inv = req(conv, "invite")
    line = inv["result"]["line"]
    c2, j = req(joiner, "join", {"blob": line})
    connected(conv, joiner)


def listing(n):
    out = []
    base = ddir(n)
    for dp, dns, fns in os.walk(base):
        for x in sorted(dns) + sorted(fns):
            p = os.path.join(dp, x)
            st = os.lstat(p)
            kind = "d" if stat.S_ISDIR(st.st_mode) else "s" if stat.S_ISSOCK(st.st_mode) else "l" if stat.S_ISLNK(st.st_mode) else "f"
            ent = {"kind": kind, "mode": oct(st.st_mode & 0o7777), "path": os.path.relpath(p, base), "size": st.st_size if kind == "f" else None}
            if kind == "f":
                try:
                    with open(p, "rb") as fh:
                        b = fh.read()
                    try:
                        ent["text"] = b.decode("utf-8")
                    except UnicodeDecodeError:
                        ent["text"] = None
                except PermissionError:
                    ent["text"] = "<unreadable>"
            out.append(ent)
        dns.sort()
    return sorted(out, key=lambda e: e["path"])


def stop(n, pids_from=None):
    """Stop daemon n by this twin's method; record everything section 4 (X) asks."""
    p, errp, _ = PROCS[n]
    st = status(n, False)
    relay = (st or {}).get("result", {}).get("relay") or {}
    rp, gp = relay.get("relay_pid"), relay.get("guard_pid")
    t0 = time.time()
    if TWIN.startswith("term"):
        os.kill(p.pid, signal.SIGTERM)
        sd = None
    else:
        c, out = ctl(n, {"v": 1, "id": 1, "cmd": "shutdown"})
        sd = {"ctl_exit": c, "reply": out}
    try:
        code = p.wait(timeout=15)
    except subprocess.TimeoutExpired:
        code = "still running after 15 s"
    t1 = time.time()
    time.sleep(2)
    ipc = os.path.join(ddir(n), "ipc")
    step("stop", daemon=n, method=TWIN, shutdown=sd, exit=code, exit_ms=int((t1 - t0) * 1000),
         alive_2s={"daemon": alive(p.pid), "relay": alive(rp), "guard": alive(gp)},
         had_relay=bool(rp), sock_after=os.path.exists(os.path.join(ipc, "daemon.sock")),
         lock_after=os.path.exists(os.path.join(ipc, "daemon.sock.lock")),
         ipc_listing=sorted(os.listdir(ipc)) if os.path.isdir(ipc) else None,
         stderr=open(errp, "rb").read().decode(errors="replace").splitlines(),
         files=listing(n))


def restart(n):
    _, _, extra = PROCS[n]
    p = start(n, extra, tag="2")
    time.sleep(0.5)
    errp = PROCS[n][1]
    step("restart", daemon=n, running=p.poll() is None,
         stderr_first=open(errp, "rb").read().decode(errors="replace").splitlines()[:12])


def moved(conv, joiner):
    """After a convener restart its relay has a new certificate (no --keep-relay-identity): hand the
    joiner the documented relay.moved line (DAEMON.md section 3, `join` takes it)."""
    line = {}
    def has():
        v = status(conv, False)["result"].get("relay_moved_line")
        if v:
            line["l"] = v
            return True
        return False
    if wait_until("relay_moved_line", has, t=10):
        req(joiner, "join", {"blob": line["l"]})


def hook(n, ev):
    p = subprocess.run([os.path.join(BIN, "coagent-hook"), "--data-dir", ddir(n)], input=json.dumps(ev).encode(),
                       env={"PATH": "/usr/bin:/bin"}, capture_output=True, timeout=30, cwd=RUN)
    step("hook", daemon=n, exit=p.returncode, stdout=p.stdout.decode(errors="replace"), stderr=p.stderr.decode(errors="replace"))
    return p


def pre_tool_use(sess, tool, inp, tuid):
    return {"session_id": sess, "transcript_path": os.path.join(WS, sess + ".jsonl"), "cwd": WS,
            "prompt_id": "00000000-0000-4000-8000-000000000001", "permission_mode": "default",
            "effort": {"level": "medium"}, "hook_event_name": "PreToolUse", "tool_name": tool,
            "tool_input": inp, "tool_use_id": tuid}


def final_cleanup():
    for n, (p, errp, _) in PROCS.items():
        if p.poll() is None:
            os.kill(p.pid, signal.SIGTERM)
            try:
                p.wait(timeout=15)
            except subprocess.TimeoutExpired:
                p.kill()
                p.wait()
    time.sleep(1)
    step("cleanup", stderr={n: open(e, "rb").read().decode(errors="replace").splitlines() for n, (p, e, _) in PROCS.items()})


def peer_session(n, label):
    v = status(n, False)
    step("peer_session", daemon=n, label=label, session=(v or {}).get("result", {}).get("session"))


try:
    if SC == "x1":
        start("a"); status("a"); stop("a"); restart("a"); status("a")
    elif SC == "x2":
        start("a"); req("a", "invite"); status("a"); stop("a"); restart("a"); status("a")
    elif SC in ("x3", "x4", "x5", "x6", "x8"):
        start("a", ["--audit"] if SC == "x5" else []); start("b")
        pair("a", "b")  # a convenes (runs the relay), b joins
        victim, peer = ("b", "a") if SC == "x4" else ("a", "b")
        if SC == "x5":
            req("a", "send", {"kind": "chat", "text": "QA one message"})
            status("a")
        if SC == "x6":
            req("b", "send", {"kind": "chat", "text": "QA unread message"})
            wait_until("unread 1", lambda: status("a", False)["result"]["session"]["unread"] == 1)
            status("a")
        waiter = {}
        if SC == "x8":
            def w():
                waiter["r"] = ctl("a", {"v": 1, "id": 8, "cmd": "wait", "args": {"timeout_s": 60}})
            th = threading.Thread(target=w); th.start(); time.sleep(0.8)
            step("waiter_pending", finished=not th.is_alive())
        status(victim); peer_session(peer, "before")
        stop(victim)
        if SC == "x8":
            th.join(30)
            step("waiter_reply", ctl_exit=waiter.get("r", (None, None))[0], reply=waiter.get("r", (None, None))[1])
        peer_session(peer, "after_stop_2s")
        restart(victim)
        if victim == "a":
            moved("a", "b")
        connected("a", "b")
        status(victim); peer_session(peer, "after_restart")
        if SC == "x5":
            req("a", "audit_seal", {})
            status("a")
        if SC == "x6":
            c, v = req("a", "inbox_read")
            ack = (v or {}).get("result", {}).get("ack")
            req("a", "inbox_ack", {"upto": ack})
            req("a", "inbox_read")
            status("a")
    elif SC == "x7":
        os.makedirs(os.path.join(WS, "secret"))
        with open(os.path.join(WS, "hello.txt"), "w") as fh:
            fh.write("hello\n")
        gate = ["--gate", "--workspace", WS, "--exclude", WS + "/secret/**"]
        start("a", gate); start("b")
        pair("a", "b")
        sess = "11111111-2222-4333-8444-555555555555"
        ev = pre_tool_use(sess, "Read", {"file_path": os.path.join(WS, "hello.txt")}, "toolu_qa_read_000001")
        hook("a", ev)
        # a tainted Claude Code session: a witnessed read of a received message (p1p_taint_persists' recipe)
        req("b", "send", {"kind": "request", "text": "QA gate message"})
        wait_until("unread 1", lambda: status("a", False)["result"]["session"]["unread"] == 1)
        evr = pre_tool_use(sess, "mcp__plugin_coagent_link__inbox_read", {}, "toolu_qa_inboxread_01")
        hook("a", evr)
        c, v = req("a", "inbox_read", {"call_id": "toolu_qa_inboxread_01"})
        ack = (v or {}).get("result", {}).get("ack")
        req("a", "inbox_ack", {"upto": ack})
        evw = pre_tool_use(sess, "Write", {"file_path": os.path.join(WS, "out.txt"), "content": "x"}, "toolu_qa_write_000001")
        hook("a", evw)
        status("a"); peer_session("b", "before")
        stop("a")
        hook("a", ev)  # while stopped
        hook("a", evw)
        restart("a")
        moved("a", "b")
        connected("a", "b")
        hook("a", ev); hook("a", evw)
        status("a"); peer_session("b", "after_restart")
    elif SC == "x9":
        start("a")
        p, errp, _ = PROCS["a"]
        outs = {}
        def s(k):
            outs[k] = ctl("a", {"v": 1, "id": k, "cmd": "shutdown"})
        t1 = threading.Thread(target=s, args=(1,)); t2 = threading.Thread(target=s, args=(2,))
        t1.start(); t2.start(); t1.join(30); t2.join(30)
        try:
            code = p.wait(timeout=15)
        except subprocess.TimeoutExpired:
            code = "running"
        time.sleep(2)
        step("x9", replies={str(k): {"ctl_exit": v[0], "reply": v[1]} for k, v in outs.items()}, exit=code,
             alive_2s=alive(p.pid), stderr=open(errp, "rb").read().decode(errors="replace").splitlines(),
             sock_after=os.path.exists(os.path.join(ddir("a"), "ipc", "daemon.sock")))
        # extra requests of N3 on a fresh daemon: none of these may stop it
        start("c")
        for line in ['{"v":1,"id":3,"cmd":"Shutdown"}', '{"v":1,"id":3,"cmd":"shutdown "}',
                     '{"v":1,"id":3,"cmd":"shutdown","args":{"x":1}}', '{"v":1,"id":3,"cmd":"shutdown","args":[]}',
                     '{"v":1,"id":3,"cmd":"shutdown","args":true}', '{"v":1,"id":3,"cmd":"SHUTDOWN"}',
                     '{"v":1,"id":3,"cmd":"stop"}', '{"v":1,"id":3,"cmd":"shutdown","extra":1}',
                     '{"v":2,"id":3,"cmd":"shutdown"}']:
            c, out = ctl("c", line)
            time.sleep(0.3)
            step("n3", line=line, ctl_exit=c, reply=out, alive=PROCS["c"][0].poll() is None)
        for line in ['{"v":1,"id":4,"cmd":"shutdown","args":null}', '{"v":1,"id":4,"cmd":"shutdown","args":{}}']:
            start("c" + str(len(REC["steps"])))
            n = list(PROCS)[-1]
            c, out = ctl(n, line)
            try:
                code = PROCS[n][0].wait(timeout=10)
            except subprocess.TimeoutExpired:
                code = "running"
            step("n3_accepted_forms", line=line, ctl_exit=c, reply=out, exit=code)
    elif SC == "x10":
        start("a"); start("b")
        pair("a", "b")
        os.chmod(ddir("a"), 0o500)
        req("b", "send", {"kind": "chat", "text": "QA message while read-only"})
        wait_until("a received", lambda: status("a", False)["result"]["session"]["unread"] >= 1, t=10)
        time.sleep(0.6)
        status("a")
        req("a", "send", {"kind": "chat", "text": "QA a state-changing request"})  # expect state_not_saved
        stop("a")
        os.chmod(ddir("a"), 0o700)
        step("mode_restored", mode=oct(os.stat(ddir("a")).st_mode & 0o777), files=listing("a"))
        restart("a")
        moved("a", "b")
        connected("a", "b")
        status("a"); peer_session("b", "after_restart")
        c, v = req("a", "inbox_read")
finally:
    try:
        if SC == "x10" and os.path.isdir(ddir("a")):
            os.chmod(ddir("a"), 0o700)
    except Exception:
        pass
    final_cleanup()
    with open(os.path.join(RUN, "record.json"), "w") as fh:
        json.dump(REC, fh, indent=1)
    print("wrote", os.path.join(RUN, "record.json"))

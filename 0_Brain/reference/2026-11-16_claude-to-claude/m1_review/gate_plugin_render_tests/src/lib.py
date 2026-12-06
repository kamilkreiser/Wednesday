"""QA-PLUGIN-RENDER driver library (the check's own; lives in Q/w)."""
import hashlib, json, os, stat, subprocess, time

Q = "/private/tmp/qa-pr-f84b5f"
SCRIPT = Q + "/h/preview/make-plugin.sh"
APPS = "/Library/Application Support"
TAIL = APPS + "/CoAgent/data"


def harness_bin():
    import glob
    c = [p for p in glob.glob(Q + "/thx/debug/build/coagent-app/*/out/qa_pr_render-*") if os.access(p, os.X_OK) and not p.endswith(".d")]
    assert len(c) == 1, c
    return c[0]


def D(home):
    return home + TAIL


def P(home):
    return home + APPS + "/CoAgent/plugin"


def sock_bytes(home):
    return len(os.fsencode(D(home) + "/ipc/daemon.sock"))


def listing(root):
    """lstat walk, links never followed: relpath -> (type, size, mode, link, sha256, mtime_ns)."""
    out = {}
    if not os.path.lexists(root):
        return out
    def row(p):
        st = os.lstat(p)
        m = st.st_mode
        if stat.S_ISLNK(m):
            return ("l", 0, stat.S_IMODE(m), os.readlink(p), None, None)
        if stat.S_ISDIR(m):
            return ("d", 0, stat.S_IMODE(m), None, None, None)
        if stat.S_ISREG(m):
            h = hashlib.sha256(open(p, "rb").read()).hexdigest()
            return ("f", st.st_size, stat.S_IMODE(m), None, h, st.st_mtime_ns)
        return ("o", 0, stat.S_IMODE(m), None, None, None)
    out[""] = row(root)
    for dp, dns, fns in os.walk(root, followlinks=False):
        for n in sorted(dns + fns):
            p = os.path.join(dp, n)
            out[os.path.relpath(p, root)] = row(p)
    return out


def diff_listing(before, after, allowed_new=()):
    """Return list of problems: changed/vanished existing rows; new rows not allowed;
    staging folders. allowed_new: relpath prefixes that may appear."""
    probs = []
    for k, v in before.items():
        if k not in after:
            probs.append("vanished %r" % k)
        elif after[k] != v:
            probs.append("changed %r: %r -> %r" % (k, v, after[k]))
    for k in after:
        if k in before:
            continue
        if ".plugin-staging-" in k:
            probs.append("staging left %r" % k)
        elif not any(k == a or k.startswith(a + "/") for a in allowed_new):
            probs.append("new path not allowed %r" % k)
    return probs


def tree_compare(a, b):
    """(F) comparer: same relpath set (root excluded), only files/dirs, equal bytes, all dirs incl.
    root 0700 and files 0600 on both sides."""
    la, lb = listing(a), listing(b)
    probs = []
    if not la or not lb:
        return ["missing side: %s %s" % (bool(la), bool(lb))]
    ka, kb = set(la) - {""}, set(lb) - {""}
    if ka != kb:
        probs.append("path sets differ: only A %r only B %r" % (sorted(ka - kb), sorted(kb - ka)))
    for side, l in (("A", la), ("B", lb)):
        for k, v in l.items():
            if v[0] == "d" and v[2] != 0o700:
                probs.append("%s %r folder mode %o" % (side, k, v[2]))
            elif v[0] == "f" and v[2] != 0o600:
                probs.append("%s %r file mode %o" % (side, k, v[2]))
            elif v[0] not in "df":
                probs.append("%s %r type %s" % (side, k, v[0]))
    for k in ka & kb:
        if la[k][0] == "f" and lb[k][0] == "f":
            if open(os.path.join(a, k), "rb").read() != open(os.path.join(b, k), "rb").read():
                probs.append("bytes differ %r" % k)
        elif la[k][0] != lb[k][0]:
            probs.append("types differ %r" % k)
    return probs


def mkhome(home, decoys=False):
    os.makedirs(home, mode=0o700)
    os.chmod(home, 0o700)
    os.makedirs(home + APPS)
    if decoys:
        os.makedirs(home + "/.claude")
        open(home + "/.claude/settings.json", "w").write('{"decoy": 1}\n')
        open(home + "/.claude.json", "w").write('{"decoy": 2}\n')
        os.makedirs(home + "/ccd")
        open(home + "/ccd/settings.json", "w").write('{"decoy": 3}\n')


def stubs(bindir):
    os.makedirs(bindir)
    for n in ("coagent-hook", "coagent-mcp"):
        p = os.path.join(bindir, n)
        open(p, "wb").close()
        os.chmod(p, 0o755)


def run_script(home, bindir, data, out):
    cmd = ["/usr/bin/env", "-i", "PATH=/usr/bin:/bin", "HOME=" + home, "/bin/bash", "-c",
           'umask 022 && echo "umask=$(umask) python=$(python3 --version 2>&1)" >&2 && exec bash "$0" "$@"', SCRIPT, bindir, data, out]
    t = time.time()
    r = subprocess.run(cmd, cwd=Q, capture_output=True)
    return {"cmd": cmd, "exit": r.returncode, "stdout": r.stdout.decode("utf-8", "replace"),
            "stderr": r.stderr.decode("utf-8", "replace"), "seconds": round(time.time() - t, 3)}


def run_harness(test, env, sandbox=None):
    e = {"PATH": "/usr/bin:/bin", "TMPDIR": Q + "/tools/tmp"}
    e.update(env)
    cmd = [harness_bin(), "--exact", test, "--test-threads=1", "--nocapture"]
    if sandbox:
        cmd = ["/usr/bin/sandbox-exec", "-p", sandbox] + cmd
    t = time.time()
    r = subprocess.run(cmd, cwd=Q, env=e, capture_output=True, preexec_fn=lambda: os.umask(0o022))
    out = r.stdout.decode("utf-8", "replace")
    qa = [json.loads(l[l.index("QA {") + 3:]) for l in out.splitlines() if "QA {" in l]
    return {"cmd": cmd, "env": e, "exit": r.returncode, "qa": qa, "stdout": out,
            "stderr": r.stderr.decode("utf-8", "replace"), "seconds": round(time.time() - t, 3)}

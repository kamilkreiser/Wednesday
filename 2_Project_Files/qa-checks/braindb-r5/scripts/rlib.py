#!/usr/bin/env python3
"""qlib.py - ADAPTED COPY of the third checker's qlib.py for the round 5 re-check: only S and TOOL changed (my scratch, my byte copy); helpers added below the line of dashes.
Runs the SCRATCH COPY of the tool only (never the lane's own copy, never the lane's cluster)."""
import os, subprocess, re, sys

S = "/private/tmp/claude-501/-Volumes-DevMASTER-WEDNESDAY/09341493-f74e-45e8-8fc2-2844ac8c8551/scratchpad"
TOOL = os.environ.get("QTOOL") or S + "/lane/WEDNESDAY/2_Project_Files/brain-db/braindb.sh"
PGBIN = "/opt/homebrew/opt/postgresql@15/bin"
L = "0_Brain/learnings/"


def clean_env(extra=None):
    e = dict((k, v) for k, v in os.environ.items() if not k.startswith("BRAINDB_") and k != "WED_AGENT" and not k.startswith("PG"))
    e.update(extra or {})
    return e


def tool(args, root, pgd, sock, scope=None, extra=None, toolpath=TOOL, timeout=600):
    e = dict(BRAINDB_ROOT=root, BRAINDB_PGDATA=pgd, BRAINDB_SOCKDIR=sock)
    if scope:
        e["BRAINDB_SCOPE"] = scope
    if os.environ.get("QPY"):
        e["BRAINDB_PYTHON"] = os.environ["QPY"]          # run the tool under another Python (3.9.6)
    e.update(extra or {})
    r = subprocess.run(["/bin/bash", toolpath] + list(args), env=clean_env(e), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout)
    return r.returncode, r.stdout.decode("utf-8", errors="replace")


def dump(sock, port="5432"):
    r = subprocess.run([PGBIN + "/pg_dump", "--data-only", "--schema=brain", "-h", sock, "-p", port, "-d", "braindb"],
                       env=clean_env(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if r.returncode != 0:
        return None, r.stderr.decode("utf-8", errors="replace")
    return r.stdout.decode("utf-8", errors="replace"), ""


def psql(sock, sql, db="braindb", port="5432"):
    r = subprocess.run([PGBIN + "/psql", "-X", "-At", "-h", sock, "-p", port, "-d", db, "-c", sql], env=clean_env(),
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return r.returncode, r.stdout.decode("utf-8", errors="replace").strip(), r.stderr.decode("utf-8", errors="replace").strip()


def left_out_from_report(out):
    """rebuild report -> {file name: clause}"""
    cl, res = None, {}
    for line in out.split("\n"):
        m = re.match(r"\s+clause \((\w)\) ", line)
        if m:
            cl = m.group(1)
            continue
        m = re.match(r"\s{11}(.+?)  \[(.*)\]$", line)
        if m and cl:
            res[m.group(1)] = (cl, m.group(2))
            continue
        if not line.startswith("     "):
            cl = None
    return res


def w(root, rel, data):
    p = os.path.join(root, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if isinstance(data, bytes):
        with open(p, "wb") as f:
            f.write(data)
    else:
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write(data)
    return p


def row(key, seats="all", status="live", trig="drive", rule=None, fam="learning-loop"):
    return "\t".join([key, status, seats, fam, trig, "-", rule or "When testing: do the thing."])


FM = "---\ndate: 2027-01-01\ntype: correction\nstatus: live\ntier: W\n---\n"


def base_tree(root):
    """the non-lesson files of a minimal WEDNESDAY tree, plus one control lesson (token qzcontrol)"""
    w(root, "CLAUDE.md", "# Rules\n\n0. **First.** qzrulesfile lives here.\n")
    w(root, "0_Brain/CLAUDE.md", "# Brain\n\n## Folders\n\nqzbrainfile\n")
    w(root, "0_Brain/skills/ritual.md", "# ritual\n\nqzskill\n")
    w(root, L + "_ledger.md", "# Ledger\n\n| Date | What |\n|---|---|\n| 2027-01-01 | **qzledger thing** [[2027-01-01_q-control]] Rule: do it. | x |\n")
    w(root, L + "2027-01-01_q-control.md", FM + "\n# Control\n\nThe word is qzcontrol here.\n")
    return [row("2027-01-01_q-control.md", rule="When testing: qzcontrolrule do it.")]


# ------------------------------------------------------------------ added for round 5 (fourth checker)
import tempfile, time, ctypes, shutil


def tool_holds(args, root, pgd, sock, actions, extra=None, timeout=120):
    """Run the tool with its own TEST-ONLY pause points (BRAINDB_TEST_READ_HOLD). actions: [(tag, fn)] in the order
    they will be reached; at each, the tool waits, fn() runs, then the tool goes on. -> (rc, output, [tags reached])"""
    hd = tempfile.mkdtemp(prefix="hold-", dir=S + "/work")
    for tag, _ in actions:
        open(os.path.join(hd, "at-" + tag), "w").close()
    e = dict(BRAINDB_ROOT=root, BRAINDB_PGDATA=pgd, BRAINDB_SOCKDIR=sock, BRAINDB_TEST_READ_HOLD=hd)
    e.update(extra or {})
    p = subprocess.Popen(["/bin/bash", TOOL] + list(args), env=clean_env(e), stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    reached = []
    for tag, fn in actions:
        t0 = time.time()
        while not os.path.exists(os.path.join(hd, "waiting-" + tag)) and p.poll() is None and time.time() - t0 < timeout:
            time.sleep(0.02)
        if os.path.exists(os.path.join(hd, "waiting-" + tag)):
            reached.append(tag)
            fn()
        open(os.path.join(hd, "go-" + tag), "w").close()
    out = p.communicate(timeout=timeout)[0].decode("utf-8", errors="replace")
    return p.returncode, out, reached


def put(path, text):
    """atomic replace (a new inode), as the third checker's writer"""
    tmp = path + ".tmp-r5"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.replace(tmp, path)


_libc = ctypes.CDLL("/usr/lib/libSystem.B.dylib", use_errno=True)


def swap_names(a, b):
    """renamex_np(RENAME_SWAP): the two names change places in one step"""
    if _libc.renamex_np(a.encode(), b.encode(), 2):
        raise OSError(ctypes.get_errno(), "renamex_np")


def postmasters():
    """[(pid, -D value)] of every postgres postmaster on this Mac: selected by executable, then -D read"""
    r = subprocess.run(["ps", "-axww", "-o", "pid=,command="], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    res = []
    for line in r.stdout.decode("utf-8", errors="replace").split("\n"):
        m = re.match(r"\s*(\d+)\s+(\S*/postgres)\s+(.*)$", line)
        if m:
            dm = re.search(r"-D\s+(\S+)", m.group(3))
            if dm:
                res.append((int(m.group(1)), dm.group(1)))
    return res


def df_free():
    r = subprocess.run(["df", "-g", "/"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return int(r.stdout.decode().strip().split("\n")[-1].split()[3])


def guard_disk(label):
    f = df_free()
    print("  [df / : %d GiB free ; %s ; %s]" % (f, label, time.strftime("%H:%M:%S")), flush=True)
    if f < 50:
        print("STOP: under 50 GiB free"); sys.exit(9)


def first(out, n=1):
    return " | ".join(l[:330] for l in out.strip().split("\n")[:n])


def last(out):
    return out.strip().split("\n")[-1][:420]

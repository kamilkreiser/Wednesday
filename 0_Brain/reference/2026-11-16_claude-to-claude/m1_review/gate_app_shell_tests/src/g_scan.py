#!/usr/bin/env python3
"""(G) byte scan for names. Needles come ONLY from argv (after --), never from a file, never printed
in full (each hit is reported by needle index and a masked form). Usage:
  g_scan.py <mode> -- needle1 needle2 ...
mode 'head': every added file whole at H + appended BACKLOG bytes + the three commit messages.
mode 'control': a planted text copy and a planted binary under Q/gc (must hit)."""
import subprocess, sys, urllib.parse

Q = "/private/tmp/qa-as-b4011c"
G = Q + "/gho"
B = "740903aebd9d0d8fe98dd08911f953236abc2cea"
H = "96375ada9df88c610ddf0d2c938b597bafc5784e"
mode = sys.argv[1]
needles = sys.argv[sys.argv.index("--") + 1:]


def forms(n):
    out = set()
    for v in {n, n.lower(), n.upper(), n.title()}:
        out.add(v.encode())
        out.add(urllib.parse.quote(v).encode())
        out.add(urllib.parse.quote_plus(v).encode())
        out.add(v.replace(" ", "\\ ").replace("!", "\\!").encode())
        out.add(v.encode("utf-16-le"))
    return {f for f in out if len(f) >= 3}


def mask(n):
    return n[:2] + "*" * (len(n) - 2)


def scan(label, data):
    hits = []
    low = data.lower()
    for i, n in enumerate(needles):
        for f in forms(n):
            hay = low if f.isascii() and not f.startswith(b"\x00") and b"\x00" not in f else data
            ff = f.lower() if hay is low else f
            k = hay.find(ff)
            if k >= 0:
                hits.append((i, mask(n), k, "utf16" if b"\x00" in f else ("url" if b"%" in f else "plain")))
                break
    for h in hits:
        print("HIT %s needle#%d %s at byte %d (%s)" % (label, h[0], h[1], h[2], h[3]))
    return len(hits)


def git(*a):
    return subprocess.run(["git", "-C", G, *a], capture_output=True, check=True).stdout


total = 0
if mode == "head":
    names = git("diff", "--name-only", "--diff-filter=A", B, H).decode().split()
    for p in names:
        total += scan(p, git("show", "%s:%s" % (H, p)))
    bb = git("show", B + ":BACKLOG.md")
    hb = git("show", H + ":BACKLOG.md")
    total += scan("BACKLOG.md(appended)", hb[len(bb):])
    total += scan("Cargo.toml(root, whole at H)", git("show", H + ":Cargo.toml"))
    for c in git("rev-list", "%s..%s" % (B, H)).decode().split():
        total += scan("commit:" + c[:7], git("log", "-1", "--format=%B", c))
    print("scanned %d added files + BACKLOG append + root Cargo.toml + 3 commits; hits %d; needles %d" % (len(names), total, len(needles)))
else:
    t = open(Q + "/gc/app.js", "rb").read()
    b = open(Q + "/gc/icon.ico", "rb").read()
    total += scan("control:app.js", t)
    total += scan("control:icon.ico", b)
    print("control hits %d" % total)

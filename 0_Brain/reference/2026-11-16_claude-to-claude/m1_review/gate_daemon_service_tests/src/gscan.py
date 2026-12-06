#!/usr/bin/env python3
"""(G) byte scan. usage: gscan.py <file-list-mode: head|plant> [--plant-dir D] -- <word> <word> ...
Words come ONLY from the command line (never written to a file). Scans every changed file WHOLE at the
head (from Q/gho objects) and the commit messages, in five spellings per word: plain (any case),
URL-encoded, backslash-escaped, UTF-16LE (any case). A hit on a line that is not an added line is
listed as base-identical, not graded."""
import re, subprocess, sys, urllib.parse, os

G = "/private/tmp/qa-ds-44f38e/gho"
B = "740903aebd9d0d8fe98dd08911f953236abc2cea"
H = "33b6c12a6f381f27a660978216197a40717cb49d"
argv = sys.argv[1:]
i = argv.index("--")
opts, words = argv[:i], [w for w in argv[i + 1:] if w]


def git(*a):
    return subprocess.run(["git", "-C", G, *a], capture_output=True, check=True).stdout


def spellings(w):
    out = {("plain", w.lower().encode())}
    q = urllib.parse.quote(w)
    if q != w:
        out.add(("url", q.lower().encode()))
    q2 = urllib.parse.quote(w, safe="")
    if q2 != w:
        out.add(("url", q2.lower().encode()))
    if "/" in w or "\\" in w or " " in w:
        out.add(("bslash", w.replace("/", "\\").lower().encode()))
        out.add(("bslash2", w.replace("/", "\\\\").lower().encode()))
        out.add(("escsp", w.replace(" ", "\\ ").lower().encode()))
    out.add(("utf16le", w.lower().encode("utf-16-le")))
    return out


def scan(name, data, added):
    low = data.lower()
    hits = []
    for w in words:
        for kind, pat in spellings(w):
            hay = low
            if kind == "utf16le":
                # lower-case the ASCII letters of a UTF-16LE stream
                hay = bytes(b + 32 if 65 <= b <= 90 else b for b in data)
            for m in re.finditer(re.escape(pat), hay):
                ln = data.count(b"\n", 0, m.start()) + 1
                line = data.split(b"\n")[ln - 1] if kind != "utf16le" else b"<utf16>"
                hits.append((w, kind, ln, line in added, line[:160]))
    return hits


files = {}
if "plant" in opts:
    d = opts[opts.index("--plant-dir") + 1]
    for f in sorted(os.listdir(d)):
        files[f] = (open(os.path.join(d, f), "rb").read(), None)
else:
    for p in git("diff", "--name-only", B, H).decode().split("\n"):
        if not p:
            continue
        data = git("cat-file", "blob", "%s:%s" % (H, p))
        diff = git("diff", "-U0", B, H, "--", p)
        added = {l[1:] for l in diff.split(b"\n") if l.startswith(b"+") and not l.startswith(b"+++")}
        files[p] = (data, added)
    msg = git("log", "--format=%B", "%s..%s" % (B, H))
    files["<commit messages>"] = (msg, {l for l in msg.split(b"\n")})
graded = 0
for name, (data, added) in files.items():
    hs = scan(name, data, added if added is not None else {l for l in data.split(b"\n")} | {b"<utf16>"})
    new = [h for h in hs if h[3]]
    old = [h for h in hs if not h[3]]
    graded += len(new)
    print("%s: %d bytes; hits on added lines %d; on base-identical lines %d" % (name, len(data), len(new), len(old)))
    for w, kind, ln, _, line in new:
        print("   ADDED-LINE HIT word#%d kind=%s line %d: %r" % (words.index(w), kind, ln, line))
    seen = set()
    for w, kind, ln, _, line in old:
        key = (words.index(w), kind)
        if key not in seen:
            seen.add(key)
            print("   base-identical: word#%d kind=%s (first at line %d)" % (words.index(w), kind, ln))
print("GRADED HITS (added lines + commit messages): %d" % graded)

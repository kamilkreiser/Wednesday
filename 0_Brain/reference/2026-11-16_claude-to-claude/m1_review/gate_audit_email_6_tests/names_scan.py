"""P8: byte scan of the six head files (whole) and the commit message for the words given on the
command line (never stored here or in any output: hits name a word by its index). Forms: as written,
slug, separators removed, URL-encoded, backslash-escaped, each also as UTF-16LE, any letter case.
Also lists every `@` + dotted domain of the added lines and the message that is not a reserved name.
Planted controls are built in memory, so no word is written to a file.
usage: names_scan.py <gho> <word> [<word> ...]"""
import re, subprocess, sys
from urllib.parse import quote

gho, words = sys.argv[1], sys.argv[2:]
BASE = "945087df630682d89bba4751ab79371842472471"
HEAD = "014c931a24638a9fbc3851259d6a17c932fa3c2c"


def git(*a):
    return subprocess.run(["git", "-C", gho, *a], capture_output=True, check=True).stdout


def forms(w):
    sep = r"[ _\-./\\!]"
    f = {w, re.sub(sep + "+", "-", w).strip("-"), re.sub(sep + "+", "_", w).strip("_"), re.sub(sep, "", w),
         quote(w), quote(w, safe=""), "".join("%%%02X" % c for c in w.encode()),
         re.sub(r"([ !&()'])", r"\\\1", w)}
    out = set()
    for x in f:
        if len(x) >= 3:
            out.add(x.encode().lower())
            out.add(x.encode("utf-16-le").lower())
    return out


F = [forms(w) for w in words]


def scan(data):
    """[(line number, word index)]"""
    hits = []
    for n, line in enumerate(data.split(b"\n"), 1):
        low = line.lower()
        for i, fs in enumerate(F, 1):
            if any(x in low for x in fs):
                hits.append((n, i))
    return hits


files = git("diff", "--name-only", BASE, HEAD).decode().split()
msg = git("show", "-s", "--format=%B", HEAD)
added = []  # (file, line number, bytes)
for p in files:
    d = git("diff", "-U0", BASE, HEAD, "--", p).split(b"\n")
    n = 0
    for l in d:
        m = re.match(rb"@@ -\S+ \+(\d+)", l)
        if m:
            n = int(m.group(1)); continue
        if l.startswith(b"+") and not l.startswith(b"+++"):
            added.append((p, n, l[1:])); n += 1
added_at = {(p, n) for p, n, _ in added}
print(f"words given: {len(words)}; files: {len(files)}; added lines: {len(added)}; message {len(msg)} bytes")
tot_old, graded = 0, []
for p in files:
    data = git("show", f"{HEAD}:{p}")
    base_lines = set(git("show", f"{BASE}:{p}").split(b"\n"))
    L = data.split(b"\n")
    old = {}
    for n, i in scan(data):
        if L[n - 1] in base_lines and (p, n) not in added_at:
            old.setdefault(i, []).append(n); tot_old += 1
        else:
            graded.append((p, n, i, L[n - 1]))
    print(f"  {p}: hits on base lines by word index: " + (", ".join(f"w{i}x{len(v)}" for i, v in sorted(old.items())) or "none"))
for n, i in scan(msg):
    graded.append(("(commit message)", n, i, msg.split(b"\n")[n - 1]))
print(f"hits on lines equal to a base line: {tot_old} (listed, not graded)")
print(f"hits on added lines and the message: {len(graded)}")
for p, n, i, line in graded:
    print(f"  {p}:{n} word index {i} (the line's text is not copied here)")
    sys.stderr.write(f"  [terminal only] {p}:{n} w{i}={words[i - 1]!r}: ...{line.decode(errors='replace')[:0]}\n")
    low = line.lower()
    for x in F[i - 1]:
        k = low.find(x)
        if k >= 0:
            sys.stderr.write(f"      context: {line[max(0, k - 50):k + 50].decode(errors='replace')!r}\n")
            break

# controls, in memory
plant = git("show", f"{HEAD}:crates/coagent-audit/tests/ae5_email.rs") + b"\n// planted " + words[0].upper().encode() + b"\n"
c1 = [i for _, i in scan(plant) if i == 1]
binary = b"\x00\x01\x02" + words[1].upper().encode("utf-16-le") + b"\xff\x00"
c2 = [i for _, i in scan(binary) if i == 2]
print(f"control planted line (word 1, upper case): {'reported' if c1 else 'NOT REPORTED'}")
print(f"control planted binary (word 2, UTF-16LE): {'reported' if c2 else 'NOT REPORTED'}")

DOM = re.compile(rb"@([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+)")


def reserved(d):
    d = d.lower().rstrip(".")
    return (d.split(".")[-1] in ("example", "test", "invalid", "localhost")
            or any(d == r or d.endswith("." + r) for r in ("example.com", "example.net", "example.org")))


def domains(items):
    out = {}
    for where, line in items:
        for m in DOM.finditer(line):
            d = m.group(1).decode()
            if not reserved(d):
                out.setdefault(d, []).append(where)
    return out


items = [(f"{p}:{n}", l) for p, n, l in added] + [(f"message:{n}", l) for n, l in enumerate(msg.split(b"\n"), 1)]
for d, w in sorted(domains(items).items()):
    print(f"  non-reserved @domain {d!r} x{len(w)}: {sorted(set(w))}")
ctl = domains([("planted", b"mail zz-planted@qae6-made-up-domain.zz now")])
print(f"control planted non-reserved address: {'reported' if ctl else 'NOT REPORTED'}")

# QA-POLICY-C (G): byte scan. Words are given on the command line after "--" and never written to a file.
# usage: python3 -B bytescan.py <base-commit> <head-commit> <extra file>... -- <word>...
# Scans every file the range changes, WHOLE at head (bytes), the commit messages of the range, and any extra file.
import subprocess, sys, re, urllib.parse
G = ["git", "--no-optional-locks", "-C", "/private/tmp/qpc-81eead/gho"]
i = sys.argv.index("--"); BASE, HEAD, *extra = sys.argv[1:i]; words = sys.argv[i + 1:]
def forms(w):
    out = set()
    for v in {w, w.lower(), w.upper(), w.title()}:
        out.add(v); out.add(urllib.parse.quote(v)); out.add(urllib.parse.quote(v, safe=""))
        out.add(v.replace("/", "\\")); out.add(v.replace("/", "\\\\"))
        s = re.sub(r"[^a-z0-9]+", "-", v.lower()).strip("-")
        if len(s) >= 3: out.add(s); out.add(s.replace("-", "_")); out.add(s.replace("-", ""))
    return {f for f in out if len(f) >= 3}
pats = set()
for w in words:
    for f in forms(w):
        pats.add(f.encode().lower()); pats.add(f.encode("utf-16-le").lower())
print(f"words {len(words)} spellings {len(pats)}")
files = git = lambda *a: subprocess.run(G + list(a), capture_output=True, check=True).stdout
names = git("diff", "--name-only", BASE, HEAD).decode().split()
targets = [(f"{HEAD}:{n}", git("show", f"{HEAD}:{n}"), set(git("show", f"{BASE}:{n}").splitlines()) if subprocess.run(G + ["cat-file", "-e", f"{BASE}:{n}"]).returncode == 0 else set()) for n in names]
for c in git("rev-list", f"{BASE}..{HEAD}").decode().split():
    targets.append((f"message {c[:7]}", git("log", "-1", "--format=%B", c), set()))
for e in extra:
    targets.append((e, open(e, "rb").read(), set()))
new = base = 0; bl = {}
for name, data, baselines in targets:
    low = data.lower()
    for p in sorted(pats):
        for m in re.finditer(re.escape(p), low):
            ln = data.count(b"\n", 0, m.start()) + 1
            line = data.splitlines()[ln - 1] if data.splitlines() else b""
            isbase = line in baselines
            if isbase: base += 1
            else: new += 1
            ctx = data[max(0, m.start() - 20): m.end() + 20]
            if not isbase: print(f"NEW {name}:{ln} pattern#{sorted(pats).index(p)} ctx={ctx!r}"[:300])
            else: bl.setdefault(name, []).append(ln)
print(f"targets {len(targets)}: NEW hits {new}, hits on base-identical lines {base}")
for k, v in bl.items(): print("BASE-IDENTICAL", k, "lines", sorted(set(v))[:40], "hits", len(v))

# QA-POLICY-B-R2: byte scan of the round's ADDED lines (git diff cd7b6fd 8051c84) and its five commit messages for words given
# ONLY on the command line (never written to a file); five forms each (plain, URL-encoded, quote_plus, backslash-escaped, slug)
# plus UTF-16LE. Controls: a planted line holding word 0 and a planted binary holding word 0 in UTF-16LE. Output masks words.
import re, subprocess, sys, urllib.parse
C = "/private/tmp/claude-501/qpb2/repo"; A = "cd7b6fdd1a4b2de5937795b052a68d793146eb6d"; H = "8051c844fdd9c2df5838b3da83dda1e783d93410"
words = sys.argv[1:]
def forms(w):
    f = {w, urllib.parse.quote(w), urllib.parse.quote_plus(w), re.sub(r"([ !~&()'\"$\\])", r"\\\1", w), re.sub(r"[^a-z0-9]+", "-", w.lower()).strip("-")}
    return [x.encode() for x in f if x] + [w.encode("utf-16-le")]
PAT = [(i, re.compile(re.escape(x), re.I)) for i, w in enumerate(words) for x in forms(w)]
def g(*a): return subprocess.run(["git", "-C", C, *a], capture_output=True, check=True).stdout
def scan(label, lines):
    n = 0
    for k, line in enumerate(lines):
        f = sorted({i for i, p in PAT if p.search(line)})
        if f: n += 1; print(f"  HIT {label}#{k} words {f}")
    return n
diff = g("diff", "--text", A, H)
added = [l[1:] for l in diff.split(b"\n") if l.startswith(b"+") and not l.startswith(b"+++")]
msgs = g("log", "--format=%B%x00", f"{A}..{H}").split(b"\x00")
print("words", len(words), "patterns", len(PAT), "added lines", len(added), "messages", len([m for m in msgs if m.strip()]))
print("added-line hits", scan("added", added))
print("message hits", scan("msg", [l for m in msgs for l in m.split(b"\n")]))
print("control planted line hits", scan("plant", [b"x " + words[0].encode() + b" y"]))
print("control planted binary hits", scan("bin", [b"\x00\x01" + words[0].encode("utf-16-le") + b"\xff"]))

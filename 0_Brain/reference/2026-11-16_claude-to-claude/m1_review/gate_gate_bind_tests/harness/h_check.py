#!/usr/bin/env python3
"""(H) scope and history checks, read-only git verbs over gho. Run: python3 -I -B h_check.py <gho> <lane brief>"""
import hashlib, re, subprocess, sys

G, BRIEF = sys.argv[1], sys.argv[2]
BASE, C1, C2, HEAD = "4aa9104", "8bd1591", "81e30a1", "32d42e0"


def git(*a, ok=True):
    r = subprocess.run(["git", "--no-optional-locks", "-C", G, *a], capture_output=True)
    if ok and r.returncode != 0:
        raise SystemExit(f"git {a}: {r.stderr.decode()}")
    return r.stdout


def show(rev, path):
    return git("show", f"{rev}:{path}")


out = []
p = lambda *s: out.append(" ".join(str(x) for x in s))

# 1. changed paths vs the owned list (brief :125)
OWNED_EXACT = {
    "crates/coagent-daemon/src/gate.rs", "crates/coagent-daemon/src/engine.rs", "crates/coagent-daemon/src/ipc.rs",
    "crates/coagent-mcp/src/main.rs", "crates/coagent-daemon/build.rs", "crates/coagent-mcp/build.rs",
    "scripts/red-controls-daemon.sh", "crates/coagent-daemon/tests/p1p_liveness.rs",
    "crates/coagent-daemon/tests/p1p_taint_persists.rs", "crates/coagent-daemon/tests/la_every_decision.rs",
    "crates/coagent-daemon/tests/p1p_support/mod.rs", "docs/DAEMON.md", "BACKLOG.md", "docs/M0-OUTCOMES.md",
}
OWNED_RE = re.compile(r"^crates/coagent-daemon/tests/gb_[^/]*\.rs$")


def outside(paths):
    return [x for x in paths if x not in OWNED_EXACT and not OWNED_RE.match(x)]


names = git("diff", "--name-only", BASE, HEAD).decode().split()
p("(H1) changed paths base..head:", len(names))
for n in names:
    p("   ", n)
p("(H1) outside the owned list:", outside(names))
ctl = git("diff", "--name-only", "4aa9104~1", BASE).decode().split()
p("(H1) control: range 4aa9104~1..4aa9104 outside owned list ->", len(outside(ctl)), "paths, e.g.", outside(ctl)[:3])
for a, b in [(BASE, C1), (C1, C2), (C2, HEAD)]:
    p(f"(H1) per commit {a}..{b}:", git("diff", "--name-only", a, b).decode().split())

# 2. protected sha256 (brief :129-154)
lines = open(BRIEF).read().splitlines()
prot = []
for l in lines:
    m = re.match(r"^([0-9a-f]{64})  (\S+)$", l)
    if m:
        prot.append((m.group(1), m.group(2)))
p("(H2) protected entries read from the lane brief:", len(prot))
eq = diff = 0
for rev in (BASE, C1, C2, HEAD):
    for h, path in prot:
        got = hashlib.sha256(show(rev, path)).hexdigest()
        if got == h:
            eq += 1
        else:
            diff += 1
            p("   DIFFERENT", rev, path, got)
p(f"(H2) protected sha256: {eq} equal, {diff} different ({len(prot)} paths x 4 revisions)")
h0, path0 = prot[0]
ctl = hashlib.sha256(show(HEAD, path0) + b"x").hexdigest() != h0
p("(H2) control (", path0, "+ 1 byte) caught:", ctl)

# 3. hook blobs, symlinks
for path in ["crates/coagent-hook/src/main.rs", "crates/coagent-hook/build.rs"]:
    ids = {rev: git("rev-parse", f"{rev}:{path}").decode().strip() for rev in (BASE, C1, C2, HEAD)}
    p("(H3)", path, "blob ids:", {k: v[:12] for k, v in ids.items()}, "equal:", len(set(ids.values())) == 1)
p("(H3) git diff --stat base..head -- crates/coagent-hook:", repr(git("diff", "--stat", BASE, HEAD, "--", "crates/coagent-hook").decode()))
for path in ["crates/coagent-daemon/tests/gate/common", "crates/coagent-daemon/tests/gate/gate/gate_hostile"]:
    for rev in (BASE, HEAD):
        p("(H3)", rev, git("ls-tree", rev, path).decode().strip())

# 4. byte prefixes
for path in ["BACKLOG.md", "docs/M0-OUTCOMES.md"]:
    b = show(BASE, path)
    for rev in (C1, C2, HEAD):
        h = show(rev, path)
        p(f"(H4) {path}: base ({len(b)}) prefix of {rev} ({len(h)}):", h.startswith(b))
    h = show(HEAD, path)
    flipped = bytearray(h)
    flipped[len(b) // 2] ^= 1
    p(f"(H4) control {path}: one flipped byte inside the base part -> prefix?", bytes(flipped).startswith(b), "(must be False)")
# 81e30a1's and 32d42e0's M0 change position
for a, b in [(C1, C2), (C2, HEAD)]:
    x, y = show(a, "docs/M0-OUTCOMES.md"), show(b, "docs/M0-OUTCOMES.md")
    i = next((k for k in range(min(len(x), len(y))) if x[k] != y[k]), min(len(x), len(y)))
    p(f"(H4) docs/M0-OUTCOMES.md {a}->{b}: first differing byte at {i}; base length {len(show(BASE, 'docs/M0-OUTCOMES.md'))}; after base: {i >= len(show(BASE, 'docs/M0-OUTCOMES.md'))}")
    x, y = show(a, "BACKLOG.md"), show(b, "BACKLOG.md")
    p(f"(H4) BACKLOG.md {a}->{b}: {a} file prefix of {b}:", y.startswith(x))

# 5. DAEMON.md hunks: every hunk in §3's two rows or §8
d = show(HEAD, "docs/DAEMON.md").decode().splitlines()
heads = [(i + 1, l) for i, l in enumerate(d) if l.startswith("## ")]
def section(n):
    s = None
    for ln, l in heads:
        if ln <= n:
            s = l
    return s
diff = git("diff", "-U0", BASE, HEAD, "--", "docs/DAEMON.md").decode().splitlines()
for l in diff:
    m = re.match(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", l)
    if m:
        st = int(m.group(3)); cnt = int(m.group(4) or 1)
        p(f"(H5) DAEMON.md hunk +{st},{cnt}: section {section(max(st,1))!r}" + (f" lines: {d[st-1][:90]!r}" if cnt and cnt <= 2 else ""))
p("(H5) section headings:", [(ln, l[:40]) for ln, l in heads])

# 6. Cargo files, deps, unsafe and the dark-audit names in added lines
cargo = git("diff", "--stat", BASE, HEAD, "--", "Cargo.toml", "Cargo.lock", "crates/*/Cargo.toml").decode()
p("(H6) Cargo.toml / Cargo.lock / crates/*/Cargo.toml diff --stat:", repr(cargo))
full = git("diff", "-U0", BASE, HEAD).decode().splitlines()
added = [l[1:] for l in full if l.startswith("+") and not l.startswith("+++")]
words = ["unsafe", "OwnerAllow", "decide_with_owner_allow", "decide_with_mode", "bound_sessions"]
for w in words:
    hits = [l for l in added if re.search(r"\b" + re.escape(w) + r"\b", l)]
    p(f"(H6) added lines with {w!r}: {len(hits)}", hits[:3])
ctl_added = added + ["    let x = unsafe { OwnerAllow::new() };"]
p("(H6) control (planted line in a scratch copy of the added lines):",
  {w: sum(bool(re.search(r'\b' + re.escape(w) + r'\b', l)) for l in ctl_added) for w in words[:2]})
p("(H6) added lines in total:", len(added))
print("\n".join(out))

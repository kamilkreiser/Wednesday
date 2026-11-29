#!/usr/bin/env python3
"""R2 item (1) scope, read-only git verbs over gho. usage: python3 -I -B scope.py <gho> <lane brief>"""
import hashlib, re, subprocess, sys
G, BRIEF = sys.argv[1], sys.argv[2]
BASE, R1, HEAD = "4aa9104", "32d42e0", "86c79db"
def git(*a):
    r = subprocess.run(["git", "--no-optional-locks", "-C", G, *a], capture_output=True)
    assert r.returncode == 0, (a, r.stderr)
    return r.stdout
show = lambda rev, p: git("show", f"{rev}:{p}")
OWNED = {"crates/coagent-daemon/src/gate.rs", "crates/coagent-daemon/src/engine.rs", "crates/coagent-daemon/src/ipc.rs",
 "crates/coagent-mcp/src/main.rs", "crates/coagent-daemon/build.rs", "crates/coagent-mcp/build.rs",
 "scripts/red-controls-daemon.sh", "crates/coagent-daemon/tests/p1p_liveness.rs", "crates/coagent-daemon/tests/p1p_taint_persists.rs",
 "crates/coagent-daemon/tests/la_every_decision.rs", "crates/coagent-daemon/tests/p1p_support/mod.rs", "docs/DAEMON.md",
 "BACKLOG.md", "docs/M0-OUTCOMES.md"}
OWNED_RE = re.compile(r"^crates/coagent-daemon/tests/gb_[^/]*\.rs$")
out = lambda paths: [x for x in paths if x not in OWNED and not OWNED_RE.match(x)]
for a, b in ((R1, HEAD), (BASE, HEAD)):
    n = git("diff", "--name-only", a, b).decode().split()
    print(f"(1a) {a}..{b}: {len(n)} changed paths, outside the owned list: {out(n)}")
ctl = git("diff", "--name-only", BASE, "4aa9104~3").decode().split()
print(f"(1a) control: a range that touches other paths ({BASE}..4aa9104~3): {len(ctl)} paths, outside the owned list: {len(out(ctl))}")
# protected sha256 from the lane brief
txt = open(BRIEF).read()
prot = re.findall(r"^([0-9a-f]{64})  (\S+)$", txt, re.M)
print(f"(1b) protected entries parsed from the lane brief: {len(prot)}")
eq = sum(hashlib.sha256(show(HEAD, p)).hexdigest() == h for h, p in prot)
eqb = sum(hashlib.sha256(show(BASE, p)).hexdigest() == h for h, p in prot)
print(f"(1b) equal at {HEAD}: {eq}/{len(prot)}; at {BASE}: {eqb}/{len(prot)}")
h0, p0 = prot[0]
print(f"(1b) control: {p0} plus one byte -> equal? {hashlib.sha256(show(HEAD, p0) + b'x').hexdigest() == h0}")
# hook blobs
for p in ("crates/coagent-hook/src/main.rs", "crates/coagent-hook/build.rs"):
    b = git("rev-parse", f"{BASE}:{p}").decode().strip(); h = git("rev-parse", f"{HEAD}:{p}").decode().strip()
    print(f"(1c) {p}: base {b[:8]} head {h[:8]} equal={b == h}")
b = git("rev-parse", f"{BASE}:crates/coagent-daemon/src/gate.rs").decode().strip(); h = git("rev-parse", f"{HEAD}:crates/coagent-daemon/src/gate.rs").decode().strip()
print(f"(1c) control: gate.rs base {b[:8]} head {h[:8]} equal={b == h}")
print("(1c) hook/policy diff stat 32d42e0..86c79db bytes:", len(git("diff", "--stat", R1, HEAD, "--", "crates/coagent-hook", "crates/coagent-policy")))
# prefixes
for p in ("BACKLOG.md", "docs/M0-OUTCOMES.md"):
    B, M, H = show(BASE, p), show(R1, p), show(HEAD, p)
    print(f"(1d) {p}: base {len(B)} B, 32d42e0 {len(M)} B, head {len(H)} B; base prefix of head: {H.startswith(B)}; 32d42e0 prefix of head: {H.startswith(M)}; 32d42e0 minus final newline prefix of head: {H.startswith(M[:-1] if M.endswith(b'\n') else M)}")
    i = next((k for k in range(min(len(M), len(H))) if M[k] != H[k]), min(len(M), len(H)))
    print(f"      first byte where 32d42e0 and head differ: {i} (32d42e0 length {len(M)}); head adds {len(H) - i} bytes from there; 32d42e0 bytes after it: {M[i:]!r}")
    if p.endswith("M0-OUTCOMES.md"):
        sec = H.rfind(b"\n## ")
        print(f"      the head's last section heading starts at byte {sec + 1}: {H[sec+1:sec+60]!r}; change starts after it: {i > sec}; base length {len(B)} < section start: {len(B) <= sec + 1}")
        lines_m, lines_h = M.split(b"\n"), H.split(b"\n")
        print(f"      lines 32d42e0 {len(lines_m)} head {len(lines_h)}; lines that differ: {[k+1 for k in range(max(len(lines_m),len(lines_h))) if (lines_m[k] if k < len(lines_m) else None) != (lines_h[k] if k < len(lines_h) else None)]}")
    flip = bytearray(H); flip[len(B) // 2] ^= 1
    print(f"      control: one flipped byte inside the base part -> base prefix? {bytes(flip).startswith(B)}")

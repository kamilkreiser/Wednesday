#!/usr/bin/env python3
"""(H) scope checks, by program, over git objects in Q/gho (read verbs only)."""
import hashlib, re, subprocess, sys

G = "/private/tmp/qa-ds-44f38e/gho"
B = "740903aebd9d0d8fe98dd08911f953236abc2cea"
H = "33b6c12a6f381f27a660978216197a40717cb49d"
OWNED = {
    "crates/coagent-daemon/src/ipc.rs", "crates/coagent-daemon/src/engine.rs",
    "crates/coagent-daemon/src/main.rs", "crates/coagent-daemon/tests/ds_service.rs",
    "crates/coagent-daemon/build.rs", "scripts/red-controls-daemon.sh", "docs/DAEMON.md", "BACKLOG.md",
}
PROT = """961c92eda61f5dc18e6e5ba95682f6087a3e6bff7139d71b76cba42bd6964bba  Cargo.toml
cd92a00c34d64befb242c730efa51c9ee0b722ff43d1ea23ee05d2541555ef94  Cargo.lock
5e4349e029542fc8a4d98b266e74c6a1241542faaaaa6d02fbb8a11314c03ce1  scripts/check.sh
a438237a1a3ddcf21a0c376192aa572c457cbd9ebbce18ac033a3c6b061de51f  crates/coagent-daemon/src/audit.rs
37c5ae59c3c95a9b6aabb9aa45cb9e02d5247e964d3457fa4f805d85fef72a34  crates/coagent-daemon/src/gate.rs
4f374ab2b2d2470e30344cb69eceef66e5a2e5c93b861efd951e801d8f4857f8  crates/coagent-daemon/src/watch.rs
915428cf52e3a01c7a070826ecb58b1f1f2574292ef0b3acce69e659d40ab475  crates/coagent-daemon/src/activity.rs
d85f56a597484b7c64f85ee293bba4b987b21ce60ddfdb85e8d6eda3176c1c51  crates/coagent-daemon/src/datadir.rs
87aecf18fb5473b69478f2f50853e08ca4c198b36050849e060a4a2cec106f2a  crates/coagent-daemon/src/relay_child.rs
450c8ed56c14e389953cce335125a62e0b99cded01e118f983603c46d01f0334  crates/coagent-daemon/src/limits.rs
08ed3f585cf09a22bc0e1cc93a7e0b953cb43c37ee7107a66db6336282d0e5c9  crates/coagent-daemon/tests/common/mod.rs
f5a4a3635845e6d4744f314094cba2acde3421f5a70629808163850b2e898040  crates/coagent-daemon/tests/aw_peer.rs
2cd8ee5f41e8c1b325f22f1aacf9a55c722b5cc6f38faa505c691198c010db50  crates/coagent-daemon/tests/dn_help.rs
807f9be8d97c737b06c36120588fd0a75a8a4a6254dde442e678d783a96d72be  crates/coagent-daemon/tests/win_guards.rs
1ee5785a1412318dc71e69602f4c8842eb41d9769ec793cbf88f7a1600290ba0  crates/coagent-daemon/tests/release_audit.rs
a07dac6ae1584034f32402bbf36c04d45d9d8a55e3933b4716147ffea3dbce58  crates/coagent-mcp/src/main.rs
8375470f3ae299b3215fc25d2ebf91475f658d1208f4d5b93ef6597550358015  crates/coagent-hook/src/main.rs"""
TREES = {"crates/coagent-ipc": "4f72ab6774c943cc1980b701a53cc16fa4b0284e",
         "crates/coagent-policy": "46e6464bd5747effc60469522ba6224c310439e3",
         "crates/coagent-audit": "129837332ad09c8ac9b77b13ecbf55ba30f9be14",
         "crates/coagent-audit-host": "7808b4ddc5414b6a3f592a7d647ee54a9de130e7",
         "preview": "69e880c817157f1d20751bdd1cca4d71d9214455"}


def git(*a, check=True):
    p = subprocess.run(["git", "-C", G, *a], capture_output=True)
    if check and p.returncode != 0:
        raise SystemExit("git %s failed: %s" % (a, p.stderr.decode()))
    return p


def show(rev, path):
    p = git("cat-file", "blob", "%s:%s" % (rev, path), check=False)
    if p.returncode != 0:
        return None  # a missing path is refused, never hashed empty
    return p.stdout


def names(a, b):
    return [l for l in git("diff", "--name-only", a, b).stdout.decode().splitlines() if l]


out = []
# 1 scope
hn = names(B, H)
outside = [n for n in hn if n not in OWNED]
out.append("H1 diff --name-only %s..%s: %d paths; outside owned: %s" % (B[:7], H[:7], len(hn), outside or "none"))
ctl = [n for n in names("3ab8f12", B) if n not in OWNED]
out.append("H1 control 3ab8f12..740903a: %d paths outside owned (must be >0), e.g. %s" % (len(ctl), ctl[:3]))
# 2 protected sha256
bad = []
missing = []
for line in PROT.splitlines():
    h, p = line.split("  ", 1)
    data = show(H, p)
    if data is None:
        missing.append(p)
    elif hashlib.sha256(data).hexdigest() != h:
        bad.append(p)
out.append("H2 protected sha256 at head: %d checked, differ %s, missing %s" % (len(PROT.splitlines()), bad or "none", missing or "none"))
out.append("H2 control: a missing path -> %r (refused, not hashed)" % (show(H, "crates/coagent-daemon/src/NO_SUCH_FILE.rs"),))
tb = []
for p, t in TREES.items():
    r = git("rev-parse", "%s:%s" % (H, p)).stdout.decode().strip()
    if r != t:
        tb.append((p, r))
out.append("H2 tree ids at head: %d checked, differ %s" % (len(TREES), tb or "none"))
# 3 BACKLOG prefix
bb, hb = show(B, "BACKLOG.md"), show(H, "BACKLOG.md")
out.append("H3 BACKLOG base %d bytes, head %d bytes, base is byte prefix: %s" % (len(bb), len(hb), hb.startswith(bb)))
flip = bytearray(bb)
flip[len(flip) // 2] ^= 1
out.append("H3 control (one byte flipped in base copy): prefix -> %s (must be False)" % hb.startswith(bytes(flip)))
# 4 unsafe / deps
d = git("diff", "-U0", B, H).stdout.decode(errors="replace")
added = [l[1:] for l in d.splitlines() if l.startswith("+") and not l.startswith("+++")]
un = [l for l in added if re.search(r"\bunsafe\b", l)]
out.append("H4 added lines with `unsafe`: %d %s" % (len(un), un))
cd = [n for n in hn if n.endswith("Cargo.toml") or n.endswith("Cargo.lock")]
out.append("H4 Cargo.toml/Cargo.lock in diff: %s" % (cd or "none"))
# 5 engine.rs hunks
e = git("diff", "-U0", B, H, "--", "crates/coagent-daemon/src/engine.rs").stdout.decode()
hunks = [l for l in e.splitlines() if l.startswith("@@")]
out.append("H5 engine.rs hunks: %s" % hunks)
print("\n".join(out))

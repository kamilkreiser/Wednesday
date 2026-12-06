#!/usr/bin/env python3
"""(H) the product's core untouched: scope, forbidden folders, root Cargo.toml diff, protected
hashes and tree ids, BACKLOG prefix, each with its control. Read verbs on Q/gho only."""
import hashlib, subprocess, sys

G = "/private/tmp/qa-as-b4011c/gho"
B = "740903aebd9d0d8fe98dd08911f953236abc2cea"
H = "96375ada9df88c610ddf0d2c938b597bafc5784e"
FORBID = ["apps/desktop/src-tauri/src/plugin/", "apps/desktop/src-tauri/src/service/",
          "apps/desktop/templates/", "apps/desktop/scripts/", "apps/desktop/ui/text/"]
ok = True


def git(*a, check=True):
    p = subprocess.run(["git", "-C", G, *a], capture_output=True)
    if check and p.returncode != 0:
        raise RuntimeError("git %s: %s" % (a, p.stderr.decode()))
    return p


def say(cond, what):
    global ok
    ok &= cond
    print(("PASS " if cond else "FAIL ") + what)


def allowed(p):
    if p in ("Cargo.toml", "BACKLOG.md"):
        return True
    return p.startswith("apps/desktop/") and not any(p.startswith(f) for f in FORBID)


names = git("diff", "--name-only", B, H).stdout.decode().split()
bad = [p for p in names if not allowed(p)]
say(len(names) == 32 and not bad, "scope: %d paths, outside the allowed set: %s" % (len(names), bad))
ctl = git("diff", "--name-only", "3ab8f12", B).stdout.decode().split()
cbad = [p for p in ctl if not allowed(p)]
say(len(cbad) > 0, "control scope (3ab8f12..B): %d paths outside the set (must be >0)" % len(cbad))

for f in FORBID:
    out = git("ls-tree", "-r", "--name-only", H, "--", f).stdout.decode().strip()
    say(out == "", "nothing at H under %s" % f)
cui = git("ls-tree", "-r", "--name-only", H, "--", "apps/desktop/ui").stdout.decode().split()
say(len(cui) == 3, "control: ls-tree over apps/desktop/ui prints %d names %s" % (len(cui), cui))

d = git("diff", "-U0", B, H, "--", "Cargo.toml").stdout.decode().splitlines()
body = [l for l in d if l.startswith(("@@", "-", "+")) and not l.startswith(("---", "+++"))]
want = ['@@ -20 +20 @@ members = [', '-exclude = ["spikes"]', '+exclude = ["spikes", "apps/desktop"]']
say(body == want, "root Cargo.toml diff is exactly the exclude line: %s" % body)


def sha(rev, path):
    p = git("show", "%s:%s" % (rev, path), check=False)
    if p.returncode != 0:
        return None
    return hashlib.sha256(p.stdout).hexdigest()


PROT = {"Cargo.lock": "cd92a00c34d64befb242c730efa51c9ee0b722ff43d1ea23ee05d2541555ef94",
        "deny.toml": "4ce016092ac1764c4adba291d8d044f26d90debf1b1331088e248590d2c58b44",
        "rust-toolchain.toml": "6b1cf8341d9a08d76c6deb1e9df90a0b208d0ef0d00ee05e0173e9cd4f0f425d",
        ".gitignore": "2757b26c8f08bedda9a8bba3856c292f0fae06ac68dd897e1760223bfe016e00",
        "scripts/check.sh": "5e4349e029542fc8a4d98b266e74c6a1241542faaaaa6d02fbb8a11314c03ce1"}
for p, v in PROT.items():
    b, h = sha(B, p), sha(H, p)
    say(b == v and h == v, "%s sha256 B=%s H=%s" % (p, b, h))
say(sha(H, "apps/desktop/no-such-file") is None, "control: an absent path is refused, not hashed")
for t, v in (("crates", "d7a6b7c337d8eaf4464a683115f0ab41757d2c31"), ("preview", "69e880c817157f1d20751bdd1cca4d71d9214455"),
             ("scripts", None), ("docs", None), ("spikes", None), ("ci", None)):
    b = git("rev-parse", "%s:%s" % (B, t)).stdout.decode().strip()
    h = git("rev-parse", "%s:%s" % (H, t)).stdout.decode().strip()
    say(b == h and (v is None or b == v), "tree %s B=%s H=%s" % (t, b, h))

bb = git("show", B + ":BACKLOG.md").stdout
hb = git("show", H + ":BACKLOG.md").stdout
say(hb[:len(bb)] == bb and len(hb) > len(bb), "BACKLOG.md at B (%d bytes) is a byte prefix of H (%d bytes)" % (len(bb), len(hb)))
flip = bytearray(bb)
flip[1000] ^= 1
say(hb[:len(flip)] != bytes(flip), "control: one flipped byte at 1000 is reported (not a prefix)")
print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)

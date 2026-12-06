#!/usr/bin/env python3
"""(H) members and resolve: cargo metadata --locked at Q/b and Q/h compared after the prefix swap."""
import hashlib, json, os, subprocess, sys
Q = "/private/tmp/qa-as-b4011c"
env = {k: v for k, v in os.environ.items() if not k.startswith(("CARGO", "RUSTUP", "COAGENT"))}
env.update({"RUSTUP_HOME": Q + "/tools/rustup", "CARGO_HOME": Q + "/tools/cargo", "RUSTUP_TOOLCHAIN": "1.100.0",
            "TMPDIR": Q + "/tools/tmp", "PATH": Q + "/tools/cargo/bin:" + os.environ["PATH"]})


def meta(tree):
    lock = open(tree + "/Cargo.lock", "rb").read()
    p = subprocess.run(["cargo", "metadata", "--format-version", "1", "--locked"], cwd=tree, env=env, capture_output=True)
    assert p.returncode == 0, p.stderr.decode()
    after = open(tree + "/Cargo.lock", "rb").read()
    return json.loads(p.stdout), hashlib.sha256(lock).hexdigest(), hashlib.sha256(after).hexdigest()


mb, lb0, lb1 = meta(Q + "/b")
mh, lh0, lh1 = meta(Q + "/h")
sw = lambda o: json.loads(json.dumps(o).replace(Q + "/b", Q + "/h"))
wb, wh = sw(mb["workspace_members"]), mh["workspace_members"]
rb, rh = sw(mb["resolve"]), mh["resolve"]
print("members B=%d H=%d equal=%s" % (len(wb), len(wh), wb == wh))
print("resolve nodes B=%d H=%d equal=%s" % (len(rb["nodes"]), len(rh["nodes"]), rb == rh))
print("root Cargo.lock sha256 B before/after %s %s ; H before/after %s %s" % (lb0, lb1, lh0, lh1))
# control: one member removed must differ
print("control: members with one removed differ: %s" % (wb[1:] != wh))
names = sorted(m.split("#")[0].rsplit("/", 1)[-1] for m in wh)
print("members:", names)
ok = wb == wh and rb == rh and lb0 == lb1 == lh0 == lh1 == "cd92a00c34d64befb242c730efa51c9ee0b722ff43d1ea23ee05d2541555ef94"
print("ALL PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)

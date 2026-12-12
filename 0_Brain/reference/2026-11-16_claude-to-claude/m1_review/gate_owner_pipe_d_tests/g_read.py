"""g_read.py <MG> : (G) step 2 by read verbs (Python sets), step 3 in a clone of my own under Q/g. Conflict text goes out as hex only."""
import subprocess, sys, re, os, hashlib
repo = "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files"; H = "8d69cc56b508396fa2e39b3051f38b84a50726ca"; MG = sys.argv[1]
B = "1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac"; Q = "/private/tmp/qop"
E = "/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_owner_pipe_d_tests"
def g(*a, ok=True):
    r = subprocess.run(["git", "-C", repo, *a], capture_output=True, text=True)
    if ok: assert r.returncode == 0, r.stderr
    return r.stdout if ok else r.returncode
print("cat-file", g("cat-file", "-t", MG).strip())
MB = g("merge-base", H, MG).strip(); print("base of the two", MB, "== B:", MB == B, "| H ancestor of MG: rc", g("merge-base", "--is-ancestor", H, MG, ok=False), "| B ancestor of MG: rc", g("merge-base", "--is-ancestor", B, MG, ok=False))
a, b = [{p for p in g("diff", "--name-only", MB, x).split("\n") if p} for x in (MG, H)]
c = sorted(a & b)
print("MB..MG", len(g("rev-list", f"{MB}..{MG}").split()), "commits,", len(a), "paths; MB..H", len(b), "paths; both sides:", c)
print("control, a planted path in both:", sorted((a | {"planted"}) & (b | {"planted"}) - (a & b)))
for p in c: print("  ", p, "| main", g("diff", "--numstat", MB, MG, "--", p).split("\t")[:2], "| lane", g("diff", "--numstat", MB, H, "--", p).split("\t")[:2])
print("main's paths:", sorted(a))
for t in ["Cargo.lock", "Cargo.toml", "rust-toolchain.toml"] + ["crates/" + x for x in g("ls-tree", "--name-only", f"{MB}:crates").split()]:
    i, j = [g("rev-parse", f"{x}:{t}").strip() for x in (MB, MG)]
    if i != j: print("changed by main:", t)
env = dict(os.environ, HOME=f"{Q}/home", GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1")
pre = ["git", "-c", "user.name=qop", "-c", "user.email=qop@invalid", "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null"]
def w(*a):
    r = subprocess.run(pre + list(a), capture_output=True, text=True, env=env); print("$ git", " ".join(x if len(x) < 60 else x[:57] + "..." for x in a), "-> rc", r.returncode, (r.stdout + r.stderr).strip()[:900].replace("<" * 7, "[7 lt]").replace(">" * 7, "[7 gt]")); return r
assert not os.path.exists(f"{Q}/g") and not os.path.exists(f"{Q}/mg"), "Q/g or Q/mg exists"
w("clone", "--no-hardlinks", "--quiet", repo, f"{Q}/g")
w("-C", f"{Q}/g", "checkout", "--quiet", "--detach", H)
w("-C", f"{Q}/g", "merge", "--no-ff", "--no-edit", MG)
bad = [p for p in w("-C", f"{Q}/g", "diff", "--name-only", "--diff-filter=U").stdout.split("\n") if p]
print("conflicted paths:", bad)
for p in bad:
    d = open(f"{Q}/g/{p}", "rb").read(); L = d.split(b"\n"); k = 0; st = None
    for i, l in enumerate(L):
        if l.startswith(b"<" * 7): st = i; k += 1
        elif l == b"=" * 7 and st is not None: mid = i
        elif l.startswith(b">" * 7): print(f"   {p}: hunk {k} at line {st+1}: lane {mid-st-1} lines, main {i-mid-1} lines"); st = None
    hunks = subprocess.run(pre + ["-C", f"{Q}/g", "diff", "--", p], capture_output=True, env=env).stdout
    n = "joined_" + p.replace("/", "_") + ".diff"
    x = hunks.hex(); open(f"{E}/{n}.hex", "w").write("\n".join(x[i:i+64] for i in range(0, len(x), 64)) + "\n")
    open(f"{E}/{n}.hex.raw_sha256", "w").write(hashlib.sha256(hunks).hexdigest() + "\n"); print("   stored", n + ".hex", len(hunks), "raw bytes")
# build.rs and the red script as they stand in the clone: both sides' lines present?
for p in ["crates/coagent-daemon/build.rs", "scripts/red-controls-daemon.sh", "docs/DAEMON.md", "BACKLOG.md"]:
    t = open(f"{Q}/g/{p}").read().split("\n")
    for nm, s in (("main", MG), ("lane", H)):
        add = [l[1:] for l in g("diff", "-U0", MB, s, "--", p).split("\n") if l.startswith("+") and not l.startswith("+++")]
        import collections
        miss = collections.Counter(add) - collections.Counter(t); print(f"   {p}: {nm}'s {len(add)} added lines, missing in the joined file: {sum(miss.values())}")
ms, hs = [g("show", f"{s}:crates/coagent-daemon/build.rs") for s in (MG, H)]
print("main's build.rs names COAGENT_RED_OP", ms.count("COAGENT_RED_OP"), "times (COAGENT_RED_SW", ms.count("COAGENT_RED_SW"), "); the lane's names COAGENT_RED_SW", hs.count("COAGENT_RED_SW"), "times")
def rows(s):
    L = g("show", f"{s}:scripts/red-controls-daemon.sh").split("\n"); i = L.index("ROWS=("); return len([l for l in L[i+1:L.index(")", i)] if l.startswith('  "')])
print("ROWS: base", rows(MB), "main", rows(MG), "lane", rows(H), "-> joined", rows(MG) + rows(H) - rows(MB))

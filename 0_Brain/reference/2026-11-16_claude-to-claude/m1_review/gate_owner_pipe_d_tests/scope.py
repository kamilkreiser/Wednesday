import subprocess, re, fnmatch, hashlib
repo = "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files"
H = "8d69cc56b508396fa2e39b3051f38b84a50726ca"; B = "1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac"
LB = "/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-11_coagent_OWNER-PIPE-D_brief.md"
def git(*a, ok=True):
    r = subprocess.run(["git", "-C", repo, *a], capture_output=True)
    if ok: assert r.returncode == 0, r.stderr
    return r.stdout
def show(s, p): return git("show", f"{s}:{p}")
def say(name, ok, ctl): print(f"{'OK  ' if ok else 'DIFF'} control {'fired' if ctl else 'SILENT'} | {name}")
D = "crates/coagent-daemon/"
PAT = [D+"src/owner.rs", D+"src/main.rs", D+"src/lib.rs", D+"tests/op_*.rs", D+"tests/op_support/mod.rs", D+"build.rs",
       "scripts/red-controls-daemon.sh", "docs/DAEMON.md", "BACKLOG.md", "docs/M0-OUTCOMES.md"]
open("/private/tmp/qop/owned.txt", "w").write("\n".join(PAT) + "\n")
def outside(ps): return [p for p in ps if not any(fnmatch.fnmatchcase(p, q) for q in PAT)]
names = git("diff", "--name-only", B, H).decode().split()
print(git("diff", "--numstat", B, H).decode())
say(f"paths {len(names)}, outside: {outside(names)}", not outside(names), outside(names + [D+"src/gate.rs"]) == [D+"src/gate.rs"])

# inserts of new over base: list of (index in base lines before which it goes, lines) or None if a base line is gone
import difflib
def inserts(b, h):
    sm = difflib.SequenceMatcher(None, b, h, autojunk=False); out = []
    for t, i1, i2, j1, j2 in sm.get_opcodes():
        if t == "equal": continue
        if t != "insert": return None
        out.append((i1, h[j1:j2]))
    return out
def lines(s, p): return show(s, p).decode().split("\n")
# main.rs: places by anchor text at B
bm, hm = lines(B, D+"src/main.rs"), lines(H, D+"src/main.rs")
def one(txt):
    i = [k for k, l in enumerate(bm) if l == txt]; assert len(i) == 1, (txt, i); return i[0]
p1 = one("    let mut gate_dirs: Vec<PathBuf> = vec![];") + 1
p2 = one("        let v = match a.as_str() {")
p3 = one('        eprintln!("coagentd: --data-dir is required\\n{USAGE}");') + 3
p4 = one("    match coagent_daemon::run(cfg).await {")
places = {p1, p2, p3, p4}
def main_ok(h):
    ins = inserts(bm, h)
    return ins is not None and all(any(abs(i - p) == 0 or (bm[p-1:p] and i == p) for p in places) for i, _ in ins), ins
ok, ins = main_ok(hm)
if not ok:  # difflib may slide an insert over an equal line (a closing brace): use git's own hunks
    hk = re.findall(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", git("diff", "-U0", B, H, "--", D+"src/main.rs").decode(), re.M)
    print("git hunks", hk, "places (0-based base index)", sorted(places)); ok = all(int(a) in places and c == "0" for a, c, _, _ in hk)
bad = hm[:60] + ["// planted"] + hm[60:]; ok2, _ = main_ok(bad)
say(f"main.rs: places {sorted(places)}, inserts {[(i, len(l)) for i, l in ins]}", ok, not ok2)
for i, l in ins: print("   ", i, l)
bl, hl = lines(B, D+"src/lib.rs"), lines(H, D+"src/lib.rs"); il = inserts(bl, hl)
say(f"lib.rs: {il}, between {bl[il[0][0]-1]!r} and {bl[il[0][0]]!r}", len(il) == 1 and il[0][1] == ["pub mod owner;"], inserts(bl, hl + ["x"]) != il)
for p in [D+"build.rs", "scripts/red-controls-daemon.sh", "docs/DAEMON.md"]:
    b, h = lines(B, p), lines(H, p); x = inserts(b, h); k = h.index(b[40]); dropped = h[:k] + h[k+1:]
    say(f"{p}: inserts (base index, lines) {[(i, len(l)) for i, l in x] if x else x}", x is not None, inserts(b, dropped) is None or len(b[40]) == 0)
    for i, l in x: print("    after", repr(b[i-1][:70]), "| first", repr(l[0][:80]), "| last", repr(l[-1][:80]), "| before", repr(b[i][:60] if i < len(b) else "<end>"))
for p in ["BACKLOG.md", "docs/M0-OUTCOMES.md"]:
    b, h = show(B, p), show(H, p); fl = bytearray(h); fl[len(b)//2] ^= 1
    say(f"{p}: base {len(b)} a prefix of {len(h)}", h.startswith(b), not bytes(fl).startswith(b))
tab = re.findall(r"^([0-9a-f]{64})  (\S+)$", open(LB).read(), re.M)
def chk(t): return [p for s, p in t if hashlib.sha256(show(H, p)).hexdigest() != s]
t2 = [("0"*64, tab[0][1])] + tab[1:]
say(f"protected sha256: {len(tab)} pairs, differing {chk(tab)}", len(tab) == 24 and not chk(tab), chk(t2) == [tab[0][1]])
a, b = git("rev-parse", f"{B}:apps").strip(), git("rev-parse", f"{H}:apps").strip()
say(f"apps tree {a.decode()[:10]} {b.decode()[:10]}", a == b, git("rev-parse", f"{B}:docs") != git("rev-parse", f"{H}:docs"))
add = [l[1:] for l in git("diff", "-U0", B, H, "--", "crates").decode().split("\n") if l.startswith("+") and not l.startswith("+++")]
pub = re.compile(r"^\s*pub(\([^)]*\))?\s")
c = [l for l in ["pub fn x() {}", "    pub(crate) fn y() {}"] if pub.match(l)]
print(f"added lines under crates: {len(add)}; pub control {len(c)}/2")
for l in add:
    if pub.match(l): print("   pub:", l.strip()[:110])
uns = [l for l in add if re.search(r"\bunsafe\b", l)]
say(f"unsafe in added lines: {uns}", not [u for u in uns if not u.strip().startswith("//")], bool(re.search(r"\bunsafe\b", "    unsafe {")))
man = [p for p in git("ls-tree", "-r", "--name-only", H).decode("utf8", "replace").split("\n") if p.endswith(("Cargo.toml", "Cargo.lock"))]
say(f"{len(man)} manifests and locks, changed {[p for p in man if p in names]}", not [p for p in man if p in names], len(man) > 5)
ex = [p for p in names if "/tests/" in p and subprocess.run(["git", "-C", repo, "cat-file", "-e", f"{B}:{p}"], capture_output=True).returncode == 0]
say(f"test files changed that exist at B: {ex}", not ex, subprocess.run(["git", "-C", repo, "cat-file", "-e", f"{B}:{D}tests/ipc.rs"]).returncode == 0)
def rows(s):
    L = lines(s, "scripts/red-controls-daemon.sh"); i = L.index("ROWS=("); j = L.index(")", i)
    return [l for l in L[i+1:j] if l.startswith('  "')]
rb, rh = rows(B), rows(H)
print(f"ROWS entries (two spaces and a quote, inside ROWS): B {len(rb)} H {len(rh)}; new:"); [print("   ", r) for r in rh if r not in rb]
t = [l for l in add if l.strip() == "#[test]"]; print("added #[test] lines", len(t))

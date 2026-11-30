"""Each sentence read as a predicate and run against the redactor on generated inputs. The oracles
are written from the words (the token end and the domain test from the doc comment), not from the
code. A control oracle for each family MUST report violations.
usage: sweep.py <probe binary> <logs dir>"""
import itertools, os, random, subprocess, sys

binary, logs = sys.argv[1:3]
rng = random.Random(0x9AE6)


def run(inputs, name):
    path = os.path.join(logs, f"sweep_{name}_inputs.tsv")
    with open(path, "w") as f:
        for i, t in enumerate(inputs):
            f.write(f"{i}\t{t.encode().hex()}\n")
    out = subprocess.run([binary, path], capture_output=True, text=True, check=True).stdout.splitlines()
    assert len(out) == len(inputs)
    res = []
    for line in out:
        _, spans, p, _r = line.split("\t")
        res.append([tuple(map(int, s.split("-"))) for s in spans.split(",") if s])
    return res


def masked_at(spans, at):
    return any(s <= at < e for s, e in spans)


# ---- the domain test of the doc comment, on a string
def dom_ok(d):
    labels = d.split(".")
    if len(labels) < 2 or any(l == "" for l in labels):
        return False
    last = labels[-1]
    return (len(last) >= 2 and last.isascii() and last.isalpha()) or last[:4].lower() == "xn--"


def rule_domain_len(run_):
    t = run_.rstrip(".-")
    if dom_ok(t):
        return len(t)
    for k in range(len(t), 0, -1):
        p = run_[:k].rstrip(".-")
        if dom_ok(p):
            return len(p)
    return None


DOMCH = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.-")

# ---- family A: S-8 (glued, other user), S-12, S-15, S-16 (glued, the user git)
users = ["git", ".git", "..git", "alice", "GIT", "Git", "legit", "x.git", "deploy", "git+x", "a"]
hosts = ["b.example", "host.example.com", "b.example.", "b3.example", "b.ex4mple", "x.y.example",
         "b.example-", "b.example1", "b.example9x", "b", "localhost", "192.0.2.1", "b.e"]
schemes = ["https", "http", "ssh", "HTTPS", "file", "ftp", "s3", "h2", "http2", "svn+ssh", "git+ssh",
           "x-y", "a.b", "a.bb", "a1.bb", "a1.b", "com.apple", "chrome-extension", "web+x", "x.", "x-",
           "a2", "2a", "ab1cd", "xn--p1ai", "z", "zz", "coap+tcp", "ms-word", "iris.beep"]
A = []
for u, h, s in itertools.product(users, hosts, schemes):
    A.append((u, h, s, f"{u}@{h}{s}://x.example/p"))
res = run([a[3] for a in A], "A")
cnt = dict(n=len(A), git_cond=0, git_cond_bad=0, git_nocond=0, git_nocond_masked=0, git_nocond_kept=0,
           git_noaddr=0, other_addr=0, other_addr_bad=0, naive_git=0, naive_bad=0, s16_bad=0, oracle_diff=0)
examples = {"s16": [], "naive": [], "git_nocond_kept": [], "other": [], "cond": []}
for (u, h, s, text), spans in zip(A, res):
    at = text.index("@")
    run_ = h + s
    assert set(run_) - {"+"} <= DOMCH
    cut = run_.split("+")[0]
    k = rule_domain_len(cut)
    addr = k is not None
    whole = addr and "+" not in run_ and k == len(run_)
    is_git = u.lstrip(".") == "git"
    m = masked_at(spans, at)
    # my model of the code, to show the oracle's parse agrees with the product
    model = addr and not (is_git and whole)
    cnt["oracle_diff"] += model != m
    if is_git:
        if not addr:
            cnt["git_noaddr"] += 1
        elif whole:
            cnt["git_cond"] += 1
            if m:
                cnt["git_cond_bad"] += 1; examples["cond"].append(text)
        else:
            cnt["git_nocond"] += 1
            cnt["git_nocond_masked" if m else "git_nocond_kept"] += 1
            if not m:
                examples["git_nocond_kept"].append(text)
        # S-16 as committed: every address of git glued to a following link stays readable
        if addr and m:
            cnt["s16_bad"] += 1; examples["s16"].append(text)
        # CONTROL (and the naive reading): "the scheme word is made of domain characters"
        if addr and "+" not in s:
            cnt["naive_git"] += 1
            if m:
                cnt["naive_bad"] += 1; examples["naive"].append(text)
    elif addr:
        cnt["other_addr"] += 1
        if not m:
            cnt["other_addr_bad"] += 1; examples["other"].append(text)
print("family A (glued):", cnt)
for k, v in examples.items():
    pick = [x for x in v if "b.example" in x][:6] or v[:6]
    print(f"  {k}: {len(v)} e.g. {pick}")

# ---- family B: S-1, S-4, S-6, S-8, S-11, S-13 outside a link's user-info part
STOP = set(" \t\n\x0c\r\"'<>`")


def token_after(t, stop=STOP):
    for i, c in enumerate(t):
        if c in stop or ord(c) >= 0x80:
            return t[:i]
    return t


users = ["git", ".git", "alice", "GIT", "legit", "x.git", "git+x", "a", "-git", "git."]
hosts = ["host.example", "example.org", "a.b.example", "x.xn--p1ai"]
prefixes = ["", "see ", "https://x.example/p?to=", "https://x.example/", "see ://", "https://x.example.com,", "mailto:", "(", "user:"]
atoms = ["/", "~", ".git", "a", "x", " ", "\t", ")", ",", ";", '"', "'", "<", ">", "`", "\u00e9", "\x0b", ":", ".", "-", "git", "#", "?"]
tails = {"", "~", "/", "/x", "~/x", "~bob/x", "repo", "repo.git", "repo.git)", "repo.git,", "x y/z", "22", "file.txt"}
while len(tails) < 1500:
    tails.add("".join(rng.choice(atoms) for _ in range(rng.randint(1, 6))))
tails = sorted(tails)
B = []
for tail in tails:
    for _ in range(14):
        u, h, p = rng.choice(users), rng.choice(hosts), rng.choice(prefixes)
        if tail in ("", "~", "/", "/x", "~/x"):
            pass
        B.append((u, p, tail, f"{p}{u}@{h}:{tail}"))
for tail in ["", "~", "/", "/x", "~/x", "~bob/x", "repo", "repo.git", "repo.git)", "repo.git,", "x y/z"]:
    for u, h, p in itertools.product(users, hosts, prefixes):
        B.append((u, p, tail, f"{p}{u}@{h}:{tail}"))
res = run([b[3] for b in B], "B")
names = ["S-1 git, token holds / or ends .git => kept",
         "S-4 token is ~ alone: kept iff user git",
         "S-6 corrected: after : comes / or ~ => other user masked, git kept",
         "S-8/S-11 kept => user git and (token ~.. or / or .git)",
         "converse of S-8: user git and (token ~.. or / or .git) => kept",
         "S-13 git, no / no leading ~ no .git end => masked",
         "S-8 other user before : => masked",
         "CONTROL: token also ends at ) and , (a wrong reading) must report",
         "CONTROL: any user kept like git (a wrong rule) must report"]
n = [0] * len(names); bad = [0] * len(names); ex = [[] for _ in names]


def judge(i, cond_ok, text):
    n[i] += 1
    if not cond_ok:
        bad[i] += 1
        if len(ex[i]) < 4:
            ex[i].append(text)


for (u, p, tail, text), spans in zip(B, res):
    at = text.index("@", len(p))
    m = masked_at(spans, at)
    tok = token_after(tail)
    git = u.lstrip(".") == "git"
    a = tok.startswith("~") or "/" in tok or tok.endswith(".git")
    if git and ("/" in tok or tok.endswith(".git")):
        judge(0, not m, text)
    if tok == "~":
        judge(1, (not m) == git, text)
    if tail[:1] in ("/", "~"):
        judge(2, (not m) == git, text)
    if not m:
        judge(3, git and a, text)
    if git and a:
        judge(4, not m, text)
    if git and not a:
        judge(5, m, text)
    if not git:
        judge(6, m, text)
    tok2 = token_after(tail, STOP | {")", ","})
    a2 = tok2.startswith("~") or "/" in tok2 or tok2.endswith(".git")
    judge(7, (not m) == (git and a2), text)
    judge(8, (not m) == a, text)
print("family B (outside user-info):", len(B), "inputs")
for i, name in enumerate(names):
    print(f"  {name}: judged {n[i]}, violations {bad[i]} {ex[i] if bad[i] else ''}")

# ---- family C: inside a link's user-info part (users with no end byte)
C = []
for p, u, h, tail in itertools.product(["ssh://", "https://", "sftp://", "scp://", "http://localhost=", "x://"],
                                       ["git", "alice", "GIT", "legit", "git+x"],
                                       ["host.example.com", "example.org"],
                                       ["~", "/x", "~/x", "/srv/x", "repo", "22", "a.git", ""]):
    C.append((u, p, tail, f"{p}{u}@{h}:{tail}"))
res = run([c[3] for c in C], "C")
kept = sum(not masked_at(s, t.index("@")) for (u, p, tail, t), s in zip(C, res))
other_path = [t for (u, p, tail, t), s in zip(C, res) if u != "git" and tail[:1] in ("/", "~") and not masked_at(s, t.index("@"))]
total_other = sum(1 for u, p, tail, t in C if u != "git" and tail[:1] in ("/", "~"))
print(f"family C (inside user-info): {len(C)} inputs, kept {kept}; S-6 as committed: another user before :/ or :~ KEPT in {len(other_path)} of {total_other}, e.g. {other_path[:4]}")

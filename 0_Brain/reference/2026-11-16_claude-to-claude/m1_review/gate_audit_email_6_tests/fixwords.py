"""The replacement words of my fix list, read as predicates and run against the redactor.
usage: fixwords.py <probe binary> <logs dir>"""
import itertools, os, random, subprocess, sys

binary, logs = sys.argv[1:3]
rng = random.Random(0xF1C5)


def run(inputs, name):
    path = os.path.join(logs, f"fix_{name}_inputs.tsv")
    with open(path, "w") as f:
        for i, t in enumerate(inputs):
            f.write(f"{i}\t{t.encode().hex()}\n")
    out = subprocess.run([binary, path], capture_output=True, text=True, check=True).stdout.splitlines()
    assert len(out) == len(inputs)
    res = []
    for line in out:
        _, spans, p, _r = line.split("\t")
        res.append(([tuple(map(int, s.split("-"))) for s in spans.split(",") if s], bytes.fromhex(p).decode()))
    return res


def accepted(d):
    """'a domain the rule accepts', as the replacement words spell it out."""
    if not d or any(not (c.isascii() and (c.isalnum() or c in ".-")) for c in d):
        return False
    labels = d.split(".")
    if len(labels) < 2 or "" in labels or d[-1] in ".-":
        return False
    last = labels[-1]
    return (len(last) >= 2 and last.isalpha()) or last[:4].lower() == "xn--"


# S-16 replacement line
users = ["git", ".git"]
hosts = ["b.example", "host.example.com", "b.example.", "b..example", "b.example_x", "bb.cc_d.", "b.example-",
         "b.example1", "b.ex4mple", "b", "b_c.example", "192.0.2.1", "localhost", "b.e", "xn--bb.xn--cc"]
atoms = ["a", "b", "https", "http", "2", "1", "+", "-", ".", "ssh", "svn", "xn--", "Z"]
schemes = {"https", "http2", "svn+ssh", "x.", "x-", "git+ssh", "h2", "a1.bb"}
while len(schemes) < 300:
    s = rng.choice(["a", "h", "s", "x", "Z"]) + "".join(rng.choice(atoms) for _ in range(rng.randint(0, 4)))
    schemes.add(s)
A = [(u, h, s, f"{u}@{h}{s}://x.example/p") for u, h, s in itertools.product(users, hosts, sorted(schemes))]
res = run([a[3] for a in A], "s16")
kc = kb = mc = mb = silent = 0
for (u, h, s, text), (spans, p) in zip(A, res):
    name = h + s
    at = text.index("@")
    masked = any(a <= at < b for a, b in spans)
    if accepted(name):
        kc += 1; kb += masked or p != text
    elif any(accepted(name[:k]) for k in range(1, len(name))):
        mc += 1; mb += not masked
    else:
        silent += 1
print(f"S-16 replacement words: {len(A)} inputs; 'stays readable' claimed {kc}, violations {kb}; 'is masked' claimed {mc}, violations {mb}; neither claimed {silent}")
ex = ["git@b.examplehttps://x.example/p", "git@b.example1https://x.example/p", "git@b.examplehttp2://x.example/p", "git@b.examplesvn+ssh://x.example/p"]
want = [ex[0], "[REDACTED]1https://x.example/p", "[REDACTED]2://x.example/p", "[REDACTED]+ssh://x.example/p"]
got = [p for _, p in run(ex, "s16ex")]
print("S-16 replacement examples byte-equal:", got == want, list(zip(ex, got)))
# control: the committed words ("which stays readable", unqualified) over the same inputs
print("control, committed S-16 words: git glued forms with an address that are masked:", mc - mb)

# S-6 replacement comment: outside a link's user-info part, another user before :/ or :~ masked; git kept
users = ["git", ".git", "alice", "GIT", "legit", "x.git", "deploy", "a"]
hosts = ["host.example", "host.example.com", "example.org", "x.xn--p1ai"]
pre = ["", "scp notes.txt ", "https://x.example/p?to=", "https://x.example/", "see ://", "https://x.example.com,", "(", "user:"]
tails = ["/", "~", "/x", "~/x", "~bob/x", "/srv/notes/", "/etc/hosts: fix typo", "~/src$", "/a.git", "//x", "~)", "/,"]
B = [(u, p, f"{p}{u}@{h}:{t}") for u, h, p, t in itertools.product(users, hosts, pre, tails)]
res = run([b[2] for b in B], "s6")
bad = ctl = 0
for (u, p, text), (spans, _) in zip(B, res):
    at = text.index("@", len(p))
    masked = any(a <= at < b for a, b in spans)
    bad += masked != (u.lstrip(".") != "git")
    ctl += masked != True  # control: "every address before :/ or :~ is masked" must report the git ones
print(f"S-6 replacement words: {len(B)} inputs, violations {bad}; control ('every user masked') violations {ctl}")
a = "// The owner's ruling: outside a link's user-info part, an address of a user other than `git`"
b = "// before `:/` or `:~` is masked; the user `git` is kept"
print("S-6 replacement line lengths:", len(a), len(b))

# names that separate a looser parenthetical (one label, or a '_') from the words as now written
sep = [f"git@{h}://x.example/p" for h in ["localhost1https", "localhosthttps", "bb.cc_x.dd", "b_b.examplehttps"]]
for t, (spans, p) in zip(sep, run(sep, "s16sep")):
    name = t[4:t.index("://")]
    claim = "readable" if accepted(name) else ("masked" if any(accepted(name[:k]) for k in range(1, len(name))) else "nothing")
    print(f"separating name {name!r}: words claim {claim}; preview {p!r}; holds: {claim == 'nothing' or (claim == 'readable') == (p == t)}")

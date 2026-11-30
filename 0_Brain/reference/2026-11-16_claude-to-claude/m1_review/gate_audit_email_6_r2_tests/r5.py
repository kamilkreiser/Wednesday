"""R5: the five committed sentences read as predicates over generated inputs.
The code's answers come only from my probe (spans of patterns::emails, preview). Everything the
sentences say is judged by predicates written here from the sentences' own words: the domain test is
W-3's bracket, clause by clause; "inside a link's user-info part" is the documented definition.
argv: <probe binary> <head tree> <git bare repo> <work dir for batch files>"""
import itertools, random, re, subprocess, sys, collections

PROBE, HEAD, GHO, WORK = sys.argv[1:5]
MASK = "[REDACTED]"
LETTERS = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
DIGITS = set("0123456789")
NAMEB = LETTERS | DIGITS | set(".-")
LOCALB = LETTERS | DIGITS | set("._%+-")


# ---------------- the bracket of W-3, clause by clause; `drop` removes one clause (controls)
def accept(n, drop=None):
    if drop != "bytes" and any(c not in NAMEB for c in n):
        return False
    if drop == "bytes" and any(c not in NAMEB | set("+") for c in n):
        return False
    lab = n.split(".")
    if drop != "two" and len(lab) < 2:
        return False
    if drop != "empty" and any(x == "" for x in lab):
        return False
    if drop != "end" and n.endswith((".", "-")):
        return False
    last = lab[-1]
    letters_only = all(c in LETTERS for c in last) or drop == "letters"
    long_enough = len(last) >= (1 if drop == "min2" else 2)
    if drop == "xn":
        xn = False
    elif drop == "anycase":
        xn = last.startswith("xn--")
    else:
        xn = last.lower().startswith("xn--")
    return (letters_only and long_enough) or xn


def front(n, drop=None):
    """longest strictly shorter front part that is such a domain, or None"""
    for k in range(len(n) - 1, 0, -1):
        if accept(n[:k], drop):
            return n[:k]
    return None


# ---------------- inside a link's user-info part (documented definition), on cleaned bytes
FMT = re.compile("[\u00ad\u180e\u200b-\u200f\u202a-\u202e\u2060-\u2064\ufeff]")
TOKEND = set(b" \t\n\x0c\r\"'<>`") | set(range(0x80, 0x100))
INFOEND = set(b"/?#,;)]}|&([{.\\^") | set(range(0, 0x20)) | {0x7F}
SCHEMEB = set(b"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789+.-")


def parts(b):
    out, i = [], 0
    while True:
        p = b.find(b"://", i)
        if p < 0:
            return out
        s = e = p + 3
        while e < len(b) and b[e] not in TOKEND:
            e += 1
        if p > 0 and b[p - 1] in SCHEMEB:
            k = s
            while k < e and b[k] not in INFOEND:
                k += 1
            out.append((s, k))
        i = max(e, s)


def read_address(b, at):
    """what the rule reads as an address at this @: (start, end) or None (documented grammar)"""
    s = at
    while s > 0 and chr(b[s - 1]) in LOCALB:
        s -= 1
    while s < at and b[s] == ord("."):
        s += 1
    if s == at:
        return None
    e = at + 1
    while e < len(b) and chr(b[e]) in NAMEB:
        e += 1
    run = b[at + 1:e].decode().rstrip(".-")
    d = run if accept(run) else front(run)
    return None if d is None else (s, at + 1 + len(d))


# ---------------- probe
def run_probe(texts, tag):
    f = f"{WORK}/{tag}.hex"
    with open(f, "w") as w:
        w.write("".join(t.encode().hex() + "\n" for t in texts))
    p = subprocess.run([PROBE, f], check=True, capture_output=True, text=True)
    rows = []
    for line in p.stdout.split("\n")[:-1]:
        pv, sp, rd = line.split("\t")
        spans = [tuple(map(int, x.split("-"))) for x in sp.split(",") if x]
        rows.append((bytes.fromhex(pv).decode(), spans, bytes.fromhex(rd).decode()))
    assert len(rows) == len(texts), (len(rows), len(texts))
    return rows


percls = collections.Counter()


# ---------------- the pool. A case = (context, user, name, after)
OUT_CTX = ["", "see ", "(", "<", "\"", "'", "`", "[", "to=", "x\n", "git clone ", "scp a ", "mailto:", "x,", "a/", "?",
           "https://x.example/p?to=", "https://x.example/", "https://h/p#", "https://x.example.com,", "http://a;",
           "see ://", "://", "x=://a,https://", "é://", "a@b.example ", "https://x.example/ ", "key: ", "curl -u ",
           "token ", "password=", "https://x.example.com:443/p/", "ssh://a b ", "ssh://h)"]
IN_CTX = ["ssh://", "https://", "x://", "git+ssh://", "a-://", "x.y://", "1://", "see sftp://", "http://localhost=",
          "https://localhost-", "http://localhost:", "ssh://u:", "http://a@", "ssh://alice+", "http://localhost!",
          "scp://q~", "(ssh://"]
USERS = ["git", ".git", "..git", "agit", ".agit", "git2", "GIT", "Git", "gIt", "giT", "git.", "git-", "-git", "_git",
         "%git", "+git", "git+x", "x+git", "x.git", "a-git", "g.it", "gi", "it", "gitx", "gi t", "alice", "bob", "a",
         "first.last", "git%40", "a!git", "x=git", "x:git", "a'git", "jö" "git", "é.git", "\u200bgit", "g\u00adit",
         "a~git", "x@git", "1git", "git1", "root", "u"]
HOSTS = ["b.example", "host.example.com", "B.EXAMPLE", "b-1.example", "b.example.", "b.example-", "b.example1",
         "b.exam2ple", "b.123", "b", "localhost", "192.0.2.1", "b..example", ".b.example", "b.ex_ample", "b.e",
         "-b.example", "b-.example", "b.xn", "b.x", "b.", "b.xn--p1ai", "b.XN--P1AI", "b.Xn--a", "b.xN--9", "b.xn--",
         "xn--a.example", "b.example.xn--", "b.XN--a", "b.example.XN--a", "bücher.example", "b.exämple", "b.example+x", ""]
SCHEMES = ["https", "HTTPS", "HtTp", "http", "ssh", "http2", "1https", "h323", "s3", "svn+ssh", "git+ssh", "coap+tcp",
           "a+b", "+x", "x+", "a-b", "ms-help", "a-", "-a", "--", "a.b", "a.", ".a", "a..b", ".b1", ".ab", "x", "1",
           "-", ".", "", "z39.50r", "xn--a", "XN--a", "Xn--9", "xN--", ".xn--a", ".xN--p1ai", ".XN--", "-xn--", "a_b",
           ".https", "-https", "https-", "https.", "https+1"]
LINK_TAILS = ["://x.example/p", "://", "://u:p@h.example/", "://[::1]/"]
PATH_TAILS = [":/", ":~", ":/srv/x", ":~/r", ":~u", ":/)", ":~\"q", ":/é", "://x.example/p", ":~,", ":/a.git"]


def cases():
    seen = set()

    def emit(c, u, h, w, t, kind):
        k = (c, u, h + w, t)
        if k not in seen:
            seen.add(k)
            yield (c, u, h + w, t, kind)

    allctx = OUT_CTX + IN_CTX
    core_names = [("b.example", w) for w in SCHEMES] + [(h, "https") for h in HOSTS] + [(h, "") for h in HOSTS]
    # 1. every context x every user x the sentences' four names and a spread
    few = [("b.example", w) for w in ("https", "1https", "http2", "svn+ssh", "a-", "a.")] + [("b.xn--p1ai", ""), ("b", "https")]
    for c, u, (h, w), t in itertools.product(allctx, USERS, few, LINK_TAILS[:1] + PATH_TAILS[:4]):
        yield from emit(c, u, h, w, t, "grid-users")
    # 2. every host x every scheme word
    for c, u, h, w, t in itertools.product(["", "see ", "https://x.example/p?to=", "ssh://", "http://localhost="],
                                           ["git", ".git", "agit", "git2", "GIT", "alice"], HOSTS, SCHEMES, LINK_TAILS[:1]):
        yield from emit(c, u, h, w, t, "grid-names")
    # 3. contexts x names x tails for git and another user
    for c, u, (h, w), t in itertools.product(allctx, ["git", "alice"], core_names, LINK_TAILS):
        yield from emit(c, u, h, w, t, "grid-links")
    for c, u, h, t in itertools.product(allctx, ["git", ".git", "agit", "GIT", "alice"], HOSTS, PATH_TAILS):
        yield from emit(c, u, h, "", t, "grid-paths")
    # 4. exhaustive names
    names = set()
    for stem, alpha, n in (("b.example", "a1+-._", 5), ("b", "aB1.-+", 6), ("b.", "aZ1.-+", 6), ("", "a1.-+", 6)):
        for k in range(n + 1):
            for x in itertools.product(alpha, repeat=k):
                names.add(stem + "".join(x))
    for xn in ["".join(p) for p in itertools.product("xX", "nN", "-", "-")] + ["xn-", "xn", "x--", "xm--"]:
        for stem in ("b.", "b.example.", "b.example", "b.a1.", ""):
            for k in range(4):
                for x in itertools.product("a1-.+", repeat=k):
                    names.add(stem + xn + "".join(x))
    for nm in sorted(names):
        for c in ("", "ssh://"):
            for u in ("git", ".git"):
                yield from emit(c, u, nm, "", "://x.example/p", "exhaustive")
        yield from emit("", "alice", nm, "", "://x.example/p", "exhaustive")
    # 5. random compositions
    rnd = random.Random(716573)
    frag = allctx + ["https://", "://", ".", "/", "=", "-", "+", ",", ":", " ", "@", "git", "a@b.example", "http://h", "?q=", "x"]
    for _ in range(150000):
        c = "".join(rnd.choice(frag) for _ in range(rnd.randint(0, 4)))
        u = rnd.choice(USERS + ["git"] * 20)
        h = rnd.choice(HOSTS + ["b.example"] * 10 + ["".join(rnd.choice("abXN1.-") for _ in range(rnd.randint(1, 12)))] * 10)
        w = rnd.choice(SCHEMES + ["".join(rnd.choice("aHxn1+-.") for _ in range(rnd.randint(1, 8)))] * 15)
        t = rnd.choice(LINK_TAILS + PATH_TAILS + ["://git@c.example/", "://x.example/p git@d.examplehttps://y"])
        yield from emit(c, u, h, w, t, "random")


ALL = list(cases())
TEXTS = [c + u + "@" + n + t for c, u, n, t, _ in ALL]
ROWS = run_probe(TEXTS, "pool")
print(f"pool: {len(TEXTS)} inputs; by family {dict(collections.Counter(k for *_, k in ALL))}")


class Tally:
    def __init__(s, name):
        s.name, s.n, s.bad, s.ex = name, collections.Counter(), collections.Counter(), collections.defaultdict(list)

    def add(s, bucket, ok, text, row):
        s.n[bucket] += 1
        if not ok:
            s.bad[bucket] += 1
            if len(s.ex[bucket]) < 6:
                s.ex[bucket].append((text, row[0], row[1]))

    def show(s, examples=True):
        for b in sorted(s.n):
            print(f"  {s.name} [{b}]: judged {s.n[b]}, against {s.bad[b]}")
            if examples:
                for t, pv, sp in s.ex[b][:4]:
                    print(f"      {t!r} -> {pv!r} spans {sp}")


T = collections.defaultdict(lambda: None)


def tally(n):
    if T[n] is None:
        T[n] = Tally(n)
    return T[n]


apart = collections.Counter()
apart_ex = collections.defaultdict(list)


def note(key, text, row):
    apart[key] += 1
    if len(apart_ex[key]) < 4:
        apart_ex[key].append((text, row[0], row[1]))


DROPS = ["bytes", "two", "empty", "end", "letters", "min2", "xn", "anycase"]
for (c, u, name, tail, kind), text, row in zip(ALL, TEXTS, ROWS):
    pv, spans, red = row
    clean = FMT.sub("", text)
    b = clean.encode()
    at = len(FMT.sub("", c + u).encode())
    assert b[at] == ord("@")
    inside = any(s <= at < e for s, e in parts(b))
    where = "inside" if inside else "outside"
    covering = [sp for sp in spans if sp[0] <= at < sp[1]]
    ad = read_address(b, at)
    tally("oracle").add("inside by my definition => no email span", not (inside and covering), text, row)
    if not inside and ad is not None and b[ad[1]:ad[1] + 1] != b":":
        tally("oracle").add("outside, read address not before a colon => exactly that span", covering == [ad], text, row)
    # clause-drop controls: every glued input whose local run is `git`, address read or not
    j = at
    while j > 0 and chr(b[j - 1]) in LOCALB:
        j -= 1
    nm0 = FMT.sub("", name)
    if (not inside and b[j:at].decode().lstrip(".") == "git" and tail.startswith("://") and nm0
            and b[at + 1:].startswith((nm0 + tail).encode()) and ":" not in nm0 and "/" not in nm0):
        for d in [None] + DROPS:
            if accept(nm0, d):
                tally(f"W-3-drop:{d}").add("accepted => readable", not covering, text, row)
            elif front(nm0, d):
                tally(f"W-3-drop:{d}").add("front only => masked", bool(covering), text, row)
    if not inside:
        # the documented grammar against the code: a span exists only where an address is read, and equals it
        if covering and (ad is None or covering[0] != ad):
            tally("grammar").add("span differs from the read address", False, text, row)
        else:
            tally("grammar").add("span agrees or none", True, text, row)
    if ad is None:
        if not inside:
            note(("no address read", "masked" if covering else "no span"), text, row)
        # fall through for W-4/W-5 not applicable
        continue
    s, e = ad
    user = b[s:at].decode()
    lit_dot = u.lstrip(".") != u and user == "git"
    glued_other = user == "git" and FMT.sub("", u).lstrip(".") != "git"
    addr = b[s:e].decode()
    w_u = FMT.sub("", u)
    ucls = ("git" if w_u == "git" else "dots+git" if w_u.lstrip(".") == "git" else
            "rule reads git, written user longer" if user == "git" else
            "contains/resembles git" if "git" in w_u.lower() or w_u in ("gi", "g.it", "gi t") else "another user")
    masked = bool(covering)
    kept_email = not covering
    shown = kept_email and addr in pv

    # ---- W-1
    if b[e:e + 2] in (b":/", b":~"):
        git = user == "git"
        ok = (kept_email if git else covering == [(s, e)])
        for scope in ([where, "all(scope removed)"]):
            tally("W-1").add(f"{scope} / {'git kept' if git else 'other user masked'}", ok, text, row)
        if not inside:
            percls[("W-1", ucls, "kept" if kept_email else "masked")] += 1
        # wrong reading: `.git` counted as another user
        if not inside and lit_dot:
            tally("W-1-alt").add("literal `.git` is another user -> masked", masked, text, row)
        if not inside and glued_other:
            note(("W-1 rule user git, written user differs by a non-local byte", "kept" if kept_email else "masked"), text, row)
        if not inside and git and kept_email and (addr not in pv):
            note(("W-1 git kept by the email rule, hidden by another rule", ""), text, row)
    else:
        if not inside and tail.startswith((":/", ":~")):
            note(("W-1 address read does not stand directly before the colon",
                  "user git" if user == "git" else "other user", "masked" if masked else "no span"), text, row)

    if user != "git" and not inside and tail.startswith("://") and name and ":" not in name and "/" not in name:
        nm = FMT.sub("", name)
        if b[at + 1:].startswith((nm + tail).encode()) and (accept(nm) or front(nm)):
            percls[("outside W-3..5 (other users, no claim) " + ("accepted" if accept(nm) else "front only"), ucls,
                    "kept" if kept_email else "masked")] += 1
    # ---- W-3, W-4, W-5: user git glued to a following link `name://`
    full = FMT.sub("", name + tail).encode()
    if user == "git" and tail.startswith("://") and b[at + 1:].startswith(full) and name and ":" not in name and "/" not in name:
        nm = FMT.sub("", name)
        acc, fr = accept(nm), front(nm)
        if glued_other and not inside:
            note(("W-3..5 rule user git, written user differs by a non-local byte", "kept" if kept_email else "masked"), text, row)
        cls = "accepted" if acc else ("front only" if fr else "neither")
        if not inside:
            percls[("W-3..5 " + cls, ucls, "kept" if kept_email else "masked")] += 1
        if cls == "neither":
            note(("glued: neither the name nor a front part is a domain (but an address was read)", where), text, row)
        for scope in (where, "all(scope removed)"):
            if acc:
                tally("W-3").add(f"{scope} / name accepted => readable (email rule)", kept_email, text, row)
                tally("W-3p").add(f"{scope} / name accepted => readable (in the preview)", shown, text, row)
                tally("W-5").add(f"{scope} / accepted => readable", kept_email, text, row)
            elif fr:
                tally("W-4").add(f"{scope} / front only => masked", covering == [(s, e)] and MASK in pv, text, row)
                tally("W-5").add(f"{scope} / front only => masked", covering == [(s, e)], text, row)
        if not inside:
            # W-3's condition removed (always readable); W-4 without "only"
            tally("W-3-nocond").add("outside / every such address readable", kept_email, text, row)
            tally("W-2-quoted").add("outside / `which stays readable`, unqualified", kept_email, text, row)
            # W-5 read as "the rule accepts after trimming trailing . and -"
            if nm.endswith((".", "-")) and accept(nm.rstrip(".-")):
                tally("W-5-trimread").add("`accepts` read as after trimming => readable", kept_email, text, row)

print()
for n in sorted(k for k in T if T[k] is not None):
    T[n].show(examples=True)
print("\napart (outside a user-info part unless said):")
for k in sorted(apart):
    print(f"  {k}: {apart[k]}")
    for t, pv, sp in apart_ex[k][:3]:
        print(f"      {t!r} -> {pv!r} spans {sp}")

print("\nwhat hides, in the preview, a git address the email rule keeps (accepted name, outside a part):")
why = collections.Counter()
wex = {}
for (c, u, name, tail, kind), text, row in zip(ALL, TEXTS, ROWS):
    if not tail.startswith("://"):
        continue
    clean = FMT.sub("", text)
    b = clean.encode()
    at = len(FMT.sub("", c + u).encode())
    if any(x <= at < y for x, y in parts(b)):
        continue
    ad = read_address(b, at)
    nm = FMT.sub("", name)
    if ad is None or b[ad[0]:at] != b"git" or not accept(nm) or ":" in nm or "/" in nm or not b[at + 1:].startswith((nm + tail).encode()):
        continue
    if any(x <= at < y for x, y in row[1]) or b[ad[0]:ad[1]].decode() in row[0]:
        continue
    # the URL rule's signature: from a `://` to the LAST `@` of the token, with a `:` in between
    ps = [m.end() for m in re.finditer("://", clean[:len(b[:at].decode())])]
    url = False
    if ps:
        seg = clean[ps[0]:len(b[:at].decode())]
        url = ":" in seg and not re.search("[ \t\n\x0c\r\"'<>`]|[^\x00-\x7f]", seg) and "[REDACTED]@" in row[2]
    k = "URL rule (user-info up to this @)" if url else "other"
    why[k] += 1
    wex.setdefault(k, []).append((text, row[2]))
for k, v in why.items():
    print(f"  {k}: {v}")
    for t, r in sorted(wex[k], key=lambda x: len(x[0]))[:6]:
        print(f"      {t!r} -> redact {r!r}")
print("\nper written user, outside a part (sentence, user class, what the email rule did):")
for k in sorted(percls):
    print(f"  {k}: {percls[k]}")

# ---------------- scheme-only URIs glued (not a `scheme://` link): apart
print("\nglued to a scheme-only URI (no `://`):")
mx = []
for w, rest in [("mailto", "alice@y.example"), ("tel", "+15550100"), ("urn", "isbn:1"), ("news", "comp.x"), ("data", "text/plain,hi"),
                ("sip", "bob@y.example"), ("file", "/etc/x"), ("magnet", "?xt=1")]:
    mx.append(f"git@b.example{w}:{rest}")
for t, r in zip(mx, run_probe(mx, "mailto")):
    print(f"  {t!r} -> {r[0]!r} spans {r[1]}")

# ---------------- quoted examples, taken by program from the committed bytes
print("\nexamples from the committed text:")
m0 = open(f"{HEAD}/docs/M0-OUTCOMES.md", encoding="utf-8").read().split("\n")[459]
pairs = re.findall(r"`([^`]*@[^`]*)` gives `([^`]*)`", m0)
res = run_probe([i for i, _ in pairs], "examples")
bad = 0
for k, ((i, o), r) in enumerate(zip(pairs, res)):
    ok = r[0] == o
    bad += not ok
    nm = i.split("@", 1)[1].split("://")[0]
    print(f"  {'W-3' if k == 0 else 'W-4'} {i!r} stated {o!r} got {r[0]!r} equal {ok}; name {nm!r}: accepted {accept(nm)}, front {front(nm)!r}")
print(f"  M0 examples: {len(pairs)} pairs, {bad} differ")
ctl = run_probe([pairs[1][0]], "exctl")[0][0] == pairs[1][1].replace("1https", "1http")
print(f"  control: stated output with one byte removed equals the preview: {ctl}")
msg = subprocess.run(["git", "-C", GHO, "log", "--format=%B", "-1", "ea36af5"], capture_output=True, text=True, check=True).stdout
sent = [l for l in msg.split("\n") if l.startswith("Outside a link's user-info part")]
assert len(sent) == 1
groups = re.findall(r"\(([^()]*)\)", sent[0])
kept, masked_ = groups[0].split(", "), groups[1].split(", ")
inp = [f"git@{n}://x.example/p" for n in kept + masked_]
for n, i, r in zip(kept + masked_, inp, run_probe(inp, "msgex")):
    said = "readable" if n in kept else "masked"
    got = "readable" if not r[1] and r[0] == i else ("masked" if r[1] else "other")
    print(f"  W-5 {n!r} said {said}; {i!r} -> {r[0]!r} spans {r[1]}: {got}; accepted {accept(n)}, front {front(n)!r}")

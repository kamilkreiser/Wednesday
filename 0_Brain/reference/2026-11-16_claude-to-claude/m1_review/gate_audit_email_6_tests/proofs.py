"""P1, P2, P4, P5, P6 of the check brief, from my own clone, each with its control.
usage: proofs.py <gho> <scratch dir> <AE2 brief> <list base> <list head>"""
import hashlib, os, re, subprocess, sys

gho, scratch, ae2brief, lbase, lhead = sys.argv[1:6]
BASE = "945087df630682d89bba4751ab79371842472471"
HEAD = "014c931a24638a9fbc3851259d6a17c932fa3c2c"
fails, ctl_fails = [], []


def git(*a, ok=True):
    r = subprocess.run(["git", "-C", gho, *a], capture_output=True)
    if ok:
        assert r.returncode == 0, (a, r.stderr)
        return r.stdout
    return r


def blob(c, p):
    return git("show", f"{c}:{p}")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def check(name, cond):
    print(f"  {'pass' if cond else 'FAIL'}  {name}")
    if not cond:
        fails.append(name)


def control(name, reported):
    print(f"  {'reported' if reported else 'NOT REPORTED'}  control: {name}")
    if not reported:
        ctl_fails.append(name)


OWNED = {"BACKLOG.md", "docs/M0-OUTCOMES.md", "docs/AUDIT.md",
         "crates/coagent-audit/tests/ae2_email.rs", "crates/coagent-audit/tests/ae3_email.rs",
         "crates/coagent-audit/tests/ae5_email.rs"}

print("P1 scope")
names = git("diff", "--name-only", BASE, HEAD).decode().split()
print("  changed:", names)
check("changed paths are within the owned list", set(names) <= OWNED)
other = git("diff", "--name-only", "4aa910411365fbc5c808ea36a5806ba8ed3ad6b2", BASE).decode().split()
outside = [p for p in other if p not in OWNED]
control(f"range 4aa9104..945087d: {len(outside)} paths outside, redact.rs among them",
        "crates/coagent-audit/src/redact.rs" in outside)
print("  numstat:", git("diff", "--numstat", BASE, HEAD).decode().replace("\n", " | "))
modes = git("diff", "--raw", BASE, HEAD).decode().split("\n")
check("only content modifications, no mode change, add or delete",
      all(l.split()[4] == "M" and l.split()[0][1:] == l.split()[1] for l in modes if l))

print("P2 comment-only .rs")
COMMENT = re.compile(rb"^\s*//")
LIFTED = {"ae2_email.rs": [(227, 227)], "ae3_email.rs": [(352, 353), (549, 549)], "ae5_email.rs": [(12, 14), (81, 81)]}


def strip(b):
    return b"".join(l for l in b.splitlines(keepends=True) if not COMMENT.match(l))


def noncomment_changes(a, b, tag):
    pa, pb = os.path.join(scratch, tag + ".a"), os.path.join(scratch, tag + ".b")
    open(pa, "wb").write(a); open(pb, "wb").write(b)
    r = subprocess.run(["git", "diff", "--no-index", "-U0", pa, pb], capture_output=True)
    body = r.stdout.split(b"\n")
    i = next(k for k, l in enumerate(body) if l.startswith(b"@@"))
    ch = [l for l in body[i:] if l[:1] in (b"-", b"+")]
    hunks = [l for l in body[i:] if l.startswith(b"@@")]
    return ch, [l for l in ch if not COMMENT.match(l[1:])], hunks


for f, lifted in LIFTED.items():
    p = "crates/coagent-audit/tests/" + f
    a, b = blob(BASE, p), blob(HEAD, p)
    ch, non, hunks = noncomment_changes(a, b, "p2_" + f)
    check(f"{f}: {len(ch)} -/+ lines, all whole comment lines (non-comment: {len(non)})", ch and not non)
    check(f"{f}: equal with whole comment lines removed (head sha256 {sha(strip(b))[:16]})", strip(a) == strip(b))
    old = []
    for h in hunks:
        m = re.match(rb"@@ -(\d+)(?:,(\d+))? ", h)
        s, n = int(m.group(1)), int(m.group(2) or 1)
        old.append((s, s + n - 1))
    check(f"{f}: old-side hunks {old} inside the lifted lines {lifted}",
          all(any(x <= s and e <= y for x, y in lifted) for s, e in old))
    # control 1: one code byte changed
    k = b.index(b"check_kept(")
    m1 = b[:k] + b"check_kepT(" + b[k + 11:]
    _, non1, _ = noncomment_changes(a, m1, "p2c1_" + f)
    control(f"{f}: one code byte changed (non-comment lines {len(non1)}, stripped differs {strip(a) != strip(m1)})",
            bool(non1) and strip(a) != strip(m1))
    # control 2: a comment marker removed from a changed head line
    first_plus = next(l[1:] for l in ch if l[:1] == b"+")
    assert b.count(first_plus + b"\n") == 1
    m2 = b.replace(first_plus + b"\n", first_plus.replace(b"//", b"", 1) + b"\n")
    _, non2, _ = noncomment_changes(a, m2, "p2c2_" + f)
    control(f"{f}: a comment marker removed (non-comment lines {len(non2)}, stripped differs {strip(a) != strip(m2)})",
            bool(non2) and strip(a) != strip(m2))

print("P3 test list")
x, y = open(lbase, "rb").read(), open(lhead, "rb").read()
tests = [l for l in y.split(b"\n") if l.endswith(b": test")]
check(f"--list byte-equal base/head ({len(tests)} tests, sha256 {sha(y)})", x == y)
edited = y.replace(b"ae3_tilde_alone_is_kept", b"ae3_tilde_alone_is_kepT", 1)
control("the list with one name edited", edited != y and x != edited)

print("P4 protected")
SEVEN = ["crates/coagent-audit/src/redact.rs", "crates/coagent-audit/build.rs", "crates/coagent-audit/Cargo.toml",
         "scripts/red-controls-audit.sh", "crates/coagent-audit/tests/ae_email.rs",
         "crates/coagent-audit/tests/ae4_email.rs"]
LB = {"crates/coagent-audit/src/redact.rs": "0cd9fc4c", "crates/coagent-audit/build.rs": "14ae3627",
      "crates/coagent-audit/Cargo.toml": "67facec9", "scripts/red-controls-audit.sh": "8f9c82f4",
      "crates/coagent-audit/tests/ae_email.rs": "c5ff368b", "crates/coagent-audit/tests/ae4_email.rs": "2101dca0"}
for p in SEVEN:
    a, b = sha(blob(BASE, p)), sha(blob(HEAD, p))
    check(f"{p}: base {a}  head {b}", a == b and a.startswith(LB[p]))
ta, tb = (git("rev-parse", f"{c}:crates/coagent-audit-host").decode().strip() for c in (BASE, HEAD))
check(f"tree crates/coagent-audit-host: base {ta} head {tb}", ta == tb == "7808b4ddc5414b6a3f592a7d647ee54a9de130e7")
lines = open(ae2brief, encoding="utf-8").read().split("\n")[102:125]
rows = [re.match(r"- `([^`]+)` ([0-9a-f]+)", l) for l in lines]
check(f"23 rows parsed from the AUDIT-EMAIL-2 brief :103-125 ({sum(bool(r) for r in rows)})", len(rows) == 23 and all(rows))
eq = listed = 0
for r in rows:
    p = "crates/coagent-audit/tests/" + r.group(1)
    a, b = sha(blob(BASE, p)), sha(blob(HEAD, p))
    eq += a == b
    listed += a == r.group(2)
    print(f"      {r.group(1)} {a[:16]} {b[:16]} listed {r.group(2)[:16]}")
check(f"23-file program: equal base/head {eq} of 23; equal to the brief's listed value {listed} of 23", eq == 23)
miss = git("show", f"{HEAD}:crates/coagent-audit/tests/no_such_file.rs", ok=False)
control(f"a missing path is refused (rc {miss.returncode}, {len(miss.stdout)} bytes)", miss.returncode == 128 and miss.stdout == b"")

print("P5 documents")


def backlog_ok(a, b):
    L = b.split(b"\n")
    ins = [1864, 1865, 1866]
    rest = b"\n".join(l for i, l in enumerate(L, 1) if i not in ins)
    return rest == a and b"that commit pinned the four boundary samples" in L[1862]


a, b = blob(BASE, "BACKLOG.md"), blob(HEAD, "BACKLOG.md")
check("BACKLOG: head without lines 1864-1866 equals base byte for byte; line 1863 holds the quoted words", backlog_ok(a, b))
check("BACKLOG: the quoted words are on exactly one base line",
      sum(b"that commit pinned the four boundary samples" in l for l in a.split(b"\n")) == 1)
h = git("diff", "-U0", BASE, HEAD, "--", "BACKLOG.md").decode()
check(f"BACKLOG: one hunk {re.findall(r'^@@[^@]*@@', h, re.M)}", re.findall(r"^@@ (\S+ \S+) @@", h, re.M) == ["-1863,0 +1864,3"])
ns = git("diff", "--numstat", BASE, HEAD, "--", "BACKLOG.md", "docs/M0-OUTCOMES.md").decode().split("\n")
check(f"numstat {ns[:2]}", ns[0].split()[:2] == ["3", "0"] and ns[1].split()[:2] == ["4", "0"])
k = a.index(b"alloc") if b"alloc" in a else 100
flip = b[:k] + bytes([b[k] ^ 1]) + b[k + 1:]
control("BACKLOG: one flipped byte inside the base part", not backlog_ok(a, flip))
a, b = blob(BASE, "docs/M0-OUTCOMES.md"), blob(HEAD, "docs/M0-OUTCOMES.md")
check(f"M0: base ({len(a)} bytes) is a byte prefix of head ({len(b)} bytes); {b[len(a):].count(10)} lines appended",
      b.startswith(a) and a.endswith(b"\n") and b[len(a):].count(b"\n") == 4)
flip = b[:100] + bytes([b[100] ^ 1]) + b[101:]
control("M0: one flipped byte inside the base part", not flip.startswith(a))

print("P6 reflow of docs/AUDIT.md")
a, b = blob(BASE, "docs/AUDIT.md").decode(), blob(HEAD, "docs/AUDIT.md").decode()


def one(s):
    return re.sub(r"\s+", " ", s)


def para(text, line):
    L = text.split("\n")
    s = line - 1
    while s > 0 and L[s - 1].strip() and not L[s].startswith("- "):
        s -= 1
    e = line - 1
    while e + 1 < len(L) and L[e + 1].strip() and not L[e + 1].startswith("- "):
        e += 1
    return s + 1, e + 1, L[s:e + 1]


check("whole file equal with whitespace runs made one space", one(a) == one(b))
for bl, hl in ((49, 49), (726, 727)):
    s1, e1, p1 = para(a, bl)
    s2, e2, p2 = para(b, hl)
    check(f"paragraph base :{s1}-{e1} / head :{s2}-{e2} equal with whitespace runs made one space", one("\n".join(p1)) == one("\n".join(p2)))
    w1, w2 = max(map(len, p1)), max(map(len, p2))
    check(f"  widest line {w1} -> {w2} characters (limit 122); lines over 122 at head: {sum(len(l) > 122 for l in p2)}", w2 <= 122)
    check("  lead-in blank line or bullet start identical", p1[0] == p2[0])
h = git("diff", "-U0", BASE, HEAD, "--", "docs/AUDIT.md").decode()
hk = re.findall(r"^@@ (\S+ \S+) @@", h, re.M)
check(f"hunks {hk} lie in the two paragraphs only", hk == ["-49,2 +49,3", "-726,5 +727,5"])
# line breaks changed only: no indentation of a first line, bullet or fence changed outside the hunks
k = b.index("copy targets and prompts")
m = b[:k] + "cOpy targets and prompts" + b[k + 24:]
control("one changed byte inside a word", one(a) != one(m))

print("failed:", fails if fails else "none")
print("controls not reported:", ctl_fails if ctl_fails else "none")

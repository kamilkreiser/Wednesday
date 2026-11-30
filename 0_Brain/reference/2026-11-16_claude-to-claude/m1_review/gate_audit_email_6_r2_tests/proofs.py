"""R1, R2, R3, R6 of QA-AUDIT-EMAIL-6-R2, read from my own bare clone. Each proof is a function of its
inputs, so that the same function judges the real data and the planted control."""
import hashlib, re, subprocess, sys

GHO = sys.argv[1]
BASE, OLD, NEW = "945087d630682df89bba4751ab79371842472471"[:0] or "945087d", "014c931", "ea36af5"
AE5 = "crates/coagent-audit/tests/ae5_email.rs"
M0 = "docs/M0-OUTCOMES.md"
RED = "crates/coagent-audit/src/redact.rs"


def git(*a):
    return subprocess.run(["git", "-C", GHO, *a], check=True, capture_output=True).stdout


def sha(b):
    return hashlib.sha256(b).hexdigest()


failed = []


def want(name, ok, text):
    print(("PASS " if ok else "FAIL ") + name + ": " + text)
    if not ok:
        failed.append(name)


# R1
def names(a, b):
    return git("diff", "--name-only", a, b).decode().split()


r1 = names(OLD, NEW)
want("R1", sorted(r1) == sorted([AE5, M0]), f"names {r1}")
c = names(BASE, OLD)
want("R1-control", len(c) == 6 and sorted(c) != sorted([AE5, M0]), f"{BASE}..{OLD} reports {len(c)}: {c}")
print("R1 raw:", git("diff", "--raw", "--no-renames", OLD, NEW).decode().strip().replace("\n", " | "))
print("R1 numstat:", git("diff", "--numstat", OLD, NEW).decode().strip().replace("\n", " | "))


# R2
def comment(line):
    return re.match(rb"^\s*//", line) is not None


def stripped(data):
    return b"".join(l for l in data.splitlines(keepends=True) if not comment(l))


def r2_judge(old, new):
    """Comment-only judge on two byte strings: (non-comment changed lines, stripped files equal)."""
    import tempfile, os
    d = tempfile.mkdtemp(dir=os.path.dirname(GHO.rstrip("/")))
    a, b = os.path.join(d, "a"), os.path.join(d, "b")
    open(a, "wb").write(old)
    open(b, "wb").write(new)
    out = subprocess.run(["git", "diff", "--no-index", "-U0", a, b], capture_output=True).stdout
    hunks, minus, plus, inside = [], [], [], False
    for l in out.split(b"\n"):
        if l.startswith(b"@@"):
            inside = True
            hunks.append(l.split(b"@@")[1].strip().decode())
        elif inside and l.startswith(b"-"):
            minus.append(l[1:])
        elif inside and l.startswith(b"+"):
            plus.append(l[1:])
    bad = [l for l in minus + plus if not comment(l)]
    return hunks, minus, plus, bad, stripped(old) == stripped(new), d


old, new = git("show", f"{OLD}:{AE5}"), git("show", f"{NEW}:{AE5}")
hunks, minus, plus, bad, same, _ = r2_judge(old, new)
gd = git("diff", "-U0", OLD, NEW, "--", AE5).decode()
gm = [l[1:] for l in gd.split("\n") if l.startswith("-") and not l.startswith("---")]
gp = [l[1:] for l in gd.split("\n") if l.startswith("+") and not l.startswith("+++")]
want("R2-lines", gm == [m.decode() for m in minus] and gp == [p.decode() for p in plus] and not bad and len(minus) == 1 and len(plus) == 2,
     f"{len(minus)} removed, {len(plus)} added, non-comment {len(bad)} (repository diff and file diff agree)")
want("R2-stripped", same, f"stripped sha256 {sha(stripped(old))[:16]} / {sha(stripped(new))[:16]}, "
     f"{len(stripped(old).splitlines())} code lines")
hh = re.findall(r"^@@ -(\S+) \+(\S+) @@", gd, re.M)
want("R2-hunk", hh == [("81", "81,2")], f"hunks (old,new) {hh}")
print("R2 old line 81:", old.split(b"\n")[80].decode())
for i in (80, 81):
    l = new.split(b"\n")[i].decode()
    print(f"R2 new line {i+1} ({len(l)} columns):", l)
rs = [sha(git("show", f"{c}:{RED}")) for c in (OLD, NEW)]
want("R2-redact", rs[0] == rs[1] and rs[0].startswith("0cd9fc4c07e2f4f5"), f"{rs[0]} / {rs[1]}")
# controls: one code byte changed; and a byte that turns a code line's content, in a scratch copy
i = new.index(b"fn check_kept") + 3
ctl = new[:i] + b"X" + new[i + 1:]
_, _, _, bad2, same2, d = r2_judge(old, ctl)
want("R2-control", bool(bad2) and not same2, f"one code byte changed: non-comment lines {len(bad2)}, stripped equal {same2} (copy in {d})")
j = new.index(b"// The owner's ruling: outside")
ctl2 = new[:j] + b"xx" + new[j + 2:]
_, _, _, bad3, same3, _ = r2_judge(old, ctl2)
want("R2-control-marker", bool(bad3) and not same3, f"comment marker removed: non-comment lines {len(bad3)}, stripped equal {same3}")


# R3
def r3_judge(o, n):
    prefix = n.startswith(o)
    added = n[len(o):] if prefix else None
    return prefix, added


o, n = git("show", f"{OLD}:{M0}"), git("show", f"{NEW}:{M0}")
prefix, added = r3_judge(o, n)
want("R3", prefix and o.endswith(b"\n") and added.count(b"\n") == 1 and added.endswith(b"\n"),
     f"prefix {prefix}; old {len(o)} bytes ends newline {o.endswith(b'\n')}; appended {len(added)} bytes, {added.count(10)} line")
k = len(o) // 2
flipped = n[:k] + bytes([n[k] ^ 1]) + n[k + 1:]
p2, _ = r3_judge(o, flipped)
want("R3-control", not p2, f"byte {k} of the old part flipped: prefix {p2}")
print("R3 appended sha256", sha(added))

# R6
ol, nl = o.decode().split("\n")[:-1], n.decode().split("\n")[:-1]
want("R6-place", len(nl) == len(ol) + 1 and nl[len(ol) - 1] == ol[-1] and nl[len(ol)] == added.decode()[:-1],
     f"old last line is :{len(ol)}; the new line is :{len(nl)}, directly after it")
print("R6 old last line begins:", ol[-1][:140])
full = git("rev-parse", "--verify", "014c931^{commit}").decode().strip()
parent = git("rev-parse", "ea36af5^").decode().strip()
want("R6-commit", full == parent == "014c931a24638a9fbc3851259d6a17c932fa3c2c", f"014c931 -> {full}; parent of head {parent}")
q = "an address of the user `git` glued to a following link, which stays readable"


def count_in_msg(quote, rev):
    msg = " ".join(git("log", "--format=%B", "-1", rev).decode().split())
    return msg.count(" ".join(quote.split()))


in_line = nl[-1].count(f'"{q}"')
want("W2-quote", in_line == 1 and count_in_msg(q, "014c931") == 1,
     f"quoted words in the M0 line {in_line}; in the message of 014c931 (whitespace runs made one space) {count_in_msg(q, '014c931')}")
bent = q.replace("glued", "glued"[:-1] + "e", 1)
want("W2-quote-control", count_in_msg(bent, "014c931") == 0, f"one byte changed ({bent!r}): found {count_in_msg(bent, '014c931')}")

heads = [(i + 1, l) for i, l in enumerate(nl) if re.match(r"^#{1,6} ", l)]
dated = [h for h in heads if "2026-11-30" in h[1]]
print(f"R6 headings in the head file: {len(heads)}; holding 2026-11-30: {len(dated)}")
for h in dated:
    print(f"   :{h[0]} {h[1]}")
start = [h for h in heads if re.match(r"^#{1,6} 2026-11-30\b", h[1])]
print(f"R6 headings that BEGIN with the date 2026-11-30: {len(start)}")
print("R6 lines naming 'the 2026-11-30 section':", [i + 1 for i, l in enumerate(nl) if "the 2026-11-30 section" in l])
print("R6 occurrences of that phrase:", sum(l.count("the 2026-11-30 section") for l in nl))
print("R6 heading control (planted second dated heading) count:",
      sum(1 for l in nl + ["## 2026-11-30 — planted"] if re.match(r"^#{1,6} .*2026-11-30", l)))

msg = git("log", "--format=%B", "-1", "ea36af5").decode()
print("--- message of ea36af5 ---")
print(msg)
print("FAILED:", failed or "none")

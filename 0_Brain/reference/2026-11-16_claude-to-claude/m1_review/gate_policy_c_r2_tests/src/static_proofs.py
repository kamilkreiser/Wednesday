"""QA-POLICY-C-R2: R1, R2, R3, R6 by program, each with its control. Reads the fetch-only repository
and the first verdict; writes nothing but its own stdout."""
import hashlib
import re
import subprocess
import sys

REPO = sys.argv[1]
VERDICT = sys.argv[2]
BASE7 = "827cc937af4abb172ddcb8ad3a1db5abc0c5e6c3"
HEAD = "7489ce30193bb785701da11c163275a13420a07c"
LANE_BASE = "4aa910411365fbc5c808ea36a5806ba8ed3ad6b2"
SRC = "crates/coagent-policy/src"
T29 = "crates/coagent-policy/tests/t29_free_text.rs"
ok_all = {}


def git(*args):
    return subprocess.run(["git", "-C", REPO, *args], check=True, capture_output=True).stdout


def blob(sha, path):
    return git("show", f"{sha}:{path}")


def say(proof, name, passed):
    ok_all.setdefault(proof, []).append(passed)
    print(f"  [{'PASS' if passed else 'FAIL'}] {name}")


def flip(data, at):
    return data[:at] + bytes([data[at] ^ 1]) + data[at + 1:]


print("== R1 scope")
names = git("diff", "--name-only", BASE7, HEAD).decode().split("\n")[:-1]
print("  names:", names)
say("R1", "exactly the two paths", sorted(names) == sorted(["BACKLOG.md", T29]))
stat = git("diff", "--stat", BASE7, HEAD, "--", SRC)
say("R1", f"src diff --stat empty ({len(stat)} bytes)", stat == b"")
a, b = git("rev-parse", f"{BASE7}:{SRC}"), git("rev-parse", f"{HEAD}:{SRC}")
say("R1", f"src tree object equal: {a.decode().strip()} / {b.decode().strip()}", a == b)
raw = git("diff", "--raw", "--no-renames", BASE7, HEAD).decode()
print("  raw (modes):", raw.strip().replace("\n", " | "))
ctl = [p for p in git("diff", "--name-only", LANE_BASE, BASE7).decode().split() if p.startswith(SRC + "/")]
say("R1", f"CONTROL {LANE_BASE[:7]}..{BASE7[:7]} reports src paths: {ctl}", len(ctl) > 0)

print("== R2 test file: added rows only")
old, new = blob(BASE7, T29), blob(HEAD, T29)
patch = git("diff", "-U0", "--no-color", BASE7, HEAD, "--", T29).decode()
hunks = re.findall(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", patch, re.M)
body = patch.split("\n@@", 1)[1].split("\n")
removed = [l for l in body if l.startswith("-")]
added_nos = set()
for _o, _ol, n, nl in hunks:
    n, nl = int(n), int(nl or 1)
    added_nos.update(range(n, n + nl))
print("  hunks:", hunks)


def without_added(data):
    lines = data.splitlines(keepends=True)
    return b"".join(l for i, l in enumerate(lines, 1) if i not in added_nos)


say("R2", f"removed lines in the patch: {len(removed)}", len(removed) == 0)
say("R2", f"added lines: {len(added_nos)}", len(added_nos) == 62)
say("R2", f"head minus the added lines == base byte for byte ({len(old)} B; head {len(new)} B)", without_added(new) == old)
say("R2", "also: base is a byte prefix of head (rows appended at the end, none inside an old item)", new.startswith(old))
say("R2", "base ends with a newline and a closing brace", old.endswith(b"}\n"))
for at in (0, len(old) // 2, len(old) - 1):
    say("R2", f"CONTROL byte {at} of the old part flipped in a copy of head: reported unequal", without_added(flip(new, at)) != old)

print("== R3 BACKLOG")
bo, bn = blob(BASE7, "BACKLOG.md"), blob(HEAD, "BACKLOG.md")
say("R3", f"base is a byte prefix of head ({len(bo)} -> {len(bn)} B)", bn.startswith(bo))
tail = bn[len(bo):]
say("R3", f"suffix is one line (newlines {tail.count(b'\n')}, ends with newline, base ends with newline)",
    tail.count(b"\n") == 1 and tail.endswith(b"\n") and bo.endswith(b"\n") and b"\r" not in tail)
for at in (0, len(bo) // 2, len(bo) - 1):
    say("R3", f"CONTROL byte {at} of the old part flipped in a copy of head: reported", not flip(bn, at).startswith(bo))

print("== R6 the record line")
line = tail.decode().rstrip("\n")
print("  line:", line)
odd = sorted({f"U+{ord(c):04X}" for c in line if ord(c) > 126})
print("  non-ASCII in line:", odd)
PHRASE = ("coagent-policy (POLICY-C; the coordinator's ruling): the work measure of scan B does not weigh "
          "what a piece folds to")
quoted = re.search(r'in the entry above beginning "([^"]+)"', line).group(1)
say("R6a", "the line's quoted first words equal the brief's", quoted == PHRASE)
others = bn.decode().split("\n")[:-1]
assert others[-1] == line
others = others[:-1]


def first_words_hits(words):
    return [i for i, l in enumerate(others, 1) if re.match(r"^- \[[ x]\] ", l) and l[6:].startswith(words)]


hits = first_words_hits(quoted)
say("R6a", f"found exactly once as an entry's first words, outside the line: BACKLOG lines {hits}", len(hits) == 1)
anywhere = [i for i, l in enumerate(others, 1) if quoted in l]
print("  lines holding the words anywhere (outside the line):", anywhere)
for at in (0, len(quoted) // 2, len(quoted) - 1):
    bad = quoted[:at] + chr(ord(quoted[at]) ^ 1) + quoted[at + 1:]
    say("R6a", f"CONTROL byte {at} of the quote changed: found {len(first_words_hits(bad))} times", len(first_words_hits(bad)) == 0)
entry = [others[hits[0] - 1]]
for l in others[hits[0]:]:
    if not l.startswith("  "):
        break
    entry.append(l)
entry = "\n".join(entry)

vbytes = open(VERDICT, "rb").read()
print("  first verdict sha256:", hashlib.sha256(vbytes).hexdigest())
vlines = vbytes.decode().split("\n")
table = []
for n in (104, 105):
    cells = [c.strip() for c in vlines[n - 1].split("|")[1:-1]]
    m = re.search(r"`(c4:\d+)` \(([\d ]+) units\)", cells[0])
    assert cells[1] == "LONG / default", cells[1]
    main = cells[3].split(" / ")
    head = cells[4].strip("*").split(" / ")
    table.append(dict(name=m.group(1), units=m.group(2), long=head[0].strip("*"), default=head[1].strip("*"),
                      main_long=main[0], main_default=main[1]))
header = [c.strip() for c in vlines[95].split("|")[1:-1]]
print("  table header (verdict :96):", header[:5])
assert header[3] == "main ms" and header[4] == "head ms", header
for r in table:
    print("  table row:", r)

NUM = r"(\d{1,3}(?: \d{3})*(?:\.\d+)?)"
PAT = (r"`(c4:\d+)` \(" + NUM + r" checked units\) and `(c4:\d+)` \(" + NUM + r" checked units\), deciding in "
       + NUM + " and " + NUM + " ms with the longer list and " + NUM + " and " + NUM
       + r" ms with the default list \(release; " + NUM + " and " + NUM + r" ms, refused as too large, at `4aa9104`\)")
A, B = table
# 0.4/0.4: both rows and both lists read 0.4 on main, so the pair is checked against each row's two main cells.
EXPECT = [A["name"], A["units"], B["name"], B["units"], A["long"], B["long"], A["default"], B["default"]]


def compare(text):
    m = re.search(PAT, text)
    if not m:
        return ["the sentence no longer parses"]
    got = list(m.groups())
    bad = [f"{g!r} != {e!r}" for g, e in zip(got[:8], EXPECT) if g != e]
    for g, row in zip(got[8:], table):
        if not (g == row["main_long"] == row["main_default"]):
            bad.append(f"main {row['name']}: {g!r} != {row['main_long']!r}/{row['main_default']!r}")
    return bad


diff = compare(line)
print("  extracted:", re.search(PAT, line).groups())
say("R6b", f"all 10 figures/names equal verdict :104-105 (differences: {diff})", diff == [])
m = re.search(PAT, line)
planted = reported = 0
for g in range(1, 11):
    s, e = m.span(g)
    for at in range(s, e):
        if line[at].isdigit():
            copy = line[:at] + str((int(line[at]) + 1) % 10) + line[at + 1:]
            planted += 1
            reported += compare(copy) != []
say("R6b", f"CONTROL one digit changed in a copy, every digit of the 10 figures in turn: {reported}/{planted} reported",
    planted > 0 and planted == reported)
rest = line[:m.start()] + " <TABLE> " + line[m.end():]
left = re.findall(r"[0-9a-f]*\d[0-9a-f]*(?:-\d\d-\d\d)?", rest)
print("  digit runs outside the parsed table sentence:", left)
say("R6b", "those are only the date, the quoted old figure 811 to 822",
    left == ["2026-11-30", "811", "822"])
for q in ('811 to 822 ms', "POLICY-C's slowest built row"):
    say("R6b", f"quoted record text {q!r} stands in the named entry", q in entry and q in line)
say("R6c", "attributes the figures to POLICY-C's check", "POLICY-C's check measured at the POLICY-C head" in line)

print("== summary")
for k, v in ok_all.items():
    print(f"  {k}: {sum(v)}/{len(v)} pass")
sys.exit(0 if all(all(v) for v in ok_all.values()) else 1)

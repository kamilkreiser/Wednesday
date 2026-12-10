#!/usr/bin/env python3
"""mk2995.py (stamp prep B2996): vm2974.py (sha256 21b2f8a6..., which ran once on Azure for seat X426) -> vm2995.py,
by exact replacements, each with its count asserted. Cut from mk2974.py's recipe (B2975, sha256 ec2341bc...): the same
renames one seat on (X426 -> X440, the seat before X420 -> X426), the before state = seat X426's AFTER values, NEVER_BESIDE
adds X426, EXISTING 116.36. No judgement changes (kit B2995A: 46522dcb -> 3a52f970 changes no build input, boot.sh on its
pin, Dockerfile:6 unchanged; ServerHost.cs +2 font routes and one setting read Suite:Panel:FontDirectory, left unset; the
page reads hold). Writes a NEW file only (PINS still vm2974's; re-pin with pins2807.py --write, which changes only PINS lines).
Usage: mk2995.py <vm2974.py> <out vm2995.unpinned.py>"""
import hashlib, sys

src, out = sys.argv[1], sys.argv[2]
b = open(src, "rb").read()
assert hashlib.sha256(b).hexdigest() == "21b2f8a6dfd197fd553cdfa44c9d1cb3b5887d104a27a626ec926f8f434deb17", "vm2974.py off its pin"
t = b.decode()
for absent in ("46522dcb", "8a39c3b4", "278240256", "116.36", "3a52f970", "X440", "x440", "2995", "@@"):
    assert absent not in t, "already in the source: %r" % absent
n = 0


def R(old, new, count=1):
    global t, n
    c = t.count(old)
    assert c == count, "want %d of %r, found %d" % (count, old[:90], c)
    t = t.replace(old, new)
    n += 1


def RA(old, new):
    R(old, new, t.count(old))


# ---- 0. the header is rewritten whole in section 6: cut it out first so no rename touches it
i = t.index('"""vm2974.py (kit B2974A, seat X426)')
j = t.index("THE STAMP: stamp2974.json")
t = t[:i] + "@@HEADER@@\n" + t[j:]
n += 1
# ---- 1. never beside: X426 (the seat before) added; X420, X408, X349 and the rest kept. Done on placeholders before the renames.
R("# never beside this seat: vm2963.py's list (X349 and X408 in it) plus X420 (the seat before X426)", "@@CMT-NB@@")
R('''"Datasec/OXPd2-X349", "Datasec/OXPd2-X408", "Datasec/OXPd2-X420")''',
  '''"Datasec/OXPd2-X349", "@@P408@@", "@@P420@@", "@@P426@@")''', 2)
R("X349, X408 and X420; a code seat", "X349, @@K408@@, @@K420@@ and @@K426@@; a code seat")
# ---- 2. the fake account (before the renames): seat X426's blob at its real size, X420's dd17b4cf blob still listed beside
#         it (X426 STATUS:33 docker save, :91 BLOB: PASS "suite-images-dd17b4cfde65.tar still listed"); X408's da93e8ed line
#         kept as it was; X426's backup folder exists (X426 STATUS:114 UNDO "/var/lib/datasec-suite/backups/x426/boot.env")
R('''                      "suite-images-dd17b4cfde65.tar": {"s": 278239744, "sha": "052ab3d267f639d3353081d2135a18fd368d4f66b1b8c1e7bd39600569a25cc1"},
''', '''                      "suite-images-@@NEW12@@.tar": {"s": 278240256, "sha": "@@NEWSHA@@"},
                      "suite-images-@@PREV12@@.tar": {"s": 278239744, "sha": "@@PREVSHA@@"},
''')
R('''"var/lib/datasec-suite/backups/x408", "var/lib/datasec-suite/backups/x420",
''', '''"var/lib/datasec-suite/backups/@@b408@@", "var/lib/datasec-suite/backups/@@b420@@", "var/lib/datasec-suite/backups/@@b426@@",
''')
R('''    open(os.path.join(VMR, "var/lib/datasec-suite/backups/x408", "boot.env"), "w").write("synthetic X408 backup\\n")
    open(os.path.join(VMR, "var/lib/datasec-suite/backups/x420", "boot.env"), "w").write("synthetic X420 backup\\n")
''', '''    open(os.path.join(VMR, "var/lib/datasec-suite/backups/@@b408@@", "boot.env"), "w").write("synthetic @@K408@@ backup\\n")
    open(os.path.join(VMR, "var/lib/datasec-suite/backups/@@b420@@", "boot.env"), "w").write("synthetic @@K420@@ backup\\n")
    open(os.path.join(VMR, "var/lib/datasec-suite/backups/@@b426@@", "boot.env"), "w").write("synthetic @@K426@@ backup\\n")
''')
for left in ("x408", "X408", "x420"):
    assert left not in t, "a %s left outside the placeholders" % left
# ---- 3. relayed numbers of the seat before (X426 STATUS:33 docker save, :91 BLOB: PASS, :120-122 BOARD LINES environment)
R("OLD_BYTES = 278239744  # X420 STATUS:12 (docker save) and :18 (BLOB: PASS) (RELAYED)",
  "OLD_BYTES = 278240256  # @@K426@@ STATUS:33 (docker save) and :91 (BLOB: PASS) (RELAYED)")
R("EXISTING, CEILING = 116.35, 120.0  # X420 STATUS:34-36, BOARD LINES (RELAYED)",
  "EXISTING, CEILING = 116.36, 120.0  # @@K426@@ STATUS:120-122, BOARD LINES (RELAYED)")
# ---- 4. names: this seat X426 -> X440; the seat before X420 -> X426; lane b2974a-x426 -> b2995a-x440; tool vm2995, stamp2995
RA("X426", "@@SEAT@@")
RA("x426", "@@seat@@")
RA("X420", "X426")          # every remaining X420 names the seat before (its image, its STATUS, its blob)
RA("@@SEAT@@", "X440")
RA("@@seat@@", "x440")
R("@@P408@@", "Datasec/OXPd2-X408", 2)
R("@@P420@@", "Datasec/OXPd2-X420", 2)
R("@@P426@@", "Datasec/OXPd2-X426", 2)
RA("@@K408@@", "X408")
RA("@@K420@@", "X420")
RA("@@K426@@", "X426")
R("@@b408@@", "x408", 2)
R("@@b420@@", "x420", 2)
R("@@b426@@", "x426", 2)
RA("B2974A", "B2995A")
RA("b2974a", "b2995a")
RA("vm2974", "vm2995")
RA("stamp2974", "stamp2995")
assert "2974" not in t, "a 2974 left"
assert "2963" not in t, "a 2963 left"
# ---- 5. the before state: seat X426's AFTER values (X426 STATUS:28, :33, :91, :92, :129; 2026-12-10)
RA("dd17b4cfde656f1f877d55996573fdb374fb3844", "46522dcb28021c1a1ffbdf882fd57670449430db")
RA("dd17b4cfde65", "46522dcb2802")
RA("dd17b4cf", "46522dcb")
RA("052ab3d267f639d3353081d2135a18fd368d4f66b1b8c1e7bd39600569a25cc1", "8a39c3b4d6d83a478ae95801b7f5fde3a497effc6f59f0e529478480ef802e2b")
assert t.count("278239744") == 1 and "116.35" not in t, "an X420 number left beyond the fake's PREV blob line"
R("@@NEW12@@", "46522dcb2802")
R("@@NEWSHA@@", "8a39c3b4d6d83a478ae95801b7f5fde3a497effc6f59f0e529478480ef802e2b")
R("@@PREV12@@", "dd17b4cfde65")
R("@@PREVSHA@@", "052ab3d267f639d3353081d2135a18fd368d4f66b1b8c1e7bd39600569a25cc1")
R("@@CMT-NB@@", "# never beside this seat: vm2974.py's list (X349, X408 and X420 in it) plus X426 (the seat before X440)")
# ---- 6. the header
t = t.replace("@@HEADER@@\n", '''"""vm2995.py (kit B2995A, seat X440) -- the OXPd mock client's server VM brought from seat X426's image
(main 46522dcb) to the image of ONE stamped main, by the OXPd agent login inside oxpd2-dev-rg ONLY, the settings and the
store kept. Re-cut from vm2974.py (sha256 21b2f8a6..., which ran once on Azure for seat X426) by mk2995.py (stamp prep B2996).
NEVER RUN ON AZURE as cut: its az lines are vm2974.py's, unchanged but for the backup folder (x440) and the before state
(seat X426's image).
No judgement changed from vm2974.py: the state route is served BEFORE too (see THE STATE ROUTE below).

''', 1)
n += 1
assert "@@" not in t, "a placeholder left"
open(out, "x").write(t)
print("MK2995: %d replacements, wrote %s sha256 %s" % (n, out, hashlib.sha256(t.encode()).hexdigest()))

#!/usr/bin/env python3
"""mk2974.py (stamp prep B2975): vm2963.py (sha256 f8f34f9f..., which ran once on Azure for seat X420) -> vm2974.py,
by exact replacements, each with its count asserted. Cut from mk2963.py's recipe (B2964, sha256 f42b06d5...): the same
renames one seat on (X420 -> X426, the seat before X408 -> X420), the before state = seat X420's AFTER values, NEVER_BESIDE
adds X420, EXISTING 116.35. No judgement changes (kit B2974A: dd17b4cf -> 46522dcb changes no build input, no setting
read, boot.sh equal, ServerHost.cs byte-equal; the page reads hold). Writes a NEW file only (PINS still vm2963's;
re-pin with pins2807.py --write, which changes only PINS lines).
Usage: mk2974.py <vm2963.py> <out vm2974.unpinned.py>"""
import hashlib, sys

src, out = sys.argv[1], sys.argv[2]
b = open(src, "rb").read()
assert hashlib.sha256(b).hexdigest() == "f8f34f9fcbac3eaf33c369f1cb6bf40c63e6b6871ced4bf4a07d796386444b6d", "vm2963.py off its pin"
t = b.decode()
for absent in ("dd17b4cf", "052ab3d2", "278239744", "116.35", "46522dcb", "X426", "x426", "2974", "@@"):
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
i = t.index('"""vm2963.py (kit B2963A, seat X420)')
j = t.index("THE STAMP: stamp2963.json")
t = t[:i] + "@@HEADER@@\n" + t[j:]
n += 1
# ---- 1. never beside: X420 (the seat before) added; X408, X349 and the rest kept. Done on placeholders before the renames.
R("# never beside this seat: vm2931.py's list (X349 in it) plus X408 (the seat before X420)", "@@CMT-NB@@")
R('''"Datasec/OXPd2-X349", "Datasec/OXPd2-X408")''', '''"Datasec/OXPd2-X349", "@@P408@@", "@@P420@@")''', 2)
R("X331, X349 and X408; a code seat", "X331, X349, @@K408@@ and @@K420@@; a code seat")
# ---- 2. the fake account (before the renames): seat X420's blob at its real size, X408's da93e8ed blob still listed beside
#         it (X420 STATUS:12 docker save, :18 BLOB: PASS "suite-images-da93e8ed1006.tar still listed: True"); X420's backup
#         folder exists (X420 STATUS:18 "backup /var/lib/datasec-suite/backups/x420/boot.env present")
R('''                      "suite-images-da93e8ed1006.tar": {"s": 278237696, "sha": "8ee1df12f69c1f80ec10397941a1a8f9343824504d51c4944765631d8f765b48"},
''', '''                      "suite-images-@@NEW12@@.tar": {"s": 278239744, "sha": "@@NEWSHA@@"},
                      "suite-images-@@PREV12@@.tar": {"s": 278237696, "sha": "@@PREVSHA@@"},
''')
R('''"var/lib/datasec-suite/backups/x349", "var/lib/datasec-suite/backups/x408",
''', '''"var/lib/datasec-suite/backups/x349", "var/lib/datasec-suite/backups/@@b408@@", "var/lib/datasec-suite/backups/@@b420@@",
''')
R('''    open(os.path.join(VMR, "var/lib/datasec-suite/backups/x408", "boot.env"), "w").write("synthetic X408 backup\\n")
''', '''    open(os.path.join(VMR, "var/lib/datasec-suite/backups/@@b408@@", "boot.env"), "w").write("synthetic @@K408@@ backup\\n")
    open(os.path.join(VMR, "var/lib/datasec-suite/backups/@@b420@@", "boot.env"), "w").write("synthetic @@K420@@ backup\\n")
''')
assert "x408" not in t, "an x408 left outside the placeholders"
# ---- 3. relayed numbers of the seat before (X420 STATUS:12 docker save, :18 BLOB: PASS, :34-36 BOARD LINES environment)
R("OLD_BYTES = 278237696  # X408 STATUS:29 (docker save) and :95 (BLOB: PASS) (RELAYED)",
  "OLD_BYTES = 278239744  # @@K420@@ STATUS:12 (docker save) and :18 (BLOB: PASS) (RELAYED)")
R("EXISTING, CEILING = 116.34, 120.0  # X408 STATUS:226-233, BOARD LINES and RESOURCES AND COST (RELAYED)",
  "EXISTING, CEILING = 116.35, 120.0  # @@K420@@ STATUS:34-36, BOARD LINES (RELAYED)")
# ---- 4. names: this seat X420 -> X426; the seat before X408 -> X420; lane b2963a-x420 -> b2974a-x426; tool vm2974, stamp2974
RA("X420", "@@SEAT@@")
RA("x420", "@@seat@@")
RA("X408", "X420")          # every remaining X408 names the seat before (its image, its STATUS, its blob)
RA("@@SEAT@@", "X426")
RA("@@seat@@", "x426")
R("@@P408@@", "Datasec/OXPd2-X408", 2)
R("@@P420@@", "Datasec/OXPd2-X420", 2)
RA("@@K408@@", "X408")
RA("@@K420@@", "X420")
R("@@b408@@", "x408", 2)
R("@@b420@@", "x420", 2)
RA("B2963A", "B2974A")
RA("b2963a", "b2974a")
RA("vm2963", "vm2974")
RA("stamp2963", "stamp2974")
assert "2963" not in t, "a 2963 left"
# ---- 5. the before state: seat X420's AFTER values (X420 STATUS:12, :18, :19, :21, :40; 2026-12-10)
RA("da93e8ed1006a14add7dde3c42b2ad1ced307a2c", "dd17b4cfde656f1f877d55996573fdb374fb3844")
RA("da93e8ed1006", "dd17b4cfde65")
RA("da93e8ed", "dd17b4cf")
RA("8ee1df12f69c1f80ec10397941a1a8f9343824504d51c4944765631d8f765b48", "052ab3d267f639d3353081d2135a18fd368d4f66b1b8c1e7bd39600569a25cc1")
R("@@NEW12@@", "dd17b4cfde65")
R("@@NEWSHA@@", "052ab3d267f639d3353081d2135a18fd368d4f66b1b8c1e7bd39600569a25cc1")
R("@@PREV12@@", "da93e8ed1006")
R("@@PREVSHA@@", "8ee1df12f69c1f80ec10397941a1a8f9343824504d51c4944765631d8f765b48")
R("@@CMT-NB@@", "# never beside this seat: vm2963.py's list (X349 and X408 in it) plus X420 (the seat before X426)")
# ---- 6. the header
t = t.replace("@@HEADER@@\n", '''"""vm2974.py (kit B2974A, seat X426) -- the OXPd mock client's server VM brought from seat X420's image
(main dd17b4cf) to the image of ONE stamped main, by the OXPd agent login inside oxpd2-dev-rg ONLY, the settings and the
store kept. Re-cut from vm2963.py (sha256 f8f34f9f..., which ran once on Azure for seat X420) by mk2974.py (stamp prep B2975).
NEVER RUN ON AZURE as cut: its az lines are vm2963.py's, unchanged but for the backup folder (x426) and the before state
(seat X420's image).
No judgement changed from vm2963.py: the state route is served BEFORE too (see THE STATE ROUTE below).

''', 1)
n += 1
assert "@@" not in t, "a placeholder left"
open(out, "x").write(t)
print("MK2974: %d replacements, wrote %s sha256 %s" % (n, out, hashlib.sha256(t.encode()).hexdigest()))

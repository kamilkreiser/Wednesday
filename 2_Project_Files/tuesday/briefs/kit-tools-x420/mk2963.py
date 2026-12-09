#!/usr/bin/env python3
"""mk2963.py (stamp prep B2964): vm2931.py (sha256 21572093..., which ran once on Azure for seat X408) -> vm2963.py,
by exact replacements, each with its count asserted. Cut from mk2931.py's recipe (B2932, sha256 ec62fdf2...): the same
renames one seat on (X408 -> X420, the seat before X349 -> X408), the before state = seat X408's AFTER values, NEVER_BESIDE
adds X408, EXISTING 116.34. No judgement changes (kit B2963A: StateAsync and EntryAsync identical da93e8ed -> dd17b4cf,
and vm2931's before rule for the state route already matches da93e8ed). Writes a NEW file only (PINS still vm2931's;
re-pin with pins2807.py --write, which changes only PINS lines).
Usage: mk2963.py <vm2931.py> <out vm2963.unpinned.py>"""
import hashlib, sys

src, out = sys.argv[1], sys.argv[2]
b = open(src, "rb").read()
assert hashlib.sha256(b).hexdigest() == "21572093c47e60c5e3a9464d938265c8d5e85aa78b96146e6533d690800fe79c", "vm2931.py off its pin"
t = b.decode()
for absent in ("da93e8ed1006a", "8ee1df12f69c", "278237696", "116.34", "X420", "x420", "2963", "@@"):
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


# ---- 0. the header is rewritten whole in section 5: cut it out first so no rename touches it
i = t.index('"""vm2931.py (kit B2931A, seat X408)')
j = t.index("THE STAMP: stamp2931.json")
t = t[:i] + "@@HEADER@@\n" + t[j:]
n += 1
# ---- 1. never beside: X408 (the seat before) added; X349 and the rest kept. Done on placeholders before the renames.
R("# never beside this seat: vm2931.py's list plus X408 (the seat before X408)", "@@CMT-NB@@")
R('''"Datasec/OXPd2-X331", "Datasec/OXPd2-X349")''', '''"Datasec/OXPd2-X331", "@@P349@@", "@@P408@@")''', 2)
R("X326, X325, X332, X331 and X349; a code seat", "X326, X325, X332, X331, @@K349@@ and @@K408@@; a code seat")
# kept as they are (history, not the seat before): PR 239's landing main; seat X349's own synthetic backup on the fake VM
R("# PR 239 (a6245b77): no binder", "# PR 239 (@@PR239@@): no binder")
R('"synthetic X349 backup\\n"', '"synthetic @@K349@@ backup\\n"')
# ---- 2. the fake account (before the renames): seat X408's blob at its real size, X349's a6245b77 blob still listed beside it
#         (X408 STATUS:29, :95, :232 "Blobs in the container after the upload: 10"); X408's backup folder exists (STATUS:208)
R('''                      "suite-images-a6245b774fd7.tar": {"s": 278133248, "sha": "28eb52df1eb6c9eb889d21eab3f3466c86d93c931f1c23f676249e413e55cfc0"},
''', '''                      "suite-images-@@NEW12@@.tar": {"s": 278237696, "sha": "@@NEWSHA@@"},
                      "suite-images-@@PREV12@@.tar": {"s": 278133248, "sha": "@@PREVSHA@@"},
''')
R('''"var/lib/datasec-suite/backups/x331", "var/lib/datasec-suite/backups/x349",
''', '''"var/lib/datasec-suite/backups/x331", "var/lib/datasec-suite/backups/x349", "var/lib/datasec-suite/backups/@@b408@@",
''')
R('''    open(os.path.join(VMR, "var/lib/datasec-suite/backups/x349", "boot.env"), "w").write("synthetic @@K349@@ backup\\n")
''', '''    open(os.path.join(VMR, "var/lib/datasec-suite/backups/x349", "boot.env"), "w").write("synthetic @@K349@@ backup\\n")
    open(os.path.join(VMR, "var/lib/datasec-suite/backups/@@b408@@", "boot.env"), "w").write("synthetic @@K408@@ backup\\n")
''')
# ---- 3. relayed numbers of the seat before (X408 STATUS:29 docker save, :95 BLOB: PASS, :233 environment)
R("OLD_BYTES = 278133248  # X349 STATUS:27 (docker save) and :88 (BLOB: PASS) (RELAYED)",
  "OLD_BYTES = 278237696  # @@K408@@ STATUS:29 (docker save) and :95 (BLOB: PASS) (RELAYED)")
R("EXISTING, CEILING = 116.33, 120.0  # X349 STATUS:218-225, RESOURCES AND COST (RELAYED)",
  "EXISTING, CEILING = 116.34, 120.0  # @@K408@@ STATUS:226-233, BOARD LINES and RESOURCES AND COST (RELAYED)")
# ---- 4. names: this seat X408 -> X420; the seat before X349 -> X408; lane b2931a-x408 -> b2963a-x420; tool vm2963, stamp2963
RA("X408", "@@SEAT@@")
RA("x408", "@@seat@@")
RA("X349", "X408")          # every remaining X349 names the seat before (its image, its STATUS, its blob)
RA("@@SEAT@@", "X420")
RA("@@seat@@", "x420")
R("@@P349@@", "Datasec/OXPd2-X349", 2)
R("@@P408@@", "Datasec/OXPd2-X408", 2)
RA("@@K349@@", "X349")
RA("@@K408@@", "X408")
R("@@b408@@", "x408", 2)
RA("B2931A", "B2963A")
RA("b2931a", "b2963a")
RA("vm2931", "vm2963")
RA("stamp2931", "stamp2963")
assert "2931" not in t, "a 2931 left"
# ---- 5. the before state: seat X408's AFTER values (X408 STATUS:29, :110, :128, :204, :259; 2026-12-09)
RA("a6245b774fd71b61faf06645264841cccc2a8730", "da93e8ed1006a14add7dde3c42b2ad1ced307a2c")
RA("a6245b774fd7", "da93e8ed1006")
RA("a6245b77", "da93e8ed")
RA("28eb52df1eb6c9eb889d21eab3f3466c86d93c931f1c23f676249e413e55cfc0", "8ee1df12f69c1f80ec10397941a1a8f9343824504d51c4944765631d8f765b48")
R("@@NEW12@@", "da93e8ed1006")
R("@@NEWSHA@@", "8ee1df12f69c1f80ec10397941a1a8f9343824504d51c4944765631d8f765b48")
R("@@PREV12@@", "a6245b774fd7")
R("@@PREVSHA@@", "28eb52df1eb6c9eb889d21eab3f3466c86d93c931f1c23f676249e413e55cfc0")
R("@@PR239@@", "a6245b77")
R("@@CMT-NB@@", "# never beside this seat: vm2931.py's list (X349 in it) plus X408 (the seat before X420)")
# ---- 6. the header
t = t.replace("@@HEADER@@\n", '''"""vm2963.py (kit B2963A, seat X420) -- the OXPd mock client's server VM brought from seat X408's image
(main da93e8ed) to the image of ONE stamped main, by the OXPd agent login inside oxpd2-dev-rg ONLY, the settings and the
store kept. Re-cut from vm2931.py (sha256 21572093..., which ran once on Azure for seat X408) by mk2963.py (stamp prep B2964).
NEVER RUN ON AZURE as cut: its az lines are vm2931.py's, unchanged but for the backup folder (x420) and the before state
(seat X408's image).
No judgement changed from vm2931.py: the state route is served BEFORE too (see THE STATE ROUTE below).

''', 1)
n += 1
assert "@@" not in t, "a placeholder left"
open(out, "x").write(t)
print("MK2963: %d replacements, wrote %s sha256 %s" % (n, out, hashlib.sha256(t.encode()).hexdigest()))

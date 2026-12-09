#!/usr/bin/env python3
"""mk2931.py (stamp prep B2932): vm2807.py (sha256 45d73e41..., which ran once on Azure for seat X349) -> vm2931.py,
by exact replacements, each with its count asserted. Writes a NEW file only (PINS still vm2807's; re-pin with pins2807.py).
Usage: mk2931.py <vm2807.py> <out vm2931.py>"""
import hashlib, sys

src, out = sys.argv[1], sys.argv[2]
b = open(src, "rb").read()
assert hashlib.sha256(b).hexdigest() == "45d73e41b3dc6f7f6e8888004d3896ebce7cfc9656b702e21047d3d0a8003513", "vm2807.py off its pin"
t = b.decode()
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
i = t.index('"""vm2807.py (kit B2807, seat X349)')
j = t.index("THE STAMP: stamp2807.json")
t = t[:i] + "@@HEADER@@\n" + t[j:]
n += 1
# ---- 1. never beside: X349 (the seat before) added; X331, X325, X332 kept. Done on placeholders before the renames.
R("# never beside this seat: vm2758.py's list plus X331 (the seat before X349)",
  "# never beside this seat: vm2807.py's list plus X349 (the seat before X408)")
R('''"Datasec/OXPd2-X332", "Datasec/OXPd2-X331")''', '''"Datasec/OXPd2-X332", "@@P331@@", "@@P349@@")''', 2)
R("never beside: vm2717's seven plus X307, X308, X315, X314, X326, X325, X332 and X331;",
  "never beside: vm2717's seven plus X307, X308, X315, X314, X326, X325, X332, @@K331@@ and @@K349@@;")
# ---- 2. names: this seat X349 -> X408; the seat before X331 -> X349; lane b2807-x349 -> b2931a-x408; tool vm2931, stamp2931
RA("X349", "@@SEAT@@")
RA("x349", "@@seat@@")
RA("X331", "X349")          # every remaining X331 names the seat before (its image, its STATUS, its blob)
RA("@@SEAT@@", "X408")
RA("@@seat@@", "x408")
R("@@P331@@", "Datasec/OXPd2-X331", 2)
R("@@P349@@", "Datasec/OXPd2-X349", 2)
R("@@K331@@", "X331")
R("@@K349@@", "X349")
RA("B2807", "B2931A")
RA("b2807", "b2931a")
RA("vm2807", "vm2931")
RA("stamp2807", "stamp2931")
# ---- 3. the before state: seat X349's AFTER values (X349 STATUS:27-29, :88, :101-105, :196, :224-225; 2026-12-08)
RA("afe5ebfa6e716837b324f40d85d1602e7dea7b38", "a6245b774fd71b61faf06645264841cccc2a8730")
RA("afe5ebfa6e71", "a6245b774fd7")
RA("afe5ebfa", "a6245b77")
RA("5d140167e43fc5a59f969dd79a0584146584604f46fedb8293a1d57b93efc3ae", "28eb52df1eb6c9eb889d21eab3f3466c86d93c931f1c23f676249e413e55cfc0")
R("OLD_BYTES = 278092800  # X349 STATUS, THE IMAGE (docker save) and BLOB (RELAYED)",
  "OLD_BYTES = 278133248  # X349 STATUS:27 (docker save) and :88 (BLOB: PASS) (RELAYED)")
R("EXISTING, CEILING = 116.32, 120.0  # X349 STATUS, RESOURCES AND COST (RELAYED)",
  "EXISTING, CEILING = 116.33, 120.0  # X349 STATUS:218-225, RESOURCES AND COST (RELAYED)")
# the fake account: X349's blob at its real size, and X331's afe5ebfa blob still listed beside it (X349 STATUS:74, :200)
R('''                      "suite-images-a6245b774fd7.tar": {"s": 278092800, "sha": "28eb52df1eb6c9eb889d21eab3f3466c86d93c931f1c23f676249e413e55cfc0"},
''', '''                      "suite-images-a6245b774fd7.tar": {"s": 278133248, "sha": "28eb52df1eb6c9eb889d21eab3f3466c86d93c931f1c23f676249e413e55cfc0"},
                      "suite-images-afe5ebfa6e71.tar": {"s": 278092800, "sha": "5d140167e43fc5a59f969dd79a0584146584604f46fedb8293a1d57b93efc3ae"},
''')
# X349's backup folder exists on the VM (X349 STATUS:110-111, :200)
R('''"var/lib/datasec-suite/backups/x325", "var/lib/datasec-suite/backups/x331",
''', '''"var/lib/datasec-suite/backups/x325", "var/lib/datasec-suite/backups/x331", "var/lib/datasec-suite/backups/x349",
''')
R('''    open(os.path.join(VMR, "var/lib/datasec-suite/backups/x331", "boot.env"), "w").write("synthetic X349 backup\\n")
''', '''    open(os.path.join(VMR, "var/lib/datasec-suite/backups/x331", "boot.env"), "w").write("synthetic X331 backup\\n")
    open(os.path.join(VMR, "var/lib/datasec-suite/backups/x349", "boot.env"), "w").write("synthetic X349 backup\\n")
''')
# ---- 4. THE STATE ROUTE IS SERVED BEFORE TOO (the one change of judgement; not in the kit's recipe):
# the image the VM runs (a6245b77, X349 READY: "state route 200 png 67") already has PR 239's route, and BASE keeps it
# (StateAsync at 4249bea3: no binder -> 200 image/png 67; README:37). vm2807's before rule "must NOT answer 200" would
# FAIL PAGES-BEFORE on the real VM and STOP the seat at Step 5. Here the before read must answer the SAME 200 | png | 67.
R('''        if sb is None or sb["rc"] != "0" or sb["http"] == "200" or STATE in loc:
            have.append("%s is served before the deploy, or did not answer (want rc 0 and any http but 200 on the image the VM runs; got %s)" % (''',
  '''        if sb is None or (sb["rc"], sb["http"], sb["type"], sb["size"]) != STATE_SHAPE or STATE in loc:
            have.append("%s is not 200 image/png 67 before the deploy (seat X349's image serves it: X349 READY; got %s)" % (''')
R('''the baseline; the existing entry's answer recorded; the state route not served, http %s)" % got[STATE]["http"]''',
  '''the baseline; the existing entry's answer recorded; the state route 200 image/png %s bytes, as after)" % got[STATE]["size"]''')
R("""    code,typ,body=(404,'','') if v['server_image']=='@OLDIMG@' or fl('state-absent') else (200,'image/png','P'*67)""",
  """    code,typ,body=(404,'','') if fl('state-absent') else (200,'image/png','P'*67)""")
R('''           "JP /panel/hub/phone/state rc 0 | http 404 | type  | size 0 | text no (0)\\n")
    for i_, (nm_, txt_) in enumerate((("the state route already served (200 image/png 67)", JPB.replace("state rc 0 | http 404 | type  | size 0", "state rc 0 | http 200 | type image/png | size 67")),''',
  '''           "JP /panel/hub/phone/state rc 0 | http 200 | type image/png | size 67 | text no (0)\\n")
    for i_, (nm_, txt_) in enumerate((("the state route 404 before (seat X349's image serves it)", JPB.replace("state rc 0 | http 200 | type image/png | size 67", "state rc 0 | http 404 | type  | size 0")),
                                     ("the state route 200 of another size before", JPB.replace("state rc 0 | http 200 | type image/png | size 67", "state rc 0 | http 200 | type image/png | size 390")),
                                     ("the state route 200 text/html before", JPB.replace("state rc 0 | http 200 | type image/png | size 67", "state rc 0 | http 200 | type text/html; charset=utf-8 | size 67")),''')
R('''("the state route rc 7", JPB.replace("state rc 0 | http 404", "state rc 7 | http 000")),''',
  '''("the state route rc 7", JPB.replace("state rc 0 | http 200", "state rc 7 | http 000")),''')
R('''"PAGE post:/panel/entry http 400 | type text/html; charset=utf-8", "PAGES-BEFORE: PASS"])''',
  '''"PAGE post:/panel/entry http 400 | type text/html; charset=utf-8", "PAGE /panel/hub/phone/state http 200 | type image/png | size 67", "PAGES-BEFORE: PASS"])''')
# ---- 5. --dry-run: every az command the run would issue, the way back included; sends nothing, reads no file
R('''def main(a):
    if a == ["--selftest"]:''',
  '''def do_dry_run(base, mac):
    """--dry-run <BASE> <mac>: the PLAN (every az command of Steps 4-8 in order) and then the way back's commands, which the
    plan leaves out because they run only on the kit's condition. Prints only; no az, no file read beyond the stamp."""
    rc = do_plan(base, mac)
    if rc != 0:
        return rc
    k = 0
    for entry in ("back", "restart-back"):
        e = ENTRIES["agent"][entry]
        args = list(e["args"])
        if "@SCRIPT@" in args:
            args[args.index("@SCRIPT@")] = "<the back template sha256 %s... : /var/lib/datasec-suite/backups/x408/boot.env put back>" % PINS["back-template"][:12]
        print("DRY-RUN 8 %-10s az account show --output json   (identity check before the call)" % (entry + "-id"))
        print("DRY-RUN 8 %-10s az %s   [WRITE, once, WAY BACK ONLY: on the kit's Step 8 condition]" % (entry, " ".join(args)))
        k += 2
    print("DRY-RUN: the plan above plus %d way-back az commands (2 writes, conditional); nothing sent, no az called" % k)
    return 0


def main(a):
    if len(a) == 3 and a[0] == "--dry-run":
        return do_dry_run(a[1], a[2])
    if a == ["--selftest"]:''')
R("""  vm2931.py --selftest | list | plan <BASE sha40> <mac> | fakeaz <new folder>""",
  """  vm2931.py --selftest | list | plan <BASE sha40> <mac> | --dry-run <BASE sha40> <mac> | fakeaz <new folder>""")
# ---- 6. the header
t = t.replace("@@HEADER@@\n", '''"""vm2931.py (kit B2931A, seat X408) -- the OXPd mock client's server VM brought from seat X349's image
(main a6245b77) to the image of ONE stamped main, by the OXPd agent login inside oxpd2-dev-rg ONLY, the settings and the
store kept. Re-cut from vm2807.py (sha256 45d73e41..., which ran once on Azure for seat X349) by mk2931.py (stamp prep B2932).
NEVER RUN ON AZURE as cut: its az lines are vm2807.py's, unchanged but for the backup folder (x408) and the before state
(seat X349's image). One judgement changed: the state route is served BEFORE too (see THE STATE ROUTE below).

''', 1)
n += 1
R('''the image the VM runs has no such route (PREDICTED 404, no body). Before any write it must NOT answer 200 (its answer is
recorded); after the restart it must answer 200 | image/png | 67.''',
  '''the image the VM runs (seat X349's a6245b77) serves it the same (X349 READY: state route 200 png 67). Before any write it
must answer 200 | image/png | 67 (recorded); after the restart it must answer the same.''')
R("THE PHONE ENTRY: it is ON the image the VM\nruns (f25abc4c).", "THE PHONE ENTRY: it is ON the image the VM\nruns (a6245b77, seat X349's).")
assert "@@" not in t, "a placeholder left"
open(out, "x").write(t)
print("MK2931: %d replacements, wrote %s sha256 %s" % (n, out, hashlib.sha256(t.encode()).hexdigest()))

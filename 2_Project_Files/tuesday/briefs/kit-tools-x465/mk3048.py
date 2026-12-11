#!/usr/bin/env python3
"""mk3048.py (tool cut B3050B for kit B3048A, seat X465): vm2995b.py (sha256 8e8fb667..., X440's tool, re-cut B3000,
which ran once on Azure for seat X440) -> vm3048.py, by exact replacements, each with its count asserted. Cut from
mk2995.py's recipe (B2996, sha256 4ead1934...) one seat on: this seat X440 -> X465, the seat before X426 -> X440; lane
b2995a-x440 -> b3048a-x465; the before state = seat X440's AFTER values (X440 STATUS:39, :42, :122, :123, :171: image
3a52f970d0bb, blob sha256 fe578abc..., 278254592 B); EXISTING 116.37 (X440 STATUS:121, :161-169); NEVER_BESIDE adds
X440 and X454; vm2995b's STORE rule and second-login rule kept unchanged. No judgement changed.
PART 2 (B3050B, Tuesday's call on kit Q-3 / Q-B): ONE switch, `lab_held_jobs` in stamp3048.json, "off" (the default) or
"on". OFF: every script and judge is vm2995b's (renamed). ON: upd also backs up compose.json into the same backup folder
and adds EXACTLY ONE member, Suite__UniversalPrint__LabHeldJobs = "on", to services.server.environment (the only path
by which a setting reaches the server container: boot.sh:272 `docker compose --env-file "$ENV_FILE" -f "$COMPOSE_FILE"`
interpolates ${...} only, and boot.sh:86-91 FAILs the boot on any boot.env key that is not upper case or not in
ENV_KEYS); back puts compose.json back too. Writes a NEW file only (PINS still vm2995b's; re-pin with pins2807.py
--write, which changes only PINS lines). Usage: mk3048.py <vm2995b.py> <out vm3048.unpinned.py>"""
import hashlib, sys

src, out = sys.argv[1], sys.argv[2]
b = open(src, "rb").read()
assert hashlib.sha256(b).hexdigest() == "8e8fb667a5522c0cc0eab5329829012187fd9ef8859486b721cb9ca21a063bc0", "vm2995b.py off its pin"
t = b.decode()
for absent in ("fe578abc", "278254592", "116.37", "X465", "x465", "X454", "x454", "3048", "@@", "LabHeldJobs", "LAB_"):
    assert absent not in t, "already in the source: %r" % absent
assert t.count("3a52f970") == 1, "3a52f970 is not on the one history line"
n = 0


def R(old, new, count=1):
    global t, n
    c = t.count(old)
    assert c == count, "want %d of %r, found %d" % (count, old[:90], c)
    t = t.replace(old, new)
    n += 1


def RA(old, new):
    R(old, new, t.count(old))


# ---- 0. the header is rewritten whole in section 6; the one history line that names both mains is kept as it is
i = t.index('"""vm2995b.py (kit B2995A, seat X440, re-cut B3000)')
j = t.index("THE STAMP: stamp2995.json")
t = t[:i] + "@@HEADER@@\n" + t[j:]
n += 1
R("# sessions/ and 32 lower-case hex of 16 random bytes (src/Datasec.Suite.Sessions at 46522dcb, unchanged at 3a52f970:\n", "@@L156@@\n")
R("vm2995's", "@@VOLDJS@@", 3)     # vm2995's JS_BODY pin and its history: kept as they are
R("JS_BODY_2995", "@@JSBOLD@@", 2)
# ---- 1. never beside: X440 (the seat before) and X454 (the forwarder window on X440's image) added; the rest kept
R("# never beside this seat: vm2974.py's list (X349, X408 and X420 in it) plus X426 (the seat before X440)", "@@CMT-NB@@")
R('''"Datasec/OXPd2-X349", "Datasec/OXPd2-X408", "Datasec/OXPd2-X420", "Datasec/OXPd2-X426")''',
  '''"Datasec/OXPd2-X349", "Datasec/OXPd2-X408", "Datasec/OXPd2-X420", "@@P426@@", "@@P440@@", "@@P454@@")''', 2)
R("X349, X408, X420 and X426; a code seat", "X349, X408, X420, @@K426@@, @@K440@@ and @@K454@@; a code seat")
# ---- 2. the fake account: seat X440's blob at its real size beside X426's (X440 STATUS:122 "suite-images-46522dcb2802.tar
#         still listed"); X440's backup folder exists (X440 STATUS:155 "/var/lib/datasec-suite/backups/x440/boot.env")
R('''                      "suite-images-46522dcb2802.tar": {"s": 278240256, "sha": "8a39c3b4d6d83a478ae95801b7f5fde3a497effc6f59f0e529478480ef802e2b"},
''', '''                      "suite-images-@@NEW12@@.tar": {"s": 278254592, "sha": "@@NEWSHA@@"},
                      "suite-images-@@PREV12@@.tar": {"s": 278240256, "sha": "@@PREVSHA@@"},
''')
R('''"var/lib/datasec-suite/backups/x408", "var/lib/datasec-suite/backups/x420", "var/lib/datasec-suite/backups/x426",
''', '''"var/lib/datasec-suite/backups/x408", "var/lib/datasec-suite/backups/x420", "var/lib/datasec-suite/backups/@@b426@@", "var/lib/datasec-suite/backups/@@b440@@",
''')
R('''    open(os.path.join(VMR, "var/lib/datasec-suite/backups/x426", "boot.env"), "w").write("synthetic X426 backup\\n")
''', '''    open(os.path.join(VMR, "var/lib/datasec-suite/backups/@@b426@@", "boot.env"), "w").write("synthetic @@K426@@ backup\\n")
    open(os.path.join(VMR, "var/lib/datasec-suite/backups/@@b440@@", "boot.env"), "w").write("synthetic @@K440@@ backup\\n")
''')
# ---- 3. relayed numbers of the seat before (X440 STATUS:39 docker save, :122 BLOB: PASS, :121 and :161-169 the environment)
R("OLD_BYTES = 278240256  # X426 STATUS:33 (docker save) and :91 (BLOB: PASS) (RELAYED)",
  "OLD_BYTES = 278254592  # @@K440@@ STATUS:39 (docker save) and :122 (BLOB: PASS) (RELAYED)")
R("EXISTING, CEILING = 116.36, 120.0  # X426 STATUS:120-122, BOARD LINES (RELAYED)",
  "EXISTING, CEILING = 116.37, 120.0  # @@K440@@ STATUS:121, :161-169, BOARD LINES (RELAYED)")
# ---- 4. names: this seat X440 -> X465; the seat before X426 -> X440; lane b2995a-x440 -> b3048a-x465; vm3048, stamp3048
RA("X440", "@@SEAT@@")
RA("x440", "@@seat@@")
RA("X426", "X440")          # every remaining X426 names the seat before (its image, its STATUS, its blob)
RA("x426", "x440")
RA("@@SEAT@@", "X465")
RA("@@seat@@", "x465")
for k_, v_ in (("@@P426@@", "Datasec/OXPd2-X426"), ("@@P440@@", "Datasec/OXPd2-X440"), ("@@P454@@", "Datasec/OXPd2-X454")):
    R(k_, v_, 2)
RA("@@K426@@", "X426")
RA("@@K440@@", "X440")
RA("@@K454@@", "X454")
R("@@b426@@", "x426", 2)
R("@@b440@@", "x440", 2)
RA("B2995A", "B3048A")
RA("b2995a", "b3048a")
RA("vm2995.py", "vm3048.py")
RA("vm2995-selftest", "vm3048-selftest")
RA("stamp2995", "stamp3048")
for left in ("2995", "2974"):
    assert left not in t, "a %s left" % left
# ---- 5. the before state: seat X440's AFTER values (X440 STATUS:39, :42, :122, :123, :171; 2026-12-10)
RA("46522dcb28021c1a1ffbdf882fd57670449430db", "3a52f970d0bbe6315aac50847598fd912cd51de0")
RA("46522dcb2802", "3a52f970d0bb")
RA("46522dcb", "3a52f970")
RA("8a39c3b4d6d83a478ae95801b7f5fde3a497effc6f59f0e529478480ef802e2b", "fe578abc399933fb5eccd721a65975f0a3a11a4d5d0be7bc1bf661ce2401a338")
assert t.count("278240256") == 1 and "116.36" not in t, "an X426 number left beyond the fake's PREV blob line"
R("@@NEW12@@", "3a52f970d0bb")
R("@@NEWSHA@@", "fe578abc399933fb5eccd721a65975f0a3a11a4d5d0be7bc1bf661ce2401a338")
R("@@PREV12@@", "46522dcb2802")
R("@@PREVSHA@@", "8a39c3b4d6d83a478ae95801b7f5fde3a497effc6f59f0e529478480ef802e2b")
R("@@CMT-NB@@", "# never beside this seat: vm2995b.py's list (X349, X408, X420 and X426 in it) plus X440 (the seat before X465) and X454 (the forwarder window on X440's image)")
R("@@L156@@\n", "# sessions/ and 32 lower-case hex of 16 random bytes (src/Datasec.Suite.Sessions at 46522dcb, unchanged at 3a52f970:\n")
R("@@VOLDJS@@", "vm2995's", 3)
R("@@JSBOLD@@", "JS_BODY_2995", 2)
# ---- 6. the header
t = t.replace("@@HEADER@@\n", '''"""vm3048.py (kit B3048A, seat X465, cut B3050B) -- the OXPd mock client's server VM brought from seat X440's image
(main 3a52f970) to the image of ONE stamped main, by the OXPd agent login inside oxpd2-dev-rg ONLY, the settings and the
store kept. Cut from vm2995b.py (sha256 8e8fb667..., X440's tool, re-cut B3000, which ran once on Azure for seat X440)
by mk3048.py (tool cut B3050B). NEVER RUN ON AZURE as cut: its az lines are vm2995b.py's, unchanged but for the backup
folder (x465) and the before state (seat X440's image); with lab_held_jobs "on" (below) upd and back also carry the
compose part, which is new.
No judgement changed from vm2995b.py with lab_held_jobs "off": the state route is served BEFORE too (see THE STATE
ROUTE below). THE STORE RULE (vm2995b's, B3000) is kept: "the store is unchanged across the deploy": the precheck
allows X307's three records plus at most ONE server sign-in session record (sessions/<32 hex>, never printed) and records
the count and the sha256 of the sorted names (RECORDS-NAMES-SHA, computed on the VM); any other extra name FAILs; the
storecheck requires the same count, the same RECORDS-NAMES-SHA and the same bytes (RECORDS-SHA). THE LOGIN (B3000): one
second login in a lane (saved as login-2), only after a LOGGED-OUT read newer than the first login and with no write
attempted.

''', 1)
n += 1
assert "@@" not in t, "a placeholder left"
for k_, c_ in (("X465", None), ("fe578abc", None), ("X454", 4)):
    if c_ is not None:
        assert t.count(k_) == c_, "%s count %d, want %d" % (k_, t.count(k_), c_)
print("MK3048 PART 1: %d replacements, sha256 %s" % (n, hashlib.sha256(t.encode()).hexdigest()))

# ======== PART 2 (B3050B): ONE switch, lab_held_jobs in the stamp, default "off" ========
n1 = n
# ---- 2.0 the header says what the switch does
R("""attempted.

THE STAMP: stamp3048.json beside this file holds exactly `base` (the stamped main, 40 lower-case hex), `start_text` (a
text only the new sign-in start page shows) and `again_text` (a text only the new "Sign in again" page shows).""",
  """attempted.
THE SWITCH (cut B3050B; Tuesday's call on kit B3048A Q-3): stamp3048.json's `lab_held_jobs`, "off" (the default) or "on".
OFF: every script, entry and judge is vm2995b.py's (renamed one seat on). ON: upd ALSO backs up compose.json into the
same backup folder (x465) and adds EXACTLY ONE member, Suite__UniversalPrint__LabHeldJobs = "on", to
services.server.environment by a program (vm2717.py's cmp program, kit X307's, re-pointed as vm2997.py's was); back ALSO
puts compose.json back from that backup. Why compose.json and not boot.env (MEASURED at main b5569e92): boot.sh:272
`docker compose --project-name datasec-suite --env-file "$ENV_FILE" -f "$COMPOSE_FILE" up -d` takes boot.env for the
${...} interpolation only (packaging/linux/compose.json has no env_file), and boot.sh:86-91 FAIL the boot on a boot.env
key with a lower-case letter ("a line that is not KEY=value") or one not in ENV_KEYS ("unknown key"). UP2 (kit B3039B,
PanelHeldJobSource.Read): absent, empty or "off" = no lab source, exactly "on" = the lab source, any other value = the
host refuses to start; an image without UP2 ignores the member. No other write is added: still up-img, upd, restart.

THE STAMP: stamp3048.json beside this file holds exactly `base` (the stamped main, 40 lower-case hex), `start_text` (a
text only the new sign-in start page shows), `again_text` (a text only the new "Sign in again" page shows) and
`lab_held_jobs` ("off" or "on", above).""")
R("""        die(4, "REFUSED: stamp3048.json is missing beside this tool or is not JSON (%s)" % path)
    if not isinstance(d, dict) or sorted(d) != ["again_text", "base", "start_text"] or not re.fullmatch(r"[0-9a-f]{40}", str(d["base"])):
        die(4, "REFUSED: stamp3048.json does not hold exactly base (40 lower-case hex), start_text and again_text")
""", """        die(4, "REFUSED: stamp3048.json is missing beside this tool or is not JSON (%s)" % path)
    if not isinstance(d, dict) or sorted(d) != ["again_text", "base", "lab_held_jobs", "start_text"] or not re.fullmatch(r"[0-9a-f]{40}", str(d["base"])):
        die(4, "REFUSED: stamp3048.json does not hold exactly base (40 lower-case hex), start_text, again_text and lab_held_jobs")
    if d["lab_held_jobs"] not in ("off", "on"):
        die(4, "REFUSED: stamp3048.json's lab_held_jobs is not \\"off\\" or \\"on\\"")
""")
R("""NEW_IMAGE = "datasec-suite-server:" + NEW_SHA12
""", """NEW_IMAGE = "datasec-suite-server:" + NEW_SHA12
# THE SWITCH (B3050B): "on" adds ONE compose member in upd (and back takes it out); "off" is vm2995b's behaviour
LAB = STAMP["lab_held_jobs"] == "on"
LAB_KEY, LAB_VALUE = "Suite__UniversalPrint__LabHeldJobs", "on"  # UP2 kit B3039B: PanelHeldJobSource.Key "Suite:UniversalPrint:LabHeldJobs"
""")
# ---- 2.1 the templates: the plain ones stay as they are; the lab ones are the plain ones plus the compose part
R('''T_BACK = (BACK_SRC.replace("@OLD_BLOB@", OLD["SUITE_IMAGE_BLOB"]).replace("@OLD_IMGSHA@", OLD["SUITE_IMAGE_SHA256"])
          .replace("@OLD_IMAGE@", OLD["SUITE_SERVER_IMAGE"]).replace("@OLD_NAMES@", OLD["SUITE_SECRET_NAMES"]))
''', '''T_BACK = (BACK_SRC.replace("@OLD_BLOB@", OLD["SUITE_IMAGE_BLOB"]).replace("@OLD_IMGSHA@", OLD["SUITE_IMAGE_SHA256"])
          .replace("@OLD_IMAGE@", OLD["SUITE_SERVER_IMAGE"]).replace("@OLD_NAMES@", OLD["SUITE_SECRET_NAMES"]))
T_UPD_PLAIN, T_BACK_PLAIN = T_UPD, T_BACK
# B3050B, the switch ON: the compose part. The add program is vm2717.py's cmp program (kit X307's, ran once on Azure;
# vm2997.py's re-pointing of it) with the member LAB_KEY = LAB_VALUE fixed in its text; the check program proves the new
# file is the old one plus exactly that member (canonical dump). Both files are made before either is moved; the boot
# env moves first, then compose.json. The member's NAME and VALUE are literals of the template (pinned), never a fill.
LAB_UPD_PART = r"""[ ! -e "$C.x465lab" ] || no 'step 4: a .x465lab file exists'
[ -f "$C" ] && [ ! -L "$C" ] || no 'step 4: compose.json is not a plain file'
[ "$(h "$C")" = '@BEFORE_CMP@' ] || no 'step 4: compose.json is not the file jf read'
cp -p "$C" "$K/compose.json" || no 'step 4: copy compose.json'
chmod 0600 "$K/compose.json" || no 'step 4: chmod'
chown root:root "$K/compose.json" || no 'step 4: chown'
cmp -s "$C" "$K/compose.json" || no 'step 4: the compose backup differs from its file'
python3 -I -c '
import json, os, sys
c, n = sys.argv[1], sys.argv[2]
add = (("Suite__UniversalPrint__LabHeldJobs", "on"),)
d = json.loads(open(c, "rb").read().decode("utf-8"))
e = d["services"]["server"]["environment"]
if not isinstance(e, dict):
    print("UPD-FAIL step 4: the environment is not a mapping")
    sys.exit(1)
for k, v in add:
    if k in e:
        print("UPD-FAIL step 4: %s already exists (refused)" % k)
        sys.exit(1)
if "Suite__Devices__0__Serial" not in e:
    print("UPD-FAIL step 4: Suite__Devices__0__Serial is absent (refused)")
    sys.exit(1)
if len(e) != 17:
    print("UPD-FAIL step 4: the environment holds %d members, not 17 (refused)" % len(e))
    sys.exit(1)
for k, v in add:
    e[k] = v
st = os.stat(c)
fd = os.open(n, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
with os.fdopen(fd, "w", encoding="utf-8") as f:
    f.write(json.dumps(d, indent=2, ensure_ascii=True) + "\\n")
os.chmod(n, st.st_mode & 0o7777)
os.chown(n, st.st_uid, st.st_gid)
' "$C" "$C.x465lab" || no 'step 4: the program refused or failed (compose.json and the boot env are unchanged)'
python3 -I -c '
import json, sys
cd = lambda d: json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
o = json.loads(open(sys.argv[1], "rb").read().decode("utf-8"))
n = json.loads(open(sys.argv[2], "rb").read().decode("utf-8"))
e = n["services"]["server"]["environment"]
ok = e.get("Suite__UniversalPrint__LabHeldJobs") == "on"
e.pop("Suite__UniversalPrint__LabHeldJobs", None)
sys.exit(0 if ok and cd(o) == cd(n) else 1)
' "$K/compose.json" "$C.x465lab" || no 'step 4: the new file is not the old one plus exactly the one member (compose.json and the boot env are unchanged)'
"""
LAB_BACK_PART = r"""[ -f "$K/compose.json" ] && [ ! -L "$K/compose.json" ] || no 'step 1: the compose backup is not there'
[ "$(h "$K/compose.json")" = '@BEFORE_CMP@' ] || no 'step 1: the compose backup is not the file jf read before upd'
[ ! -e "$C.x465lab" ] || no 'step 1: a .x465lab file exists'
cp -p "$C" "$C.x465lab" || no 'step 2: copy compose.json (its mode and owner)'
cat "$K/compose.json" > "$C.x465lab" || no 'step 2: put the backup bytes in'
cmp -s "$K/compose.json" "$C.x465lab" || no 'step 2: the compose copy differs'
"""
_mvE = """mv -f "$E.x237new" "$E" || no 'step 3: move the boot env'
"""
assert T_UPD.count(_mvE) == 1 and T_BACK.count(_mvE) == 1
T_UPD_LAB = (T_UPD.replace("# x465 upd (THE write: back up boot.env, then rewrite ONLY its three image keys;",
                           "# x465 upd, lab held jobs ON (THE write: back up boot.env and compose.json, rewrite ONLY the three image keys and add ONLY the member Suite__UniversalPrint__LabHeldJobs=on;", 1)
             .replace(_mvE, LAB_UPD_PART + _mvE + """mv -f "$C.x465lab" "$C" || no 'step 5: move compose.json (the boot env is already the new one)'
printf 'UPD-LAB %s=%s added\\\\n' 'Suite__UniversalPrint__LabHeldJobs' 'on'
"""))
T_BACK_LAB = (T_BACK.replace("# x465 back (THE way back: upd's own backup of boot.env put back in place;",
                             "# x465 back, lab held jobs ON (THE way back: upd's own backups of boot.env and compose.json put back in place;", 1)
              .replace(_mvE, LAB_BACK_PART + _mvE + """mv -f "$C.x465lab" "$C" || no 'step 4: move compose.json (the boot env is already put back)'
"""))
assert T_UPD_LAB != T_UPD and T_BACK_LAB != T_BACK and "LabHeldJobs" not in T_UPD + T_BACK
UPD_PIN, BACK_PIN = ("upd-lab-template", "back-lab-template") if LAB else ("upd-template", "back-template")
if LAB:
    T_UPD, T_BACK = T_UPD_LAB, T_BACK_LAB
''')
R('''WRITE_TEMPLATES = {"upd": "upd-template", "back": "back-template"}''', '''WRITE_TEMPLATES = {"upd": UPD_PIN, "back": BACK_PIN}''')
R('''    "back-template": "2a278276a194e3ff5725fc1e39081b8d78d349f3045a2868c2c24d8f3d8c2227",
}''', '''    "back-template": "2a278276a194e3ff5725fc1e39081b8d78d349f3045a2868c2c24d8f3d8c2227",
    "upd-lab-template": "1111111111111111111111111111111111111111111111111111111111111111",
    "back-lab-template": "2222222222222222222222222222222222222222222222222222222222222222",
}''')
# ---- 2.2 render: the pin of the active template; the lab templates take compose.json's before sha256 (precheck's)
R('''    if sha(template) != PINS["upd-template"]:
        return None, "the upd template is not its pin %s..." % PINS["upd-template"][:12]''',
  '''    if sha(template) != PINS[UPD_PIN]:
        return None, "the upd template is not its pin %s..." % PINS[UPD_PIN][:12]''')
R('''    s = (template.replace("@BOOT_PIN@", boot_pin).replace("@BEFORE_REST@", f["before_rest"]).replace("@NEW_BLOB@", f["blob"])
         .replace("@NEW_IMGSHA@", f["imgsha"]).replace("@NEW_IMAGE@", f["image"]))
''', '''    s = (template.replace("@BOOT_PIN@", boot_pin).replace("@BEFORE_REST@", f["before_rest"]).replace("@NEW_BLOB@", f["blob"])
         .replace("@NEW_IMGSHA@", f["imgsha"]).replace("@NEW_IMAGE@", f["image"]))
    s, why = lab_fill(s, f)
    if s is None:
        return None, why
''')
R('''    if sha(template) != PINS["back-template"]:
        return None, "the back template is not its pin %s..." % PINS["back-template"][:12]''',
  '''    if sha(template) != PINS[BACK_PIN]:
        return None, "the back template is not its pin %s..." % PINS[BACK_PIN][:12]''')
R('''    s = template.replace("@BOOT_PIN@", boot_pin).replace("@BEFORE_REST@", f["before_rest"]).replace("@NEW_IMAGE@", f["image"])
''', '''    s = template.replace("@BOOT_PIN@", boot_pin).replace("@BEFORE_REST@", f["before_rest"]).replace("@NEW_IMAGE@", f["image"])
    s, why = lab_fill(s, f)
    if s is None:
        return None, why
''')
R('''RENDER = {"upd": render_upd, "back": render_back}
''', '''def lab_fill(s, f):
    """B3050B: a lab template carries @BEFORE_CMP@ (compose.json's raw sha256 as the precheck's jf read it); a plain
    template does not, and is returned as it is."""
    if "@BEFORE_CMP@" not in s:
        return s, "ok"
    if not re.fullmatch(r"[0-9a-f]{64}", f.get("before_cmp") or ""):
        return None, "compose.json's before sha256 is not 64 hex (precheck first)"
    return s.replace("@BEFORE_CMP@", f["before_cmp"]), "ok"


RENDER = {"upd": render_upd, "back": render_back}
''')
R('''    fills = dict(inputs or {}, before_rest=pre.get("rest_sha", ""))
''', '''    fills = dict(inputs or {}, before_rest=pre.get("rest_sha", ""), before_cmp=pre.get("cmp_raw", ""))
''')
R('''    return sorted(list(READ_SCRIPTS.items()) + [("jh-template", T_JH), ("jp-template", T_JP), ("upd-template", T_UPD),
                                                ("back-template", T_BACK)])''',
  '''    return sorted(list(READ_SCRIPTS.items()) + [("jh-template", T_JH), ("jp-template", T_JP), (UPD_PIN, T_UPD),
                                                (BACK_PIN, T_BACK)])''')
R('''PINS["upd-template"][:12], BOOT_PIN[:12], inputs["blob"], sha12)''', '''PINS[UPD_PIN][:12], BOOT_PIN[:12], inputs["blob"], sha12)''')
R('''PINS["back-template"][:12]''', '''PINS[BACK_PIN][:12]''')
# ---- 2.3 the entries' undo and board text name the member when ON
R('''                undo="one run-command copying /var/lib/datasec-suite/backups/x465/boot.env back into place, then one restart: entries back and restart-back (seat X440's image 3a52f970d0bb returns), run only on the kit's condition",
                board="OXPd mock client: the server VM's boot env (the three image keys; the secret list checked unchanged) rewritten by one run-command (backup on the VM in /var/lib/datasec-suite/backups/x465; the boot script unchanged); A$0"),''',
  '''                undo="one run-command copying /var/lib/datasec-suite/backups/x465/boot.env" + (" and compose.json" if LAB else "") + " back into place, then one restart: entries back and restart-back (seat X440's image 3a52f970d0bb returns" + (", Suite__UniversalPrint__LabHeldJobs absent again" if LAB else "") + "), run only on the kit's condition",
                board="OXPd mock client: the server VM's boot env (the three image keys; the secret list checked unchanged) rewritten by one run-command (backup on the VM in /var/lib/datasec-suite/backups/x465; the boot script unchanged)" + ("; compose.json gained ONE member, Suite__UniversalPrint__LabHeldJobs=on, in the same run-command (backup x465/compose.json)" if LAB else "") + "; A$0"),''')
# ---- 2.4 updcheck: ON, the compose part is judged (backup = the file jf read, 18 members, the panel key kept, the line)
R('''    if f["backup_names"] != ["boot.env"]:
        why.append("the backups listed are %s (want exactly boot.env)" % f["backup_names"])
''', '''    if f["backup_names"] != (["boot.env", "compose.json"] if LAB else ["boot.env"]):
        why.append("the backups listed are %s (want exactly %s)" % (f["backup_names"], "boot.env and compose.json" if LAB else "boot.env"))
''')
R('''    if f["CMP-RAW-SHA"] != pre.get("cmp_raw"):
        why.append("compose.json changed during upd (it is cmp's, after updcheck)")
    ok = not why
    record(lane, "upd", {"ok": ok, "why": why})
''', '''    if not LAB and f["CMP-RAW-SHA"] != pre.get("cmp_raw"):
        why.append("compose.json changed during upd (it is cmp's, after updcheck)")
    if LAB:
        why += lab_upd_bad(t, after, f, pre)
    ok = not why
    record(lane, "upd", dict({"ok": ok, "why": why}, **({"cmp_after": f["CMP-RAW-SHA"]} if LAB else {})))
''')
R('''        ", ".join("%s=%s" % (k, want[k]) for k in KEYS[:3]), pre["rest_sha"][:12]) if ok else "FAIL (" + "; ".join(why) + "): STOP before the restart"))
    return 0 if ok else 1
''', '''        ", ".join("%s=%s" % (k, want[k]) for k in KEYS[:3]), pre["rest_sha"][:12]) + (
        "; and the switch ON: compose.json gained ONE member %s=%s, %d members, a 2nd backup (compose.json) = the file jf read" % (LAB_KEY, LAB_VALUE, ENV_N + 1) if LAB else "")
        if ok else "FAIL (" + "; ".join(why) + "): STOP before the restart"))
    return 0 if ok else 1


def lab_upd_bad(t, after, f, pre):
    """B3050B, the switch ON: upd's compose part, from upd's own answer: the script's UPD-LAB line (printed only after its
    check program proved the new file is the old one plus exactly the member), the compose backup byte-equal to the file
    jf read before any write and mode 0600, compose.json changed, ENV_N + 1 members, the panel key's hash kept."""
    why = []
    if "UPD-LAB %s=%s added" % (LAB_KEY, LAB_VALUE) not in t.splitlines():
        why.append("no UPD-LAB line for %s=%s" % (LAB_KEY, LAB_VALUE))
    cl = [l for l in after.splitlines() if l.startswith("BACKUP ") and l.split()[-1] == "compose.json"]
    if len(cl) != 1 or not cl[0].startswith("BACKUP -rw------- "):
        why.append("the compose backup's mode is not 0600 (%s)" % (cl[0] if cl else "no line"))
    if f["CMP-BACKUP-RAW-SHA"] != pre.get("cmp_raw"):
        why.append("the compose backup is not the file jf read before any write")
    if f["CMP-RAW-SHA"] == pre.get("cmp_raw") or not re.fullmatch(r"[0-9a-f]{64}", str(f["CMP-RAW-SHA"])):
        why.append("compose.json did not change (the member was not added)")
    if f["CMP-ENV-N"] != str(ENV_N + 1):
        why.append("the environment holds %s members after, not %d" % (f["CMP-ENV-N"], ENV_N + 1))
    if f["CMP-KEY " + PANEL_KEY] != PANEL_HASH:
        why.append("%s after is not seat X307's hash" % PANEL_KEY)
    return why
''')
# ---- 2.5 keepcheck: ON, compose.json after the restart must be byte-equal to upd's after (the before file plus the member)
R('''    f = jf_fields(vm_msg(lane, lf, "jf"))
    why = settings_bad(f, pre, new_values(inputs), boot_pin)
    ok = not why
    record(lane, "keep", {"ok": ok, "why": why})
    print("KEEP: %s" % ("PASS (compose.json %s... byte-equal before and after, %d members, %s=%s; the rest of the boot env %s... and the secret list unchanged; boot script BOOT_PIN)" % (
        pre["cmp_raw"][:12], ENV_N, PANEL_KEY, PANEL_HASH, pre["rest_sha"][:12]) if ok else "FAIL (" + "; ".join(why) + ")"))''',
  '''    f = jf_fields(vm_msg(lane, lf, "jf"))
    cmp_after = (load_rec(lane, "upd") or {}).get("cmp_after") if LAB else None
    why = settings_bad(f, pre, new_values(inputs), boot_pin, cmp_raw=cmp_after or ("UNREAD" if LAB else None))
    ok = not why
    record(lane, "keep", {"ok": ok, "why": why})
    print("KEEP: %s" % (("PASS (compose.json %s... byte-equal before and after, %d members, %s=%s; the rest of the boot env %s... and the secret list unchanged; boot script BOOT_PIN)" % (
        pre["cmp_raw"][:12], ENV_N, PANEL_KEY, PANEL_HASH, pre["rest_sha"][:12]) if not LAB else
        "PASS (compose.json %s... byte-equal to upd's after: the file before plus %s=%s, %d members, %s=%s; the rest of the boot env %s... and the secret list unchanged; boot script BOOT_PIN)" % (
        str(cmp_after)[:12], LAB_KEY, LAB_VALUE, ENV_N + 1, PANEL_KEY, PANEL_HASH, pre["rest_sha"][:12])) if ok else "FAIL (" + "; ".join(why) + ")"))''')
R('''def settings_bad(f, pre, want, boot_pin):
    """The kept settings of a jf read taken after a restart, against the precheck's read: the reasons they differ."""''',
  '''def settings_bad(f, pre, want, boot_pin, cmp_raw=None):
    """The kept settings of a jf read taken after a restart, against the precheck's read: the reasons they differ.
    B3050B: cmp_raw, when given, is the compose.json sha256 wanted (the switch ON: upd's after) in place of the before."""''')
R('''    if f["CMP-RAW-SHA"] != pre["cmp_raw"]:
        why.append("compose.json is not byte-equal to the file jf read before any write")
    if f["CMP-KEY " + PANEL_KEY] != PANEL_HASH:
        why.append("%s is not seat X307's hash" % PANEL_KEY)
    return why''', '''    if cmp_raw is None and f["CMP-RAW-SHA"] != pre["cmp_raw"]:
        why.append("compose.json is not byte-equal to the file jf read before any write")
    if cmp_raw is not None and f["CMP-RAW-SHA"] != cmp_raw:
        why.append("compose.json is not byte-equal to the file upd left (the file before plus %s)" % LAB_KEY)
    if f["CMP-KEY " + PANEL_KEY] != PANEL_HASH:
        why.append("%s is not seat X307's hash" % PANEL_KEY)
    return why''')
# ---- 2.6 result names the member when ON
R('''        ", ".join(x["entry"] for x in led), sum(x["monthly"] for x in led)))
    record(lane, "result", {"line": line})''', '''        ", ".join(x["entry"] for x in led), sum(x["monthly"] for x in led))) + (" | %s=%s added" % (LAB_KEY, LAB_VALUE) if LAB else "")
    record(lane, "result", {"line": line})''')

# ---- 2.7 the selftest: both modes. The structural cases name the PLAIN templates (true in both modes); the lab
#         templates get their own cases; the planted upd answers and the keep cases follow the mode.
R('''        fills = dict(load_inputs(lane), before_rest=load_rec(lane, "pre")["rest_sha"])
''', '''        fills = dict(load_inputs(lane), before_rest=load_rec(lane, "pre")["rest_sha"], before_cmp=load_rec(lane, "pre")["cmp_raw"])
''')
R('''    case("the upd template checks the four before values, writes the three image keys only (no sed of SUITE_SECRET_NAMES; its line checked unchanged), and no boot-script write",
         all(("%s=%s" % (k, OLD[k])) in T_UPD for k in KEYS) and ("SUITE_SECRET_NAMES=" + OLD["SUITE_SECRET_NAMES"]) in T_UPD
         and "s|^SUITE_SECRET_NAMES=" not in T_UPD and T_UPD.count("s|^SUITE_") == 3
         and "base64" not in T_UPD and 'mv -f "$B' not in T_UPD and '> "$B' not in T_UPD)
    case("the back template puts the backup back by a copy and a mv, checks the four before values, and writes nothing else",
         all(("%s=%s" % (k, OLD[k])) in T_BACK for k in KEYS) and T_BACK.count("mv -f") == 1 and 'mv -f "$E.x237new" "$E"' in T_BACK
         and not re.search(r"(^|[\\s;|&(])sed ", T_BACK.split("printf 'BACK-OK", 1)[0], re.M) and '> "$' not in T_BACK)
    case("no template writes compose.json or the store: cmp and sput-entra are refused by name; 2 write templates (upd, back)",
         all(ENTRIES["agent"][x]["kind"] == "refused" and x in REFUSED_NAMES and x not in WRITES for x in ("cmp", "sput-entra"))
         and "secret-put" not in T_UPD + T_BACK and not any(x in T_UPD + T_BACK for x in ('> "$C', '"$C.', 'mv -f "$C')) and sorted(WRITE_TEMPLATES) == ["back", "upd"])
''', '''    case("the upd template checks the four before values, writes the three image keys only (no sed of SUITE_SECRET_NAMES; its line checked unchanged), and no boot-script write",
         all(("%s=%s" % (k, OLD[k])) in T_UPD_PLAIN for k in KEYS) and ("SUITE_SECRET_NAMES=" + OLD["SUITE_SECRET_NAMES"]) in T_UPD_PLAIN
         and "s|^SUITE_SECRET_NAMES=" not in T_UPD_PLAIN and T_UPD_PLAIN.count("s|^SUITE_") == 3
         and "base64" not in T_UPD_PLAIN and 'mv -f "$B' not in T_UPD_PLAIN and '> "$B' not in T_UPD_PLAIN)
    case("the back template puts the backup back by a copy and a mv, checks the four before values, and writes nothing else",
         all(("%s=%s" % (k, OLD[k])) in T_BACK_PLAIN for k in KEYS) and T_BACK_PLAIN.count("mv -f") == 1 and 'mv -f "$E.x237new" "$E"' in T_BACK_PLAIN
         and not re.search(r"(^|[\\s;|&(])sed ", T_BACK_PLAIN.split("printf 'BACK-OK", 1)[0], re.M) and '> "$' not in T_BACK_PLAIN)
    case("no plain template writes compose.json or the store: cmp and sput-entra are refused by name; 2 write templates (upd, back)",
         all(ENTRIES["agent"][x]["kind"] == "refused" and x in REFUSED_NAMES and x not in WRITES for x in ("cmp", "sput-entra"))
         and "secret-put" not in T_UPD_PLAIN + T_BACK_PLAIN and not any(x in T_UPD_PLAIN + T_BACK_PLAIN for x in ('> "$C', '"$C.', 'mv -f "$C')) and sorted(WRITE_TEMPLATES) == ["back", "upd"])
    # B3050B: the switch
    case("THE SWITCH: the stamp's lab_held_jobs is %r; the active templates are %s (%s, %s); the writes are still up-img, upd, restart" % (
        STAMP["lab_held_jobs"], "the lab ones" if LAB else "vm2995b's plain ones", UPD_PIN, BACK_PIN),
         LAB == (STAMP["lab_held_jobs"] == "on") and (T_UPD, T_BACK) == ((T_UPD_LAB, T_BACK_LAB) if LAB else (T_UPD_PLAIN, T_BACK_PLAIN))
         and WRITE_TEMPLATES == {"upd": UPD_PIN, "back": BACK_PIN} and WRITES[:3] == ("up-img", "upd", "restart") and "cmp" in REFUSED_NAMES)
    t95 = lambda s_: (s_.replace("x465", "x440").replace(OLD["SUITE_IMAGE_BLOB"], "suite-images-46522dcb2802.tar")
                      .replace(OLD["SUITE_IMAGE_SHA256"], "8a39c3b4d6d83a478ae95801b7f5fde3a497effc6f59f0e529478480ef802e2b")
                      .replace(OLD["SUITE_SERVER_IMAGE"], "datasec-suite-server:46522dcb2802"))
    case("SWITCH OFF = vm2995b's writes: the plain upd and back templates, with the backup folder x465 -> x440 and X440's three before values -> X426's, are vm2995b.py's upd-template 3a09baf8... and back-template 2a278276... byte for byte (so the boot env upd writes is vm2995b's for the same inputs, and compose.json is never written)",
         sha(t95(T_UPD_PLAIN)) == "3a09baf8088a3ff035fc973a3c7966b5b777400641ea11a3093e9ee648a2426e"
         and sha(t95(T_BACK_PLAIN)) == "2a278276a194e3ff5725fc1e39081b8d78d349f3045a2868c2c24d8f3d8c2227"
         and PINS["upd-template"] == sha(T_UPD_PLAIN) and PINS["back-template"] == sha(T_BACK_PLAIN))
    case("SWITCH ON = the plain writes plus the compose part only: the lab upd template is the plain one with its first line re-worded and the compose part (one member %s=%s, both files made before either moves) put in before the boot env's mv; the lab back template likewise; each on its own pin" % (LAB_KEY, LAB_VALUE),
         PINS["upd-lab-template"] == sha(T_UPD_LAB) and PINS["back-lab-template"] == sha(T_BACK_LAB)
         and T_UPD_LAB.split("\\n", 1)[1] == T_UPD_PLAIN.split("\\n", 1)[1].replace(_mvE, LAB_UPD_PART + _mvE + """mv -f "$C.x465lab" "$C" || no 'step 5: move compose.json (the boot env is already the new one)'
printf 'UPD-LAB %s=%s added\\\\n' 'Suite__UniversalPrint__LabHeldJobs' 'on'
""")
         and T_BACK_LAB.split("\\n", 1)[1] == T_BACK_PLAIN.split("\\n", 1)[1].replace(_mvE, LAB_BACK_PART + _mvE + """mv -f "$C.x465lab" "$C" || no 'step 4: move compose.json (the boot env is already put back)'
""")
         and T_UPD_LAB.count(LAB_KEY) == 4 and T_UPD_LAB.count('add = (("%s", "%s"),)' % (LAB_KEY, LAB_VALUE)) == 1 and T_UPD_LAB.count("add = (") == 1
         and "Suite__Entra__" not in T_UPD_LAB and T_UPD_LAB.count("s|^SUITE_") == 3 and "LabHeldJobs" not in T_BACK_LAB)
    # the configuration the server container takes, both ways, by the templates themselves run on a synthetic VM tree
    def cfg_run(tpl_, tag_, mutate=None, stale=False):
        """upd rendered from tpl_ and run by /bin/sh on a new synthetic VM tree (the fake's path rewrite); returns
        (rc, out, boot.env bytes, compose.json bytes, the server container's environment lines as compose makes them)."""
        vr = os.path.join(root, "cfg-" + tag_)
        for d_ in ("usr/local/sbin", "etc/datasec-suite", "var/lib/datasec-suite/backups"):
            os.makedirs(os.path.join(vr, d_))
        open(os.path.join(vr, "usr/local/sbin/datasec-suite-boot"), "w").write("synthetic boot\\n")
        envl = ["SUITE_KV_URI=https://kv.example.invalid", "SUITE_IMAGE_BLOB=" + OLD["SUITE_IMAGE_BLOB"], "SUITE_IMAGE_SHA256=" + OLD["SUITE_IMAGE_SHA256"],
                "SUITE_SERVER_IMAGE=" + OLD["SUITE_SERVER_IMAGE"], "SUITE_HOST_NAME=printsuite.mock.datasec-rd.com", "SUITE_SECRET_NAMES=" + OLD["SUITE_SECRET_NAMES"]]
        open(os.path.join(vr, "etc/datasec-suite/boot.env"), "w").write("\\n".join(envl) + "\\n")
        open(os.path.join(vr, "boot.env.before"), "w").write("\\n".join(envl) + "\\n")
        open(os.path.join(vr, "etc/datasec-suite/compose.json"), "w").write(json.dumps(COMPOSE_VM, indent=2, ensure_ascii=True) + "\\n")
        bcmp = sha(open(os.path.join(vr, "etc/datasec-suite/compose.json"), "rb").read())
        if mutate:
            mutate(os.path.join(vr, "etc/datasec-suite/compose.json"))
        bsha = sha(open(os.path.join(vr, "usr/local/sbin/datasec-suite-boot"), "rb").read())
        rest = sha("".join(l + "\\n" for l in envl if not re.match(r"(SUITE_IMAGE_BLOB|SUITE_IMAGE_SHA256|SUITE_SERVER_IMAGE|SUITE_SECRET_NAMES)=", l)))
        f_ = dict(sha12=NEW_SHA12, bootsha=bsha, blob=NEW_BLOB, image=NEW_IMAGE, imgsha="b" * 64, before_rest=rest,
                  before_cmp=bcmp if stale else sha(open(os.path.join(vr, "etc/datasec-suite/compose.json"), "rb").read()))
        s_ = tpl_.replace("@BOOT_PIN@", bsha).replace("@BEFORE_REST@", f_["before_rest"]).replace("@NEW_BLOB@", f_["blob"]).replace(
            "@NEW_IMGSHA@", f_["imgsha"]).replace("@NEW_IMAGE@", f_["image"]).replace("@BEFORE_CMP@", f_["before_cmp"])
        s_ = s_.split(JF_BODY, 1)[0]  # the write part only (the jf read after it is jf's own case)
        s_ = re.sub(r"(/usr/local/sbin/|/etc/datasec-suite/|/var/lib/datasec-suite)", lambda m_: vr + "/" + m_.group(1).lstrip("/"), s_)
        shim = os.path.join(root, "cfg-shim")
        if not os.path.isdir(shim):
            os.makedirs(shim)
            for n_, b_ in SHIMS.items():
                open(os.path.join(shim, n_), "w").write(b_)
                os.chmod(os.path.join(shim, n_), 0o755)
        p_ = subprocess.run(["/bin/sh", "-c", s_], capture_output=True, text=True, env={"PATH": shim + ":/usr/bin:/bin", "LANG": "C"}, timeout=60)
        be = open(os.path.join(vr, "etc/datasec-suite/boot.env"), "rb").read()
        cj = open(os.path.join(vr, "etc/datasec-suite/compose.json"), "rb").read()
        benv = dict(l.split("=", 1) for l in be.decode().splitlines() if "=" in l)
        ctr = sorted("%s=%s" % (k_, str(v_).replace("${SUITE_HOST_NAME}", benv.get("SUITE_HOST_NAME", "")))
                     for k_, v_ in json.loads(cj.decode())["services"]["server"]["environment"].items())
        return p_.returncode, p_.stdout + p_.stderr, be, cj, ctr
    rp_, op_, bp_, cp_, ep_ = cfg_run(T_UPD_PLAIN, "plain")
    rl_, ol_, bl_, cl_, el_ = cfg_run(T_UPD_LAB, "lab")
    c0_ = (json.dumps(COMPOSE_VM, indent=2, ensure_ascii=True) + "\\n").encode()
    e0_ = sorted("%s=%s" % (k_, str(v_).replace("${SUITE_HOST_NAME}", "printsuite.mock.datasec-rd.com")) for k_, v_ in COMPOSE_VM["services"]["server"]["environment"].items())
    import difflib
    dl_ = [l_ for l_ in difflib.unified_diff(ep_, el_, lineterm="", n=0) if l_[:1] in "+-" and not l_.startswith(("+++", "---"))]
    dc_ = [l_ for l_ in difflib.unified_diff(cp_.decode().splitlines(), cl_.decode().splitlines(), lineterm="", n=0) if l_[:1] in "+-" and not l_.startswith(("+++", "---"))]
    print("CONFIG OFF: upd rc %d | boot.env sha256 %s | compose.json byte-equal to before: %s | container environment %d lines" % (rp_, sha(bp_)[:12], cp_ == c0_, len(ep_)))
    print("CONFIG ON:  upd rc %d | boot.env sha256 %s | compose.json byte-equal to before: %s | container environment %d lines" % (rl_, sha(bl_)[:12], cl_ == c0_, len(el_)))
    print("CONFIG DIFF container environment OFF -> ON (%d line(s)): %s" % (len(dl_), " | ".join(dl_)))
    print("CONFIG DIFF compose.json text OFF -> ON (%d line(s)): %s" % (len(dc_), " | ".join(dc_)))
    case("CONFIGURATION, switch OFF: the plain upd on a synthetic VM: UPD-OK; compose.json byte-equal to before and the server container's environment lines equal to before (%d lines)" % len(e0_),
         rp_ == 0 and "UPD-OK" in op_ and cp_ == c0_ and ep_ == e0_ and "LabHeldJobs" not in op_ + bp_.decode() + cp_.decode())
    case("CONFIGURATION, switch ON: the lab upd on the same synthetic VM and inputs: UPD-OK and the UPD-LAB line; boot.env byte-equal to OFF's; the server container's environment differs from OFF's by EXACTLY ONE line, +%s=%s" % (LAB_KEY, LAB_VALUE),
         rl_ == 0 and "UPD-OK" in ol_ and "UPD-LAB %s=%s added" % (LAB_KEY, LAB_VALUE) in ol_ and bl_ == bp_
         and dl_ == ["+%s=%s" % (LAB_KEY, LAB_VALUE)] and len(el_) == len(ep_) + 1
         and json.loads(open(os.path.join(root, "cfg-lab", "var/lib/datasec-suite/backups/x465/compose.json"), "rb").read()) == COMPOSE_VM
         and open(os.path.join(root, "cfg-lab", "var/lib/datasec-suite/backups/x465/compose.json"), "rb").read() == c0_)
    def cmut(fn_):
        def m_(p_):
            d_ = json.load(open(p_))
            fn_(d_["services"]["server"]["environment"])
            open(p_, "w").write(json.dumps(d_, indent=2, ensure_ascii=True) + "\\n")
        return m_
    for nm_, mu_ in (("a compose.json that already holds the member (17 + 1)", cmut(lambda e_: e_.__setitem__(LAB_KEY, LAB_VALUE))),
                     ("a 16-member environment", cmut(lambda e_: e_.pop("Suite__Devices__0__SoapPort"))),
                     ("an environment with no device serial", cmut(lambda e_: (e_.pop("Suite__Devices__0__Serial"), e_.__setitem__("Suite__X", "1")))),
                     ("a compose.json other than the file jf read (the same members, one more newline)", lambda p_: open(p_, "a").write("\\n"))):
        def mu2_(p_, mu_=mu_):
            mu_(p_)
            open(p_ + ".want", "wb").write(open(p_, "rb").read())
        rx_, ox_, bx_, cx_, ex_ = cfg_run(T_UPD_LAB, "bad%d" % len(nm_), mutate=mu2_, stale=nm_.startswith("a compose.json other"))
        vx_ = os.path.join(root, "cfg-bad%d" % len(nm_))
        case("control: the lab upd refuses %s (UPD-FAIL, rc 1); boot.env and compose.json stay as they were" % nm_,
             rx_ == 1 and "UPD-FAIL" in ox_ and "UPD-OK" not in ox_ and bx_ == open(os.path.join(vx_, "boot.env.before"), "rb").read()
             and cx_ == open(os.path.join(vx_, "etc/datasec-suite/compose.json.want"), "rb").read())
''')

R('''    F0 = {"sha12": NEW_SHA12, "before_rest": "a" * 64, "bootsha": BOOT_PIN, "blob": NEW_BLOB, "image": NEW_IMAGE, "imgsha": "b" * 64}
''', '''    F0 = {"sha12": NEW_SHA12, "before_rest": "a" * 64, "bootsha": BOOT_PIN, "blob": NEW_BLOB, "image": NEW_IMAGE, "imgsha": "b" * 64, "before_cmp": "d" * 64}
''')
R('''    case("control: render_back refuses a template off its pin", render_back(F0, T_BACK.replace("set -u", "set -u; true"))[0] is None)
''', '''    case("control: render_back refuses a template off its pin", render_back(F0, T_BACK.replace("set -u", "set -u; true"))[0] is None)
    if LAB:  # B3050B
        case("render_upd and render_back (switch ON) fill compose.json's before sha256 once each, and refuse without it",
             (s0 or "").count("d" * 64) == 1 and (s1 or "").count("d" * 64) == 1 and render_upd(dict(F0, before_cmp=""))[0] is None
             and render_upd(dict(F0, before_cmp="x"))[0] is None and render_back(dict(F0, before_cmp=""))[0] is None)
        case("control: render_upd and render_back (switch ON) refuse the plain templates (not the active pins)",
             render_upd(F0, T_UPD_PLAIN)[0] is None and render_back(F0, T_BACK_PLAIN)[0] is None)
    else:
        case("control: render_upd and render_back (switch OFF) refuse the lab templates (not the active pins); their scripts hold no compose fill",
             render_upd(F0, T_UPD_LAB)[0] is None and render_back(F0, T_BACK_LAB)[0] is None and "d" * 64 not in (s0 or "") + (s1 or ""))
''')
R('''        ("compose.json changed during upd", UPD_OK.replace("CMP-RAW-SHA " + "1" * 64, "CMP-RAW-SHA " + "3" * 64), 1),
    ]
''', '''        ("compose.json changed during upd", UPD_OK.replace("CMP-RAW-SHA " + "1" * 64, "CMP-RAW-SHA " + "3" * 64), 1),
    ]
    if LAB:  # B3050B: the switch ON: upd's answer carries the compose part (UPD-LAB, the compose backup, 18 members)
        UPD_OK = (UPD_OK.replace("BACKUP -rw------- 1 0 0 911 Dec  5 15:36 boot.env", "BACKUP -rw------- 1 0 0 911 Dec  5 15:36 boot.env\\nBACKUP -rw------- 1 0 0 10607 Dec  5 15:36 compose.json")
                  .replace("CMP-RAW-SHA " + "1" * 64, "CMP-RAW-SHA " + "3" * 64).replace("CMP-ENV-N 17", "CMP-ENV-N 18")
                  .replace("CMP-BACKUP none", "CMP-BACKUP-RAW-SHA " + "1" * 64 + "\\nCMP-BACKUP-CANON " + "5" * 64 + "\\nCMP-BACKUP-PANEL 1")
                  .replace("UPD-OK\\n", "UPD-LAB %s=%s added\\nUPD-OK\\n" % (LAB_KEY, LAB_VALUE), 1))
        upd_cases = [
            ("the three new image keys and the one compose member, SUITE_SECRET_NAMES unchanged, the rest unchanged, two 0600 backups", UPD_OK, 0),
            ("an UPD-FAIL line", "UPD-FAIL step 4: Suite__UniversalPrint__LabHeldJobs already exists (refused)\\n", 1),
            ("a fifth key written (the rest of the env changed)", UPD_OK.replace("ENV-REST-SHA " + "e" * 64, "ENV-REST-SHA " + "d" * 64), 1),
            ("the line count changed", UPD_OK.replace("ENV-LINES 14", "ENV-LINES 15"), 1),
            ("an image key left at X440's value", UPD_OK.replace("KEY SUITE_SERVER_IMAGE=" + inp["image"], "KEY SUITE_SERVER_IMAGE=" + OLD["SUITE_SERVER_IMAGE"]), 1),
            ("SUITE_SECRET_NAMES changed (entra-client-secret dropped)", UPD_OK.replace("KEY SUITE_SECRET_NAMES=" + NEW_SECRET_NAMES, "KEY SUITE_SECRET_NAMES=" + X232_NAMES), 1),
            ("the boot script not BOOT_PIN after", UPD_OK.replace("BOOT-SHA " + pin, "BOOT-SHA " + "c" * 64), 1),
            ("the boot env backup's mode 0644", UPD_OK.replace("BACKUP -rw------- 1 0 0 911", "BACKUP -rw-r--r-- 1 0 0 911"), 1),
            ("the compose backup's mode 0644", UPD_OK.replace("BACKUP -rw------- 1 0 0 10607", "BACKUP -rw-r--r-- 1 0 0 10607"), 1),
            ("no compose backup (boot.env only)", UPD_OK.replace("\\nBACKUP -rw------- 1 0 0 10607 Dec  5 15:36 compose.json", ""), 1),
            ("no UPD-LAB line", UPD_OK.replace("UPD-LAB %s=%s added\\n" % (LAB_KEY, LAB_VALUE), ""), 1),
            ("the member's value other than on", UPD_OK.replace("UPD-LAB %s=%s added" % (LAB_KEY, LAB_VALUE), "UPD-LAB %s=yes added" % LAB_KEY), 1),
            ("the compose backup not the file jf read", UPD_OK.replace("CMP-BACKUP-RAW-SHA " + "1" * 64, "CMP-BACKUP-RAW-SHA " + "4" * 64), 1),
            ("compose.json unchanged (the member not added)", UPD_OK.replace("CMP-RAW-SHA " + "3" * 64, "CMP-RAW-SHA " + "1" * 64), 1),
            ("17 members after", UPD_OK.replace("CMP-ENV-N 18", "CMP-ENV-N 17"), 1),
            ("19 members after", UPD_OK.replace("CMP-ENV-N 18", "CMP-ENV-N 19"), 1),
            ("the panel key hash gone", UPD_OK.replace("CMP-KEY Suite__Devices__0__PanelKeySha256 " + PANEL_HASH, "CMP-KEY Suite__Devices__0__PanelKeySha256 absent"), 1),
        ]
''')
R('''        ("compose.json's bytes changed", JF_AFTER.replace("CMP-RAW-SHA " + "1" * 64, "CMP-RAW-SHA " + "3" * 64), 1),
''', '''        ("compose.json's bytes changed", JF_AFTER.replace("CMP-RAW-SHA " + ("3" if LAB else "1") * 64, "CMP-RAW-SHA " + "4" * 64), 1),
''')
R('''        ("the env's mode 644", JF_AFTER.replace("ENV-MODE 600 root", "ENV-MODE 644 root"), 1),
    ]
''', '''        ("the env's mode 644", JF_AFTER.replace("ENV-MODE 600 root", "ENV-MODE 644 root"), 1),
    ] + ([("compose.json back at the file before upd (the member gone)", JF_AFTER.replace("CMP-RAW-SHA " + "3" * 64, "CMP-RAW-SHA " + "1" * 64), 1)] if LAB else [])
''')

R('''         and T_UPD_LAB.count(LAB_KEY) == 4 and''', '''         and T_UPD_LAB.count(LAB_KEY) == 5 and''')
R('''        cmp0 = open(vmf("etc/datasec-suite/compose.json"), "rb").read()
''', '''        cmp0 = open(vmf("etc/datasec-suite/compose.json"), "rb").read()
        ctr0 = sorted(vmstate()["env"])  # B3050B: the server container's environment before the deploy
''')
R('''        check("the fake VM after upd: only the three image keys changed (every other line, SUITE_SECRET_NAMES included, line for line), one backup in x465 equal to the old env, seat X307's x307 backups untouched, the boot script unchanged",
              rest3(env0) == rest3(env1) and env0 != env1 and "SUITE_IMAGE_BLOB=suite-images-%s.tar\\n" % sha12 in env1
              and "SUITE_SECRET_NAMES=%s\\n" % OLD["SUITE_SECRET_NAMES"] in env1 and bk == ["boot.env"]
''', '''        check("the fake VM after upd: only the three image keys changed (every other line, SUITE_SECRET_NAMES included, line for line), one backup in x465 equal to the old env (switch ON: and compose.json's backup equal to the old file), seat X307's x307 backups untouched, the boot script unchanged",
              rest3(env0) == rest3(env1) and env0 != env1 and "SUITE_IMAGE_BLOB=suite-images-%s.tar\\n" % sha12 in env1
              and "SUITE_SECRET_NAMES=%s\\n" % OLD["SUITE_SECRET_NAMES"] in env1 and bk == (["boot.env", "compose.json"] if LAB else ["boot.env"])
              and (not LAB or open(vmf("var/lib/datasec-suite/backups/x465/compose.json"), "rb").read() == cmp0)
''')
R('''        check("the fake VM after: compose.json byte for byte the file before", open(vmf("etc/datasec-suite/compose.json"), "rb").read() == cmp0)
''', '''        if not LAB:
            check("the fake VM after: compose.json byte for byte the file before", open(vmf("etc/datasec-suite/compose.json"), "rb").read() == cmp0)
        else:
            cj1 = json.loads(open(vmf("etc/datasec-suite/compose.json"), "rb").read())
            lv1 = cj1["services"]["server"]["environment"].pop(LAB_KEY, None)
            check("the fake VM after (switch ON): compose.json is the file before plus exactly %s=%s (canonical), %d members" % (LAB_KEY, LAB_VALUE, ENV_N + 1),
                  lv1 == LAB_VALUE and json.dumps(cj1, sort_keys=True) == json.dumps(json.loads(cmp0), sort_keys=True))
        ctr1 = sorted(vmstate()["env"])
        check("the server container's environment after the restart (as compose makes it): %s" % (
            "the one before plus exactly one line, %s=%s" % (LAB_KEY, LAB_VALUE) if LAB else "the one before, line for line"),
              [x for x in ctr1 if x not in ctr0] == (["%s=%s" % (LAB_KEY, LAB_VALUE)] if LAB else []) and [x for x in ctr0 if x not in ctr1] == []
              and len(ctr1) == len(ctr0) + (1 if LAB else 0))
''')

R(''' the three image keys only, SUITE_SECRET_NAMES checked unchanged>" % (
                    PINS[UPD_PIN][:12], BOOT_PIN[:12], inputs["blob"], sha12)''', ''' the three image keys only, SUITE_SECRET_NAMES checked unchanged%s>" % (
                    PINS[UPD_PIN][:12], BOOT_PIN[:12], inputs["blob"], sha12,
                    "; and the switch ON: compose.json gains ONE member Suite__UniversalPrint__LabHeldJobs=on, its sha256 before from jf, backup x465/compose.json" if LAB else "")''')
R('''"<the back template sha256 %s... : /var/lib/datasec-suite/backups/x465/boot.env put back>" % PINS[BACK_PIN][:12]''',
  '''"<the back template sha256 %s... : /var/lib/datasec-suite/backups/x465/boot.env%s put back>" % (PINS[BACK_PIN][:12], " and compose.json" if LAB else "")''')

assert "@@" not in t and t.count("LabHeldJobs") > 0
open(out, "x").write(t)
print("MK3048: %d replacements (part 1 %d, part 2 %d), wrote %s sha256 %s" % (n, n1, n - n1, out, hashlib.sha256(t.encode()).hexdigest()))

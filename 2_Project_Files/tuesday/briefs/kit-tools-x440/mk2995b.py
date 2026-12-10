#!/usr/bin/env python3
"""mk2995b.py (re-cut B3000): vm2995.py (sha256 d0ff2707..., X440's S6 tool, which stopped X440 at Step 5 on RECORDS 4)
-> vm2995b.py, by exact replacements, each with its count asserted. The STORE rule becomes "the store is unchanged
across the deploy": the precheck allows X307's three records plus at most ONE server sign-in session record
(sessions/<32 hex>, the name never printed) and records the count and the sha256 of the sorted names; the storecheck
requires the same count, the same names sha256 and the same bytes. One more change a resume needs: ONE second login in
the lane, only after a LOGGED-OUT read and with no write attempted (X440 logged in and out once before its stop).
Nothing else changes. Writes a NEW file only (PINS still vm2995's; re-pin with pins2807.py --write, which changes only
PINS lines). Usage: mk2995b.py <vm2995.py> <out vm2995b.unpinned.py>"""
import hashlib, sys

src, out = sys.argv[1], sys.argv[2]
b = open(src, "rb").read()
assert hashlib.sha256(b).hexdigest() == "d0ff270769b75d40dd87828d8239827c4403558a35962238af9ba1d85a713f80", "vm2995.py off its pin"
t = b.decode()
for absent in ("RECORDS-NAMES-SHA", "SESSION_NAME", "login-2", "B3000", "vm2995b"):
    assert absent not in t, "already in the source: %r" % absent
n = 0


def R(old, new, count=1):
    global t, n
    c = t.count(old)
    assert c == count, "want %d of %r, found %d" % (count, old[:90], c)
    t = t.replace(old, new)
    n += 1


def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()


# ---- 0. the js body: cut out the old one, check its pin, edit it, and carry its new sha256 into JS_BODY_PIN
i = t.index('JS_BODY = r"""') + len('JS_BODY = r"""')
j = t.index('"""', i)
old_js = t[i:j]
assert sha(old_js) == "77dd602230af3030826b274dd5d1e92d349048e25cd19f686c74509b81fc620a", "vm2995's JS_BODY off its pin"
JS_EDITS = [
    ('import hashlib, json, os, sys\nq, c = sys.argv[1], sys.argv[2]\n',
     'import hashlib, json, os, re, sys\nq, c = sys.argv[1], sys.argv[2]\n'),
    ('print("RECORDS-SHA %s" % w.hexdigest())\nfor f in files:\n',
     'print("RECORDS-SHA %s" % w.hexdigest())\nns = []\nfor f in files:\n'),
    ('        print("RECORD-NAME <unreadable>")\n        continue\n',
     '        print("RECORD-NAME <unreadable>")\n        ns.append("<unreadable>")\n        continue\n    ns.append(n)\n'),
    ('    else:\n        print("RECORD-NAME <another name, not printed>")\n',
     '    elif n.startswith("sessions/"):\n'
     '        print("RECORD-NAME sessions/<32 hex, not printed> ID-SHAPE %s" % ("yes" if re.fullmatch("[0-9a-f]{32}", n[9:]) else "no"))\n'
     '    else:\n'
     '        print("RECORD-NAME <another name, not printed> PREFIX %s" % next((p for p in ("universalprint/auto-release/", "oxpd1/panel-key-hashes/", "oxpd2/solution-refresh/", "oxpd2/callback-hash/", "uprint/") if n.startswith(p)), "other"))\n'
     'print("RECORDS-NAMES-SHA %s" % hashlib.sha256("\\n".join(sorted(ns)).encode("utf-8")).hexdigest())\n'),
]
new_js = old_js
for a_, b_ in JS_EDITS:
    assert new_js.count(a_) == 1, "js: want 1 of %r" % a_[:60]
    new_js = new_js.replace(a_, b_)
assert "'" not in new_js.split("python3 -I -c '", 1)[1].rsplit("' \"$Q\" \"$C\"", 1)[0], "a single quote inside the sh-quoted program"
t = t[:i] + new_js + t[j:]
n += 1
R('JS_BODY_PIN = "77dd602230af3030826b274dd5d1e92d349048e25cd19f686c74509b81fc620a"  # X233\'s JS_BODY (srun2558.py, cb412d68...) plus the entra/client-secret branch\n',
  'JS_BODY_PIN = "%s"  # B3000: vm2995\'s JS_BODY plus the name list, the sessions branch, the PREFIX branch and RECORDS-NAMES-SHA\n'
  'JS_BODY_2995 = "77dd602230af3030826b274dd5d1e92d349048e25cd19f686c74509b81fc620a"  # vm2995\'s JS_BODY (X233\'s plus the entra/client-secret branch)\n'
  'JS_B3000_EDITS = %r\n' % (sha(new_js), JS_EDITS))

# ---- 1. the header
R("""\"\"\"vm2995.py (kit B2995A, seat X440) -- the OXPd mock client's server VM brought from seat X426's image""",
  """\"\"\"vm2995b.py (kit B2995A, seat X440, re-cut B3000) -- the OXPd mock client's server VM brought from seat X426's image""")
R("No judgement changed from vm2974.py: the state route is served BEFORE too (see THE STATE ROUTE below).\n",
  "No judgement changed from vm2974.py: the state route is served BEFORE too (see THE STATE ROUTE below).\n"
  "RE-CUT B3000 (vm2995b.py, by mk2995b.py from vm2995.py d0ff2707...): X440 stopped at Step 5 on RECORDS 4 (X307's three\n"
  "plus one name js hides). THE STORE RULE is now \"the store is unchanged across the deploy\": the precheck allows X307's\n"
  "three records plus at most ONE server sign-in session record (sessions/<32 hex>, never printed) and records the count\n"
  "and the sha256 of the sorted names (RECORDS-NAMES-SHA, computed on the VM); any other extra name FAILs; the storecheck\n"
  "requires the same count, the same RECORDS-NAMES-SHA and the same bytes (RECORDS-SHA). THE LOGIN: one second login in\n"
  "a lane (saved as login-2), only after a LOGGED-OUT read newer than the first login and with no write attempted.\n")

# ---- 2. the allowed extra record
R('STORE_NAMES = sorted([ENTRA_SECRET, "oxpd1/admin/m577", "oxpd1/callback-hashes/<64 hex, not printed> SERIAL-HASH-MATCH yes"])\n',
  'STORE_NAMES = sorted([ENTRA_SECRET, "oxpd1/admin/m577", "oxpd1/callback-hashes/<64 hex, not printed> SERIAL-HASH-MATCH yes"])\n'
  '# B3000: a server sign-in session record. TokenBroker keeps one record per live session, written at sign-in, under\n'
  '# sessions/ and 32 lower-case hex of 16 random bytes (src/Datasec.Suite.Sessions at 46522dcb, unchanged at 3a52f970:\n'
  '# SecretStoreSessionRecordStore.cs:14 NamePrefix "sessions/", :26 Save -> Put(NameOf(id)); TokenBroker.cs:584 the id,\n'
  '# :600 WriteLocked at sign-in, :100-103 a new sign-in on the device ends the earlier one). One device: at most one.\n'
  'SESSION_NAME = "sessions/<32 hex, not printed> ID-SHAPE yes"\n'
  'MAX_SESSION_RECORDS = 1\n')

# ---- 3. store_of: the names sha line is required; no name may show 32 hex or more
R('''        why.append("no RECORDS-SHA line")
    if any("<unreadable>" in x for x in names):''',
  '''        why.append("no RECORDS-SHA line")
    if n is not None and not re.fullmatch(r"[0-9a-f]{64}", str(kv(t, "RECORDS-NAMES-SHA"))):
        why.append("no RECORDS-NAMES-SHA line")
    if any("<unreadable>" in x for x in names):''')
R('''    if any(re.search(r"[0-9a-f]{64}", x) for x in names):
        why.append("a name shows 64 hex (never printed)")
    return n, names, why
''', '''    if any(re.search(r"[0-9a-f]{32}", x) for x in names):
        why.append("a name shows 32 hex or more (never printed)")
    return n, names, why


def hexmask(x):
    """B3000: a printed name line never shows a run of 32 or more hex (the VM's js never sends one; a judge never echoes one)."""
    return re.sub(r"[0-9a-f]{32,}", "<hex, not printed>", x)


def store_rule(names):
    """B3000: (count of session records, None) when the names are X307's three, each once, plus at most
    MAX_SESSION_RECORDS lines SESSION_NAME; else (None, why). A hidden name is judged by its printed class only."""
    left = list(names)
    for k in STORE_NAMES:
        if left.count(k) != 1:
            return None, "%s is not there exactly once" % k
        left.remove(k)
    foreign = sorted(set(hexmask(x) for x in left if x != SESSION_NAME))
    if foreign:
        return None, "%d record(s) outside sessions/<32 hex>: %s" % (sum(1 for x in left if x != SESSION_NAME), "; ".join(foreign))
    if len(left) > MAX_SESSION_RECORDS:
        return None, "%d session records (at most %d: one device, one session)" % (len(left), MAX_SESSION_RECORDS)
    return len(left), None
''')

# ---- 4. the precheck
R('''    n, rn, swhy = store_of(vm_msg(lane, ljs, "js"))
    print("STORE BEFORE RECORDS %s" % n)
    for x in rn:
        print("STORE BEFORE RECORD-NAME %s" % x)
    why += ["store before: " + w for w in swhy]
    if n != 3 or rn != STORE_NAMES:
        why.append("store before: not X307's RECORDS 3 (entra/client-secret, oxpd1/admin/m577, one callback hash matching the device entry): RECORDS %s" % n)
    ok = not why
    record(lane, "pre", {"ok": ok, "why": why, "boot_id": f["BOOT-ID"], "rest_sha": f["ENV-REST-SHA"], "env_lines": f["ENV-LINES"],
                         "cmp_raw": f["CMP-RAW-SHA"], "cmp_canon": f["CMP-REST-CANON"], "cmp_n": f["CMP-ENV-N"],
                         "store_label": ljs, "store_n": n, "store_names": rn})
''', '''    jst = vm_msg(lane, ljs, "js")
    n, rn, swhy = store_of(jst)
    nsha = kv(jst, "RECORDS-NAMES-SHA")
    print("STORE BEFORE RECORDS %s" % n)
    print("STORE BEFORE RECORDS-NAMES-SHA %s" % nsha)
    for x in rn:
        print("STORE BEFORE RECORD-NAME %s" % hexmask(x))
    why += ["store before: " + w for w in swhy]
    sess, bad = store_rule(rn)
    if bad or n != len(rn):
        why.append("store before: not X307's three records (entra/client-secret, oxpd1/admin/m577, one callback hash matching the device entry) plus at most %d server sign-in session record: RECORDS %s (%s)" % (
            MAX_SESSION_RECORDS, n, bad or "the count is not the name lines"))
    ok = not why
    record(lane, "pre", {"ok": ok, "why": why, "boot_id": f["BOOT-ID"], "rest_sha": f["ENV-REST-SHA"], "env_lines": f["ENV-LINES"],
                         "cmp_raw": f["CMP-RAW-SHA"], "cmp_canon": f["CMP-REST-CANON"], "cmp_n": f["CMP-ENV-N"],
                         "store_label": ljs, "store_n": n, "store_names": rn, "store_names_sha": nsha, "store_sessions": sess})
''')
R('''store RECORDS %s: X307's three names)" % (
        ENV_N, PANEL_KEY, inputs["blob"], OLD["SUITE_IMAGE_BLOB"], n)''',
  '''store RECORDS %s: X307's three names plus %s server sign-in session record(s), names sha256 %s...)" % (
        ENV_N, PANEL_KEY, inputs["blob"], OLD["SUITE_IMAGE_BLOB"], n, sess, str(nsha)[:12])''')

# ---- 5. the storecheck
R('''            print("STORE %s RECORD-NAME %s" % (tag, x))''', '''            print("STORE %s RECORD-NAME %s" % (tag, hexmask(x)))''')
R('''    if sa != sb:
        why.append("the record files are not byte-equal (RECORDS-SHA differs)")
''', '''    if sa != sb:
        why.append("the record files are not byte-equal (RECORDS-SHA differs)")
    hb, ha = (kv(vm_msg(lane, l, "js"), "RECORDS-NAMES-SHA") for l in (lb, la))
    print("STORE RECORDS-NAMES-SHA before %s after %s" % (hb, ha))
    if hb is None or ha != hb:
        why.append("the set of record names is not kept (RECORDS-NAMES-SHA differs)")
    if hb != pre.get("store_names_sha"):
        why.append("the before read's RECORDS-NAMES-SHA is not the one the precheck recorded")
''')
R('''"PASS (RECORDS %d before, %d after: the same names, the same bytes)" % (nb, na)''',
  '''"PASS (RECORDS %d before, %d after: the same names, RECORDS-NAMES-SHA kept, the same bytes)" % (nb, na)''')

# ---- 6. the login: one second login, only after a LOGGED-OUT read and with no write attempted
R('''    if os.path.exists(os.path.join(lane, "logs", "login.rc")):
        die(3, "REFUSED: this lane logged in before (one login)")
    ok, why = gate_check(lane, **(gate_kw or {}))
    if not ok:
        die(7, "GATE: SHUT " + why)
    print("GATE: OPEN (%s)" % why)
    if not os.path.exists(os.path.join(lane, "ids.json")):
        die(4, "REFUSED: run `ids` first")
    app, tenant, pw = dep.read_sp(spfile)''', '''    llabel = "login"
    if os.path.exists(os.path.join(lane, "logs", "login.rc")):
        good, why2 = second_login_ok(lane)
        if not good:
            die(3, "REFUSED: this lane logged in before (%s)" % why2)
        llabel = "login-2"
        print("LOGIN: the second login of this lane (%s); saved as login-2" % why2)
    ok, why = gate_check(lane, **(gate_kw or {}))
    if not ok:
        die(7, "GATE: SHUT " + why)
    print("GATE: OPEN (%s)" % why)
    if not os.path.exists(os.path.join(lane, "ids.json")):
        die(4, "REFUSED: run `ids` first")
    app, tenant, pw = dep.read_sp(spfile)''')
R('''    save(lane, "login", p, "login --service-principal --username " + app + " --tenant " + tenant +''',
  '''    save(lane, llabel, p, "login --service-principal --username " + app + " --tenant " + tenant +''')
R('''# ---------- run ----------
''', '''def second_login_ok(lane):
    """B3000: a lane may log in ONCE more (login-2), only when no write was attempted in it and a LOGGED-OUT read
    (an acct-after answer that is not rc 0 and says to log in) is newer than the first login."""
    ld = os.path.join(lane, "logs")
    if os.path.exists(os.path.join(ld, "login-2.rc")):
        return False, "two logins already (login, login-2)"
    if ledger_load(lane) or any(f.startswith("attempt-") for f in os.listdir(lane)):
        return False, "a write was attempted in this lane: no second login"
    t0 = os.path.getmtime(os.path.join(ld, "login.rc"))
    for f in sorted(os.listdir(ld)):
        if not f.endswith(".entry"):
            continue
        lab = f[:-len(".entry")]
        try:
            ent = open(os.path.join(ld, f), encoding="utf-8").read().strip()
            rc = open(os.path.join(ld, lab + ".rc"), encoding="utf-8").read().strip()
            err = open(os.path.join(ld, lab + ".err"), encoding="utf-8").read()
        except OSError:
            continue
        if ent == "acct-after" and rc != "0" and re.search(r"(?i)az login|no subscription|please run", err) \\
                and os.path.getmtime(os.path.join(ld, lab + ".rc")) > t0:
            return True, "no write attempted; LOGGED-OUT read %s after the first login" % lab
    return False, "no LOGGED-OUT read (acct-after) after the first login"


# ---------- run ----------
''')
R('''label.endswith("-id") or label == "login":''', '''label.endswith("-id") or label in ("login", "login-2"):''')

# ---- 7. the selftest: the js body case; the planted store answers carry RECORDS-NAMES-SHA; the new cases
R('''    case("the js body is its pin, and is kit X233's byte for byte once the entra/client-secret branch and the RECORDS-SHA lines are taken out",
         sha(JS_BODY) == JS_BODY_PIN and sha(JS_BODY.replace('elif n.startswith("oxpd1/admin/") or n == "entra/client-secret":',
                                                             'elif n.startswith("oxpd1/admin/"):').replace(JS_DIGEST, "")) == JS_BODY_X233)
''', '''    js95 = JS_BODY
    for a_, b_ in JS_B3000_EDITS:
        js95 = js95.replace(b_, a_)
    case("the js body is its pin, and is vm2995's byte for byte once B3000's four edits are taken out (and so kit X233's once the entra/client-secret branch and the RECORDS-SHA lines are taken out too)",
         sha(JS_BODY) == JS_BODY_PIN and sha(js95) == JS_BODY_2995
         and sha(js95.replace('elif n.startswith("oxpd1/admin/") or n == "entra/client-secret":', 'elif n.startswith("oxpd1/admin/"):').replace(JS_DIGEST, "")) == JS_BODY_X233)
    # B3000: the js body run by /bin/sh on a planted store: no name is printed; the classes and the names sha
    jsd = os.path.join(root, "js-store")
    os.makedirs(jsd)
    cfp = os.path.join(root, "js-compose.json")
    json.dump({"services": {"server": {"environment": {"Suite__Devices__0__Serial": "SYNTHSERIAL1"}}}}, open(cfp, "w"))
    SID = "5e55" * 8
    FOREIGN = "universalprint/auto-release/" + "f0e1" * 16
    for f_, nm_ in (("a1", "oxpd1/admin/m577"), ("b2", "oxpd1/callback-hashes/" + sha(b"SYNTHSERIAL1")), ("c3", "entra/client-secret"),
                    ("d4", "sessions/" + SID)):
        json.dump({"name": nm_, "value": "SYNTHETIC-NOT-PRINTED"}, open(os.path.join(jsd, f_ + ".record"), "w"))

    def js_run():
        p_ = subprocess.run(["/bin/sh", "-c", "Q=\\"$1\\"\\nC=\\"$2\\"\\n" + JS_BODY, "js", jsd, cfp], capture_output=True, text=True)
        return p_.returncode, p_.stdout + p_.stderr
    rc_, o_ = js_run()
    want4 = hashlib.sha256("\\n".join(sorted(["oxpd1/admin/m577", "oxpd1/callback-hashes/" + sha(b"SYNTHSERIAL1"), "entra/client-secret", "sessions/" + SID])).encode()).hexdigest()
    case("the js body on a store of X307's three plus a session record: RECORDS 4, the session line by its class, RECORDS-NAMES-SHA of the sorted names, no id or hash printed",
         rc_ == 0 and "RECORDS 4\\n" in o_ and "RECORD-NAME " + SESSION_NAME + "\\n" in o_ and "RECORDS-NAMES-SHA " + want4 + "\\n" in o_
         and SID not in o_ and sha(b"SYNTHSERIAL1") not in o_ and store_rule(store_of(o_)[1]) == (1, None) and not store_of(o_)[2])
    json.dump({"name": FOREIGN, "value": "SYNTHETIC-NOT-PRINTED"}, open(os.path.join(jsd, "e5.record"), "w"))
    rc_, o_ = js_run()
    case("control: the js body on a store with a foreign name: printed as its prefix class only (never the name), and the rule FAILs it",
         rc_ == 0 and "RECORD-NAME <another name, not printed> PREFIX universalprint/auto-release/\\n" in o_ and "f0e1" not in o_ and SID not in o_
         and store_rule(store_of(o_)[1])[0] is None)
    os.replace(os.path.join(jsd, "e5.record"), os.path.join(root, "e5.record.moved"))
    json.dump({"name": "sessions/NOT-AN-ID", "value": "SYNTHETIC-NOT-PRINTED"}, open(os.path.join(jsd, "d4.record"), "w"))
    rc_, o_ = js_run()
    case("control: the js body on a sessions/ name that is not 32 lower-case hex: ID-SHAPE no, and the rule FAILs it",
         rc_ == 0 and "ID-SHAPE no" in o_ and "NOT-AN-ID" not in o_ and store_rule(store_of(o_)[1])[0] is None)
''')
R('''    STORE2 = "RECORDS 2\\nRECORDS-SHA " + "8" * 64 + "\\nRECORD-NAME oxpd1/admin/m577\\n" + H2 + "\\n"
    STORE3 = "RECORDS 3\\nRECORDS-SHA " + "8" * 64 + "\\nRECORD-NAME entra/client-secret\\nRECORD-NAME oxpd1/admin/m577\\n" + H2 + "\\n"
''', '''    STORE2 = "RECORDS 2\\nRECORDS-SHA " + "8" * 64 + "\\nRECORD-NAME oxpd1/admin/m577\\n" + H2 + "\\nRECORDS-NAMES-SHA " + "4" * 64 + "\\n"
    STORE3 = "RECORDS 3\\nRECORDS-SHA " + "8" * 64 + "\\nRECORD-NAME entra/client-secret\\nRECORD-NAME oxpd1/admin/m577\\n" + H2 + "\\nRECORDS-NAMES-SHA " + "6" * 64 + "\\n"
    SESS = "RECORD-NAME " + SESSION_NAME + "\\n"
    STORE4S = STORE3.replace("RECORDS 3", "RECORDS 4").replace("6" * 64, "5" * 64) + SESS
''')
R('''    case("precheck PASS again (the last precheck is the one on record)", quiet(do_precheck, jl, "jf-1", "blob-1", "js-1", real=False, boot_pin=pin)[0] == 0)
''', '''    plant("js-s4", "js", STORE4S)
    rc_, o_ = quiet(do_precheck, jl, "jf-1", "blob-1", "js-s4", real=False, boot_pin=pin)
    case("precheck PASS on X307's three plus one server sign-in session record (RECORDS 4, names sha recorded, no name printed)",
         rc_ == 0 and "PRECHECK: PASS" in o_ and "plus 1 server sign-in session record(s)" in o_ and "STORE BEFORE RECORDS-NAMES-SHA " + "5" * 64 in o_
         and (load_rec(jl, "pre") or {}).get("store_names_sha") == "5" * 64)
    for i, (nm, txt) in enumerate((
            ("a foreign prefix (RECORDS 4, universalprint/auto-release/)", STORE3.replace("RECORDS 3", "RECORDS 4") + "RECORD-NAME <another name, not printed> PREFIX universalprint/auto-release/\\n"),
            ("a name of no known prefix (RECORDS 4, other)", STORE3.replace("RECORDS 3", "RECORDS 4") + "RECORD-NAME <another name, not printed> PREFIX other\\n"),
            ("a sessions/ name not of the id shape", STORE3.replace("RECORDS 3", "RECORDS 4") + "RECORD-NAME sessions/<32 hex, not printed> ID-SHAPE no\\n"),
            ("two session records (RECORDS 5)", STORE3.replace("RECORDS 3", "RECORDS 5") + SESS + SESS),
            ("a session record in place of entra/client-secret (RECORDS 3)", STORE3.replace("RECORD-NAME entra/client-secret\\n", SESS)),
            ("RECORDS 4 with three name lines", STORE3.replace("RECORDS 3", "RECORDS 4")),
            ("no RECORDS-NAMES-SHA line", STORE4S.replace("RECORDS-NAMES-SHA " + "5" * 64 + "\\n", "")),
            ("a name line showing 32 hex", STORE3.replace("RECORDS 3", "RECORDS 4") + "RECORD-NAME sessions/" + "ab" * 16 + "\\n"))):
        plant("js-sf%d" % i, "js", txt)
        rc_, o_ = quiet(do_precheck, jl, "jf-1", "blob-1", "js-sf%d" % i, real=False, boot_pin=pin)
        case("control: precheck FAILs on " + nm, rc_ == 1 and "PRECHECK: FAIL" in o_ and "ab" * 16 not in o_)
    case("precheck PASS again (the last precheck is the one on record)", quiet(do_precheck, jl, "jf-1", "blob-1", "js-1", real=False, boot_pin=pin)[0] == 0)
''')
R('''        ("no RECORDS-SHA line", STORE3.replace("RECORDS-SHA " + "8" * 64 + "\\n", ""), 1),
    ]
''', '''        ("no RECORDS-SHA line", STORE3.replace("RECORDS-SHA " + "8" * 64 + "\\n", ""), 1),
        ("a server sign-in session record added across the deploy (3 -> 4)", STORE4S, 1),
        ("the same count and bytes with another set of names (RECORDS-NAMES-SHA differs)", STORE3.replace("6" * 64, "7" * 64), 1),
        ("no RECORDS-NAMES-SHA line", STORE3.replace("RECORDS-NAMES-SHA " + "6" * 64 + "\\n", ""), 1),
    ]
''')

# ---- 8. the login cases in the selftest's dry run, and the fake runs of the new store rule (refuse path, before R12)
R('''    def through(tag, upto, quietly=False):
        """A new world, run in the kit's order up to and including `upto` (a stage name); returns (st, lane)."""
        st, lane, K = world(tag)
''', '''    def through(tag, upto, quietly=False, setup=None):
        """A new world, run in the kit's order up to and including `upto` (a stage name); returns (st, lane).
        B3000: `setup`, if given, runs on the new fake VM before the first read."""
        st, lane, K = world(tag)
        if setup:
            setup()
''')
R('''             want_out=["store before: not X307's RECORDS 3"])
''', '''             want_out=["store before: not X307's three records"])
''')
R('''        # R12: the store changed across the restart (a record lost): storecheck FAILs, a STOP; result refuses
''', '''        # B3000 R15-R19: the store rule "unchanged across the deploy" on the fake VM, js run for real on its store
        SID = "5e55" * 8
        FOREIGN = "universalprint/auto-release/" + "f0e1" * 16

        def add_rec(fn_, nm_):
            json.dump({"name": nm_, "value": "SYNTHETIC-NOT-PRINTED"}, open(vmf("var/lib/datasec-suite/server/secrets/server/records/" + fn_), "w"))
        # R15: X307's three plus a session record before; kept across the deploy: PASS 4 -> 4
        st, lane = through("r15", "bootcheck", setup=lambda: add_rec("d4.record", "sessions/" + SID))
        run("run js (after)", 0, [A, RCI], "js-2", "js")
        step("storecheck PASS on a kept session record (4 -> 4)", 0, [], do_storecheck, lane, "js-1", "js-2", real=False,
             want_out=["STORE: PASS (RECORDS 4 before, 4 after", "RECORDS-NAMES-SHA kept"])
        check("the session id is in no lane file (r15)", grep_count(SID, lane) == 0 and grep_count(SID, st) >= 1)
        # R16: the session record lost across the deploy (as TokenBroker's restore would erase a stale one): FAIL 4 -> 3
        st, lane = through("r16", "bootcheck", setup=lambda: add_rec("d4.record", "sessions/" + SID))
        os.replace(vmf("var/lib/datasec-suite/server/secrets/server/records/d4.record"), os.path.join(st, "d4.record.moved"))
        run("run js (after)", 0, [A, RCI], "js-2", "js")
        step("storecheck FAILs on a record lost across the deploy (4 -> 3)", 1, [], do_storecheck, lane, "js-1", "js-2", real=False,
             want_out=["STORE: FAIL", "the count is not kept (4 -> 3)", "RECORDS-NAMES-SHA differs"])
        # R17: a record added across the deploy (3 -> 4): FAIL
        st, lane = through("r17", "bootcheck")
        add_rec("d4.record", "sessions/" + SID)
        run("run js (after)", 0, [A, RCI], "js-2", "js")
        step("storecheck FAILs on a record added across the deploy (3 -> 4)", 1, [], do_storecheck, lane, "js-1", "js-2", real=False,
             want_out=["STORE: FAIL", "the count is not kept (3 -> 4)", "RECORDS-NAMES-SHA differs"])
        # R18: a foreign record before: the precheck FAILs and up-img is refused; the name is never printed
        st, lane, K = world("r18")
        add_rec("e5.record", FOREIGN)
        run("run account-show", 0, [A, A], "acct-1", "account-show")
        run("run outside", 0, [A, "group create"], "outside", "outside")
        for entry, label in (("jf", "jf-1"), ("blob-list", "blob-1"), ("js", "js-1"), ("jp", "jp-0")):
            run("run %s" % entry, 0, None, label, entry)
        step("pagecheck before", 0, [], do_pagecheck, lane, "jp-0", real=False, want_out=["PAGES-BEFORE: PASS"])
        step("precheck FAILs on a foreign record (RECORDS 4, universalprint/auto-release/)", 1, [], do_precheck, lane, "jf-1", "blob-1", "js-1", real=False,
             boot_pin=boot_pin, want_out=["STORE BEFORE RECORDS 4", "PREFIX universalprint/auto-release/", "outside sessions/<32 hex>", "PRECHECK: FAIL"])
        run("REFUSE up-img after the precheck FAILed -> exit 3, nothing reached az", 3, [], "up-x", "up-img")
        check("the foreign name is in no lane file (r18)", grep_count("f0e1f0e1", lane) == 0 and grep_count("f0e1f0e1", st) >= 1)
        # R19: the second login: refused while logged in, allowed once after a LOGGED-OUT read, refused a third time,
        # and refused in a lane where a write was attempted
        st, lane, K = world("r19")
        step("REFUSE a second login before any LOGGED-OUT read -> exit 3", 3, [], do_login, lane, real=False, az=K["az"], cfgs=K["cfgs"], spfile=spf, gate_kw=GK)
        run("run logout", 0, [A, "logout"], "logout", "logout")
        run("run acct-after", 0, [A], "acct-after", "acct-after", want_out=["LOGGED-OUT: PASS"])
        step("the second login after LOGGED-OUT: PASS and no write -> rc 0, saved as login-2", 0, ["login --service-principal"], do_login, lane, real=False,
             az=K["az"], cfgs=K["cfgs"], spfile=spf, gate_kw=GK, want_out=["LOGIN: the second login of this lane"])
        check("login-2 saved beside the first login's files (both kept)", os.path.exists(os.path.join(lane, "logs", "login-2.rc")) and os.path.exists(os.path.join(lane, "logs", "login.rc")))
        run("run account-show after the second login", 0, [A, A], "acct-2", "account-show")
        run("REFUSE a run label login-2 -> exit 3", 3, [], "login-2", "account-show")
        run("run logout (2)", 0, [A, "logout"], "logout-2", "logout")
        run("run acct-after (2)", 0, [A], "acct-after-2", "acct-after")
        step("REFUSE a third login -> exit 3", 3, [], do_login, lane, real=False, az=K["az"], cfgs=K["cfgs"], spfile=spf, gate_kw=GK)
        st, lane = through("r19b", "up-img")
        run("run logout", 0, [A, "logout"], "logout", "logout")
        run("run acct-after", 0, [A], "acct-after", "acct-after")
        step("REFUSE a second login in a lane where a write was attempted -> exit 3", 3, [], do_login, lane, real=False,
             az=W["K"]["az"], cfgs=W["K"]["cfgs"], spfile=spf, gate_kw=GK)
        # R12: the store changed across the restart (a record lost): storecheck FAILs, a STOP; result refuses
''')

assert "@@" not in t
open(out, "x").write(t)
print("MK2995B: %d replacements, wrote %s sha256 %s (JS_BODY_PIN %s)" % (n, out, hashlib.sha256(t.encode()).hexdigest(), sha(new_js)))

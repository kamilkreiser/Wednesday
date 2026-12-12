#!/usr/bin/env python3
"""mk3135.py (tool re-cut B3135 for kit B3135A, seat X465): vm3048.py (sha256 1d4d6b76..., the tool of kit B3048A cut
by mk3048.py, tool cut B3050B, never run on Azure) -> vm3135.py, by exact replacements, each with its count asserted
(mk3048.py's recipe shape). WHAT CHANGES:
  1. Names: kit B3048A -> B3135A, lane b3048a-x465 -> b3135a-x465, vm3048 -> vm3135, stamp3048 -> stamp3135. The seat
     (X465), the backup folder (x465), the before state (seat X440's image 3a52f970d0bb) and every judge are kept.
  2. THE CARD TAP SWITCH (new): stamp3135.json gains `card_tap` ("off" | "on") and `card_tap_agent_id` ("" when off; a
     GUID, lower-case D form, not the empty GUID, when on). "on" needs lab_held_jobs "on". ON adds TWO more compose
     members in the same upd as the lab member: Suite__Oxpd1__CardTap = "on" and Suite__Oxpd1__CardTapAgentId = <id>
     (MEASURED at main ea74931e: CardTapWiring.cs:21 and :24; the id is a fill of the pinned template, checked as a GUID).
     The upd ON template ALSO refuses at its step 1, before any write, unless the server's store holds exactly one record
     named oxpd1/security-response-key (MEASURED ea74931e: ServerHost.cs builds the tap at start and refuses its build by
     Suite:Oxpd1:CardTap when the store holds no response key; CardTapWiring.cs:171-187; README Settings row). The precheck
     (switch ON only) admits the card reader verb's record classes (oxpd1/security-response-key, oxpd1/security-secrets/,
     oxpd1/security-clients/, oxpd1/action-tokens/; MEASURED SecretStoreSecurityKeyStore.cs:19-23,
     SecretStoreActionTokens.cs:22) and FAILs without exactly one response key. With the switch off, the store rule is
     vm3048's: any such record FAILs the precheck (every existing refusal kept). `back` puts compose.json back from upd's
     backup: every member upd added is gone.
  3. The js read prints the four verb classes by their prefix (never the hex): PREFIX list extended; JS_BODY_PIN re-pinned.
Writes a NEW file only (PINS of the changed scripts re-pinned afterwards with pins2807.py --write, one pass per mode).
Usage: mk3135.py <vm3048.py> <out vm3135.unpinned.py>"""
import hashlib, sys

src, out = sys.argv[1], sys.argv[2]
b = open(src, "rb").read()
assert hashlib.sha256(b).hexdigest() == "1d4d6b76b993537e84819dd452cc3c6ccddc428f9fff8bdd714a0aefaba49a25", "vm3048.py off its pin"
t = b.decode()
for absent in ("3135", "CardTap", "card_tap", "security-response-key", "@TAP_AGENT@"):
    assert absent not in t, "already in the source: %r" % absent
n = 0


def R(old, new, count=1):
    global t, n
    c = t.count(old)
    assert c == count, "want %d of %r, found %d" % (count, old[:100], c)
    t = t.replace(old, new)
    n += 1


def RA(old, new):
    R(old, new, t.count(old))


# ======== 1. names ========
R('"""vm3048.py (kit B3048A, seat X465, cut B3050B) -- ', '"""vm3048.py (kit B3048A, seat X465, cut B3050B; RE-CUT B3135 as vm3135.py for kit B3135A, below) -- ')
RA("B3048A", "B3135A")
RA("b3048a", "b3135a")
RA("vm3048", "vm3135")
RA("stamp3048", "stamp3135")
assert "3048" not in t.replace("mk3048", ""), "a 3048 left"
R('"""vm3135.py (kit B3135A, seat X465, cut B3050B; RE-CUT B3135 as vm3135.py for kit B3135A, below) -- ',
  '"""vm3135.py (kit B3135A, seat X465, re-cut B3135 from vm3048.py, kit B3048A\'s tool, cut B3050B) -- ')

# ======== 2. the header: the card tap switch ========
R('''THE STAMP: stamp3135.json beside this file holds exactly `base` (the stamped main, 40 lower-case hex), `start_text` (a
text only the new sign-in start page shows), `again_text` (a text only the new "Sign in again" page shows) and
`lab_held_jobs` ("off" or "on", above).''', '''THE CARD TAP SWITCH (re-cut B3135; Tuesday's call on kit B3135A Q-3 and Q-5): stamp3135.json's `card_tap` ("off", the
default, or "on") and `card_tap_agent_id` ("" when off; when on, the GUID of the authentication agent a reserve names, in
lower-case D form, not the empty GUID). "on" needs lab_held_jobs "on". ON: upd adds TWO more members in the same compose
part, Suite__Oxpd1__CardTap = "on" and Suite__Oxpd1__CardTapAgentId = <the stamped id> (main ea74931e,
CardTapWiring.cs:21 and :24), and its step 1, before any write, refuses unless the server's store holds exactly ONE
record named oxpd1/security-response-key: without it the host refuses its build by Suite:Oxpd1:CardTap (ServerHost.cs,
CardTapWiring.cs:171-187), so the restart would leave no server. The precheck with the switch ON admits the card reader
verb's record classes (oxpd1/security-response-key exactly once, oxpd1/security-secrets/, oxpd1/security-clients/,
oxpd1/action-tokens/), printed by their prefix only, and FAILs without the response key. OFF: vm3048.py's store rule (any
such record FAILs). `back` puts compose.json back from upd's backup, so every member upd added is gone.

THE STAMP: stamp3135.json beside this file holds exactly `base` (the stamped main, 40 lower-case hex), `start_text` (a
text only the new sign-in start page shows), `again_text` (a text only the new "Sign in again" page shows),
`lab_held_jobs` ("off" or "on", above), `card_tap` and `card_tap_agent_id` (above).''')

# ======== 3. the stamp ========
R('''    if not isinstance(d, dict) or sorted(d) != ["again_text", "base", "lab_held_jobs", "start_text"] or not re.fullmatch(r"[0-9a-f]{40}", str(d["base"])):
        die(4, "REFUSED: stamp3135.json does not hold exactly base (40 lower-case hex), start_text, again_text and lab_held_jobs")
    if d["lab_held_jobs"] not in ("off", "on"):
        die(4, "REFUSED: stamp3135.json's lab_held_jobs is not \\"off\\" or \\"on\\"")
''', '''    if not isinstance(d, dict) or sorted(d) != ["again_text", "base", "card_tap", "card_tap_agent_id", "lab_held_jobs", "start_text"] or not re.fullmatch(r"[0-9a-f]{40}", str(d["base"])):
        die(4, "REFUSED: stamp3135.json does not hold exactly base (40 lower-case hex), start_text, again_text, lab_held_jobs, card_tap and card_tap_agent_id")
    if d["lab_held_jobs"] not in ("off", "on"):
        die(4, "REFUSED: stamp3135.json's lab_held_jobs is not \\"off\\" or \\"on\\"")
    if d["card_tap"] not in ("off", "on"):
        die(4, "REFUSED: stamp3135.json's card_tap is not \\"off\\" or \\"on\\"")
    if d["card_tap"] == "on" and d["lab_held_jobs"] != "on":
        die(4, "REFUSED: stamp3135.json's card_tap \\"on\\" needs lab_held_jobs \\"on\\" (the card tap members ride the lab compose part)")
    if d["card_tap"] == "on" and (not re.fullmatch(GUID_D, str(d["card_tap_agent_id"])) or d["card_tap_agent_id"] == "00000000-0000-0000-0000-000000000000"):
        die(4, "REFUSED: stamp3135.json's card_tap_agent_id is not a GUID in lower-case D form other than the empty one (card_tap \\"on\\")")
    if d["card_tap"] == "off" and d["card_tap_agent_id"] != "":
        die(4, "REFUSED: stamp3135.json's card_tap_agent_id is not \\"\\" with card_tap \\"off\\"")
''')
R('''def load_stamp(path=STAMP_PATH):
''', '''GUID_D = r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"


def load_stamp(path=STAMP_PATH):
''')
R('''LAB_KEY, LAB_VALUE = "Suite__UniversalPrint__LabHeldJobs", "on"  # UP2 kit B3039B: PanelHeldJobSource.Key "Suite:UniversalPrint:LabHeldJobs"
''', '''LAB_KEY, LAB_VALUE = "Suite__UniversalPrint__LabHeldJobs", "on"  # UP2 kit B3039B: PanelHeldJobSource.Key "Suite:UniversalPrint:LabHeldJobs"
# THE CARD TAP SWITCH (re-cut B3135): main ea74931e CardTapWiring.cs:21 SwitchKey, :24 AgentIdKey (MEASURED by GET)
TAP = STAMP["card_tap"] == "on"
TAP_KEY, TAP_AGENT_KEY = "Suite__Oxpd1__CardTap", "Suite__Oxpd1__CardTapAgentId"
TAP_AGENT = STAMP["card_tap_agent_id"]
RESPONSE_KEY_NAME = "oxpd1/security-response-key"  # ea74931e SecretStoreSecurityKeyStore.cs:21
VERB_PREFIXES = ("oxpd1/security-response-key", "oxpd1/security-secrets/", "oxpd1/security-clients/", "oxpd1/action-tokens/")
MEMBERS = ([(LAB_KEY, LAB_VALUE)] if LAB else []) + ([(TAP_KEY, "on"), (TAP_AGENT_KEY, TAP_AGENT)] if TAP else [])
''')

# ======== 4. the js read: the verb's record classes printed by their prefix (both copies of the tuple: the body and
#             B3000's edit list, so the B3000 reversal check still holds)
R('''("universalprint/auto-release/", "oxpd1/panel-key-hashes/", "oxpd2/solution-refresh/", "oxpd2/callback-hash/", "uprint/")''',
  '''("universalprint/auto-release/", "oxpd1/panel-key-hashes/", "oxpd2/solution-refresh/", "oxpd2/callback-hash/", "uprint/", "oxpd1/security-response-key", "oxpd1/security-secrets/", "oxpd1/security-clients/", "oxpd1/action-tokens/")''', 2)
R('''JS_BODY_PIN = "b1e66cd2f64a3a791b95a3e0137db64b8fb5bb15489cdfb59c310da7c1a1439c"  # B3000: vm2995's JS_BODY plus the name list, the sessions branch, the PREFIX branch and RECORDS-NAMES-SHA''',
  '''JS_BODY_PIN = "4444444444444444444444444444444444444444444444444444444444444444"  # B3135: vm3048's JS_BODY (B3000's) with the card reader verb's four prefixes in the PREFIX list''')

# ======== 5. the templates: the card tap upd template (the lab one plus the response-key check, two members) ========
R('''assert T_UPD_LAB != T_UPD and T_BACK_LAB != T_BACK and "LabHeldJobs" not in T_UPD + T_BACK
UPD_PIN, BACK_PIN = ("upd-lab-template", "back-lab-template") if LAB else ("upd-template", "back-template")
if LAB:
    T_UPD, T_BACK = T_UPD_LAB, T_BACK_LAB
''', r'''assert T_UPD_LAB != T_UPD and T_BACK_LAB != T_BACK and "LabHeldJobs" not in T_UPD + T_BACK
# B3135, the card tap switch ON: the lab upd template plus (a) at step 1, before any write, the store's response key
# checked present (one record named oxpd1/security-response-key; the names only are read, never a value), and (b) the
# two card tap members beside the lab member, in the add program and in the check program; one UPD-LAB line each. The
# agent id is the ONE fill (@TAP_AGENT@, three places), checked as a GUID at render. The back template is the lab one.
TAP_ADD = 'add = (("Suite__UniversalPrint__LabHeldJobs", "on"), ("Suite__Oxpd1__CardTap", "on"), ("Suite__Oxpd1__CardTapAgentId", "@TAP_AGENT@"))'
TAP_CHECK = r"""Q=/var/lib/datasec-suite/server/secrets/server/records
python3 -I -c '
import json, os, sys
q = sys.argv[1]
n = 0
for f in (sorted(os.listdir(q)) if os.path.isdir(q) else []):
    if f.endswith(".record"):
        try:
            n += json.load(open(os.path.join(q, f))).get("name") == "oxpd1/security-response-key"
        except Exception:
            pass
sys.exit(0 if n == 1 else 1)
' "$Q" || no 'step 1: card tap ON: the store does not hold exactly one oxpd1/security-response-key record (the host would refuse its build by Suite:Oxpd1:CardTap); the card reader registration comes first'
"""
_s1 = """[ ! -e "$E.x237new" ] || no 'step 1: a .x237new file exists'
"""
_lab1 = "# x465 upd, lab held jobs ON (THE write: back up boot.env and compose.json, rewrite ONLY the three image keys and add ONLY the member Suite__UniversalPrint__LabHeldJobs=on;"
_ok1 = 'ok = e.get("Suite__UniversalPrint__LabHeldJobs") == "on"\ne.pop("Suite__UniversalPrint__LabHeldJobs", None)\n'
_pr1 = "printf 'UPD-LAB %s=%s added\\n' 'Suite__UniversalPrint__LabHeldJobs' 'on'\n"
assert all(T_UPD_LAB.count(x_) == 1 for x_ in (_s1, _lab1, _ok1, _pr1, 'add = (("Suite__UniversalPrint__LabHeldJobs", "on"),)', "plus exactly the one member"))
T_UPD_TAP = (T_UPD_LAB.replace(_lab1, "# x465 upd, lab held jobs and card tap ON (THE write: the store's response key checked present, back up boot.env and compose.json, rewrite ONLY the three image keys and add ONLY the members Suite__UniversalPrint__LabHeldJobs=on, Suite__Oxpd1__CardTap=on and Suite__Oxpd1__CardTapAgentId=<the stamped agent id>;", 1)
             .replace(_s1, _s1 + TAP_CHECK, 1)
             .replace('add = (("Suite__UniversalPrint__LabHeldJobs", "on"),)', TAP_ADD, 1)
             .replace(_ok1, TAP_ADD + "\nok = all(e.get(k) == v for k, v in add)\nfor k, v in add:\n    e.pop(k, None)\n", 1)
             .replace("plus exactly the one member", "plus exactly the three members", 1)
             .replace(_pr1, _pr1 + "printf 'UPD-LAB %s=%s added\\n' 'Suite__Oxpd1__CardTap' 'on'\nprintf 'UPD-LAB %s=%s added\\n' 'Suite__Oxpd1__CardTapAgentId' '@TAP_AGENT@'\n", 1))
assert T_UPD_TAP.count("@TAP_AGENT@") == 3 and T_UPD_TAP.count(TAP_ADD) == 2 and "CardTap" not in T_UPD_LAB + T_BACK_LAB + T_UPD_PLAIN + T_BACK_PLAIN
UPD_PIN, BACK_PIN = (("upd-tap-template" if TAP else "upd-lab-template"), "back-lab-template") if LAB else ("upd-template", "back-template")
if LAB:
    T_UPD, T_BACK = (T_UPD_TAP if TAP else T_UPD_LAB), T_BACK_LAB
''')
R('''    "back-lab-template": "939b691bae5dd93c5134c44336396d3d94753420fd6f1da932c362636852ea63",
}''', '''    "back-lab-template": "939b691bae5dd93c5134c44336396d3d94753420fd6f1da932c362636852ea63",
    "upd-tap-template": "3333333333333333333333333333333333333333333333333333333333333333",
}''')
# ---- render: the agent id fill (ON only), checked as a GUID before it is put in
R('''def lab_fill(s, f):
    """B3050B: a lab template carries @BEFORE_CMP@ (compose.json's raw sha256 as the precheck's jf read it); a plain
    template does not, and is returned as it is."""
    if "@BEFORE_CMP@" not in s:''', '''def lab_fill(s, f, agent=None):
    """B3050B: a lab template carries @BEFORE_CMP@ (compose.json's raw sha256 as the precheck's jf read it); a plain
    template does not, and is returned as it is. B3135: a card tap template also carries @TAP_AGENT@ (three places),
    filled with the stamped agent id, which must be a GUID in lower-case D form other than the empty one."""
    if "@TAP_AGENT@" in s:
        agent = TAP_AGENT if agent is None else agent
        if not re.fullmatch(GUID_D, agent or "") or agent == "00000000-0000-0000-0000-000000000000":
            return None, "the card tap agent id is not a GUID (stamp3135.json card_tap_agent_id)"
        s = s.replace("@TAP_AGENT@", agent)
    if "@BEFORE_CMP@" not in s:''')

# ======== 6. the precheck's store rule: the switch ON admits the verb's classes and needs the response key ========
R('''def store_rule(names):
    """B3000: (count of session records, None) when the names are X307's three, each once, plus at most
    MAX_SESSION_RECORDS lines SESSION_NAME; else (None, why). A hidden name is judged by its printed class only."""
    left = list(names)
    for k in STORE_NAMES:
        if left.count(k) != 1:
            return None, "%s is not there exactly once" % k
        left.remove(k)
''', '''def store_rule(names, tap=None):
    """B3000: (count of session records, None) when the names are X307's three, each once, plus at most
    MAX_SESSION_RECORDS lines SESSION_NAME; else (None, why). A hidden name is judged by its printed class only.
    B3135: with the card tap switch ON (tap, default TAP) the card reader verb's classes are admitted too
    (VERB_PREFIXES, printed by their prefix only), and the response key must be there exactly once: without it the host
    refuses its build by Suite:Oxpd1:CardTap. With the switch OFF a verb class is a foreign name, as before."""
    tap = TAP if tap is None else tap
    left = list(names)
    for k in STORE_NAMES:
        if left.count(k) != 1:
            return None, "%s is not there exactly once" % k
        left.remove(k)
    if tap:
        rk = "<another name, not printed> PREFIX " + RESPONSE_KEY_NAME
        if left.count(rk) != 1:
            return None, "card tap ON: %d %s record(s), not exactly 1 (the host would refuse its build by Suite:Oxpd1:CardTap; the card reader registration comes first)" % (left.count(rk), RESPONSE_KEY_NAME)
        left = [x for x in left if x not in ["<another name, not printed> PREFIX " + p for p in VERB_PREFIXES]]
''')
R('''        why.append("store before: not X307's three records (entra/client-secret, oxpd1/admin/m577, one callback hash matching the device entry) plus at most %d server sign-in session record: RECORDS %s (%s)" % (
            MAX_SESSION_RECORDS, n, bad or "the count is not the name lines"))''',
  '''        why.append("store before: not X307's three records (entra/client-secret, oxpd1/admin/m577, one callback hash matching the device entry)%s plus at most %d server sign-in session record: RECORDS %s (%s)" % (
            " and, card tap ON, the card reader verb's records with exactly one response key" if TAP else "", MAX_SESSION_RECORDS, n, bad or "the count is not the name lines"))''')

# ======== 7. the judges and texts: every member, not one ========
R('''        "; and the switch ON: compose.json gained ONE member %s=%s, %d members, a 2nd backup (compose.json) = the file jf read" % (LAB_KEY, LAB_VALUE, ENV_N + 1) if LAB else "")''',
  '''        "; and the switch ON: compose.json gained %s member(s) %s, %d members, a 2nd backup (compose.json) = the file jf read" % (
            len(MEMBERS), ", ".join("%s=%s" % m_ for m_ in MEMBERS), ENV_N + len(MEMBERS)) if LAB else "")''')
R('''    if "UPD-LAB %s=%s added" % (LAB_KEY, LAB_VALUE) not in t.splitlines():
        why.append("no UPD-LAB line for %s=%s" % (LAB_KEY, LAB_VALUE))
''', '''    for k_, v_ in MEMBERS:
        if "UPD-LAB %s=%s added" % (k_, v_) not in t.splitlines():
            why.append("no UPD-LAB line for %s=%s" % (k_, v_))
    if len([l for l in t.splitlines() if l.startswith("UPD-LAB ")]) != len(MEMBERS):
        why.append("UPD-LAB lines are not exactly the %d member(s)" % len(MEMBERS))
''')
R('''    if f["CMP-ENV-N"] != str(ENV_N + 1):
        why.append("the environment holds %s members after, not %d" % (f["CMP-ENV-N"], ENV_N + 1))
''', '''    if f["CMP-ENV-N"] != str(ENV_N + len(MEMBERS)):
        why.append("the environment holds %s members after, not %d" % (f["CMP-ENV-N"], ENV_N + len(MEMBERS)))
''')
R('''        "PASS (compose.json %s... byte-equal to upd's after: the file before plus %s=%s, %d members, %s=%s; the rest of the boot env %s... and the secret list unchanged; boot script BOOT_PIN)" % (
        str(cmp_after)[:12], LAB_KEY, LAB_VALUE, ENV_N + 1, PANEL_KEY, PANEL_HASH, pre["rest_sha"][:12]))''',
  '''        "PASS (compose.json %s... byte-equal to upd's after: the file before plus %s, %d members, %s=%s; the rest of the boot env %s... and the secret list unchanged; boot script BOOT_PIN)" % (
        str(cmp_after)[:12], ", ".join("%s=%s" % m_ for m_ in MEMBERS), ENV_N + len(MEMBERS), PANEL_KEY, PANEL_HASH, pre["rest_sha"][:12]))''')
R('''        ", ".join(x["entry"] for x in led), sum(x["monthly"] for x in led))) + (" | %s=%s added" % (LAB_KEY, LAB_VALUE) if LAB else "")''',
  '''        ", ".join(x["entry"] for x in led), sum(x["monthly"] for x in led))) + "".join(" | %s=%s added" % m_ for m_ in MEMBERS)''')
R('''", Suite__UniversalPrint__LabHeldJobs absent again" if LAB else ""''', '''", " + " and ".join(k_ for k_, v_ in MEMBERS) + " absent again" if LAB else ""''')
R('''("; compose.json gained ONE member, Suite__UniversalPrint__LabHeldJobs=on, in the same run-command (backup x465/compose.json)" if LAB else "")''',
  '''("; compose.json gained %d member(s), %s, in the same run-command (backup x465/compose.json)" % (len(MEMBERS), ", ".join("%s=%s" % m_ for m_ in MEMBERS)) if LAB else "")''')
R('''"; and the switch ON: compose.json gains ONE member Suite__UniversalPrint__LabHeldJobs=on, its sha256 before from jf, backup x465/compose.json" if LAB else "")''',
  '''"; and the switch ON: compose.json gains %d member(s) %s, its sha256 before from jf, backup x465/compose.json%s" % (
                        len(MEMBERS), ", ".join("%s=%s" % m_ for m_ in MEMBERS), "; card tap: the store's response key checked first" if TAP else "") if LAB else "")''')

# ======== 8. the selftest ========
# 8.1 the switch case: the active templates follow both switches
R('''         LAB == (STAMP["lab_held_jobs"] == "on") and (T_UPD, T_BACK) == ((T_UPD_LAB, T_BACK_LAB) if LAB else (T_UPD_PLAIN, T_BACK_PLAIN))''',
  '''         LAB == (STAMP["lab_held_jobs"] == "on") and TAP == (STAMP["card_tap"] == "on") and (T_UPD, T_BACK) == ((((T_UPD_TAP if TAP else T_UPD_LAB), T_BACK_LAB)) if LAB else (T_UPD_PLAIN, T_BACK_PLAIN))''')
# 8.2 the existing store-rule cases judge the rule with the switch OFF (vm3048's rule), in every mode
R('''store_rule(store_of(o_)[1]) == (1, None)''', '''store_rule(store_of(o_)[1], tap=False) == (1, None)''')
R('''store_rule(store_of(o_)[1])[0] is None''', '''store_rule(store_of(o_)[1], tap=False)[0] is None''', 2)
# 8.3 the synthetic VM of the configuration cases: a store holding the response key (unless told not to); the agent fill
R('''    def cfg_run(tpl_, tag_, mutate=None, stale=False):''', '''    def cfg_run(tpl_, tag_, mutate=None, stale=False, nokey=False):''')
R('''        for d_ in ("usr/local/sbin", "etc/datasec-suite", "var/lib/datasec-suite/backups"):
            os.makedirs(os.path.join(vr, d_))
''', '''        for d_ in ("usr/local/sbin", "etc/datasec-suite", "var/lib/datasec-suite/backups", "var/lib/datasec-suite/server/secrets/server/records"):
            os.makedirs(os.path.join(vr, d_))
        if not nokey:  # B3135: the card reader verb's response key in the synthetic store (the card tap check reads names only)
            json.dump({"name": RESPONSE_KEY_NAME, "value": "SYNTHETIC-NOT-PRINTED"}, open(os.path.join(vr, "var/lib/datasec-suite/server/secrets/server/records", "r9.record"), "w"))
''')
R('''.replace("@NEW_IMAGE@", f_["image"]).replace("@BEFORE_CMP@", f_["before_cmp"])
        s_ = s_.split(JF_BODY, 1)[0]''', '''.replace("@NEW_IMAGE@", f_["image"]).replace("@BEFORE_CMP@", f_["before_cmp"]).replace("@TAP_AGENT@", SYNTH_AGENT)
        s_ = s_.split(JF_BODY, 1)[0]''')
# 8.4 new cases after the lab configuration cases: the card tap template, its configuration, its refusals, the stamp,
#     the store rule and the js classes (these run in every mode: they judge the template and the rules, not the mode)
R('''    def cmut(fn_):
        def m_(p_):''', r'''    # ---- B3135: the card tap switch
    case("CARD TAP TEMPLATE: the card tap upd template is the lab one with its first line re-worded, the response-key check after step 1's last refusal (before any write), the add and check programs over the same three members, and two more UPD-LAB lines; on its own pin; the back template is the lab one",
         PINS["upd-tap-template"] == sha(T_UPD_TAP)
         and T_UPD_TAP.split("\n", 1)[1] == T_UPD_LAB.split("\n", 1)[1].replace(_s1, _s1 + TAP_CHECK, 1).replace('add = (("Suite__UniversalPrint__LabHeldJobs", "on"),)', TAP_ADD, 1).replace(
             _ok1, TAP_ADD + "\nok = all(e.get(k) == v for k, v in add)\nfor k, v in add:\n    e.pop(k, None)\n", 1).replace("plus exactly the one member", "plus exactly the three members", 1).replace(
             _pr1, _pr1 + "printf 'UPD-LAB %s=%s added\\n' 'Suite__Oxpd1__CardTap' 'on'\nprintf 'UPD-LAB %s=%s added\\n' 'Suite__Oxpd1__CardTapAgentId' '@TAP_AGENT@'\n", 1)
         and T_UPD_TAP.index(TAP_CHECK) < T_UPD_TAP.index('mkdir -m 0700 "$K"') and T_UPD_TAP.count("@TAP_AGENT@") == 3
         and T_UPD_TAP.count("s|^SUITE_") == 3 and "Suite__Entra__" not in T_UPD_TAP and "CardTap" not in T_BACK_LAB)
    rt_, ot_, bt_, ct_, et_ = cfg_run(T_UPD_TAP, "tap")
    dt_ = [l_ for l_ in difflib.unified_diff(ep_, et_, lineterm="", n=0) if l_[:1] in "+-" and not l_.startswith(("+++", "---"))]
    print("CONFIG TAP: upd rc %d | container environment %d lines | DIFF OFF -> TAP (%d line(s)): %s" % (rt_, len(et_), len(dt_), " | ".join(dt_)))
    case("CONFIGURATION, card tap ON: the card tap upd on the same synthetic VM (its store holding the response key): UPD-OK and three UPD-LAB lines; boot.env byte-equal to OFF's; the server container's environment differs from OFF's by EXACTLY THREE lines, +%s=on, +%s=on, +%s=<the agent id>" % (LAB_KEY, TAP_KEY, TAP_AGENT_KEY),
         rt_ == 0 and "UPD-OK" in ot_ and [l_ for l_ in ot_.splitlines() if l_.startswith("UPD-LAB ")] == ["UPD-LAB %s=on added" % LAB_KEY, "UPD-LAB %s=on added" % TAP_KEY, "UPD-LAB %s=%s added" % (TAP_AGENT_KEY, SYNTH_AGENT)]
         and bt_ == bp_ and sorted(dt_) == sorted(["+%s=on" % LAB_KEY, "+%s=on" % TAP_KEY, "+%s=%s" % (TAP_AGENT_KEY, SYNTH_AGENT)]) and len(et_) == len(ep_) + 3
         and open(os.path.join(root, "cfg-tap", "var/lib/datasec-suite/backups/x465/compose.json"), "rb").read() == c0_)
    rn_, on_, bn_, cn_, en_ = cfg_run(T_UPD_TAP, "tapnokey", nokey=True)
    case("control: the card tap upd refuses a store with no response key at step 1 (UPD-FAIL, rc 1): no backup folder made, boot.env and compose.json as they were",
         rn_ == 1 and "UPD-FAIL step 1: card tap ON" in on_ and "UPD-OK" not in on_ and not os.path.exists(os.path.join(root, "cfg-tapnokey", "var/lib/datasec-suite/backups/x465"))
         and bn_ == open(os.path.join(root, "cfg-tapnokey", "boot.env.before"), "rb").read() and cn_ == c0_)
    case("control: render refuses a card tap template whose agent id is not a GUID or is the empty GUID; fills a good one in all three places",
         lab_fill(T_UPD_TAP, {"before_cmp": "d" * 64}, agent="not-a-guid")[0] is None and lab_fill(T_UPD_TAP, {"before_cmp": "d" * 64}, agent="00000000-0000-0000-0000-000000000000")[0] is None
         and lab_fill(T_UPD_TAP, {"before_cmp": "d" * 64}, agent=SYNTH_AGENT.upper())[0] is None
         and (lab_fill(T_UPD_TAP, {"before_cmp": "d" * 64}, agent=SYNTH_AGENT)[0] or "").count(SYNTH_AGENT) == 3)
    sdir_ = os.path.join(root, "stamps")
    os.makedirs(sdir_)
    sb_ = dict(STAMP)
    for nm_, ch_ in (("card_tap missing", {"card_tap": None}), ("card_tap \"yes\"", {"card_tap": "yes"}),
                     ("card_tap on with lab_held_jobs off", {"card_tap": "on", "lab_held_jobs": "off", "card_tap_agent_id": SYNTH_AGENT}),
                     ("card_tap on with no agent id", {"card_tap": "on", "lab_held_jobs": "on", "card_tap_agent_id": ""}),
                     ("card_tap on with the empty GUID", {"card_tap": "on", "lab_held_jobs": "on", "card_tap_agent_id": "00000000-0000-0000-0000-000000000000"}),
                     ("card_tap on with an upper-case GUID", {"card_tap": "on", "lab_held_jobs": "on", "card_tap_agent_id": SYNTH_AGENT.upper()}),
                     ("card_tap off with an agent id", {"card_tap": "off", "card_tap_agent_id": SYNTH_AGENT})):
        d_ = dict(sb_, **ch_)
        d_ = {k_: v_ for k_, v_ in d_.items() if v_ is not None}
        p_ = os.path.join(sdir_, "s%d.json" % len(os.listdir(sdir_)))
        json.dump(d_, open(p_, "w"))
        case("control: load_stamp refuses %s (exit 4)" % nm_, code(load_stamp, p_) == 4)
    d_ = dict(sb_, card_tap="on", lab_held_jobs="on", card_tap_agent_id=SYNTH_AGENT)
    p_ = os.path.join(sdir_, "good-on.json")
    json.dump(d_, open(p_, "w"))
    case("load_stamp takes card_tap on with lab_held_jobs on and a lower-case GUID", load_stamp(p_)["card_tap"] == "on")
    VL_ = ["<another name, not printed> PREFIX " + p_ for p_ in VERB_PREFIXES]
    case("STORE RULE, card tap ON: X307's three plus the verb's four classes (one response key) PASS; the same with two secrets and a session PASS",
         store_rule(STORE_NAMES + VL_, tap=True) == (0, None) and store_rule(STORE_NAMES + VL_ + [VL_[1], SESSION_NAME], tap=True) == (1, None))
    case("control: STORE RULE, card tap ON: no response key FAILs (the host would refuse its build); two response keys FAIL; a foreign class still FAILs",
         store_rule(STORE_NAMES + VL_[1:], tap=True)[0] is None and "Suite:Oxpd1:CardTap" in str(store_rule(STORE_NAMES, tap=True)[1])
         and store_rule(STORE_NAMES + VL_ + [VL_[0]], tap=True)[0] is None
         and store_rule(STORE_NAMES + VL_ + ["<another name, not printed> PREFIX universalprint/auto-release/"], tap=True)[0] is None)
    case("control: STORE RULE, card tap OFF (vm3048's rule): any verb class FAILs",
         all(store_rule(STORE_NAMES + [x_], tap=False)[0] is None for x_ in VL_) and store_rule(STORE_NAMES, tap=False) == (0, None))
    jsv_ = os.path.join(root, "js-verb")
    os.makedirs(jsv_)
    for f_, nm_ in (("a1", "oxpd1/admin/m577"), ("b2", "oxpd1/callback-hashes/" + sha(b"SYNTHSERIAL1")), ("c3", "entra/client-secret"),
                    ("v1", RESPONSE_KEY_NAME), ("v2", "oxpd1/security-secrets/" + "ab12" * 16), ("v3", "oxpd1/security-clients/" + "cd34" * 16),
                    ("v4", "oxpd1/action-tokens/" + "ef56" * 16)):
        json.dump({"name": nm_, "value": "SYNTHETIC-NOT-PRINTED"}, open(os.path.join(jsv_, f_ + ".record"), "w"))
    pv_ = subprocess.run(["/bin/sh", "-c", "Q=\"$1\"\nC=\"$2\"\n" + JS_BODY, "js", jsv_, cfp], capture_output=True, text=True)
    ov_ = pv_.stdout + pv_.stderr
    case("the js body on a store holding the card reader verb's four records: each printed by its prefix only (no hex), RECORDS 7; the rule with the switch ON PASSes it, OFF FAILs it",
         pv_.returncode == 0 and "RECORDS 7\n" in ov_ and all(("RECORD-NAME " + x_ + "\n") in ov_ for x_ in VL_) and not any(x_ in ov_ for x_ in ("ab12ab12", "cd34cd34", "ef56ef56"))
         and store_rule(store_of(ov_)[1], tap=True) == (0, None) and store_rule(store_of(ov_)[1], tap=False)[0] is None)
    def cmut(fn_):
        def m_(p_):''')
R('''    rp_, op_, bp_, cp_, ep_ = cfg_run(T_UPD_PLAIN, "plain")''', '''    SYNTH_AGENT = "5a5a5a5a-1b1b-4c4c-8d8d-9e9e9e9e9e9e"  # B3135: a synthetic agent id for the card tap template's cases
    rp_, op_, bp_, cp_, ep_ = cfg_run(T_UPD_PLAIN, "plain")''')
# 8.5 the planted upd answers with the switch ON: one UPD-LAB line per member, ENV_N + len(MEMBERS) members
R(r'''"3" * 64).replace("CMP-ENV-N 17", "CMP-ENV-N 18")''', r'''"3" * 64).replace("CMP-ENV-N 17", "CMP-ENV-N %d" % (ENV_N + len(MEMBERS)))''')
R(r'''                  .replace("UPD-OK\n", "UPD-LAB %s=%s added\nUPD-OK\n" % (LAB_KEY, LAB_VALUE), 1))''',
  r'''                  .replace("UPD-OK\n", "".join("UPD-LAB %s=%s added\n" % m_ for m_ in MEMBERS) + "UPD-OK\n", 1))''')
R(r'''            ("17 members after", UPD_OK.replace("CMP-ENV-N 18", "CMP-ENV-N 17"), 1),
            ("19 members after", UPD_OK.replace("CMP-ENV-N 18", "CMP-ENV-N 19"), 1),''',
  r'''            ("one member short after", UPD_OK.replace("CMP-ENV-N %d" % (ENV_N + len(MEMBERS)), "CMP-ENV-N %d" % (ENV_N + len(MEMBERS) - 1)), 1),
            ("one member more after", UPD_OK.replace("CMP-ENV-N %d" % (ENV_N + len(MEMBERS)), "CMP-ENV-N %d" % (ENV_N + len(MEMBERS) + 1)), 1),
            ("an extra UPD-LAB line", UPD_OK.replace("UPD-OK\n", "UPD-LAB Suite__Other=on added\nUPD-OK\n", 1), 1),''')
R(r'''            ("the panel key hash gone", UPD_OK.replace("CMP-KEY Suite__Devices__0__PanelKeySha256 " + PANEL_HASH, "CMP-KEY Suite__Devices__0__PanelKeySha256 absent"), 1),
        ]
''', r'''            ("the panel key hash gone", UPD_OK.replace("CMP-KEY Suite__Devices__0__PanelKeySha256 " + PANEL_HASH, "CMP-KEY Suite__Devices__0__PanelKeySha256 absent"), 1),
        ] + ([("no UPD-LAB line for the card tap agent id", UPD_OK.replace("UPD-LAB %s=%s added\n" % (TAP_AGENT_KEY, TAP_AGENT), ""), 1),
              ("the card tap switch's value other than on", UPD_OK.replace("UPD-LAB %s=on added" % TAP_KEY, "UPD-LAB %s=yes added" % TAP_KEY), 1),
              ("an UPD-FAIL line for the response key", "UPD-FAIL step 1: card tap ON: the store does not hold exactly one oxpd1/security-response-key record\n", 1)] if TAP else [])
''')
# 8.6 the fake deploys: with the card tap switch ON the fake store holds the verb's response key (seeded in every world)
R('''        json.dump(good_acct, open(os.path.join(st, "acct.json"), "w"))
        lane = os.path.join(work, "lane-" + tag)''', '''        json.dump(good_acct, open(os.path.join(st, "acct.json"), "w"))
        if TAP:  # B3135: the card reader verb's response key in the fake store (as the registration would leave it)
            json.dump({"name": RESPONSE_KEY_NAME, "value": "SYNTHETIC-NOT-PRINTED"}, open(os.path.join(st, "vm/var/lib/datasec-suite/server/secrets/server/records", "r9.record"), "w"))
        lane = os.path.join(work, "lane-" + tag)''')
R('''"STORE BEFORE RECORDS 3", "BEFORE COMPOSE "''', '''"STORE BEFORE RECORDS %d" % (3 + TAP), "BEFORE COMPOSE "''')
R('''want_out=["STORE: PASS (RECORDS 3 before, 3 after"])''', '''want_out=["STORE: PASS (RECORDS %d before, %d after" % (3 + TAP, 3 + TAP)])''', 2)
R('''want_out=["STORE: PASS (RECORDS 4 before, 4 after", "RECORDS-NAMES-SHA kept"])''', '''want_out=["STORE: PASS (RECORDS %d before, %d after" % (4 + TAP, 4 + TAP), "RECORDS-NAMES-SHA kept"])''')
R('''want_out=["STORE BEFORE RECORDS 4", "PREFIX universalprint/auto-release/"''', '''want_out=["STORE BEFORE RECORDS %d" % (4 + TAP), "PREFIX universalprint/auto-release/"''')
R('''            cj1 = json.loads(open(vmf("etc/datasec-suite/compose.json"), "rb").read())
            lv1 = cj1["services"]["server"]["environment"].pop(LAB_KEY, None)
            check("the fake VM after (switch ON): compose.json is the file before plus exactly %s=%s (canonical), %d members" % (LAB_KEY, LAB_VALUE, ENV_N + 1),
                  lv1 == LAB_VALUE and json.dumps(cj1, sort_keys=True) == json.dumps(json.loads(cmp0), sort_keys=True))''',
  '''            cj1 = json.loads(open(vmf("etc/datasec-suite/compose.json"), "rb").read())
            lv1 = [cj1["services"]["server"]["environment"].pop(k_, None) for k_, v_ in MEMBERS]
            check("the fake VM after (switch ON): compose.json is the file before plus exactly %s (canonical), %d members" % (", ".join("%s=%s" % m_ for m_ in MEMBERS), ENV_N + len(MEMBERS)),
                  lv1 == [v_ for k_, v_ in MEMBERS] and json.dumps(cj1, sort_keys=True) == json.dumps(json.loads(cmp0), sort_keys=True))''')
R('''            "the one before plus exactly one line, %s=%s" % (LAB_KEY, LAB_VALUE) if LAB else "the one before, line for line"),
              [x for x in ctr1 if x not in ctr0] == (["%s=%s" % (LAB_KEY, LAB_VALUE)] if LAB else []) and [x for x in ctr0 if x not in ctr1] == []
              and len(ctr1) == len(ctr0) + (1 if LAB else 0))''',
  '''            "the one before plus exactly %d line(s), %s" % (len(MEMBERS), ", ".join("%s=%s" % m_ for m_ in MEMBERS)) if LAB else "the one before, line for line"),
              sorted(x for x in ctr1 if x not in ctr0) == sorted("%s=%s" % m_ for m_ in MEMBERS) and [x for x in ctr0 if x not in ctr1] == []
              and len(ctr1) == len(ctr0) + len(MEMBERS))''')
# 8.7 the planted js answers: with the switch ON each planted store also holds the response key (one class line, count + 1)
R('''    def plant(label, entry, stdout, rc="0"):
        msg = "Enable succeeded: \\n[stdout]\\n" + stdout + "\\n[stderr]\\n"''', '''    def plant(label, entry, stdout, rc="0"):
        if TAP and entry == "js" and re.search(r"^RECORDS \\d+$", stdout, re.M):  # B3135: the verb's response key, as the fake worlds hold it
            stdout = re.sub(r"^RECORDS (\\d+)$", lambda m_: "RECORDS %d" % (int(m_.group(1)) + 1), stdout, count=1, flags=re.M) + "RECORD-NAME <another name, not printed> PREFIX " + RESPONSE_KEY_NAME + "\\n"
        msg = "Enable succeeded: \\n[stdout]\\n" + stdout + "\\n[stderr]\\n"''')

# 8.8 the fake deploys' record counts with the card tap switch ON (the seeded response key: one record more)
R(''' | store 3 kept | phone entry kept''', ''' | store " + str(3 + TAP) + " kept | phone entry kept''')
R('''and len(os.listdir(vmf("var/lib/datasec-suite/server/secrets/server/records"))) == 3)''',
  '''and len(os.listdir(vmf("var/lib/datasec-suite/server/secrets/server/records"))) == 3 + TAP)''')
R('''"the count is not kept (4 -> 3)"''', '''"the count is not kept (%d -> %d)" % (4 + TAP, 3 + TAP)''')
R('''"the count is not kept (3 -> 4)"''', '''"the count is not kept (%d -> %d)" % (3 + TAP, 4 + TAP)''')
R('''"the count is not kept (3 -> 2)"''', '''"the count is not kept (%d -> %d)" % (3 + TAP, 2 + TAP)''')

assert "@@" not in t
open(out, "x").write(t)
print("MK3135: %d replacements, wrote %s sha256 %s" % (n, out, hashlib.sha256(t.encode()).hexdigest()))

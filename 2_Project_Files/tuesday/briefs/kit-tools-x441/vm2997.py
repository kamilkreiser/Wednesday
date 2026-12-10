#!/usr/bin/env python3
"""vm2997.py (kit B2997A, seat X441, stamp prep B2999) -- HP Forma ON (or OFF) for the panel screens of the OXPd mock
client's server VM, which runs main 3a52f970's image since seat X440, by the OXPd agent login inside oxpd2-dev-rg ONLY.
No image, no boot-env, no store, no repository and no printer write. Re-cut by mk2997.py from vm2995b.py (sha256
8e8fb667..., X440's tool, re-cut B3000), whose STORE rule (X307's three records plus at most ONE server sign-in session
record, the store unchanged across the deploy) and second-login rule (login-2) it keeps. The cmp template is vm2717.py's
(sha256 789d9091..., kit X307's, ran once on Azure) re-pointed to ONE member, Suite__Panel__FontDirectory.
NEVER RUN ON AZURE as cut: up-font, fnt, cmp, back (compose) and fontcheck are new; restart and every read are vm2995b's.

THE MODE is the lane's: <project>/.tools/b2997a-x441 is MODE ON, <project>/.tools/b2997a-x441-off is MODE OFF.
MODE ON writes: up-font (two new blobs images/fonts-x441/HPFormaDJROffice-{Regular,Bold}.ttf, --overwrite false, from
the two files beside this tool, each on its pin), fnt (one run-command: the VM fetches both blobs by its own identity as
boot.sh fetches the image, checks each sha256 against its pin and places them, mode 0444, in
/var/lib/datasec-suite/server/fonts; refused if that folder exists), cmp (one run-command: backs up
/etc/datasec-suite/compose.json to /var/lib/datasec-suite/backups/x441/compose.json and adds EXACTLY ONE member,
Suite__Panel__FontDirectory=/var/lib/datasec-suite/server/fonts, by a program; refused unless 17 members and the key
absent), restart. THE WAY BACK in MODE ON: back (compose.json put back from the x441 backup) and restart-back, each
once, refused unless the restart is in the ledger and a judge after it FAILED or the boot never read DONE.
MODE OFF writes: back (refused unless the live compose.json is the x441 backup plus exactly that one member, and the
before read shows FONT: ON) and restart-back (refused until backcmpcheck PASSed). REFUSED in both modes: up-img, upd,
any boot.env write, any other member, a delete, a second of any write. The fonts and the blobs stay (inert while the
member is absent: both font routes answer 404).

THE STAMP: stamp2997.json beside this file holds exactly `base` (main 3a52f970..., the image X440 deployed and this kit
keeps), `start_text` and `again_text` (as stamp2995.json) and `font_regular_sha256` and `font_bold_sha256` (each equal
to this tool's pin). THE BEFORE STATE for MODE ON is seat X440's AFTER: the boot env's four keys X440's (image
datasec-suite-server:3a52f970d0bb), 17 members, the font member absent, no font folder, no x441 backup; the precheck
FAILs before any write otherwise. FONT judge (fontcheck, on a jp read): FONT: ON is the stylesheet with `HP Forma DJR
Office` 3 times and both font routes 200 font/ttf with the pinned size and sha256; FONT: OFF is the stylesheet with 0
and both routes 404. No script prints a secret, a token, a body or the sign-in address's query.

Usage (absolute paths; the project path holds '!', so single-quote it):
  vm2997.py --selftest | list | plan | --dry-run | fakeaz <new folder>
  vm2997.py dryrun <new work folder> fire|refuse <main boot.sh>
  vm2997.py ids|gate|login|result <lane>
  vm2997.py run agent <lane> <label> <entry>
  vm2997.py pagecheck <lane> <jp label>      before any write: PAGES-BEFORE: PASS | FAIL; after the restart: PAGES: PASS | FAIL
  vm2997.py fontcheck <lane> <jp label>      FONT: ON | OFF | FAIL (rc 0 only on the state this lane wants then)
  vm2997.py precheck <lane> <jf label> <blob-list label> <js label>        PRECHECK: PASS | FAIL
  vm2997.py fontblobcheck <lane> <blob-list label>                         FONTBLOB: PASS | FAIL   (ON, after up-font)
  vm2997.py fntcheck <lane> <fnt label>                                    FNT: PASS | FAIL        (ON, after fnt)
  vm2997.py cmpcheck <lane> <cmp label>                                    CMP: PASS | FAIL        (ON, after cmp)
  vm2997.py backcmpcheck <lane> <back label>                               BACKCMP: PASS | FAIL    (OFF, after back)
  vm2997.py bootcheck <lane> <j1 label>             BOOT: DONE | NOT YET (exit 2) | FAILED (exit 1)
  vm2997.py svccheck <lane> <j5 label> <jh label> <jz label>               SERVICES: PASS | FAIL
  vm2997.py listencheck <lane> <hyco-show label>    LISTENER: PASS | NOT YET (exit 2)
  vm2997.py keepcheck <lane> <jf label>                                    KEEP: PASS | FAIL
  vm2997.py storecheck <lane> <js before label> <js after label>           STORE: PASS | FAIL
  vm2997.py backcheck <lane> <jf label> <j5 label> <jh label>              BACK: PASS | FAIL   (ON way back, after restart-back)
Order (enforced) ON: pagecheck BEFORE, fontcheck BEFORE (FONT: OFF) and precheck PASS -> up-font -> fontblobcheck -> fnt
-> fntcheck -> cmp -> cmpcheck -> restart -> bootcheck DONE -> svccheck, listencheck, keepcheck, storecheck, pagecheck,
fontcheck (FONT: ON). OFF: pagecheck BEFORE, fontcheck BEFORE (FONT: ON) and precheck PASS -> back -> backcmpcheck ->
restart-back -> bootcheck DONE -> svccheck, listencheck, keepcheck, storecheck, pagecheck, fontcheck (FONT: OFF).
Exit codes: az's own rc for an allowed entry; 1 a judge FAIL; 2 usage or NOT YET; 3 refused (entry, label, form, order,
second write, mode); 4 bad file or pin; 5 identity or boundary proof; 6 ceiling; 7 gate shut; 8 the boundary probe was
NOT refused as required; 9 token-shaped text in an answer (masked before save; a STOP).
"""
import base64, hashlib, importlib.util, io, ipaddress, json, os, re, shutil, subprocess, sys, tarfile, tempfile, time

HERE = os.path.dirname(os.path.abspath(__file__))
DEP_PATH = os.path.join(HERE, "dep2339.py")
DEP_SHA = "d6b09c23fa1fef67ad180ae355ef1367a418074d0c78b4326b1e28a4a5ad4c40"


def load_dep(path=DEP_PATH, pin=DEP_SHA):
    try:
        b = open(path, "rb").read()
    except OSError:
        print("REFUSED: dep2339.py is not beside this tool (%s)" % path)
        sys.exit(4)
    if hashlib.sha256(b).hexdigest() != pin:
        print("REFUSED: dep2339.py beside this tool is not its pin %s..." % pin[:16])
        sys.exit(4)
    spec = importlib.util.spec_from_file_location("dep2339", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


dep = load_dep()

PROJECT = dep.PROJECT
LANE = PROJECT + "/.tools/b2997a-x441"  # MODE ON
LANE_OFF = PROJECT + "/.tools/b2997a-x441-off"  # MODE OFF
OWN_PANE = "Datasec/OXPd2-X441"
# never beside this seat: vm2995b.py's list (X349, X408, X420 and X426 in it) plus X440 (the seat before X441)
NEVER_BESIDE = ("Datasec/OXPd2-X238", "Datasec/OXPd2-X233", "Datasec/OXPd2-X232", "Datasec/OXPd2-X228", "Datasec/OXPd2-X227",
                "Datasec/OXPd2-X237", "Datasec/OXPd2-X297", "Datasec/OXPd2-X307", "Datasec/OXPd2-X308", "Datasec/OXPd2-X315",
                "Datasec/OXPd2-X314", "Datasec/OXPd2-X326", "Datasec/OXPd2-X325", "Datasec/OXPd2-X332", "Datasec/OXPd2-X331", "Datasec/OXPd2-X349", "Datasec/OXPd2-X408", "Datasec/OXPd2-X420", "Datasec/OXPd2-X426", "Datasec/OXPd2-X440")
TENANT, SUB, RG, VMNAME = dep.TENANT, dep.SUB, dep.RG, dep.VMNAME
# the identity is pinned per mode: this tool has ONE mode, agent, and ONE Azure state folder, the agent login's
AGENT_CFG = PROJECT + "/4_Credentials/.azure-oxpd2-sp"
if dep.CFG.get("agent") != AGENT_CFG:
    print("REFUSED: dep2339.py's agent state folder is not %s" % AGENT_CFG)
    sys.exit(4)
SA, CONTAINER = "oxpd2mocksrvbkp", "images"
HOST = "printsuite.mock.datasec-rd.com"
POSTGRES_IMAGE = "datasec-suite-postgres:16-ce8115080264"  # KEPT (vm2570.py :91; unchanged since seat X129, RELAYED)
# The four boot-env values = seat X440's AFTER values (MEASURED by stamp prep B2999 at 21:35 from X440's lane inputs.json
# and its STATUS UPD: PASS line; jf reads them LIVE and the precheck FAILs on any other value). This kit NEVER writes the
# boot env: KEEP requires it byte-equal (ENV-RAW-SHA) before and after.
OLD = {"SUITE_IMAGE_BLOB": "suite-images-3a52f970d0bb.tar",
       "SUITE_IMAGE_SHA256": "fe578abc399933fb5eccd721a65975f0a3a11a4d5d0be7bc1bf661ce2401a338",
       "SUITE_SERVER_IMAGE": "datasec-suite-server:3a52f970d0bb",
       "SUITE_SECRET_NAMES": "server-tls-cert-pem,server-tls-key-pem,postgres-password,secret-store-key,oxpd-m577-admin-password,entra-client-secret"}
OLD_SHA12 = "3a52f970d0bb"
OLD_BYTES = 278254592  # X440 lane inputs.json imgbytes and STATUS BLOB: PASS (MEASURED B2999 21:35)
STAMP_PATH = os.path.join(HERE, "stamp2997.json")
# THE FONTS: the two faces the server's routes read (PanelRoutes.cs:632 FormaRegularFile, :635 FormaBoldFile at 3a52f970),
# the supplied files of 0_Brain/reference/2026-12-04_hp-fonts/ (size and sha256 MEASURED B2999 21:35); beside this tool
FONT_KEY = "Suite__Panel__FontDirectory"  # SuiteHostOptions.cs:20 "Suite:Panel:FontDirectory" in its environment form
FONT_DIR = "/var/lib/datasec-suite/server/fonts"  # inside the server's read-write mount; boot.sh:186 chowns $DATA/server
FONTS = (("HPFormaDJROffice-Regular.ttf", 118868, "70003708676c0777eeecf0a9e58026e3f716d65684093d1467576a508a507984"),
         ("HPFormaDJROffice-Bold.ttf", 117536, "d4a9a8514d2505c2554d3e669d4de18ec2f4f66ad20f9e5ac4c3ffeaeeed908f"))
FONT_BLOBS = tuple("fonts-x441/" + f for f, _, _ in FONTS)
FONT_ROUTES = (("/panel/assets/forma-regular.ttf", FONTS[0]), ("/panel/assets/forma-bold.ttf", FONTS[1]))  # PanelPaths.cs:22, :25
CSS_PATH = "/panel/assets/panel.css"  # PanelPaths.cs Stylesheet
FORMA_NAME, FORMA_N = "HP Forma DJR Office", 3  # PanelFont.Forma's three lines (PanelFont.cs at 3a52f970), 0 in PanelAssets and PanelStyle


def load_stamp(path=STAMP_PATH):
    """The stamp: exactly base, start_text, again_text, font_regular_sha256, font_bold_sha256. A text is 12 to 120 plain
    characters that the page's encoding and a single-quoted shell word keep as they are. base is the main whose image
    the VM runs since X440 and keeps; each font sha256 is this tool's pin."""
    try:
        d = json.load(open(path, encoding="utf-8"))
    except (OSError, ValueError):
        die(4, "REFUSED: stamp2997.json is missing beside this tool or is not JSON (%s)" % path)
    if not isinstance(d, dict) or sorted(d) != ["again_text", "base", "font_bold_sha256", "font_regular_sha256", "start_text"] \
            or not re.fullmatch(r"[0-9a-f]{40}", str(d["base"])):
        die(4, "REFUSED: stamp2997.json does not hold exactly base (40 lower-case hex), start_text, again_text, font_regular_sha256 and font_bold_sha256")
    if d["base"][:12] != OLD_SHA12:
        die(4, "REFUSED: the stamped base is not the main whose image the VM runs since X440 (%s)" % OLD_SHA12)
    if (d["font_regular_sha256"], d["font_bold_sha256"]) != (FONTS[0][2], FONTS[1][2]):
        die(4, "REFUSED: a stamped font sha256 is not this tool's pin")
    if not all(re.fullmatch(r"[A-Za-z0-9 .,:-]{12,120}", str(d[k])) for k in ("start_text", "again_text")) or d["start_text"] == d["again_text"]:
        die(4, "REFUSED: a stamped text is not 12 to 120 letters, digits, spaces or .,:- or the two are the same")
    return d


def die(code, msg):
    print(msg)
    sys.exit(code)


STAMP = load_stamp()
NEW_BASE, START_TEXT, AGAIN_TEXT = STAMP["base"], STAMP["start_text"], STAMP["again_text"]
NEW_SHA12 = NEW_BASE[:12]  # = OLD_SHA12: the image is kept
NEW_BLOB = OLD["SUITE_IMAGE_BLOB"]  # the blob the boot fetches again at the restart
NEW_IMAGE = OLD["SUITE_SERVER_IMAGE"]  # svccheck and pagecheck judge on this image, X440's
KEYS = ("SUITE_IMAGE_BLOB", "SUITE_IMAGE_SHA256", "SUITE_SERVER_IMAGE", "SUITE_SECRET_NAMES")
# packaging/linux/boot.sh at 1f21ed82, a1c8eadc and 2e356dc0 (B2660T: shasum -a 256 of `gh api` raw at 2e356dc0)
BOOT_PIN = "dcaece3cbaf7e7724e095801aa9e1be2da0d03817bc3c27f5b674febff5bae0d"
ROOT_PATH = PROJECT + "/.tools/ca-ceremony-20261201/public/root.crt"  # the mock root's PUBLIC certificate (KEPT)
ROOT_SHA = "650c9e060a5d6d9e8d985531c598ae39bd537ae170c150bff88da13ca43b177c"
# START_TEXT and AGAIN_TEXT are the stamp's (stamp2997.json), taken from the landed HubStrings.cs and PanelStrings.cs
HTML_TYPE = "text/html; charset=utf-8"
# kit X237's two members (ids, not secrets; README :383, :384 at 2e356dc0): on the VM before this kit, part of the
# rest that cmp keeps byte-equal
ENTRA_TENANT = "ec01829b-fdcb-4503-9834-eb2ffbd99169"
ENTRA_CLIENT = "07ae7bd7-6179-46fa-9a69-b523a9e7b625"
ENTRA_KEYS = ("Suite__Entra__TenantId", "Suite__Entra__ClientId")
# the member seat X307 added (17 members since): read before and after, never written by this tool
PANEL_KEY = "Suite__Devices__0__PanelKeySha256"
SERIAL_KEY = "Suite__Devices__0__Serial"
ENV_N = 17  # before MODE ON and after MODE OFF; ENV_N + 1 (the font member) after MODE ON and before MODE OFF
PANEL_HASH = "d648997455ecd2bdf9095df6f06274e84acfe6d9f3a75d478fa43810953bc11d"  # X307 STATUS, THE KEY and CMP: a SHA-256, not a secret
# D7: the Location the sign-in start must answer with (scheme, host, path; its query is NEVER printed)
LOC_SCHEME, LOC_HOST, LOC_PATH = "https", "login.microsoftonline.com", "/" + ENTRA_TENANT + "/oauth2/v2.0/authorize"
# the server store's three records after kit X237 (RELAYED X237 STORE): read before and after, never written by this kit
ENTRA_SECRET = "entra/client-secret"
STORE_NAMES = sorted([ENTRA_SECRET, "oxpd1/admin/m577", "oxpd1/callback-hashes/<64 hex, not printed> SERIAL-HASH-MATCH yes"])
# B3000: a server sign-in session record. TokenBroker keeps one record per live session, written at sign-in, under
# sessions/ and 32 lower-case hex of 16 random bytes (src/Datasec.Suite.Sessions at 46522dcb, unchanged at 3a52f970:
# SecretStoreSessionRecordStore.cs:14 NamePrefix "sessions/", :26 Save -> Put(NameOf(id)); TokenBroker.cs:584 the id,
# :600 WriteLocked at sign-in, :100-103 a new sign-in on the device ends the earlier one). One device: at most one.
SESSION_NAME = "sessions/<32 hex, not printed> ID-SHAPE yes"
MAX_SESSION_RECORDS = 1
# a synthetic id: 32 ASCII letters and digits (HP's nonce rule, Oxpd1AuthenticationAgent.cs:55, :58, :80 at a1c8eadc)
CTX_ID = "x237" + "%028d" % 2570
STATE = "/panel/hub/phone/state"  # PR 239 (a6245b77): no binder -> 200 image/png, 67 bytes (cell C14 no-binder)
STATE_SHAPE = ("0", "200", "image/png", "67")
PAGES = ("/panel/entry", "/panel/apps", "/oxpd1/signin", "post:/panel/entry", "post:/panel/entry/phone", STATE)
POST_ENTRY, POST_PHONE = "post:/panel/entry", "post:/panel/entry/phone"
EXISTING, CEILING = 116.37, 120.0  # X440 lane BOARD.md "the environment about A$116.37" (MEASURED B2999 21:36)
S, G, VM = dep.S, dep.G, dep.VM
HCID = dep.HCID
RG_PREFIX = "/subscriptions/%s/resourcegroups/%s/" % (SUB, RG)

# ---------- the run-command scripts (POSIX sh; each pinned by sha256 below; none prints a secret or a body) ----------

# jc: compose.json read by a program (the member count, the serial present or absent, the panel key's hash if present,
# the font member's value if it is the pinned folder, canonical sha256 values (the rest WITHOUT the font member); never a
# value of any other member). Appended to jf and to the write scripts.
JC_BODY = r"""python3 -I -c '
import hashlib, json, os, re, sys
c, k = sys.argv[1], sys.argv[2]
P, S, F = "Suite__Devices__0__PanelKeySha256", "Suite__Devices__0__Serial", "Suite__Panel__FontDirectory"
def canon(d):
    return hashlib.sha256(json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")).hexdigest()
def env_of(d):
    e = d["services"]["server"]["environment"]
    if not isinstance(e, dict):
        raise ValueError("not a mapping")
    return e
try:
    raw = open(c, "rb").read()
    d = json.loads(raw.decode("utf-8"))
    e = env_of(d)
except Exception as x:
    print("CMP-PARSE no %s" % type(x).__name__)
    sys.exit(0)
print("CMP-PARSE yes")
print("CMP-RAW-SHA %s" % hashlib.sha256(raw).hexdigest())
print("CMP-ENV-N %d" % len(e))
print("CMP-SERIAL %s" % ("present" if isinstance(e.get(S), str) and e.get(S) else "absent"))
v = e.get(P)
print("CMP-KEY %s %s" % (P, "absent" if v is None else (v if isinstance(v, str) and re.fullmatch("[0-9a-f]{64}", v) else "<not 64 hex, not printed>")))
fv = e.get(F)
print("CMP-FONTDIR %s" % ("absent" if fv is None else (fv if fv == "/var/lib/datasec-suite/server/fonts" else "<another value, not printed>")))
r = json.loads(json.dumps(d))
env_of(r).pop(F, None)
print("CMP-REST-CANON %s" % canon(r))
b = os.path.join(k, "compose.json")
if os.path.exists(b):
    try:
        braw = open(b, "rb").read()
        bd = json.loads(braw.decode("utf-8"))
        print("CMP-BACKUP-RAW-SHA %s" % hashlib.sha256(braw).hexdigest())
        print("CMP-BACKUP-CANON %s" % canon(bd))
        print("CMP-BACKUP-PANEL %d" % (1 if P in env_of(bd) else 0))
        print("CMP-BACKUP-FONTDIR %d" % (1 if F in env_of(bd) else 0))
    except Exception as x:
        print("CMP-BACKUP-CANON unreadable %s" % type(x).__name__)
else:
    print("CMP-BACKUP none")
' "$C" "$K"
"""
JF_BODY = r"""printf 'BOOT-ID %s\n' "$(cat /proc/sys/kernel/random/boot_id 2>&1)"
printf 'BOOT-SHA %s\n' "$(sha256sum "$B" 2>&1 | cut -d ' ' -f 1)"
printf 'BOOT-MODE %s\n' "$(stat -c '%a %U' "$B" 2>&1)"
printf 'ENV-MODE %s\n' "$(stat -c '%a %U' "$E" 2>&1)"
printf 'CMP-MODE %s\n' "$(stat -c '%a %U' "$C" 2>&1)"
for k in SUITE_IMAGE_BLOB SUITE_IMAGE_SHA256 SUITE_SERVER_IMAGE SUITE_SECRET_NAMES; do
  printf 'KEYN %s %s\n' "$k" "$(grep -c "^$k=" "$E")"
  grep "^$k=" "$E" | head -n 1 | sed 's/^/KEY /'
done
printf 'ENV-LINES %s\n' "$(grep -c '' "$E")"
printf 'ENV-REST-SHA %s\n' "$(grep -v -E '^(SUITE_IMAGE_BLOB|SUITE_IMAGE_SHA256|SUITE_SERVER_IMAGE|SUITE_SECRET_NAMES)=' "$E" | sha256sum | cut -d ' ' -f 1)"
printf 'ENV-RAW-SHA %s\n' "$(sha256sum "$E" 2>&1 | cut -d ' ' -f 1)"
if [ -e "$K" ]; then ls -ln "$K" | sed 's/^/BACKUP /'; else printf 'BACKUPS none\n'; fi
if [ -e "$D" ]; then
  printf 'FNT-DIR %s\n' "$(stat -c '%a' "$D" 2>&1)"
  printf 'FNT-N %s\n' "$(ls -A "$D" | grep -c '')"
  for f in HPFormaDJROffice-Regular.ttf HPFormaDJROffice-Bold.ttf; do
    printf 'FNT %s %s %s\n' "$f" "$(stat -c '%a %s' "$D/$f" 2>&1)" "$(sha256sum "$D/$f" 2>&1 | cut -d ' ' -f 1)"
  done
else
  printf 'FNT-DIR none\n'
fi
""" + JC_BODY
FILES = """B=/usr/local/sbin/datasec-suite-boot
E=/etc/datasec-suite/boot.env
C=/etc/datasec-suite/compose.json
K=/var/lib/datasec-suite/backups/x441
D=/var/lib/datasec-suite/server/fonts
I=/var/lib/datasec-suite/incoming/x441-fonts
"""
S_JF = "# x441 jf (read: the boot script's sha256, the four keys, the rest of the env and the whole env by sha256 only, the x441 backups, the font folder by mode, size and sha256, compose.json by names and canonical sha256)\n" + FILES + JF_BODY
S_J1 = ("# x237 j1 (read: the boot unit's journal of this boot)\n"
        "printf 'BOOT-ID %s\\n' \"$(cat /proc/sys/kernel/random/boot_id 2>&1)\"\n"
        "journalctl -u datasec-suite-boot.service -b 0 -o cat --no-pager 2>&1 | tail -n 60\n")
S_J5 = ("# x237 j5 (read: the containers and the images)\n"
        "docker ps -a --format 'CTR {{.Names}} {{.State}} {{.Image}}' 2>&1\n"
        "docker image ls --format 'IMG {{.Repository}}:{{.Tag}}' 2>&1\n")
S_JZ = r"""# x237 jz (read: azbridge's start against its configuration file's clock)
U=azbridge.service
C="$(grep '^SUITE_AZBRIDGE_CONFIG_PATH=' /etc/datasec-suite/boot.env | cut -d = -f 2)"
printf 'AZB-ACTIVE %s\n' "$(systemctl is-active $U 2>&1)"
printf 'AZB-PID %s\n' "$(systemctl show -p MainPID --value $U 2>&1)"
T="$(systemctl show -p ActiveEnterTimestamp --value $U 2>&1)"
printf 'AZB-STARTED %s\n' "$T"
printf 'AZB-STARTED-EPOCH %s\n' "$(date -d "$T" +%s 2>&1)"
printf 'CONF-EPOCH %s\n' "$(stat -c %Y "$C" 2>&1)"
"""
# kit X233's js body (srun2558.py JS_BODY, sha256 cb412d68...) with ONE branch added by drafter B2660T: the name
# entra/client-secret is printed whole (D5: storecheck must see it); every other rule of X233's body is unchanged.
JS_BODY = r"""python3 -I -c '
import hashlib, json, os, re, sys
q, c = sys.argv[1], sys.argv[2]
try:
    env = json.load(open(c))["services"]["server"]["environment"]
except Exception:
    env = {}
ser = env.get("Suite__Devices__0__Serial") or ""
want = "oxpd1/callback-hashes/" + hashlib.sha256(ser.encode("utf-8")).hexdigest()
if not os.path.isdir(q):
    print("RECORDS absent")
    sys.exit(0)
files = sorted(f for f in os.listdir(q) if f.endswith(".record"))
print("RECORDS %d" % len(files))
w = hashlib.sha256()
for f in files:
    w.update(f.encode("utf-8") + b"\0" + hashlib.sha256(open(os.path.join(q, f), "rb").read()).digest())
print("RECORDS-SHA %s" % w.hexdigest())
ns = []
for f in files:
    try:
        n = json.load(open(os.path.join(q, f)))["name"]
    except Exception:
        print("RECORD-NAME <unreadable>")
        ns.append("<unreadable>")
        continue
    ns.append(n)
    if n.startswith("oxpd1/callback-hashes/"):
        print("RECORD-NAME oxpd1/callback-hashes/<64 hex, not printed> SERIAL-HASH-MATCH %s" % ("yes" if (ser and n == want) else "no"))
    elif n.startswith("oxpd1/admin/") or n == "entra/client-secret":
        print("RECORD-NAME " + n)
    elif n.startswith("sessions/"):
        print("RECORD-NAME sessions/<32 hex, not printed> ID-SHAPE %s" % ("yes" if re.fullmatch("[0-9a-f]{32}", n[9:]) else "no"))
    else:
        print("RECORD-NAME <another name, not printed> PREFIX %s" % next((p for p in ("universalprint/auto-release/", "oxpd1/panel-key-hashes/", "oxpd2/solution-refresh/", "oxpd2/callback-hash/", "uprint/") if n.startswith(p)), "other"))
print("RECORDS-NAMES-SHA %s" % hashlib.sha256("\n".join(sorted(ns)).encode("utf-8")).hexdigest())
' "$Q" "$C"
"""
JS_DIGEST = 'w = hashlib.sha256()\nfor f in files:\n    w.update(f.encode("utf-8") + b"\\0" + hashlib.sha256(open(os.path.join(q, f), "rb").read()).digest())\nprint("RECORDS-SHA %s" % w.hexdigest())\n'
JS_FILES = """C=/etc/datasec-suite/compose.json
Q=/var/lib/datasec-suite/server/secrets/server/records
"""
S_JS = ("# x237 js (read: the server store's record NAMES only; a callback-hash name by its match with the device entry, never its hex)\n"
        + JS_FILES + JS_BODY)
T_JH = r"""# x237 jh (read: GET /health by the server's name on this VM, under the mock root)
umask 077
F="$(mktemp /run/x237-root.XXXXXX)" || { printf 'HEALTH-RC mktemp\n'; exit 1; }
printf '%s\n' '@ROOT_PEM@' > "$F"
O="$(curl -sS --max-time 10 --cacert "$F" --resolve printsuite.mock.datasec-rd.com:443:127.0.0.1 https://printsuite.mock.datasec-rd.com/health 2>&1)"
R=$?
printf 'HEALTH-RC %s\n' "$R"
printf 'HEALTH-BODY %s\n' "$O"
printf 'ROOT-FILE %s (on /run, a memory file system: gone at the next boot)\n' "$F"
"""
T_JP = r"""# x441 jp (read: the six page reads of x440's jp, then GET /panel/assets/panel.css (its HP Forma count) and the two font routes (status, type, size and the sha256 of the bytes; never the bytes), each twice: once for the status, once for the count or hash; and before that, as x440: GET /panel/entry, GET /panel/apps with no session and GET /oxpd1/signin, GET /panel/hub/phone/state with no cookie, then POST /panel/entry and POST /panel/entry/phone each with an EMPTY urlencoded form (no token, no device: each route's own 400 SignInAgain; nothing is started), by the server's name on this VM, under the mock root; no header but Host, on /oxpd1/signin the printer's own OXPd.AuthenticationContextId, on the two POSTs the form's Content-Type; status, type, size and the page's text yes/no only, NEVER the body; for a redirect the Location's scheme, host and path ONLY, NEVER its query or fragment)
umask 077
F="$(mktemp /run/x237-root.XXXXXX)" || { printf 'JP-RC mktemp\n'; exit 1; }
printf '%s\n' '@ROOT_PEM@' > "$F"
S='@START@'
G='@AGAIN@'
for q in 'GET /panel/entry' 'GET /panel/apps' 'GET /oxpd1/signin' 'POST /panel/entry' 'POST /panel/entry/phone' 'GET /panel/hub/phone/state'; do
  m="${q%% *}"
  p="${q#* }"
  if [ "$m" = POST ] || [ "$p" = /panel/apps ]; then T="$G"; else T="$S"; fi
  if [ "$m" = POST ]; then set -- -H 'Content-Type: application/x-www-form-urlencoded' --data-binary ''; k="post:$p"
  elif [ "$p" = /oxpd1/signin ]; then set -- -H 'OXPd.AuthenticationContextId: @CTX@'; k="$p"
  else set --; k="$p"; fi
  O="$(curl -sS --max-time 10 --cacert "$F" --resolve printsuite.mock.datasec-rd.com:443:127.0.0.1 -H 'User-Agent:' -H 'Accept:' "$@" -w '\nJP-SPLIT %{http_code}|%{content_type}|%{size_download}|%{redirect_url}' "https://printsuite.mock.datasec-rd.com$p" 2>/dev/null)"
  R=$?
  W="${O##*JP-SPLIT }"
  D="${O%JP-SPLIT *}"
  C="${W%%|*}"
  X="${W#*|}"
  Y="${X%%|*}"
  X="${X#*|}"
  Z="${X%%|*}"
  L="${X#*|}"
  N="$(printf '%s' "$D" | grep -c -F "$T")"
  if [ "$N" = 1 ]; then V=yes; else V="no ($N)"; fi
  printf 'JP %s rc %s | http %s | type %s | size %s | text %s\n' "$k" "$R" "$C" "$Y" "$Z" "$V"
  if [ -n "$L" ]; then
    L="${L%%\?*}"
    L="${L%%#*}"
    S2="${L%%://*}"
    A="${L#*://}"
    M="${A%%/*}"
    case "$A" in */*) P="/${A#*/}" ;; *) P=/ ;; esac
    printf 'JP-LOC %s scheme %s | host %s | path %s\n' "$k" "$S2" "$M" "$P"
  fi
done
for p in /panel/assets/panel.css /panel/assets/forma-regular.ttf /panel/assets/forma-bold.ttf; do
  W="$(curl -sS --max-time 30 --cacert "$F" --resolve printsuite.mock.datasec-rd.com:443:127.0.0.1 -H 'User-Agent:' -H 'Accept:' -o /dev/null -w '%{http_code}|%{content_type}|%{size_download}' "https://printsuite.mock.datasec-rd.com$p" 2>&1)"
  R=$?
  C="${W%%|*}"
  X="${W#*|}"
  Y="${X%%|*}"
  Z="${X#*|}"
  if [ "$p" = /panel/assets/panel.css ]; then
    V="forma $(curl -sS --max-time 30 --cacert "$F" --resolve printsuite.mock.datasec-rd.com:443:127.0.0.1 -H 'User-Agent:' -H 'Accept:' "https://printsuite.mock.datasec-rd.com$p" | grep -o -F 'HP Forma DJR Office' | grep -c '')"
  else
    V="sha256 $(curl -sS --max-time 30 --cacert "$F" --resolve printsuite.mock.datasec-rd.com:443:127.0.0.1 -H 'User-Agent:' -H 'Accept:' "https://printsuite.mock.datasec-rd.com$p" | sha256sum | cut -d ' ' -f 1)"
  fi
  printf 'FONT %s rc %s | http %s | type %s | size %s | %s\n' "$p" "$R" "$C" "$Y" "$Z" "$V"
done
printf 'ROOT-FILE %s (on /run, a memory file system: gone at the next boot)\n' "$F"
"""
FNT_SRC = r"""# x441 fnt (THE font write: the VM fetches the two font blobs by its OWN identity, as boot.sh fetches the image (instance metadata token for storage, the bearer header on curl's standard input, never an argument), checks each sha256 against its pin and places both, mode 0444, in the font folder; refused if that folder exists; the token is never printed; nothing else is written)
set -u
umask 022
""" + FILES + r"""no() { printf 'FNT-FAIL %s\n' "$1"; exit 1; }
h() { sha256sum "$1" | cut -d ' ' -f 1; }
[ "$(h "$B")" = '@BOOT_PIN@' ] || no 'step 1: the boot script is not BOOT_PIN'
grep -q -x -F 'SUITE_SERVER_IMAGE=@OLD_IMAGE@' "$E" || no 'step 1: the boot env does not hold the image X440 deployed'
[ ! -e "$D" ] || no 'step 1: the font folder exists (this script runs once)'
[ ! -e "$I" ] || no 'step 1: the download folder exists (this script runs once)'
U="$(grep '^SUITE_BLOB_ENDPOINT=' "$E" | cut -d = -f 2-)"
case "$U" in https://*) ;; *) no 'step 1: SUITE_BLOB_ENDPOINT is not https' ;; esac
A="$(grep '^SUITE_APP_UID=' "$E" | cut -d = -f 2)"
case "$A" in '' | *[!0-9]*) no 'step 1: SUITE_APP_UID is not a number' ;; esac
T="$(curl --fail --silent --show-error --max-time 10 --noproxy '*' -H 'Metadata: true' 'http://169.254.169.254/metadata/identity/oauth2/token?api-version=2018-02-01&resource=https%3A%2F%2Fstorage.azure.com%2F' | python3 -I -c 'import json, sys
sys.stdout.write(json.load(sys.stdin)["access_token"])')" || no 'step 2: no storage token from the instance metadata service'
case "$T" in '' | *[!A-Za-z0-9._-]*) no 'step 2: the token is not of the expected characters (never printed)' ;; esac
mkdir -m 0700 "$I" || no 'step 2: mkdir the download folder'
for fs in 'HPFormaDJROffice-Regular.ttf @REG_SHA@' 'HPFormaDJROffice-Bold.ttf @BOLD_SHA@'; do
  f="${fs% *}"
  s="${fs#* }"
  c="$(printf 'header = "Authorization: Bearer %s"\n' "$T" | curl --config - --fail --silent --show-error --proto =https --max-time 120 -H 'x-ms-version: 2021-08-06' -o "$I/$f" -w '%{http_code}' "$U/images/fonts-x441/$f")" || no "step 3: the download of $f failed (HTTP ${c:-none})"
  [ "$(h "$I/$f")" = "$s" ] || no "step 3: $f is not its pinned sha256 (the folder is not made)"
done
mkdir -m 0755 "$D" || no 'step 4: mkdir the font folder'
for f in HPFormaDJROffice-Regular.ttf HPFormaDJROffice-Bold.ttf; do
  cp "$I/$f" "$D/$f" || no "step 4: copy $f"
  chmod 0444 "$D/$f" || no "step 4: chmod $f"
  chown "$A:$A" "$D/$f" || no "step 4: chown $f"
  cmp -s "$I/$f" "$D/$f" || no "step 4: $f differs from its download"
done
chown "$A:$A" "$D" || no 'step 4: chown the font folder'
printf 'FNT-OK\n'
""" + JF_BODY
T_FNT = FNT_SRC.replace("@OLD_IMAGE@", OLD["SUITE_SERVER_IMAGE"])  # the two font pins are filled at render, from FONTS
# the compose write: vm2717.py's CMP_SRC (sha256 789d9091..., kit X307's cmp, ran once on Azure) re-pointed: the member is
# the font folder (fixed in the text, no argument), the backup folder x441 is made here (no upd before it), the font
# folder must hold both faces on their pins, and the environment must hold X307's 17 members
CMP_SRC = r"""# x441 cmp (THE compose write: back up compose.json, then add EXACTLY ONE member, Suite__Panel__FontDirectory = the font folder, to services.server.environment by a program; never a sed, never a replace of the file; re-pointed from vm2717.py's x307 cmp)
set -u
umask 077
""" + FILES + r"""no() { printf 'CMP-FAIL %s\n' "$1"; exit 1; }
h() { sha256sum "$1" | cut -d ' ' -f 1; }
[ "$(h "$B")" = '@BOOT_PIN@' ] || no 'step 1: the boot script is not BOOT_PIN'
grep -q -x -F 'SUITE_SERVER_IMAGE=@OLD_IMAGE@' "$E" || no 'step 1: the boot env does not hold the image X440 deployed'
for fs in 'HPFormaDJROffice-Regular.ttf @REG_SHA@' 'HPFormaDJROffice-Bold.ttf @BOLD_SHA@'; do
  f="${fs% *}"
  [ -f "$D/$f" ] && [ "$(h "$D/$f")" = "${fs#* }" ] || no "step 1: $f is not in the font folder on its pin (fnt first)"
done
[ ! -e "$K" ] || no 'step 1: the backup folder x441 exists (this script runs once)'
[ ! -e "$C.x441new" ] || no 'step 1: a .x441new file exists'
[ -f "$C" ] && [ ! -L "$C" ] || no 'step 1: compose.json is not a plain file'
[ "$(h "$C")" = '@BEFORE_CMP@' ] || no 'step 1: compose.json is not the file jf read'
mkdir -m 0700 "$K" || no 'step 2: mkdir'
cp -p "$C" "$K/compose.json" || no 'step 2: copy compose.json'
chmod 0600 "$K/compose.json" || no 'step 2: chmod'
chown root:root "$K" "$K/compose.json" || no 'step 2: chown'
cmp -s "$C" "$K/compose.json" || no 'step 2: the backup differs from its file'
python3 -I -c '
import json, os, sys
c, n = sys.argv[1], sys.argv[2]
add = (("Suite__Panel__FontDirectory", "/var/lib/datasec-suite/server/fonts"),)
d = json.loads(open(c, "rb").read().decode("utf-8"))
e = d["services"]["server"]["environment"]
if not isinstance(e, dict):
    print("CMP-FAIL step 3: the environment is not a mapping")
    sys.exit(1)
for k, v in add:
    if k in e:
        print("CMP-FAIL step 3: %s already exists (refused)" % k)
        sys.exit(1)
if "Suite__Devices__0__Serial" not in e:
    print("CMP-FAIL step 3: Suite__Devices__0__Serial is absent (refused)")
    sys.exit(1)
if len(e) != 17:
    print("CMP-FAIL step 3: the environment holds %d members, not 17 (refused)" % len(e))
    sys.exit(1)
for k, v in add:
    e[k] = v
st = os.stat(c)
fd = os.open(n, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
with os.fdopen(fd, "w", encoding="utf-8") as f:
    f.write(json.dumps(d, indent=2, ensure_ascii=True) + "\n")
os.chmod(n, st.st_mode & 0o7777)
os.chown(n, st.st_uid, st.st_gid)
' "$C" "$C.x441new" || no 'step 3: the program refused or failed (the file is unchanged)'
python3 -I -c '
import json, sys
cd = lambda d: json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
o = json.loads(open(sys.argv[1], "rb").read().decode("utf-8"))
n = json.loads(open(sys.argv[2], "rb").read().decode("utf-8"))
e = n["services"]["server"]["environment"]
ok = e.get("Suite__Panel__FontDirectory") == "/var/lib/datasec-suite/server/fonts"
e.pop("Suite__Panel__FontDirectory", None)
sys.exit(0 if ok and cd(o) == cd(n) else 1)
' "$K/compose.json" "$C.x441new" || no 'step 3: the new file is not the old one plus exactly the one member (the file is unchanged)'
mv -f "$C.x441new" "$C" || no 'step 4: move compose.json'
printf 'CMP-OK\n'
""" + JF_BODY
T_CMP = CMP_SRC.replace("@OLD_IMAGE@", OLD["SUITE_SERVER_IMAGE"])  # the two font pins are filled at render, from FONTS
BACK_SRC = r"""# x441 back (THE way back in MODE ON, THE write of MODE OFF: compose.json put back from the x441 backup, only when the live file is that backup plus exactly the one font member; the mode and owner of the live file kept; nothing else is written)
set -u
umask 077
""" + FILES + r"""no() { printf 'BACK-FAIL %s\n' "$1"; exit 1; }
h() { sha256sum "$1" | cut -d ' ' -f 1; }
[ "$(h "$B")" = '@BOOT_PIN@' ] || no 'step 1: the boot script is not BOOT_PIN'
grep -q -x -F 'SUITE_SERVER_IMAGE=@OLD_IMAGE@' "$E" || no 'step 1: the boot env does not hold the image X440 deployed'
[ -f "$K/compose.json" ] && [ ! -L "$K/compose.json" ] || no 'step 1: the backup is not there'
[ "$(h "$K/compose.json")" = '@BACKUP_RAW@' ] || no 'step 1: the backup is not the file the precheck read'
[ -f "$C" ] && [ ! -L "$C" ] || no 'step 1: compose.json is not a plain file'
[ ! -e "$C.x441new" ] || no 'step 1: a .x441new file exists'
python3 -I -c '
import json, sys
cd = lambda d: json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
n = json.loads(open(sys.argv[1], "rb").read().decode("utf-8"))
o = json.loads(open(sys.argv[2], "rb").read().decode("utf-8"))
e = n["services"]["server"]["environment"]
ok = e.get("Suite__Panel__FontDirectory") == "/var/lib/datasec-suite/server/fonts" and "Suite__Panel__FontDirectory" not in o["services"]["server"]["environment"]
e.pop("Suite__Panel__FontDirectory", None)
sys.exit(0 if ok and cd(o) == cd(n) else 1)
' "$C" "$K/compose.json" || no 'step 1: the live compose.json is not the backup plus exactly the one font member (refused)'
python3 -I -c '
import os, sys
c, b, n = sys.argv[1], sys.argv[2], sys.argv[3]
st = os.stat(c)
data = open(b, "rb").read()
fd = os.open(n, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
with os.fdopen(fd, "wb") as f:
    f.write(data)
os.chmod(n, st.st_mode & 0o7777)
os.chown(n, st.st_uid, st.st_gid)
' "$C" "$K/compose.json" "$C.x441new" || no 'step 2: copy the backup'
cmp -s "$K/compose.json" "$C.x441new" || no 'step 2: the copy differs from the backup'
mv -f "$C.x441new" "$C" || no 'step 3: move compose.json'
printf 'BACK-OK\n'
""" + JF_BODY
T_BACK = BACK_SRC.replace("@OLD_IMAGE@", OLD["SUITE_SERVER_IMAGE"])
READ_SCRIPTS = {"jf": S_JF, "j1": S_J1, "j5": S_J5, "jz": S_JZ, "js": S_JS}
WRITE_TEMPLATES = {"fnt": "fnt-template", "cmp": "cmp-template", "back": "back-template"}
PINS = {  # literal pins, written by drafter B2717T from this file's own text; --selftest and list check each
    "jf": "e4575e098f095d8b9af3c6b586075b2bbe39946a815f39bdd45e69ec5c8fddc2",
    "j1": "2b0133a92b292ea97a5ec762ccc638e4d45d5a1e4e9186b117af2ced59743d31",
    "j5": "105701f871210b2605db38af3576a8c7d39ed06d02bc31bca084a927e0058917",
    "jz": "709872aeeb7b7077dedcd85e738e06cd3c45c20c8b45a7a847a399322509c816",
    "js": "c0854b2cbcf00034f4e74874e4440f069ad9669ce97639a7c4977e04ee238372",
    "jh-template": "a68d6e5a01fd0326ca5fed7f5ce017e242f8b59cc41fe00337e1fbfea9753743",
    "jp-template": "0825d3b7b68e39e12b2e0683977a3573853952346e9d3be9956a3bcb47f06ae7",
    "fnt-template": "11e89d463d09890e14e3c59829820f1213e89655e4acb7ca3eda80a3d6268481",
    "cmp-template": "7321d8029cd04827fbb04a373e7e4db443e1db92c0bc4981068dbabd77d835c9",
    "back-template": "2ce18976af094431536118e32ee3c1fede456a21d3c5e8ce8fd60b2c401b4839",
}
JS_BODY_PIN = "b1e66cd2f64a3a791b95a3e0137db64b8fb5bb15489cdfb59c310da7c1a1439c"  # B3000: vm2995's JS_BODY plus the name list, the sessions branch, the PREFIX branch and RECORDS-NAMES-SHA
JS_BODY_2995 = "77dd602230af3030826b274dd5d1e92d349048e25cd19f686c74509b81fc620a"  # vm2995's JS_BODY (X233's plus the entra/client-secret branch)
JS_B3000_EDITS = [('import hashlib, json, os, sys\nq, c = sys.argv[1], sys.argv[2]\n', 'import hashlib, json, os, re, sys\nq, c = sys.argv[1], sys.argv[2]\n'), ('print("RECORDS-SHA %s" % w.hexdigest())\nfor f in files:\n', 'print("RECORDS-SHA %s" % w.hexdigest())\nns = []\nfor f in files:\n'), ('        print("RECORD-NAME <unreadable>")\n        continue\n', '        print("RECORD-NAME <unreadable>")\n        ns.append("<unreadable>")\n        continue\n    ns.append(n)\n'), ('    else:\n        print("RECORD-NAME <another name, not printed>")\n', '    elif n.startswith("sessions/"):\n        print("RECORD-NAME sessions/<32 hex, not printed> ID-SHAPE %s" % ("yes" if re.fullmatch("[0-9a-f]{32}", n[9:]) else "no"))\n    else:\n        print("RECORD-NAME <another name, not printed> PREFIX %s" % next((p for p in ("universalprint/auto-release/", "oxpd1/panel-key-hashes/", "oxpd2/solution-refresh/", "oxpd2/callback-hash/", "uprint/") if n.startswith(p)), "other"))\nprint("RECORDS-NAMES-SHA %s" % hashlib.sha256("\\n".join(sorted(ns)).encode("utf-8")).hexdigest())\n')]
JS_BODY_X233 = "cb412d688dc3c4f483859839d926ffab8955f7d92280cc6c32bf1e8b5cf40e5b"  # srun2558.py's, for the record


def sha(s):
    return hashlib.sha256(s.encode() if isinstance(s, str) else s).hexdigest()


def pem_ok(pem):
    p = pem.strip("\n")
    if p.count("-----BEGIN CERTIFICATE-----") != 1 or p.count("-----END CERTIFICATE-----") != 1 or not p.startswith("-----BEGIN CERTIFICATE-----"):
        return None, "the root PEM is not exactly one certificate"
    if re.search(r"(?i)private|key-----", p) or not re.fullmatch(r"[A-Za-z0-9+/=\n -]+", p):
        return None, "the root PEM holds a key marker or a character outside PEM"
    return p, "ok"


def render_jh(pem, template=T_JH):
    """The jh script: its template on its pin, the mock root's PEM text (one certificate, no key) filled in."""
    if sha(template) != PINS["jh-template"]:
        return None, "the jh template is not its pin %s..." % PINS["jh-template"][:12]
    p, why = pem_ok(pem)
    if p is None:
        return None, why
    return template.replace("@ROOT_PEM@", p), "ok"


def render_jp(pem, template=T_JP):
    """The jp script: its template on its pin, the PEM and the synthetic context id filled in."""
    if sha(template) != PINS["jp-template"]:
        return None, "the jp template is not its pin %s..." % PINS["jp-template"][:12]
    p, why = pem_ok(pem)
    if p is None:
        return None, why
    if not re.fullmatch(r"x237[0-9]{28}", CTX_ID):
        return None, "the context id is not x237 and 28 digits"
    return template.replace("@ROOT_PEM@", p).replace("@CTX@", CTX_ID).replace("@START@", START_TEXT).replace("@AGAIN@", AGAIN_TEXT), "ok"


def fills_bad(f, boot_pin):
    """The fill every write script shares (the boot pin): None when good, else the reason."""
    if not re.fullmatch(r"[0-9a-f]{64}", boot_pin or ""):
        return "BOOT_PIN is not 64 hex"
    return None


def render_fnt(f, template=T_FNT, boot_pin=BOOT_PIN):
    """THE font write: the template on its pin (X440's image is in its text), the two font sha256 pins filled in."""
    if sha(template) != PINS["fnt-template"]:
        return None, "the fnt template is not its pin %s..." % PINS["fnt-template"][:12]
    why = fills_bad(f, boot_pin)
    if why:
        return None, why
    if template.count("@REG_SHA@") != 1 or template.count("@BOLD_SHA@") != 1 or template.count("/images/fonts-x441/$f") != 1:
        return None, "the fnt template does not carry each font's pin slot once and the x441 blob folder once"
    s = template.replace("@BOOT_PIN@", boot_pin).replace("@REG_SHA@", FONTS[0][2]).replace("@BOLD_SHA@", FONTS[1][2])
    if re.search(r"@[A-Z_]+@", s):
        return None, "a placeholder is left in the script"
    return s, "ok"


def render_cmp(f, template=T_CMP, boot_pin=BOOT_PIN):
    """THE compose write: the template on its pin (the one member's NAME and VALUE are in its text), the raw sha256 of
    compose.json as jf read it before any write (precheck) filled in: the file the script will edit, or it refuses on
    the VM."""
    if sha(template) != PINS["cmp-template"]:
        return None, "the cmp template is not its pin %s..." % PINS["cmp-template"][:12]
    why = fills_bad(f, boot_pin)
    if why:
        return None, why
    if not re.fullmatch(r"[0-9a-f]{64}", f.get("before_cmp") or ""):
        return None, "compose.json's before sha256 is not 64 hex (precheck first)"
    if template.count('add = (("' + FONT_KEY + '", "' + FONT_DIR + '"),)\n') != 1 or template.count("add = (") != 1 or "Suite__Entra__" in template:
        return None, "the cmp template does not add exactly the one pinned member"
    if template.count("@REG_SHA@") != 1 or template.count("@BOLD_SHA@") != 1:
        return None, "the cmp template does not carry each font's pin slot once"
    s = (template.replace("@BOOT_PIN@", boot_pin).replace("@BEFORE_CMP@", f["before_cmp"])
         .replace("@REG_SHA@", FONTS[0][2]).replace("@BOLD_SHA@", FONTS[1][2]))
    if re.search(r"@[A-Z_]+@", s):
        return None, "a placeholder is left in the script"
    return s, "ok"


def render_back(f, template=T_BACK, boot_pin=BOOT_PIN):
    """THE compose way back: the template on its pin, the backup's raw sha256 (MODE ON: compose.json as jf read it
    before cmp; MODE OFF: the backup as jf read it before back) filled in."""
    if sha(template) != PINS["back-template"]:
        return None, "the back template is not its pin %s..." % PINS["back-template"][:12]
    why = fills_bad(f, boot_pin)
    if why:
        return None, why
    if not re.fullmatch(r"[0-9a-f]{64}", f.get("backup_raw") or ""):
        return None, "the backup's sha256 is not 64 hex (precheck first)"
    s = template.replace("@BOOT_PIN@", boot_pin).replace("@BACKUP_RAW@", f["backup_raw"])
    if re.search(r"@[A-Z_]+@", s):
        return None, "a placeholder is left in the script"
    return s, "ok"


RENDER = {"fnt": render_fnt, "cmp": render_cmp, "back": render_back}
TEMPLATE_OF = {"fnt": T_FNT, "cmp": T_CMP, "back": T_BACK}


# ---------- the closed entry list ----------

def R(*a):
    return {"kind": "read", "args": list(a)}


def RCX(jid, kind="read"):
    return {"kind": kind, "script": jid, "args": ["vm", "run-command", "invoke", *G, *VM, "--command-id", "RunShellScript",
                                                  "--scripts", "@SCRIPT@", *S, "--output", "json"]}


def NO(why):
    return {"kind": "refused", "args": [], "why": why}


ENTRIES = {"agent": {
    "account-show": R("account", "show", "--output", "json"),
    "roles-rg": R("role", "assignment", "list", *G, "--include-inherited", "--fill-principal-name", "false", *S, "--output", "json"),
    "outside": {"kind": "probe", "args": ["group", "create", "--name", "oxpd2-boundary-probe-x237", "--location", "australiaeast", *S, "--output", "json"],
                "cost": 0.0, "undo": "(none: the probe must be refused; if it was made, the kit STOPS and Tuesday decides)", "board": ""},
    "vm-iv": R("vm", "get-instance-view", *G, *VM, "--query", "instanceView.statuses[].code", *S, "--output", "json"),
    "blob-list": R("storage", "blob", "list", "--auth-mode", "login", "--account-name", SA, "--container-name", CONTAINER,
                   "--query", "[].{n:name,s:properties.contentLength}", *S, "--output", "json"),
    "hyco-show": R("resource", "show", "--ids", HCID, "--api-version", "2021-11-01", *S, "--output", "json"),
    "jf": RCX("jf"), "j1": RCX("j1"), "j5": RCX("j5"), "jz": RCX("jz"), "jh": RCX("jh"), "js": RCX("js"), "jp": RCX("jp"),
    # up-font: ONE entry, TWO uploads in one call (the regular face saved under the label, the bold face under <label>-bold),
    # each --overwrite false, each file checked against its pin before anything is sent; the bold one only after the
    # regular one answered rc 0
    "up-font": {"kind": "write", "args": ["storage", "blob", "upload", "--auth-mode", "login", "--account-name", SA, "--container-name",
                                          CONTAINER, "--name", "@FONTBLOB@", "--file", "@FONTFILE@", "--overwrite", "false", "--no-progress", *S, "--output", "json"],
                "cost": 0.0,
                "undo": "the two font blobs stay (inert while the member is absent; soft delete is Tuesday's word only; NOT run by this kit)",
                "board": "OXPd mock client: two blobs images/fonts-x441/HPFormaDJROffice-Regular.ttf (118868 B) and images/fonts-x441/HPFormaDJROffice-Bold.ttf (117536 B) uploaded by the agent login (new names, no overwrite); about A$0.00/month ESTIMATE"},
    "fnt": dict(RCX("fnt", kind="write"), cost=0.0,
                undo="the font folder /var/lib/datasec-suite/server/fonts stays (inert while the member is absent; NOT removed by this kit)",
                board="OXPd mock client: the server VM fetched the two font blobs by its own identity into /var/lib/datasec-suite/server/fonts (mode 0444), one run-command; A$0"),
    "cmp": dict(RCX("cmp", kind="write"), cost=0.0,
                undo="MODE OFF (lane b2997a-x441-off): back (compose.json from /var/lib/datasec-suite/backups/x441) and restart-back; in MODE ON the same two entries are the way back, run only on the kit's condition",
                board="OXPd mock client: the server VM's compose.json gained ONE member, " + FONT_KEY + "=" + FONT_DIR + ", by one run-command (backup on the VM in /var/lib/datasec-suite/backups/x441); A$0"),
    "restart": {"kind": "write", "args": ["vm", "restart", *G, *VM, *S, "--output", "json"], "cost": 0.0,
                "undo": "(none: a restart)", "board": "OXPd mock client: " + VMNAME + " restarted once, to serve the panel in HP Forma (image " + OLD["SUITE_SERVER_IMAGE"] + " kept); A$0"},
    "back": dict(RCX("back", kind="write"), cost=0.0, undo="(none: the way back itself; the x441 backup stays)",
                 board="OXPd mock client: the server VM's compose.json put back from the x441 backup (the font member gone: the printer's own font); A$0"),
    "restart-back": {"kind": "write", "args": ["vm", "restart", *G, *VM, *S, "--output", "json"], "cost": 0.0,
                     "undo": "(none: a restart)", "board": "OXPd mock client: " + VMNAME + " restarted to serve the panel in the printer's own font again (image " + OLD["SUITE_SERVER_IMAGE"] + " kept); A$0"},
    "up-img": NO("no image upload in this kit: the VM keeps X440's image " + OLD["SUITE_SERVER_IMAGE"]),
    "upd": NO("no boot-env write in this kit: the boot env is kept byte-equal (a boot.env key outside boot.sh's 14 fails the boot)"),
    "sput-entra": NO("no store import in this kit: kit X237 imported entra/client-secret; the store's records are read, never written"),
    "dns-a": NO("no DNS write in this kit (the A record printsuite is X226's and stays)"),
    "dns-remove": NO("never a delete; no DNS write"),
    "deploy": NO("no template deploy: the VM's custom data is not changed by this kit"),
    "vm-create": NO("no VM create or re-create"), "vm-delete": NO("never a delete"),
    "blob-delete": NO("never a delete; the font blobs and X440's blob stay"),
    "role-create": NO("no role write"), "kv-set": NO("no secret write"), "account-set": NO("never `account set`"),
    "restart-2": NO("one VM restart per lane; a second is Tuesday's next kit"),
    "up-img-2": NO("no image upload in this kit"), "upd-2": NO("no boot-env write in this kit"),
    "cmp-2": NO("one compose edit per lane; the undo is MODE OFF's back"),
    "up-font-2": NO("one font upload per lane (the blobs are never overwritten)"),
    "fnt-2": NO("one font placement per lane (the folder is never overwritten)"),
    "sput-entra-2": NO("no store import in this kit"),
    "kv-show": NO("never a vault read of a secret (the value goes vault -> boot staging -> secret-put on the VM, never through this tool)"),
    "secret-put": NO("no secret-put of any name in this kit"),
    "sput": NO("kit X233's admin-password import is not this kit's: no secret-put of another name"),
    "logout": {"kind": "logout", "args": ["logout"]},
    "acct-after": {"kind": "after", "args": ["account", "show", "--output", "json"]},
}}
REFUSED_NAMES = ("dns-a", "dns-remove", "deploy", "vm-create", "vm-delete", "blob-delete", "role-create", "kv-set", "account-set",
                 "restart-2", "up-img-2", "upd-2", "cmp-2", "sput-entra-2", "kv-show", "secret-put", "sput", "sput-entra", "up-img", "upd",
                 "up-font-2", "fnt-2")
WRITES = ("up-font", "fnt", "cmp", "restart", "back", "restart-back")
ON_WRITES = ("up-font", "fnt", "cmp", "restart")  # MODE ON only; back and restart-back are MODE ON's way back and MODE OFF's writes
PRE_PROOF = {"account-show", "roles-rg", "outside", "logout", "acct-after"}
RUN_KINDS = ("read", "write", "probe", "logout", "after")
# the command path (leading words) each kind may hold; anything else is refused before the gate
PATHS = {
    "read": [["account", "show"], ["role", "assignment", "list"], ["vm", "get-instance-view"], ["storage", "blob", "list"],
             ["resource", "show"], ["vm", "run-command", "invoke"]],
    "write": [["storage", "blob", "upload"], ["vm", "run-command", "invoke"], ["vm", "restart"]],
    "probe": [["group", "create"]], "logout": [["logout"]], "after": [["account", "show"]],
}
WRITE_PATH = {"up-font": ["storage", "blob", "upload"], "fnt": ["vm", "run-command", "invoke"], "cmp": ["vm", "run-command", "invoke"],
              "back": ["vm", "run-command", "invoke"], "restart": ["vm", "restart"], "restart-back": ["vm", "restart"]}
FORBID_WORDS = {"delete", "purge", "rest", "set", "get-access-token", "--debug", "--verbose", "keys", "regenerate", "deploy",
                "--no-wait", "--sas-token", "--account-key", "--connection-string", "generate-sas", "--password", "-p", "dns"}
FIXED_OPT = {"--resource-group": RG, "--subscription": SUB, "--account-name": SA, "--container-name": CONTAINER,
             "--auth-mode": "login", "--output": "json"}


def cmd_path(args):
    out = []
    for a in args:
        if a.startswith("-"):
            break
        out.append(a)
    return out


def args_ok(name, e, args=None):
    """The form of an entry's argv (after fills). Returns (ok, why)."""
    kind = e["kind"]
    args = e["args"] if args is None else args
    p = cmd_path(args)
    if p not in PATHS.get(kind, []):
        return False, "the command `az %s` is not one the kind %s may send" % (" ".join(p), kind)
    if kind == "write" and (name not in WRITES or p != WRITE_PATH[name]):
        return False, "only the named writes may be of kind write (%s)" % name
    if kind == "read" and name in WRITES:
        return False, "a write entry may not be of kind read"
    bad = [a for a in args if a in FORBID_WORDS]
    if bad:
        return False, "a forbidden word: " + ", ".join(bad)
    for i, a in enumerate(args):
        if a in FIXED_OPT and (i + 1 >= len(args) or args[i + 1] != FIXED_OPT[a]):
            return False, "%s is not %s" % (a, FIXED_OPT[a])
        if a == "--ids" and (i + 1 >= len(args) or not args[i + 1].lower().startswith(RG_PREFIX)):
            return False, "--ids outside the resource group"
        if a == "--name" and p[:1] == ["vm"] and args[i + 1] != VMNAME:
            return False, "--name is not the VM " + VMNAME
        if a in ("--scope", "--resource-group-name", "-g", "-n", "-z", "-s", "--ids-only"):
            return False, "the option %s is not used by this tool (its long form is checked)" % a
    if kind not in ("logout", "after", "probe") and p != ["account", "show"] and "--subscription" not in args:
        return False, "no --subscription"
    if kind == "probe" and (name != "outside" or "--name" not in args or args[args.index("--name") + 1] != "oxpd2-boundary-probe-x237"):
        return False, "the probe is not the boundary probe"
    if p[:2] != ["group", "create"] and p[:2] != ["account", "show"] and p != ["logout"] and "--resource-group" not in args \
            and "--ids" not in args and "--account-name" not in args:
        return False, "no resource group named"
    if "--overwrite" in args and args[args.index("--overwrite") + 1] != "false":
        return False, "--overwrite is not false"
    if name == "up-font":
        if args.count("--overwrite") != 1 or args.count("--name") != 1 or args.count("--file") != 1:
            return False, "the upload does not say --overwrite false, one --name and one --file"
        n, f_ = args[args.index("--name") + 1], args[args.index("--file") + 1]
        if n != "@FONTBLOB@" and n not in FONT_BLOBS:
            return False, "the blob name is not one of the two fonts-x441/ font blobs"
        if f_ != "@FONTFILE@" and os.path.basename(f_) != n.split("/", 1)[-1]:
            return False, "the file is not the font the blob is named for"
    if name in ("restart", "restart-back") and args != ["vm", "restart", *G, *VM, *S, "--output", "json"]:
        return False, "the restart is not the pinned restart"
    if p == ["vm", "run-command", "invoke"] and (args.count("--scripts") != 1 or "--resource-group" not in args or "--name" not in args):
        return False, "a run-command without the group, the VM or exactly one script"
    return True, "ok"


def mac_ok(ip):
    try:
        a = ipaddress.ip_address(ip)
    except ValueError:
        return False
    return a.version == 4 and any(a in ipaddress.ip_network(n) for n in ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16"))


def script_ok(name, e, sc, boot_pin=BOOT_PIN, fills=None, pem=None, templates=None):
    """A run-command script: a read is one of the pinned read scripts (or jh/jp rendered from its pinned template and
    the pinned root); a write is fnt, cmp or back rendered from its pinned template and the lane's fills."""
    tpl = dict(TEMPLATE_OF)
    tpl.update(templates or {})
    sid = e.get("script")
    if e["kind"] == "read":
        if sid in READ_SCRIPTS:
            return (True, "ok") if sha(sc) == PINS[sid] and sc == READ_SCRIPTS[sid] else (False, "the %s script is not its pin" % sid)
        if sid in ("jh", "jp"):
            want, why = (render_jh if sid == "jh" else render_jp)(pem or "")
            return (True, "ok") if want is not None and sc == want else (False, "the %s script is not the pinned template with the pinned root (%s)" % (sid, why))
        return False, "no read script %s" % sid
    if e["kind"] == "write" and name in RENDER and sid == name:
        want, why = RENDER[name](fills or {}, tpl[name], boot_pin)
        if want is None:
            return False, why
        return (True, "ok") if sc == want else (False, "the %s script is not the render of the pinned template" % name)
    return False, "a run-command script that is neither a pinned read nor one of the three pinned write scripts"


def entry_ok(name, e, args=None):
    if e["kind"] == "refused":
        return False, "refused"
    if e["kind"] not in RUN_KINDS:
        return False, "kind %s is not one this tool sends" % e["kind"]
    return args_ok(name, e, args)


# ---------- small helpers ----------

def check_lane(lane, real):
    """The lane: in a real run exactly LANE (MODE ON) or LANE_OFF (MODE OFF)."""
    if real:
        rp = os.path.realpath(lane)
        for l_ in (LANE, LANE_OFF):
            if rp == os.path.realpath(l_):
                return l_
        die(4, "REFUSED: the lane folder must be " + LANE + " (MODE ON) or " + LANE_OFF + " (MODE OFF): " + lane)
    return lane


def record(lane, name, d):
    dep.atomic_write(os.path.join(lane, "judged", name + ".json"), json.dumps(d, sort_keys=True) + "\n")


def load_rec(lane, name):
    try:
        return json.load(open(os.path.join(lane, "judged", name + ".json"), encoding="utf-8"))
    except (OSError, ValueError):
        return None


INPUTS = {"image": NEW_IMAGE, "blob": NEW_BLOB, "imgbytes": OLD_BYTES, "sha12": OLD_SHA12}


def load_inputs(lane):
    """No prep in this kit: the image is X440's, kept; the values are this tool's constants."""
    return dict(INPUTS)


def ledger_load(lane):
    p = os.path.join(lane, "ledger.json")
    return json.load(open(p, encoding="utf-8")) if os.path.isfile(p) else []


def script_of(args):
    return args[args.index("--scripts") + 1] if args[:3] == ["vm", "run-command", "invoke"] and "--scripts" in args else None


def shown_of(name, args):
    sc = script_of(args)
    if sc is None:
        return " ".join(args)
    i = args.index("--scripts")
    return " ".join(args[:i + 1]) + " <the %s script, %d characters, sha256 %s...> " % (name, len(sc), sha(sc)[:12]) + " ".join(args[i + 2:])


JWT = re.compile(r"eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}")


def save(lane, label, p, shown, values):
    """dep2339's save (the secret replaced), after token-shaped text is masked. Returns the count of tokens masked."""
    out, n1 = JWT.subn("<token masked>", p.stdout or "")
    err, n2 = JWT.subn("<token masked>", p.stderr or "")
    dep.save(lane, label, dep.Proc(p.returncode, out, err), shown, values)
    return n1 + n2


# ---------- gate, ids, prep, login ----------

def gate_check(lane, pgrep_out=None, azb_out=None, panes_out=None):
    if pgrep_out is None:
        pgrep_out = dep.spawn([dep.PGREP, "-fl", "Caskroom/azure-cli"], capture_output=True, text=True).stdout
    if pgrep_out.strip():
        return False, "an az process runs: " + pgrep_out.strip().splitlines()[0][:120]
    if azb_out is None:
        azb_out = dep.spawn([dep.PGREP, "-fl", "azbridge"], capture_output=True, text=True).stdout
    if azb_out.strip():
        return False, "an azbridge process runs: " + azb_out.strip().splitlines()[0][:120]
    try:
        beside = [l.strip() for l in open(os.path.join(lane, "beside.txt"), encoding="utf-8") if l.strip()]
    except OSError:
        return False, "<lane>/beside.txt is missing (Step 2 writes it from Stamp S4's live OXPd2 panes)"
    off = [b for b in beside if b in NEVER_BESIDE or b == OWN_PANE]
    if off:
        return False, "beside.txt names a pane never allowed beside: " + ", ".join(off)
    if panes_out is None:
        p = dep.spawn([dep.TMUX, "list-panes", "-a", "-F", "#{pane_id} #{@cockpit_name}"], capture_output=True, text=True)
        if p.returncode != 0:
            return False, "tmux list-panes rc %d" % p.returncode
        panes_out = p.stdout
    others, own = [], 0
    for line in panes_out.splitlines():
        parts = line.split(" ", 1)
        name = parts[1].strip() if len(parts) > 1 else ""
        if name == OWN_PANE:
            own += 1
        elif name in NEVER_BESIDE:
            others.append(name + " (never beside this seat)")
        elif "oxpd2" in name.lower() and name not in beside:
            others.append(name)
    if others:
        return False, "another OXPd2 pane runs: " + ", ".join(others)
    if own > 1:
        return False, "%d panes named %s" % (own, OWN_PANE)
    return True, "no az and no azbridge process; OXPd2 panes beside: %s" % (", ".join(beside) or "none")


def do_gate(lane, real=True, **kw):
    lane = check_lane(lane, real)
    ok, why = gate_check(lane, **kw)
    if not ok:
        die(7, "GATE: SHUT " + why)
    dep.atomic_write(os.path.join(lane, "gate.json"), json.dumps({"open": why}) + "\n")
    print("GATE: OPEN (%s)" % why)
    return 0


def do_ids(lane, real=True, record_line=dep.RECORD):
    return dep.do_ids(check_lane(lane, real), real=False, record=record_line)


def cfg_ok(cfgs, real):
    """The identity is pinned per mode: in a real run the ONE Azure state folder is the agent login's."""
    if real and (cfgs is not dep.CFG or cfgs.get("agent") != AGENT_CFG):
        die(4, "REFUSED: the Azure state folder is not the agent login's (%s)" % AGENT_CFG)
    return cfgs["agent"]


def do_login(lane, real=True, az=dep.AZ, cfgs=dep.CFG, spfile=dep.SPFILE, gate_kw=None):
    lane = check_lane(lane, real)
    cfg = cfg_ok(cfgs, real)
    llabel = "login"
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
    app, tenant, pw = dep.read_sp(spfile)
    if tenant != TENANT:
        die(4, "REFUSED: the login file's tenant is not the pinned tenant")
    argv = [az, "login", "--service-principal", "--username", app, "--tenant", tenant, "--output", "json"]
    env = dep.env_for(cfg)
    if any(pw in v for v in env.values()):
        die(4, "REFUSED: the secret is in the environment")
    p = dep.run_with_tty_secret(argv, env, pw)
    save(lane, llabel, p, "login --service-principal --username " + app + " --tenant " + tenant +
         " --output json (secret written to az's own prompt on a pseudo-terminal, never on argv)", [pw])
    return p.returncode


def second_login_ok(lane):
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
        if ent == "acct-after" and rc != "0" and re.search(r"(?i)az login|no subscription|please run", err) \
                and os.path.getmtime(os.path.join(ld, lab + ".rc")) > t0:
            return True, "no write attempted; LOGGED-OUT read %s after the first login" % lab
    return False, "no LOGGED-OUT read (acct-after) after the first login"


# ---------- run ----------

def fill_args(name, e, lane, inputs, pem=None, boot_pin=BOOT_PIN, templates=None, font=None):
    """The argv to send, fills applied, and the script check. Returns (args, why) with args None on a refusal. `font`
    is (blob name, local file) for up-font's one upload."""
    args = list(e["args"])
    if name == "up-font":
        if not font:
            return None, "up-font needs its font"
        args = [{"@FONTBLOB@": font[0], "@FONTFILE@": font[1]}.get(a, a) for a in args]
    pre = load_rec(lane, "pre") or {}
    fills = {"before_cmp": pre.get("cmp_raw", ""), "backup_raw": pre.get("backup_raw", "")}
    tpl = dict(TEMPLATE_OF)
    tpl.update(templates or {})
    if "@SCRIPT@" in args:
        sid = e.get("script")
        if sid in READ_SCRIPTS:
            sc = READ_SCRIPTS[sid]
        elif sid in ("jh", "jp"):
            sc, why = (render_jh if sid == "jh" else render_jp)(pem or "")
            if sc is None:
                return None, why
        elif sid in RENDER:
            sc, why = RENDER[sid](fills, tpl[sid], boot_pin)
            if sc is None:
                return None, why
        else:
            return None, "no script " + str(sid)
        args[args.index("@SCRIPT@")] = sc
        ok, why = script_ok(name, e, sc, boot_pin=boot_pin, fills=fills, pem=pem, templates=tpl)
        if not ok:
            return None, why
    sc_ = script_of(args)
    if any("@" in a for a in args if a is not sc_):
        return None, "a fill is left in the argv"
    ok, why = args_ok(name, e, args)
    return (args, "ok") if ok else (None, why)


JUDGE_NAME = {"pages-before": "pagecheck (PAGES-BEFORE: PASS)", "font-before": "fontcheck before any write (the state this lane starts from)",
              "pre": "precheck", "fontblob": "fontblobcheck", "fnt": "fntcheck", "cmp": "cmpcheck", "backcmp": "backcmpcheck",
              "boot": "bootcheck (BOOT: DONE)"}
ORDER_ON = {"up-font": ("pages-before", "font-before", "pre"), "fnt": ("pre", "fontblob"), "cmp": ("pre", "fontblob", "fnt"),
            "restart": ("pre", "fontblob", "fnt", "cmp"), "back": ("pre", "cmp"), "restart-back": ("pre", "cmp")}
WRITE_BEFORE_ON = {"fnt": "up-font", "cmp": "fnt", "restart": "cmp", "back": "restart", "restart-back": "back"}
ORDER_OFF = {"back": ("pages-before", "font-before", "pre"), "restart-back": ("pre", "backcmp")}
WRITE_BEFORE_OFF = {"restart-back": "back"}
AFTER_JUDGES = ("boot", "svc", "keep", "store", "pages")


def mode_of(lane):
    """THE MODE is the lane's: a lane folder whose name ends -off is MODE OFF; every other is MODE ON."""
    return "off" if os.path.basename(os.path.normpath(lane)).endswith("-off") else "on"


def restart_entry(lane):
    """The restart the after reads follow: restart in MODE ON, restart-back in MODE OFF."""
    return "restart" if mode_of(lane) == "on" else "restart-back"


def use_fonts(fonts):
    """Set the font pins this module judges by (the selftest and the dryrun use synthetic faces, so the real files are
    never copied by this tool); returns the ones before."""
    global FONTS, FONT_ROUTES
    old = FONTS
    FONTS = tuple(fonts)
    FONT_ROUTES = (("/panel/assets/forma-regular.ttf", FONTS[0]), ("/panel/assets/forma-bold.ttf", FONTS[1]))
    return old


def synthetic_fonts(folder):
    """Two synthetic faces under the real names in a NEW folder: (folder, FONTS-shaped pins)."""
    os.makedirs(folder)
    out = []
    for i, (name, _, _) in enumerate(FONTS):
        b = (b"SYNTHETIC-FONT-%d-" % i) * (700 + 13 * i)
        open(os.path.join(folder, name), "wb").write(b)
        out.append((name, len(b), sha(b)))
    return folder, tuple(out)


def font_files_ok(font_dir):
    """The two font files beside this tool, each at its pinned size and sha256: (ok, lines)."""
    good, lines = True, []
    for f, size, pin in FONTS:
        p = os.path.join(font_dir, f)
        got = dep.sha_file(p) if os.path.isfile(p) else None
        n = os.path.getsize(p) if os.path.isfile(p) else None
        lines.append("FONT-FILE %s %s bytes sha256 %s (pin %d bytes %s...)" % (f, n, got, size, pin[:16]))
        good = good and got == pin and n == size
    return good, lines


def order_ok(name, lane, inputs, font_dir=HERE):
    """The kit's order: each write needs every judge before it PASSED (the one in front of it last), and runs once;
    the mode's writes only."""
    led = ledger_load(lane)
    mode = mode_of(lane)
    if name in WRITES and (os.path.exists(os.path.join(lane, "attempt-%s.json" % name)) or any(x["entry"] == name for x in led)):
        return False, "%s was attempted before in this lane (each write once; a second is Tuesday's next kit)" % name
    if mode == "off" and name in ON_WRITES:
        return False, "%s is a MODE ON write; this lane is MODE OFF (back and restart-back only)" % name
    order, before = (ORDER_ON, WRITE_BEFORE_ON) if mode == "on" else (ORDER_OFF, WRITE_BEFORE_OFF)
    for r in order.get(name, ()):
        rec = load_rec(lane, r)
        if not rec or not rec.get("ok"):
            return False, "the judge `%s` has not PASSED in this lane" % JUDGE_NAME[r]
    if name in before and not any(x["entry"] == before[name] for x in led):
        return False, "%s is not in the ledger" % before[name]
    if mode == "on" and name == "back" and (load_rec(lane, "boot") or {}).get("ok") and not any((load_rec(lane, j) or {"ok": True}).get("ok") is False for j in AFTER_JUDGES):
        return False, "no judge after the restart FAILED (the way back is for a FAIL or a boot that never read DONE)"
    if mode == "on" and name == "back" and load_rec(lane, "boot") is None and time.time() - rc_clock(lane, [x for x in led if x["entry"] == "restart"][0]["label"]) < 1200:
        return False, "no boot read FAILED and the restart is under 20 minutes old: read j1 again"
    if mode == "on" and name == "restart-back":
        t = vm_msg(lane, [x for x in led if x["entry"] == "back"][0]["label"], "back")
        if "BACK-OK" not in t.splitlines() or "CMP-FONTDIR absent" not in t.splitlines():
            return False, "back did not end BACK-OK with the font member absent"
    if name == "up-font":
        good, lines = font_files_ok(font_dir)
        for l in lines:
            print(l)
        if not good:
            return False, "a font file beside this tool is not its pinned size and sha256"
    return True, "ok"


def board_of(e, inputs):
    return e.get("board", ""), e.get("undo", "")


def write_records(lane, ledger):
    dep.atomic_write(os.path.join(lane, "ledger.json"), json.dumps(ledger, indent=2) + "\n")
    tot = sum(x["monthly"] for x in ledger)
    mode = mode_of(lane).upper()
    undo = ["# UNDO B2997A-X441 MODE %s (newest first; MODE ON's undo is MODE OFF; the way back is the entries back and restart-back, on the kit's condition only)" % mode, ""]
    board = ["# BOARD LINES B2997A-X441 MODE %s (Tuesday posts them from STATUS; the seat never posts)" % mode, ""]
    for x in ledger:
        if x["board"]:
            board.append("- " + x["board"] + " | this lane A$%.2f; the environment about A$%.2f" % (tot, EXISTING + tot))
    for x in reversed(ledger):
        undo.append("- [" + x["label"] + "] " + x["undo"])
    dep.atomic_write(os.path.join(lane, "UNDO.md"), "\n".join(undo) + "\n")
    dep.atomic_write(os.path.join(lane, "BOARD.md"), "\n".join(board) + "\n")
    return tot


def read_root(path=ROOT_PATH, pin=ROOT_SHA):
    try:
        b = open(path, "rb").read()
    except OSError:
        die(4, "REFUSED: the mock root's public certificate is missing (%s)" % path)
    if sha(b) != pin:
        die(4, "REFUSED: the mock root's certificate is not its pin %s..." % pin[:12])
    return b.decode("ascii")


def do_run(mode, lane, label, name, real=True, az=dep.AZ, cfgs=dep.CFG, spfile=dep.SPFILE, gate_kw=None, entries=None,
           boot_pin=BOOT_PIN, root=(ROOT_PATH, ROOT_SHA), templates=None, font_dir=HERE):
    lane = check_lane(lane, real)
    entries = ENTRIES if entries is None else entries
    if mode != "agent":
        die(3, "REFUSED: mode must be agent (the product owner's sign-in is never used by this kit)")
    cfg = cfg_ok(cfgs, real)
    if name not in entries[mode]:
        die(3, "REFUSED: no entry %s; nothing was sent" % name)
    e = entries[mode][name]
    if e["kind"] == "refused":
        die(3, "REFUSED: %s is not run by this tool: %s; nothing was sent" % (name, e["why"]))
    ok, why = entry_ok(name, e)
    if not ok:
        die(3, "REFUSED: %s (%s); nothing was sent" % (name, why))
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,40}", label) or label.endswith("-id") or label.endswith("-bold") or label in ("login", "login-2"):
        die(3, "REFUSED: bad label " + label)
    logdir = os.path.join(lane, "logs")
    labels = [label, label + "-bold"] if name == "up-font" else [label]
    for l_ in labels:
        if os.path.exists(os.path.join(logdir, l_ + ".rc")):
            die(3, "REFUSED: label used before: " + l_)
    if not os.path.exists(os.path.join(lane, "ids.json")):
        die(4, "REFUSED: run `ids` first")
    inputs = load_inputs(lane)
    if name in WRITES:
        good, why = order_ok(name, lane, inputs, font_dir=font_dir)
        if not good:
            die(3, "REFUSED: %s (%s); nothing was sent" % (name, why))
    pem = read_root(*root) if e.get("script") in ("jh", "jp") else None
    fonts = [(b_, os.path.join(font_dir, f_)) for b_, (f_, _, _) in zip(FONT_BLOBS, FONTS)] if name == "up-font" else [None]
    argvs = []
    for ft in fonts:
        args, why = fill_args(name, e, lane, inputs, pem=pem, boot_pin=boot_pin, templates=templates, font=ft)
        if args is None:
            die(3, "REFUSED: %s (%s); nothing was sent" % (name, why))
        argvs.append(args)
    kind = e["kind"]
    if kind in ("write", "probe"):
        tot = sum(x["monthly"] for x in ledger_load(lane))
        new = EXISTING + tot + e["cost"]
        print("COST: this write A$%.2f/month; this lane so far A$%.2f; the environment after about A$%.2f; ceiling A$%.0f" % (e["cost"], tot, new, CEILING))
        if new > CEILING + 1e-9:
            die(6, "COST: OVER; nothing was sent")
        print("COST: UNDER")
    app, _, pw = dep.read_sp(spfile)
    values = [pw]
    if kind != "after":
        good, why = gate_check(lane, **(gate_kw or {}))
        if not good:
            die(7, "GATE: SHUT " + why)
        print("GATE: OPEN (%s)" % why)
        p0 = dep.spawn([az, "account", "show", "--output", "json"], env=dep.env_for(cfg), capture_output=True, text=True)
        save(lane, label + "-id", p0, "account show --output json", values)
        good, rows = dep.identity_ok(p0.stdout if p0.returncode == 0 else "", "agent", app)
        for r in rows:
            print("IDENTITY " + r)
        if not good:
            die(5, "IDENTITY: FAIL (nothing run)")
        print("IDENTITY: PASS")
        if name not in PRE_PROOF:
            good, why = dep.proof_on_record(logdir)
            if not good:
                die(5, "BOUNDARY: REFUSED " + why + "; nothing was sent")
            print("BOUNDARY: on record")
    if kind == "write":
        dep.atomic_write(os.path.join(lane, "attempt-%s.json" % name), json.dumps({"label": label, "clock": time.time()}) + "\n")
        print("ATTEMPT: %s recorded before sending (one attempt per lane)" % name)
    if kind == "probe" and os.path.exists(os.path.join(logdir, "outside.rc")):
        die(3, "REFUSED: the probe ran before in this lane")
    tok = 0
    for l_, args in zip(labels, argvs):
        p = dep.spawn([az] + args, env=dep.env_for(cfg), capture_output=True, text=True)
        tok += save(lane, l_, p, shown_of(name, args), values)
        dep.atomic_write(os.path.join(logdir, l_ + ".entry"), name + "\n")
        if len(labels) > 1:
            print("UP-FONT %s rc %d" % (args[args.index("--name") + 1], p.returncode))
        if p.returncode != 0:
            break
    if kind == "after":
        gone = p.returncode != 0 and re.search(r"(?i)az login|no subscription|please run", p.stderr or "")
        print("LOGGED-OUT: " + ("PASS" if gone else "FAIL"))
        return 0 if gone else 1
    if tok:
        print("TOKEN: FOUND %d token-shaped strings in the answer (masked before save): STOP" % tok)
        return 9
    if kind == "probe":
        if p.returncode == 0:
            print("BOUNDARY: BREACHED (rc 0: the probe group may exist; nothing deleted): STOP")
            return 8
        if "AuthorizationFailed" in (p.stderr or ""):
            print("BOUNDARY: REFUSED AS REQUIRED (AuthorizationFailed)")
            return 0
        print("BOUNDARY: FAILED OTHERWISE (rc %d): STOP" % p.returncode)
        return 8
    if kind == "write":
        if p.returncode == 0:
            b, u = board_of(e, inputs)
            led = ledger_load(lane) + [{"label": label, "entry": name, "monthly": e["cost"], "undo": u, "board": b}]
            t = write_records(lane, led)
            print("LEDGER: %d writes by this lane; A$%.2f/month new; UNDO.md and BOARD.md rewritten" % (len(led), t))
        elif "AuthorizationFailed" in (p.stderr or "") or "AuthorizationPermissionMismatch" in (p.stderr or ""):
            print("AUTHORIZATION: REFUSED at %s: copy it whole, log out, STOPPED: NEEDS TUESDAY (never a retry)" % label)
    return p.returncode


# ---------- judges ----------

def need(lane, label, entry):
    try:
        got = open(os.path.join(lane, "logs", label + ".entry"), encoding="utf-8").read().strip()
    except OSError:
        got = None
    if got != entry:
        die(4, "REFUSED: %s is not run's answer of the entry %s" % (label, entry))
    rc, o = dep.load_out(lane, label)
    if rc != "0":
        die(1, "FAIL: %s rc %s" % (label, rc))
    return o


def vm_msg(lane, label, entry):
    o = need(lane, label, entry)
    try:
        msg = json.loads(o)["value"][0]["message"]
    except (TypeError, ValueError, KeyError, IndexError):
        die(1, "FAIL: %s holds no run-command message" % label)
    if len(msg) >= 4000:
        print("VM-MESSAGE %s: %d bytes, AT THE LIMIT (a run-command answer keeps about the last 4096 bytes; UNMEASURED)" % (label, len(msg)))
    out = msg.split("[stdout]\n", 1)[-1].split("\n[stderr]", 1)[0]
    return out


def kv(text, key):
    for l in text.splitlines():
        if l.startswith(key + " "):
            return l[len(key) + 1:].strip()
    return None


def kvs(text, key):
    return [l[len(key) + 1:].strip() for l in text.splitlines() if l.startswith(key + " ")]


def jf_fields(t):
    d = {"BOOT-ID": kv(t, "BOOT-ID"), "BOOT-SHA": kv(t, "BOOT-SHA"), "BOOT-MODE": kv(t, "BOOT-MODE"), "ENV-MODE": kv(t, "ENV-MODE"),
         "ENV-LINES": kv(t, "ENV-LINES"), "ENV-REST-SHA": kv(t, "ENV-REST-SHA"), "ENV-RAW-SHA": kv(t, "ENV-RAW-SHA"), "BACKUPS": kv(t, "BACKUPS"),
         "CMP-MODE": kv(t, "CMP-MODE"), "CMP-PARSE": kv(t, "CMP-PARSE"), "CMP-RAW-SHA": kv(t, "CMP-RAW-SHA"), "CMP-ENV-N": kv(t, "CMP-ENV-N"),
         "CMP-REST-CANON": kv(t, "CMP-REST-CANON"), "CMP-BACKUP-RAW-SHA": kv(t, "CMP-BACKUP-RAW-SHA"),
         "CMP-BACKUP-CANON": kv(t, "CMP-BACKUP-CANON"), "CMP-BACKUP-PANEL": kv(t, "CMP-BACKUP-PANEL"), "CMP-BACKUP": kv(t, "CMP-BACKUP"),
         "CMP-BACKUP-FONTDIR": kv(t, "CMP-BACKUP-FONTDIR"), "CMP-FONTDIR": kv(t, "CMP-FONTDIR"),
         "CMP-SERIAL": kv(t, "CMP-SERIAL"), "FNT-DIR": kv(t, "FNT-DIR"), "FNT-N": kv(t, "FNT-N")}
    for k in KEYS:
        d["KEYN " + k] = None
        d[k] = None
    d["CMP-KEY " + PANEL_KEY] = None
    d["fonts"] = {}
    for l in t.splitlines():
        m = re.fullmatch(r"KEYN (\w+) (\d+)", l)
        if m and m.group(1) in KEYS:
            d["KEYN " + m.group(1)] = m.group(2)
        m = re.fullmatch(r"KEY (\w+)=(.*)", l)
        if m and m.group(1) in KEYS:
            d[m.group(1)] = m.group(2)
        m = re.fullmatch(r"CMP-KEY (\S+) (.*)", l)
        if m and m.group(1) == PANEL_KEY:
            d["CMP-KEY " + m.group(1)] = m.group(2)
        m = re.fullmatch(r"FNT (\S+) (.*)", l)
        if m:
            d["fonts"][m.group(1)] = m.group(2)
    d["backup_names"] = sorted(l.split()[-1] for l in t.splitlines() if l.startswith("BACKUP ") and not l.startswith("BACKUP total"))
    return d


def fonts_bad(f):
    """The font folder as jf read it: None when it holds exactly the two faces, each mode 444 at its pinned size and
    sha256; else the reason."""
    if f["FNT-DIR"] in (None, "none"):
        return "the font folder is not there (FNT-DIR %s)" % f["FNT-DIR"]
    if f["FNT-N"] != "2":
        return "the font folder holds %s entries, not 2" % f["FNT-N"]
    for name, size, pin in FONTS:
        if f["fonts"].get(name) != "444 %d %s" % (size, pin):
            return "%s is not mode 444, %d bytes, sha256 %s... (read: %s)" % (name, size, pin[:12], str(f["fonts"].get(name))[:100])
    return None


def store_of(t):
    """js's answer: (n or None, names, why-list). n is the RECORDS count; a name line is kept whole (the callback hash's
    hex is never in it: the VM prints `<64 hex, not printed>`)."""
    why = []
    raw = kv(t, "RECORDS")
    names = sorted(kvs(t, "RECORD-NAME"))
    n = int(raw) if raw is not None and re.fullmatch(r"\d+", raw) else None
    if raw is None:
        why.append("no RECORDS line")
    elif raw == "absent":
        why.append("RECORDS absent (the store folder is not there)")
    elif n is None:
        why.append("RECORDS %s is not a count" % raw)
    elif n < 1:
        why.append("RECORDS 0")
    if n is not None and n != len(names):
        why.append("RECORDS %d but %d RECORD-NAME lines" % (n, len(names)))
    if n is not None and not re.fullmatch(r"[0-9a-f]{64}", str(kv(t, "RECORDS-SHA"))):
        why.append("no RECORDS-SHA line")
    if n is not None and not re.fullmatch(r"[0-9a-f]{64}", str(kv(t, "RECORDS-NAMES-SHA"))):
        why.append("no RECORDS-NAMES-SHA line")
    if any("<unreadable>" in x for x in names):
        why.append("a record is unreadable")
    if any(re.search(r"[0-9a-f]{32}", x) for x in names):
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


def rc_clock(lane, label):
    return os.path.getmtime(os.path.join(lane, "logs", label + ".rc"))


def do_precheck(lane, ljf, lbl, ljs, real=True, boot_pin=BOOT_PIN):
    """PRECHECK, before any write. Both modes: the boot script BOOT_PIN; the boot env's four keys X440's (image
    3a52f970d0bb), recorded with its whole sha256; compose.json parses, the serial present, seat X307's panel key hash;
    X440's image blob listed (the boot fetches it again at the restart); the store X307's three records plus at most one
    server sign-in session record. MODE ON: 17 members, the font member absent, no font folder, no x441 backup, the two
    font blobs absent. MODE OFF: 18 members, the font member the pinned folder, the x441 backup (compose.json only) equal to
    the live file without that member, the font folder holding both faces on their pins."""
    lane = check_lane(lane, real)
    mode = mode_of(lane)
    if ledger_load(lane):
        die(4, "REFUSED: the precheck reads the VM BEFORE any write (the ledger holds a write)")
    f = jf_fields(vm_msg(lane, ljf, "jf"))
    for k in ("BOOT-ID", "BOOT-SHA", "BOOT-MODE", "ENV-MODE", "ENV-LINES", "ENV-REST-SHA", "ENV-RAW-SHA", "BACKUPS", "CMP-MODE", "CMP-PARSE",
              "CMP-RAW-SHA", "CMP-ENV-N", "CMP-SERIAL", "CMP-FONTDIR", "CMP-REST-CANON", "CMP-BACKUP", "CMP-BACKUP-RAW-SHA", "CMP-BACKUP-CANON",
              "CMP-BACKUP-FONTDIR", "FNT-DIR", "FNT-N"):
        print("BEFORE %s %s" % (k, f[k] if f[k] is not None else "UNREAD"))
    for k in KEYS:
        print("BEFORE %s=%s (lines %s)" % (k, f[k], f["KEYN " + k]))
    for n_, v_ in sorted(f["fonts"].items()):
        print("BEFORE FNT %s %s" % (n_, v_))
    print("BEFORE BACKUP NAMES %s" % f["backup_names"])
    print("BEFORE COMPOSE %s %s" % (PANEL_KEY, f["CMP-KEY " + PANEL_KEY]))
    why = []
    if f["BOOT-SHA"] != boot_pin:
        why.append("the boot script's sha256 %s is not BOOT_PIN %s... (a boot-script change needs its own kit)" % (f["BOOT-SHA"], boot_pin[:12]))
    for k in KEYS:
        if f["KEYN " + k] != "1" or f[k] != OLD[k]:
            why.append("%s is not on one line with X440's after value" % k)
    for k in ("ENV-REST-SHA", "ENV-RAW-SHA", "CMP-RAW-SHA", "CMP-REST-CANON"):
        if not re.fullmatch(r"[0-9a-f]{64}", str(f[k])):
            why.append("%s is UNREAD" % k)
    if not re.fullmatch(r"\d+", str(f["ENV-LINES"])):
        why.append("ENV-LINES is UNREAD")
    if f["CMP-PARSE"] != "yes" or not re.fullmatch(r"\d+", str(f["CMP-ENV-N"])):
        why.append("compose.json does not parse with a services.server.environment mapping (CMP-PARSE %s)" % f["CMP-PARSE"])
    if f["CMP-KEY " + PANEL_KEY] != PANEL_HASH:
        why.append("compose.json does not hold seat X307's %s (a STOP before any write)" % PANEL_KEY)
    if f["CMP-SERIAL"] != "present":
        why.append("compose.json has no %s (a STOP before any write)" % SERIAL_KEY)
    if mode == "on":
        if f["CMP-ENV-N"] != str(ENV_N):
            why.append("the environment holds %s members, not X307's %d (a STOP before any write)" % (f["CMP-ENV-N"], ENV_N))
        if f["CMP-FONTDIR"] != "absent":
            why.append("compose.json already holds %s (%s): the lab already serves HP Forma, or another value (a STOP before any write)" % (FONT_KEY, f["CMP-FONTDIR"]))
        if f["BACKUPS"] != "none":
            why.append("the backup folder x441 already exists on the VM")
        if f["FNT-DIR"] != "none":
            why.append("the font folder %s already exists on the VM" % FONT_DIR)
    else:
        if f["CMP-ENV-N"] != str(ENV_N + 1):
            why.append("the environment holds %s members, not %d (X307's 17 plus the font member)" % (f["CMP-ENV-N"], ENV_N + 1))
        if f["CMP-FONTDIR"] != FONT_DIR:
            why.append("compose.json does not hold %s=%s (%s): MODE ON's member is not there" % (FONT_KEY, FONT_DIR, f["CMP-FONTDIR"]))
        if f["backup_names"] != ["compose.json"]:
            why.append("the x441 backups listed are %s (want exactly compose.json)" % f["backup_names"])
        if not re.fullmatch(r"[0-9a-f]{64}", str(f["CMP-BACKUP-RAW-SHA"])) or f["CMP-BACKUP-CANON"] != f["CMP-REST-CANON"] or f["CMP-BACKUP-FONTDIR"] != "0":
            why.append("the x441 backup is not the live compose.json without the font member (raw %s, canon %s, font member %s)" % (
                str(f["CMP-BACKUP-RAW-SHA"])[:12], str(f["CMP-BACKUP-CANON"])[:12], f["CMP-BACKUP-FONTDIR"]))
        fb = fonts_bad(f)
        if fb:
            why.append(fb)
    rows = json.loads(need(lane, lbl, "blob-list") or "[]")
    names = {r.get("n"): r.get("s") for r in rows}
    for n_, s_ in sorted(names.items()):
        print("BLOB %s %s" % (n_, s_))
    if OLD["SUITE_IMAGE_BLOB"] not in names:
        why.append("X440's blob %s (the boot fetches it again at the restart) is not listed" % OLD["SUITE_IMAGE_BLOB"])
    elif names[OLD["SUITE_IMAGE_BLOB"]] != OLD_BYTES:
        print("NOTE X440's blob is %s bytes, X440 read %d (printed, not a FAIL)" % (names[OLD["SUITE_IMAGE_BLOB"]], OLD_BYTES))
    if mode == "on":
        for b_ in FONT_BLOBS:
            if b_ in names:
                why.append("the blob %s is already in images/ (a STOP: never an overwrite)" % b_)
    jst = vm_msg(lane, ljs, "js")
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
    record(lane, "pre", {"ok": ok, "why": why, "mode": mode, "boot_id": f["BOOT-ID"], "rest_sha": f["ENV-REST-SHA"], "env_lines": f["ENV-LINES"],
                         "env_raw": f["ENV-RAW-SHA"], "cmp_raw": f["CMP-RAW-SHA"], "cmp_canon": f["CMP-REST-CANON"], "cmp_n": f["CMP-ENV-N"],
                         "cmp_mode": f["CMP-MODE"],
                         "backup_raw": f["CMP-RAW-SHA"] if mode == "on" else f["CMP-BACKUP-RAW-SHA"],
                         "store_label": ljs, "store_n": n, "store_names": rn, "store_names_sha": nsha, "store_sessions": sess})
    if ok and mode == "on":
        txt = "PASS (MODE ON; boot script = BOOT_PIN; the boot env X440's four values (%s), ENV-RAW-SHA %s...; compose.json parses, %d members, the serial present, %s = seat X307's hash, %s absent; no font folder, no x441 backup; the two font blobs absent, %s listed; store RECORDS %s: X307's three names plus %s server sign-in session record(s), names sha256 %s...)" % (
            OLD["SUITE_SERVER_IMAGE"], str(f["ENV-RAW-SHA"])[:12], ENV_N, PANEL_KEY, FONT_KEY, OLD["SUITE_IMAGE_BLOB"], n, sess, str(nsha)[:12])
    elif ok:
        txt = "PASS (MODE OFF; boot script = BOOT_PIN; the boot env X440's four values (%s), ENV-RAW-SHA %s...; compose.json parses, %d members, %s = %s, the rest equal to the x441 backup %s...; the font folder holds both faces on their pins; %s listed; store RECORDS %s: X307's three names plus %s server sign-in session record(s), names sha256 %s...)" % (
            OLD["SUITE_SERVER_IMAGE"], str(f["ENV-RAW-SHA"])[:12], ENV_N + 1, FONT_KEY, FONT_DIR, str(f["CMP-BACKUP-RAW-SHA"])[:12], OLD["SUITE_IMAGE_BLOB"], n, sess, str(nsha)[:12])
    else:
        txt = "FAIL (MODE %s; %s)" % (mode.upper(), "; ".join(why))
    print("PRECHECK: " + txt)
    return 0 if ok else 1


def after_write(lane, entry, label):
    """A judge's read is taken after the write it judges: the write in the ledger, the read's clock after it."""
    w = [x for x in ledger_load(lane) if x["entry"] == entry]
    if not w:
        die(4, "REFUSED: %s is not in the ledger" % entry)
    if rc_clock(lane, label) <= rc_clock(lane, w[0]["label"]):
        die(4, "REFUSED: %s was not read after %s" % (label, entry))
    return w[0]


def in_ledger(lane, entry):
    """A write script's own answer is judged: the write must be in the ledger (the answer's entry is checked by need)."""
    if not any(x["entry"] == entry for x in ledger_load(lane)):
        die(4, "REFUSED: %s is not in the ledger" % entry)


def do_fontblobcheck(lane, lbl, real=True):
    """FONTBLOB: PASS when, read after up-font, both font blobs are listed at their pinned sizes and X440's blob still is."""
    lane = check_lane(lane, real)
    w = after_write(lane, "up-font", lbl)
    if rc_clock(lane, lbl) <= rc_clock(lane, w["label"] + "-bold"):
        die(4, "REFUSED: %s was not read after the upload" % lbl)
    names = {r.get("n"): r.get("s") for r in json.loads(need(lane, lbl, "blob-list") or "[]")}
    why = []
    for b_, (f_, size, _) in zip(FONT_BLOBS, FONTS):
        print("FONTBLOB %s %s bytes (pin %d)" % (b_, names.get(b_), size))
        if names.get(b_) != size:
            why.append("%s is %s bytes, not %d" % (b_, names.get(b_), size))
    if OLD["SUITE_IMAGE_BLOB"] not in names:
        why.append("X440's blob %s is not listed" % OLD["SUITE_IMAGE_BLOB"])
    ok = not why
    record(lane, "fontblob", {"ok": ok, "why": why})
    print("FONTBLOB: %s" % ("PASS (both font blobs at their pinned sizes; %s still listed)" % OLD["SUITE_IMAGE_BLOB"] if ok else "FAIL (" + "; ".join(why) + "): STOP before fnt"))
    return 0 if ok else 1


def env_kept_bad(f, pre, boot_pin):
    """The boot env and the boot script as jf read them after a write, against the precheck's read."""
    why = []
    if f["BOOT-SHA"] != boot_pin:
        why.append("the boot script is not BOOT_PIN (it is never written)")
    if f["ENV-RAW-SHA"] != pre.get("env_raw") or not re.fullmatch(r"[0-9a-f]{64}", str(f["ENV-RAW-SHA"])):
        why.append("the boot env is not byte-equal to the precheck's read (ENV-RAW-SHA %s, before %s)" % (str(f["ENV-RAW-SHA"])[:12], str(pre.get("env_raw"))[:12]))
    for k in KEYS:
        if f["KEYN " + k] != "1" or f[k] != OLD[k]:
            why.append("%s is not X440's value" % k)
    if f["ENV-MODE"] != "600 root":
        why.append("owner or mode of the env: %s" % f["ENV-MODE"])
    return why


def write_msg(lane, label, entry, okline, failprefix):
    """The VM's answer of a write script: (the lines after its OK line, why-list)."""
    t = vm_msg(lane, label, entry)
    for l in t.splitlines():
        if l.strip():
            print("VM " + l)
    why = []
    fails = [l for l in t.splitlines() if l.startswith(failprefix)]
    if fails or okline not in t.splitlines():
        why.append("the script did not end %s (%s)" % (okline, "; ".join(fails) or "no %s line" % okline))
    return (t.split(okline + "\n", 1)[-1] if okline in t.splitlines() else ""), why


def do_fntcheck(lane, lt, real=True, boot_pin=BOOT_PIN):
    """FNT: PASS when the script ended FNT-OK and the font folder holds exactly the two faces, mode 444, each at its
    pinned size and sha256; compose.json and the boot env are the precheck's."""
    lane = check_lane(lane, real)
    pre = load_rec(lane, "pre")
    if not pre or not pre.get("ok") or mode_of(lane) != "on":
        die(4, "REFUSED: PRECHECK: PASS first (MODE ON)")
    in_ledger(lane, "fnt")
    after, why = write_msg(lane, lt, "fnt", "FNT-OK", "FNT-FAIL")
    f = jf_fields(after)
    fb = fonts_bad(f)
    if fb:
        why.append(fb)
    if f["CMP-RAW-SHA"] != pre.get("cmp_raw"):
        why.append("compose.json changed during fnt (it is cmp's, after fntcheck)")
    why += env_kept_bad(f, pre, boot_pin)
    if f["BACKUPS"] != "none":
        why.append("an x441 backup exists after fnt (it is cmp's)")
    ok = not why
    record(lane, "fnt", {"ok": ok, "why": why})
    print("FNT: %s" % ("PASS (%s holds %s and %s, mode 444, each at its pinned size and sha256; compose.json and the boot env unchanged)" % (
        FONT_DIR, FONTS[0][0], FONTS[1][0]) if ok else "FAIL (" + "; ".join(why) + "): STOP before cmp"))
    return 0 if ok else 1


def do_cmpcheck(lane, lc, real=True, boot_pin=BOOT_PIN):
    """CMP: PASS only when the script ended CMP-OK, the file parses, every OTHER member is byte-equal to the file jf read
    before any write (canonical dump), the environment holds exactly ONE member more, that member is
    Suite__Panel__FontDirectory holding the pinned folder, the panel key and the serial are still there, and the backup
    exists (0600, byte-equal to the file jf read, without the member). The boot env is the precheck's, byte for byte;
    the font folder is fntcheck's. (vm2717.py's cmpcheck, re-pointed.)"""
    lane = check_lane(lane, real)
    pre, fn = load_rec(lane, "pre"), load_rec(lane, "fnt")
    if not pre or not pre.get("ok") or not fn or not fn.get("ok") or mode_of(lane) != "on":
        die(4, "REFUSED: PRECHECK and FNT: PASS first (MODE ON)")
    in_ledger(lane, "cmp")
    after, why = write_msg(lane, lc, "cmp", "CMP-OK", "CMP-FAIL")
    f = jf_fields(after)
    if f["CMP-PARSE"] != "yes":
        why.append("compose.json after does not parse (CMP-PARSE %s)" % f["CMP-PARSE"])
    print("CMP-REST-CANON before %s after %s" % (pre.get("cmp_canon"), f["CMP-REST-CANON"]))
    if f["CMP-REST-CANON"] != pre.get("cmp_canon") or not re.fullmatch(r"[0-9a-f]{64}", str(f["CMP-REST-CANON"])):
        why.append("a member other than %s changed (the canonical dump of the rest differs from the file jf read)" % FONT_KEY)
    try:
        grown = int(f["CMP-ENV-N"]) - int(pre.get("cmp_n"))
    except (TypeError, ValueError):
        grown = None
    if grown != 1:
        why.append("the environment grew by %s members, not 1" % grown)
    if f["CMP-FONTDIR"] != FONT_DIR:
        why.append("%s after is %s, not %s" % (FONT_KEY, f["CMP-FONTDIR"], FONT_DIR))
    if f["CMP-KEY " + PANEL_KEY] != PANEL_HASH:
        why.append("%s is not seat X307's hash after" % PANEL_KEY)
    if f["CMP-SERIAL"] != "present":
        why.append("%s is not present after" % SERIAL_KEY)
    if f["CMP-BACKUP-RAW-SHA"] != pre.get("cmp_raw") or f["CMP-BACKUP-CANON"] != pre.get("cmp_canon") or f["CMP-BACKUP-FONTDIR"] != "0":
        why.append("the compose backup is not byte-equal to the file jf read (raw %s, canon %s, font member %s)" % (
            str(f["CMP-BACKUP-RAW-SHA"])[:12], str(f["CMP-BACKUP-CANON"])[:12], f["CMP-BACKUP-FONTDIR"]))
    if f["CMP-RAW-SHA"] == pre.get("cmp_raw"):
        why.append("compose.json's bytes are the file jf read (nothing was written)")
    if f["CMP-MODE"] != pre.get("cmp_mode"):
        why.append("compose.json's mode and owner %s are not the precheck's %s" % (f["CMP-MODE"], pre.get("cmp_mode")))
    if f["backup_names"] != ["compose.json"]:
        why.append("the backups listed are %s (want exactly compose.json)" % f["backup_names"])
    bl = [l for l in after.splitlines() if l.startswith("BACKUP ") and l.split()[-1] == "compose.json"]
    if len(bl) != 1 or not bl[0].startswith("BACKUP -rw------- "):
        why.append("the compose backup's mode is not 0600 (%s)" % (bl[0] if bl else "no line"))
    why += env_kept_bad(f, pre, boot_pin)
    fb = fonts_bad(f)
    if fb:
        why.append(fb)
    ok = not why
    record(lane, "cmp", {"ok": ok, "why": why, "after_raw": f["CMP-RAW-SHA"]})
    print("CMP: %s" % ("PASS (compose.json = the file jf read plus exactly %s=%s, %d members; the rest %s... unchanged; backup x441/compose.json 0600 = the file jf read; the boot env byte-equal; the fonts in place)" % (
        FONT_KEY, FONT_DIR, ENV_N + 1, str(pre.get("cmp_canon"))[:12]) if ok else "FAIL (" + "; ".join(why) + "): STOP before the restart"))
    return 0 if ok else 1


def do_backcmpcheck(lane, lb, real=True, boot_pin=BOOT_PIN):
    """BACKCMP (MODE OFF): PASS only when back ended BACK-OK and compose.json is the x441 backup byte for byte (17 members,
    the font member absent, the panel key and the serial there, its mode and owner as before), the backup still there,
    the boot env the precheck's byte for byte, the font folder unchanged (it stays)."""
    lane = check_lane(lane, real)
    pre = load_rec(lane, "pre")
    if not pre or not pre.get("ok") or mode_of(lane) != "off":
        die(4, "REFUSED: PRECHECK: PASS first (MODE OFF)")
    in_ledger(lane, "back")
    after, why = write_msg(lane, lb, "back", "BACK-OK", "BACK-FAIL")
    f = jf_fields(after)
    if f["CMP-RAW-SHA"] != pre.get("backup_raw") or f["CMP-BACKUP-RAW-SHA"] != pre.get("backup_raw"):
        why.append("compose.json (%s...) or the backup (%s...) is not the backup the precheck read (%s...)" % (
            str(f["CMP-RAW-SHA"])[:12], str(f["CMP-BACKUP-RAW-SHA"])[:12], str(pre.get("backup_raw"))[:12]))
    if f["CMP-FONTDIR"] != "absent" or f["CMP-ENV-N"] != str(ENV_N):
        why.append("compose.json holds %s members and the font member %s (want %d and absent)" % (f["CMP-ENV-N"], f["CMP-FONTDIR"], ENV_N))
    if f["CMP-REST-CANON"] != pre.get("cmp_canon"):
        why.append("a member other than %s changed" % FONT_KEY)
    if f["CMP-KEY " + PANEL_KEY] != PANEL_HASH or f["CMP-SERIAL"] != "present":
        why.append("the panel key hash or the serial is not there")
    if f["CMP-MODE"] != pre.get("cmp_mode"):
        why.append("compose.json's mode and owner %s are not the precheck's %s" % (f["CMP-MODE"], pre.get("cmp_mode")))
    if f["backup_names"] != ["compose.json"]:
        why.append("the backups listed are %s (want exactly compose.json)" % f["backup_names"])
    why += env_kept_bad(f, pre, boot_pin)
    fb = fonts_bad(f)
    if fb:
        why.append("the font folder changed: " + fb)
    ok = not why
    record(lane, "backcmp", {"ok": ok, "why": why})
    print("BACKCMP: %s" % ("PASS (compose.json = the x441 backup %s... byte for byte, %d members, %s absent; the boot env byte-equal; the fonts and the backup stay)" % (
        str(pre.get("backup_raw"))[:12], ENV_N, FONT_KEY) if ok else "FAIL (" + "; ".join(why) + "): STOP before restart-back"))
    return 0 if ok else 1


def keep_want(lane):
    """The compose.json KEEP wants after the lane's restart: (raw sha256, font member, members)."""
    pre = load_rec(lane, "pre") or {}
    if mode_of(lane) == "on":
        return (load_rec(lane, "cmp") or {}).get("after_raw"), FONT_DIR, ENV_N + 1
    return pre.get("backup_raw"), "absent", ENV_N


def do_keepcheck(lane, lf, real=True, boot_pin=BOOT_PIN):
    """KEEP: PASS only when, read after the lane's restart: compose.json is the x441 backup plus the font member (MODE ON:
    byte-equal to cmp's result) or the x441 backup byte for byte (MODE OFF); the boot env byte-equal to the precheck's
    read; the boot script BOOT_PIN; the panel key hash there; the font folder holding both faces on their pins."""
    lane = check_lane(lane, real)
    pre = load_rec(lane, "pre")
    if not (load_rec(lane, "boot") or {}).get("ok"):
        die(4, "REFUSED: BOOT: DONE first")
    after_restart(lane, lf)
    f = jf_fields(vm_msg(lane, lf, "jf"))
    raw, fd, n = keep_want(lane)
    why = settings_bad(f, pre, raw, fd, n, boot_pin)
    ok = not why
    record(lane, "keep", {"ok": ok, "why": why})
    if mode_of(lane) == "on":
        txt = "PASS (compose.json = the x441 backup plus 1 member, %s=%s, %d members, byte-equal to cmp's result %s...; %s=%s; boot.env byte-equal (ENV-RAW-SHA %s...); boot script BOOT_PIN; the fonts in place)" % (
            FONT_KEY, FONT_DIR, n, str(raw)[:12], PANEL_KEY, PANEL_HASH, str(pre["env_raw"])[:12])
    else:
        txt = "PASS (compose.json = the x441 backup %s... byte for byte, %d members, %s absent; %s=%s; boot.env byte-equal (ENV-RAW-SHA %s...); boot script BOOT_PIN; the fonts stay)" % (
            str(raw)[:12], n, FONT_KEY, PANEL_KEY, PANEL_HASH, str(pre["env_raw"])[:12])
    print("KEEP: %s" % (txt if ok else "FAIL (" + "; ".join(why) + ")"))
    return 0 if ok else 1


def settings_bad(f, pre, want_raw, want_fontdir, want_n, boot_pin):
    """The kept settings of a jf read taken after a restart, against the precheck's read: the reasons they differ."""
    why = []
    if not f["BOOT-ID"] or f["BOOT-ID"] == pre["boot_id"]:
        why.append("the boot id is the one before the restart")
    why += env_kept_bad(f, pre, boot_pin)
    if f["CMP-RAW-SHA"] != want_raw or not re.fullmatch(r"[0-9a-f]{64}", str(want_raw)):
        why.append("compose.json is not byte-equal to the file it must be (%s..., want %s...)" % (str(f["CMP-RAW-SHA"])[:12], str(want_raw)[:12]))
    if f["CMP-FONTDIR"] != want_fontdir or f["CMP-ENV-N"] != str(want_n):
        why.append("compose.json holds %s members and %s %s (want %d and %s)" % (f["CMP-ENV-N"], FONT_KEY, f["CMP-FONTDIR"], want_n, want_fontdir))
    if f["CMP-KEY " + PANEL_KEY] != PANEL_HASH:
        why.append("%s is not seat X307's hash" % PANEL_KEY)
    fb = fonts_bad(f)
    if fb:
        why.append(fb)
    return why


def do_backcheck(lane, lf, l5, lh, real=True, boot_pin=BOOT_PIN):
    """BACK (MODE ON's way back): PASS only when, read after restart-back, compose.json is the file jf read before any
    write (the x441 backup), the boot env and every other setting unchanged, and one server of X440's image and one
    database run with health ok."""
    lane = check_lane(lane, real)
    pre = load_rec(lane, "pre")
    if mode_of(lane) != "on":
        die(4, "REFUSED: backcheck judges MODE ON's way back (MODE OFF: keepcheck after restart-back)")
    rs = [x for x in ledger_load(lane) if x["entry"] == "restart-back"]
    if not rs:
        die(4, "REFUSED: restart-back is not in the ledger")
    for l in (lf, l5, lh):
        if rc_clock(lane, l) <= rc_clock(lane, rs[0]["label"]):
            die(4, "REFUSED: %s was not read after restart-back" % l)
    why = settings_bad(jf_fields(vm_msg(lane, lf, "jf")), pre, pre["cmp_raw"], "absent", ENV_N, boot_pin)
    ctr = [l.split() for l in vm_msg(lane, l5, "j5").splitlines() if l.startswith("CTR ")]
    for img in (OLD["SUITE_SERVER_IMAGE"], POSTGRES_IMAGE):
        if len([c for c in ctr if len(c) >= 4 and c[3] == img and c[2] == "running"]) != 1:
            why.append("not one running container of %s" % img)
    th = vm_msg(lane, lh, "jh")
    if kv(th, "HEALTH-RC") != "0" or kv(th, "HEALTH-BODY") != "ok":
        why.append("health is not ok")
    ok = not why
    record(lane, "back", {"ok": ok, "why": why})
    print("BACK: %s" % ("PASS (server %s running, health ok, compose.json the file before any write, the settings unchanged)" % OLD["SUITE_SERVER_IMAGE"] if ok else "FAIL (" + "; ".join(why) + ")"))
    return 0 if ok else 1


def do_bootcheck(lane, l1, real=True):
    lane = check_lane(lane, real)
    inputs, pre = load_inputs(lane), load_rec(lane, "pre")
    rs = [x for x in ledger_load(lane) if x["entry"] == restart_entry(lane)]
    if not rs:
        die(4, "REFUSED: %s is not in the ledger" % restart_entry(lane))
    if rc_clock(lane, l1) <= rc_clock(lane, rs[0]["label"]):
        die(4, "REFUSED: %s was not read after %s" % (l1, restart_entry(lane)))
    t = vm_msg(lane, l1, "j1")
    lines = [l for l in t.splitlines() if l.startswith("datasec-suite-boot: ")]
    for l in lines:
        print("J " + l)
    bid = kv(t, "BOOT-ID")
    if not bid or bid == (pre or {}).get("boot_id"):
        record(lane, "boot", {"ok": False, "why": "same boot id"})
        die(1, "BOOT: FAILED (the boot id %s is the one before the restart: no new boot read)" % bid)
    failed = [l for l in lines if re.match(r"datasec-suite-boot: \S+: failed", l)]
    if failed:
        record(lane, "boot", {"ok": False, "why": failed})
        print("BOOT: FAILED (%s): STOP, the VM as it stands (never a second restart)" % failed[0])
        return 1
    if "datasec-suite-boot: boot: ok done" not in lines:
        print("BOOT: NOT YET (no `boot: ok done` and no `failed` line; read again in 3 minutes, at most 8 reads)")
        return 2
    want = "datasec-suite-boot: image: ok loaded " + inputs["blob"]
    azb = [l for l in lines if l.startswith("datasec-suite-boot: azbridge: ")]
    sec = [l for l in lines if l.startswith("datasec-suite-boot: secrets: ")]
    ok = want in lines and bool(azb) and "datasec-suite-boot: containers: ok compose up" in lines
    record(lane, "boot", {"ok": ok, "azbridge": azb, "secrets": sec})
    print("BOOT: %s (new boot id; `%s`; secrets `%s` (PREDICTED `secrets: ok 6 staged`, printed, not judged); azbridge `%s`)" % (
        "DONE" if ok else "FAILED", want if want in lines else "no image line of " + inputs["blob"],
        sec[0][len("datasec-suite-boot: "):] if sec else "none", azb[0][len("datasec-suite-boot: "):] if azb else "none"))
    return 0 if ok else 1


def after_restart(lane, *labels):
    """The measurements are read AFTER the lane's restart (its new boot): the restart in the ledger, each read after it."""
    rs = [x for x in ledger_load(lane) if x["entry"] == restart_entry(lane)]
    if not rs:
        die(4, "REFUSED: %s is not in the ledger (the measurements come after it)" % restart_entry(lane))
    for l in labels:
        if rc_clock(lane, l) <= rc_clock(lane, rs[0]["label"]):
            die(4, "REFUSED: %s was not read after %s" % (l, restart_entry(lane)))


def do_svccheck(lane, l5, lh, lz, real=True):
    lane = check_lane(lane, real)
    inputs = load_inputs(lane)
    if not (load_rec(lane, "boot") or {}).get("ok"):
        die(4, "REFUSED: BOOT: DONE first")
    after_restart(lane, l5, lh, lz)
    t5 = vm_msg(lane, l5, "j5")
    ctr = [l.split() for l in t5.splitlines() if l.startswith("CTR ")]
    for c in ctr:
        print(" ".join(c))
    why = []
    if inputs["image"] != NEW_IMAGE:
        why.append("prep's image is %s, not %s" % (inputs["image"], NEW_IMAGE))
    srv = [c for c in ctr if len(c) >= 4 and c[3] == inputs["image"] and c[2] == "running"]
    db = [c for c in ctr if len(c) >= 4 and c[3] == POSTGRES_IMAGE and c[2] == "running"]
    if len(srv) != 1 or len(db) != 1:
        why.append("not one running server of %s and one running database" % inputs["image"])
    th = vm_msg(lane, lh, "jh")
    hrc, body = kv(th, "HEALTH-RC"), kv(th, "HEALTH-BODY")
    print("HEALTH rc %s body %s" % (hrc, body))
    if hrc != "0" or body != "ok":
        why.append("GET /health by name under the mock root did not answer ok")
    tz = vm_msg(lane, lz, "jz")
    act, se, ce = kv(tz, "AZB-ACTIVE"), kv(tz, "AZB-STARTED-EPOCH"), kv(tz, "CONF-EPOCH")
    print("AZBRIDGE %s pid %s started %s conf %s" % (act, kv(tz, "AZB-PID"), se, ce))
    try:
        fresh = int(se) > int(ce)
    except (TypeError, ValueError):
        fresh = False
    if act != "active" or not fresh:
        why.append("azbridge is not active with a start after its configuration file's clock")
    ok = not why
    record(lane, "svc", {"ok": ok, "why": why, "image": inputs["image"]})
    print("SERVICES: %s" % ("PASS (server %s and database running; health ok; azbridge started %s s after its configuration)" % (inputs["image"], int(se) - int(ce)) if ok else "FAIL (" + "; ".join(why) + ")"))
    return 0 if ok else 1


def do_listencheck(lane, lh, real=True):
    lane = check_lane(lane, real)
    if not (load_rec(lane, "boot") or {}).get("ok"):
        die(4, "REFUSED: BOOT: DONE first")
    n = (json.loads(need(lane, lh, "hyco-show")).get("properties") or {}).get("listenerCount")
    print("HYCO %s listenerCount %s" % (lh, n))
    if isinstance(n, int) and n >= 1:
        record(lane, "listen", {"ok": True, "n": n, "label": lh})
        print("LISTENER: PASS (listenerCount %d)" % n)
        return 0
    print("LISTENER: NOT YET (listenerCount %s; one read a minute, at most 5)" % n)
    return 2


def do_storecheck(lane, lb, la, real=True):
    """STORE: PASS only when the after read names exactly the before read's records, the count kept (X307's three plus
    at most one server sign-in session record; this kit writes no record), the before read being the one the precheck
    judged (before any write) and the after read after the lane's restart (restart in MODE ON, restart-back in MODE OFF)."""
    lane = check_lane(lane, real)
    pre = load_rec(lane, "pre")
    led = ledger_load(lane)
    rs = [x for x in led if x["entry"] == restart_entry(lane)]
    up = led[:1]
    if not pre or not pre.get("ok") or pre.get("store_label") != lb:
        die(4, "REFUSED: %s is not the js read the precheck PASSED on" % lb)
    if not rs:
        die(4, "REFUSED: %s is not in the ledger" % restart_entry(lane))
    if up and rc_clock(lane, lb) >= rc_clock(lane, up[0]["label"]):
        die(4, "REFUSED: %s was not read before the first write" % lb)
    if rc_clock(lane, la) <= rc_clock(lane, rs[0]["label"]):
        die(4, "REFUSED: %s was not read after %s" % (la, restart_entry(lane)))
    nb, bnames, bwhy = store_of(vm_msg(lane, lb, "js"))
    na, anames, awhy = store_of(vm_msg(lane, la, "js"))
    for tag, n, names in (("BEFORE", nb, bnames), ("AFTER", na, anames)):
        print("STORE %s RECORDS %s" % (tag, n))
        for x in names:
            print("STORE %s RECORD-NAME %s" % (tag, hexmask(x)))
    why = ["before: " + w for w in bwhy] + ["after: " + w for w in awhy]
    if nb is None or na != nb:
        why.append("the count is not kept (%s -> %s)" % (nb, na))
    sb, sa = (kv(vm_msg(lane, l, "js"), "RECORDS-SHA") for l in (lb, la))
    print("STORE RECORDS-SHA before %s after %s" % (sb, sa))
    if sa != sb:
        why.append("the record files are not byte-equal (RECORDS-SHA differs)")
    hb, ha = (kv(vm_msg(lane, l, "js"), "RECORDS-NAMES-SHA") for l in (lb, la))
    print("STORE RECORDS-NAMES-SHA before %s after %s" % (hb, ha))
    if hb is None or ha != hb:
        why.append("the set of record names is not kept (RECORDS-NAMES-SHA differs)")
    if hb != pre.get("store_names_sha"):
        why.append("the before read's RECORDS-NAMES-SHA is not the one the precheck recorded")
    if anames != bnames:
        gone = [x for x in bnames if x not in anames]
        new = [x for x in anames if x not in bnames]
        why.append("the names are not the before names (gone: %s; new: %s)" % ("; ".join(gone) or "none", "; ".join(new) or "none"))
    ok = not why
    record(lane, "store", {"ok": ok, "why": why, "n": na, "kept": nb})
    print("STORE: %s" % ("PASS (RECORDS %d before, %d after: the same names, RECORDS-NAMES-SHA kept, the same bytes)" % (nb, na) if ok else "FAIL (" + "; ".join(why) + "): STOP (logged out first), the VM as it stands"))
    return 0 if ok else 1


PAGE_LINE = re.compile(r"JP (\S+) rc (\S*) \| http (\S*) \| type (.*?) \| size (\S*) \| text (.*)")
LOC_LINE = re.compile(r"JP-LOC (\S+) scheme (\S*) \| host (\S*) \| path (\S*)")


def pages_of(t):
    """jp's answer judged: /panel/entry 200 text/html; charset=utf-8 titled with no Location; /oxpd1/signin 302 with
    ONE Location of scheme https, host login.microsoftonline.com and the tenant's authorize path. A Location field holding
    `?`, `#`, `=` or `&` (a query reached the answer) is a FAIL and is never printed by this judge."""
    got, loc = {}, {}
    why = []
    for l in t.splitlines():
        m = LOC_LINE.fullmatch(l)
        if m:
            p = m.group(1)
            if p in loc:
                why.append("%s carried two Locations" % p)
            loc[p] = {"scheme": m.group(2), "host": m.group(3), "path": m.group(4)}
            continue
        if l.startswith("JP-LOC"):
            why.append("a Location line off its form (not printed)")
            continue
        m = PAGE_LINE.fullmatch(l)
        if not m:
            continue
        p = m.group(1)
        if p in got:
            why.append("%s answered twice" % p)
        got[p] = {"rc": m.group(2), "http": m.group(3), "type": m.group(4), "size": m.group(5), "text": m.group(6)}
    for p, v in loc.items():
        if any(c in x for x in v.values() for c in "?#=&"):
            why.append("%s: a Location field holds a query or fragment character: the query reached the answer (NEVER printed): STOP" % p)
            v.update(scheme="<withheld>", host="<withheld>", path="<withheld>")
    e, s = got.get("/panel/entry"), got.get("/oxpd1/signin")
    g = got.get("/panel/apps")
    if g is None:
        why.append("no JP line for /panel/apps")
    elif g["rc"] != "0" or g["http"] != "403" or g["type"] != HTML_TYPE or g["text"] != "yes":
        why.append("/panel/apps: rc %s | http %s | type %s | text %s (want rc 0 | http 403 | type %s | text yes)" % (
            g["rc"], g["http"], g["type"] or "(none)", g["text"], HTML_TYPE))
    if "/panel/apps" in loc:
        why.append("/panel/apps answered with a Location")
    if e is None:
        why.append("no JP line for /panel/entry")
    elif e["rc"] != "0" or e["http"] != "200" or e["type"] != HTML_TYPE or e["text"] != "yes":
        why.append("/panel/entry: rc %s | http %s | type %s | text %s (want rc 0 | http 200 | type %s | text yes)" % (
            e["rc"], e["http"], e["type"] or "(none)", e["text"], HTML_TYPE))
    if "/panel/entry" in loc:
        why.append("/panel/entry answered with a Location")
    if s is None:
        why.append("no JP line for /oxpd1/signin")
    elif s["rc"] != "0" or s["http"] != "302":
        why.append("/oxpd1/signin: rc %s | http %s | type %s | text %s (want rc 0 | http 302 to Microsoft's sign-in)" % (
            s["rc"], s["http"], s["type"] or "(none)", s["text"]))
    lo = loc.get("/oxpd1/signin")
    if lo is None:
        why.append("/oxpd1/signin answered with no Location")
    elif (lo["scheme"], lo["host"], lo["path"]) != (LOC_SCHEME, LOC_HOST, LOC_PATH):
        why.append("/oxpd1/signin's Location is %s://%s%s (want %s://%s%s)" % (lo["scheme"], lo["host"], lo["path"], LOC_SCHEME, LOC_HOST, LOC_PATH))
    for p in (POST_ENTRY, POST_PHONE):
        g = got.get(p)
        if g is None:
            why.append("no JP line for " + p)
        elif g["rc"] != "0" or g["http"] != "400" or g["type"] != HTML_TYPE or g["text"] != "yes":
            why.append("%s: rc %s | http %s | type %s | text %s (want rc 0 | http 400 | type %s | text yes: the SignInAgain page, nothing started)" % (
                p, g["rc"], g["http"], g["type"] or "(none)", g["text"], HTML_TYPE))
        if p in loc:
            why.append("%s answered with a Location" % p)
    st = got.get(STATE)
    if st is None:
        why.append("no JP line for " + STATE)
    elif (st["rc"], st["http"], st["type"], st["size"]) != STATE_SHAPE:
        why.append("%s: rc %s | http %s | type %s | size %s (want rc 0 | http 200 | type image/png | size 67: the wait-ended image of PR 239)" % (
            STATE, st["rc"], st["http"], st["type"] or "(none)", st["size"]))
    if STATE in loc:
        why.append(STATE + " answered with a Location")
    extra = [p for p in list(got) + list(loc) if p not in PAGES]
    if extra:
        why.append("a JP line of another path: " + ", ".join(sorted(set(extra))))
    return got, loc, why


def do_pagecheck(lane, lp, real=True):
    """PAGES: PASS only on `/panel/entry 200 | text/html; charset=utf-8 | text yes` AND `/oxpd1/signin 302` to
    https://login.microsoftonline.com/<tenant>/oauth2/v2.0/authorize (scheme, host and path only), judged after the restart
    only once svccheck PASSed on the stamped main's image, AND /panel/apps with no session 403 showing again_text, AND both
    POSTs (empty form) 400 SignInAgain. A read from before any write is the baseline: it PASSes only when both POSTs
    already answer 400 SignInAgain on the image the VM runs (X440's, 3a52f970: the phone entry and the state route)."""
    lane = check_lane(lane, real)
    rs = [x for x in ledger_load(lane) if x["entry"] == restart_entry(lane)]
    after = bool(rs) and rc_clock(lane, lp) > rc_clock(lane, rs[0]["label"])
    got, loc, why = pages_of(vm_msg(lane, lp, "jp"))
    if after:
        svc = load_rec(lane, "svc") or {}
        if not svc.get("ok") or svc.get("image") != NEW_IMAGE:
            why.append("svccheck has not PASSed on the server image %s (the pages are judged on that image only)" % NEW_IMAGE)
        pb = (load_rec(lane, "pages-before") or {}).get("entry_post")
        ge = got.get(POST_ENTRY)
        if not pb:
            why.append("the before read of %s is not recorded" % POST_ENTRY)
        elif ge is not None and [ge["http"], ge["type"], ge["text"]] != pb:
            why.append("%s answers http %s | type %s | text %s, before the deploy http %s | type %s | text %s (the existing entry changed)" % (
                POST_ENTRY, ge["http"], ge["type"] or "(none)", ge["text"], pb[0], pb[1] or "(none)", pb[2]))
    for p in PAGES:
        g = got.get(p)
        if g:
            print("PAGE %s http %s | type %s | size %s | text %s | rc %s" % (p, g["http"], g["type"], g["size"], g["text"], g["rc"]))
        lo = loc.get(p)
        if lo:
            print("PAGE %s Location scheme %s | host %s | path %s (the query is never printed)" % (p, lo["scheme"], lo["host"], lo["path"]))
    ok = not why
    if not after:
        if rs or ledger_load(lane):
            die(4, "REFUSED: the before read is taken before any write (the ledger holds a write)")
        have = []
        ph, en = got.get(POST_PHONE), got.get(POST_ENTRY)
        if ph is None or ph["rc"] != "0" or ph["http"] != "400" or ph["type"] != HTML_TYPE or ph["text"] != "yes" or POST_PHONE in loc:
            have.append("%s with an empty form is not 400 SignInAgain on the image the VM runs, which has the phone entry (got %s)" % (
                POST_PHONE, "no line" if ph is None else "rc %s | http %s | type %s | text %s" % (ph["rc"], ph["http"], ph["type"] or "(none)", ph["text"])))
        if en is None or en["rc"] != "0" or en["http"] != "400" or en["type"] != HTML_TYPE or en["text"] != "yes" or POST_ENTRY in loc:
            have.append("%s with an empty form is not 400 SignInAgain (got %s)" % (
                POST_ENTRY, "no line" if en is None else "rc %s | http %s | type %s | text %s" % (en["rc"], en["http"], en["type"] or "(none)", en["text"])))
        sb = got.get(STATE)
        if sb is None or (sb["rc"], sb["http"], sb["type"], sb["size"]) != STATE_SHAPE or STATE in loc:
            have.append("%s is not 200 image/png 67 before any write (X440's image serves it: X440 PAGES; got %s)" % (
                STATE, "no line" if sb is None else "rc %s | http %s | type %s | size %s" % (sb["rc"], sb["http"], sb["type"] or "(none)", sb["size"])))
        record(lane, "pages-before", {"ok": not have, "label": lp, "entry_post": [en["http"], en["type"], en["text"]] if en else None,
                                      "state": [sb["http"], sb["type"], sb["size"]] if sb else None})
        print("PAGES-BEFORE: %s" % ("PASS (the phone entry and the existing entry each answer 400 SignInAgain on the image the VM runs: the baseline; the existing entry's answer recorded; the state route 200 image/png %s bytes, as after)" % got[STATE]["size"] if not have else
                                    "FAIL (%s): STOP before any write" % "; ".join(have)))
        return 0 if not have else 1
    record(lane, "pages", {"ok": ok, "why": why, "label": lp})
    print("PAGES: %s" % ("PASS (/panel/entry 200 | %s | start_text yes; /panel/apps 403 | again_text yes; /oxpd1/signin 302 to %s://%s%s; POST /panel/entry/phone 400 SignInAgain and POST /panel/entry 400 SignInAgain, both as before; GET /panel/hub/phone/state 200 image/png 67 bytes)" % (HTML_TYPE, LOC_SCHEME, LOC_HOST, LOC_PATH)
                         if ok else "FAIL (" + "; ".join(why) + ")" + (": STOP (logged out first), the VM as it stands" if after else "")))
    return 0 if ok else 1


FONT_LINE = re.compile(r"FONT (\S+) rc (\S*) \| http (\S*) \| type (.*?) \| size (\S*) \| (forma|sha256) (.*)")


def fonts_of(t):
    """jp's FONT lines: {path: dict}, why-list. A path twice, or a path not the stylesheet or a font route, is a FAIL."""
    got, why = {}, []
    for l in t.splitlines():
        if not l.startswith("FONT "):
            continue
        m = FONT_LINE.fullmatch(l)
        if not m:
            why.append("a FONT line off its form")
            continue
        p = m.group(1)
        if p in got:
            why.append("%s answered twice" % p)
        got[p] = {"rc": m.group(2), "http": m.group(3), "type": m.group(4), "size": m.group(5), "what": m.group(6), "v": m.group(7)}
    extra = [p for p in got if p not in [CSS_PATH] + [r_ for r_, _ in FONT_ROUTES]]
    if extra:
        why.append("a FONT line of another path: " + ", ".join(sorted(extra)))
    return got, why


def font_state(t):
    """('ON'|'OFF'|None, why-list, lines). ON: the stylesheet 200 with HP Forma 3 times; both routes 200 font/ttf, the
    pinned size and sha256. OFF: the stylesheet 200 with HP Forma 0 times; both routes 404. Anything else: None."""
    got, why = fonts_of(t)
    css = got.get(CSS_PATH)
    lines = []
    if css is None:
        why.append("no FONT line for " + CSS_PATH)
        return None, why, lines
    lines.append("FONT %s http %s | type %s | size %s | %s %s | rc %s" % (CSS_PATH, css["http"], css["type"], css["size"], css["what"], css["v"], css["rc"]))
    on, off = [], []
    if css["rc"] != "0" or css["http"] != "200" or not css["type"].startswith("text/css") or css["what"] != "forma" or not re.fullmatch(r"\d+", css["v"]):
        why.append("%s: rc %s | http %s | type %s (want rc 0 | http 200 | text/css)" % (CSS_PATH, css["rc"], css["http"], css["type"] or "(none)"))
    else:
        on.append(css["v"] == str(FORMA_N))
        off.append(css["v"] == "0")
    for route, (name, size, pin) in FONT_ROUTES:
        g = got.get(route)
        if g is None:
            why.append("no FONT line for " + route)
            continue
        lines.append("FONT %s http %s | type %s | size %s | %s %s | rc %s" % (route, g["http"], g["type"], g["size"], g["what"], g["v"], g["rc"]))
        on.append(g["rc"] == "0" and g["http"] == "200" and g["type"] == "font/ttf" and g["size"] == str(size) and g["what"] == "sha256" and g["v"] == pin)
        off.append(g["rc"] == "0" and g["http"] == "404")
    if why:
        return None, why, lines
    if all(on) and len(on) == 3:
        return "ON", why, lines
    if all(off) and len(off) == 3:
        return "OFF", why, lines
    why.append("neither ON (css %d mentions; both routes 200 font/ttf, pinned size and sha256) nor OFF (css 0; both routes 404)" % FORMA_N)
    return None, why, lines


def do_fontcheck(lane, lp, real=True):
    """FONT on a jp read. Before any write it is the lane's starting state (MODE ON wants FONT: OFF, MODE OFF wants
    FONT: ON); after the lane's restart, once svccheck PASSed, it is the result (MODE ON wants FONT: ON, MODE OFF wants
    FONT: OFF). rc 0 only on the state wanted then."""
    lane = check_lane(lane, real)
    mode = mode_of(lane)
    rs = [x for x in ledger_load(lane) if x["entry"] == restart_entry(lane)]
    after = bool(rs) and rc_clock(lane, lp) > rc_clock(lane, rs[0]["label"])
    if not after and ledger_load(lane):
        die(4, "REFUSED: the before read is taken before any write (the ledger holds a write), and an after read after %s" % restart_entry(lane))
    st, why, lines = font_state(vm_msg(lane, lp, "jp"))
    for l in lines:
        print(l)
    want = ("ON" if mode == "on" else "OFF") if after else ("OFF" if mode == "on" else "ON")
    if after:
        svc = load_rec(lane, "svc") or {}
        if not svc.get("ok") or svc.get("image") != NEW_IMAGE:
            why.append("svccheck has not PASSed on the server image %s (the fonts are judged on that image only)" % NEW_IMAGE)
    ok = st == want and not why
    record(lane, "font" if after else "font-before", {"ok": ok, "state": st, "want": want, "why": why, "label": lp})
    if st == "ON":
        txt = "ON (css %d mentions of %s; forma-regular 200 font/ttf %d B sha256 %s...; forma-bold 200 font/ttf %d B sha256 %s...)" % (
            FORMA_N, FORMA_NAME, FONTS[0][1], FONTS[0][2][:12], FONTS[1][1], FONTS[1][2][:12])
    elif st == "OFF":
        txt = "OFF (css 0 mentions of %s; both font routes 404: the printer's own font)" % FORMA_NAME
    else:
        txt = "FAIL (%s)" % "; ".join(why)
    print("FONT: %s%s" % (txt, "" if ok else "; MODE %s wants FONT: %s %s: %s" % (
        mode.upper(), want, "after the restart" if after else "before any write", "STOP" + (" (logged out first), the VM as it stands; no way back for a FONT FAIL after a good boot" if after else ", no write"))))
    return 0 if ok else 1


def do_result(lane, real=True):
    lane = check_lane(lane, real)
    mode = mode_of(lane)
    need_ = ("pages-before", "font-before", "pre") + (("fontblob", "fnt", "cmp") if mode == "on" else ("backcmp",)) + (
        "boot", "svc", "listen", "keep", "store", "pages", "font")
    have = {n: load_rec(lane, n) for n in need_}
    missing = [n for n, v in have.items() if not v or not v.get("ok")]
    if missing:
        die(1, "RESULT: INCOMPLETE OR FAILED (%s)" % ", ".join(missing))
    led = ledger_load(lane)
    sec = (have["boot"].get("secrets") or ["none"])[0]
    m = re.search(r"secrets: ok (\d+) staged", sec)
    line = ("MODE %s | FONT: %s | server %s kept | boot ok done secrets %s | boot env byte-equal | compose %s | health ok | listener %d | store %d kept | pages as before | %d Azure writes (%s), A$%.2f new" % (
        mode.upper(), have["font"]["state"], NEW_IMAGE, m.group(1) if m else "UNREAD",
        ("the x441 backup plus " + FONT_KEY) if mode == "on" else "the x441 backup byte for byte", have["listen"]["n"], have["store"]["kept"],
        len(led) + (1 if mode == "on" else 0), ", ".join(("up-font (2 blobs)" if x["entry"] == "up-font" else x["entry"]) for x in led), sum(x["monthly"] for x in led)))
    record(lane, "result", {"line": line})
    print("RESULT: " + line)
    return 0


# ---------- list and plan (dry run: nothing sent) ----------

def all_scripts():
    return sorted(list(READ_SCRIPTS.items()) + [("jh-template", T_JH), ("jp-template", T_JP), ("fnt-template", T_FNT),
                                                ("cmp-template", T_CMP), ("back-template", T_BACK)])


def do_list(entries=None):
    entries = ENTRIES if entries is None else entries
    n = w = pr = refused = bad = 0
    for k, e in entries["agent"].items():
        n += 1
        print("AGENT %-12s %-8s az %s" % (k, e["kind"], " ".join(e["args"]).replace("@SCRIPT@", "<script %s>" % e.get("script"))))
        if e["kind"] == "refused":
            refused += 1
            continue
        ok, why = entry_ok(k, e)
        if not ok:
            bad += 1
            print("ENTRY-REFUSED %s: %s" % (k, why))
        w += e["kind"] == "write"
        pr += e["kind"] == "probe"
    wt = set(WRITE_TEMPLATES.values())
    reads = [(j, s_) for j, s_ in all_scripts() if j not in wt]
    sp = sum(sha(s_) == PINS[j] for j, s_ in reads)
    up = sum(sha(s_) == PINS[j] for j, s_ in all_scripts() if j in wt)
    for j, s_ in all_scripts():
        print("SCRIPT %-13s %5d characters sha256 %s %s" % (j, len(s_), sha(s_), "= pin" if sha(s_) == PINS[j] else "NOT THE PIN"))
    print("SCRIPT js body sha256 %s %s (vm2995b's body: kit X233's %s... plus the entra/client-secret branch and B3000's names sha and session class)" % (
        sha(JS_BODY), "= pin" if sha(JS_BODY) == JS_BODY_PIN else "NOT THE PIN", JS_BODY_X233[:8]))
    print("LIST: %d entries, %d write entries (%s), %d probe, %d refused entries, %d entries off their form, %d of %d read scripts on "
          "their pins, %d of %d write templates on their pins" % (n, w, ", ".join(k for k, e in entries["agent"].items() if e["kind"] == "write"),
                                                                 pr, refused, bad, sp, len(reads), up, len(wt)))
    return 0 if (w == len(WRITES) and pr == 1 and bad == 0 and refused == len(REFUSED_NAMES) and sp == len(reads) and up == len(wt)
                 and sha(JS_BODY) == JS_BODY_PIN) else 1


PLAN_BEFORE = [  # (kit step, label, entry); the judge lines are the tool's, not az
    ("3", "acct-1", "account-show"), ("3", "roles", "roles-rg"), ("3", "outside", "outside"),
    ("3", "vm-iv-1", "vm-iv"), ("3", "blob-1", "blob-list"), ("3", "hyco-1", "hyco-show"), ("3", "jf-1", "jf"), ("3", "jz-1", "jz"),
    ("3", "js-1", "js"), ("3", "jp-1", "jp"), ("3", "pagecheck", None), ("3", "fontcheck", None), ("3", "precheck", None)]
PLAN_AFTER = [
    ("4", "j1-1", "j1"), ("4", "bootcheck", None),
    ("5", "j5-1", "j5"), ("5", "jh-1", "jh"), ("5", "jz-2", "jz"), ("5", "svccheck", None), ("5", "hyco-2", "hyco-show"),
    ("5", "listencheck", None), ("5", "jf-2", "jf"), ("5", "keepcheck", None), ("5", "js-2", "js"), ("5", "storecheck", None),
    ("5", "jp-2", "jp"), ("5", "pagecheck", None), ("5", "fontcheck", None),
    ("6", "logout", "logout"), ("6", "acct-after", "acct-after")]
PLAN_ON = PLAN_BEFORE + [
    ("4", "up-font", "up-font"), ("4", "blob-2", "blob-list"), ("4", "fontblobcheck", None),
    ("4", "fnt", "fnt"), ("4", "fntcheck", None), ("4", "cmp", "cmp"), ("4", "cmpcheck", None), ("4", "restart", "restart")] + PLAN_AFTER
PLAN_OFF = PLAN_BEFORE + [("4", "back", "back"), ("4", "backcmpcheck", None), ("4", "restart-back", "restart-back")] + PLAN_AFTER


def plan_lines(tag, plan):
    """Print one mode's plan; returns (az commands, writes)."""
    print("PLAN %s 3   login      az login --service-principal --username <appId from the login file> --tenant %s --output json   (the secret on az's own prompt, never on argv)" % (tag, TENANT))
    n, w = 1, 0
    for step, label, entry in plan:
        if entry is None:
            print("PLAN %s %-3s judge  vm2997.py %s <lane> ... (reads saved answers; sends nothing)" % (tag, step, label))
            continue
        e = ENTRIES["agent"][entry]
        if e["kind"] != "after":
            print("PLAN %s %-3s %-12s az account show --output json   (identity check before the call)" % (tag, step, label + "-id"))
            n += 1
        sends = [(label, [{"@FONTBLOB@": b_, "@FONTFILE@": "<lane>/gate/" + f_}.get(a, a) for a in e["args"]]) for b_, (f_, _, _), label in
                 zip(FONT_BLOBS, FONTS, (label, label + "-bold"))] if entry == "up-font" else [(label, list(e["args"]))]
        for lab, args in sends:
            if "@SCRIPT@" in args:
                sid = e["script"]
                if sid in READ_SCRIPTS:
                    txt = "<the %s script, %d characters, sha256 %s...>" % (sid, len(READ_SCRIPTS[sid]), PINS[sid][:12])
                elif sid in ("jh", "jp"):
                    txt = "<the %s template sha256 %s... with the mock root's PEM (file sha256 %s...)>" % (sid, PINS[sid + "-template"][:12], ROOT_SHA[:12])
                elif sid == "fnt":
                    txt = "<the fnt template sha256 %s... with BOOT_PIN %s...: the VM fetches images/fonts-x441/ by its own identity into %s>" % (PINS["fnt-template"][:12], BOOT_PIN[:12], FONT_DIR)
                elif sid == "cmp":
                    txt = "<the cmp template sha256 %s... with BOOT_PIN %s... and compose.json's raw sha256 from the precheck: adds %s=%s, backup x441>" % (PINS["cmp-template"][:12], BOOT_PIN[:12], FONT_KEY, FONT_DIR)
                else:
                    txt = "<the back template sha256 %s... with BOOT_PIN %s... and the backup's raw sha256 from the precheck: compose.json put back from /var/lib/datasec-suite/backups/x441>" % (PINS["back-template"][:12], BOOT_PIN[:12])
                args[args.index("@SCRIPT@")] = txt
            print("PLAN %s %-3s %-12s az %s%s" % (tag, step, lab, " ".join(args), "   [WRITE, once]" if e["kind"] == "write" else "   [PROBE: must be refused]" if e["kind"] == "probe" else ""))
            n += 1
            w += e["kind"] == "write"
    return n, w


def do_plan():
    n1, w1 = plan_lines("ON ", PLAN_ON)
    n2, w2 = plan_lines("OFF", PLAN_OFF)
    print("PLAN: MODE ON %d az commands (%d writes: 2 font uploads, fnt, cmp, restart); MODE OFF %d az commands (%d writes: back, restart-back); nothing sent; NEVER RUN ON AZURE" % (n1, w1, n2, w2))
    return 0


# ---------- the fake az and its VM shims (written by `fakeaz` from THIS build; never the real az) ----------

# The compose fixture the fake VM starts from, shaped like the VM's file: main 2e356dc0's packaging/linux/compose.json
# (MEASURED: `gh api` raw at 2e356dc0, sha256 b63f3d72...) with seat X232's three store keys and six device keys and seat
# X237's two Entra ids (16 members: RELAYED X237 STATUS, its CMP) added to
# services.server.environment (RELAYED: srun2558.py COMPOSE_X232, itself from X232's V-b; the VM's own bytes are
# UNMEASURED, so its formatting is NOT the VM's: the fixture is written with indent 4, the cmp program writes indent 2,
# and the judge compares by canonical dump, never by bytes). The serial is synthetic.
COMPOSE_VM = {"services": {
    "server": {"image": "${SUITE_SERVER_IMAGE}", "pull_policy": "never", "user": "${SUITE_APP_UID}", "read_only": True,
               "ports": ["127.0.0.1:443:8443"],
               "volumes": ["/run/datasec-suite/kv:/run/secrets/suite:ro", "/var/lib/datasec-suite/server:/var/lib/datasec-suite/server"],
               "environment": {"Kestrel__Endpoints__Https__Url": "https://0.0.0.0:8443",
                               "Kestrel__Endpoints__Https__Certificate__Path": "/run/secrets/suite/server-tls-cert-pem",
                               "Kestrel__Endpoints__Https__Certificate__KeyPath": "/run/secrets/suite/server-tls-key-pem",
                               "Suite__HostName": "${SUITE_HOST_NAME}", "Suite__Jobs__SpoolRoot": "/var/lib/datasec-suite/server/spool",
                               "Secrets__RootFolder": "/var/lib/datasec-suite/server/secrets", "Secrets__Partition": "server",
                               "Secrets__KeyFilePath": "/run/secrets/suite/secret-store-key",
                               "Suite__Devices__0__Serial": "SYNTHX237SERIAL", "Suite__Devices__0__Host": "127.0.0.1",
                               "Suite__Devices__0__SoapPort": "7627",
                               "Suite__Devices__0__CertificateSha256": "436488252755208c399c5b3fedc9db026804bc889e664dfb32c5d98138911fac",
                               "Suite__Devices__0__PrinterUri": "ipps://127.0.0.1:631/ipp/print",
                               "Suite__Devices__0__AdminPasswordSecret": "oxpd1/admin/m577",
                               "Suite__Entra__TenantId": "ec01829b-fdcb-4503-9834-eb2ffbd99169",
                               "Suite__Entra__ClientId": "07ae7bd7-6179-46fa-9a69-b523a9e7b625",
                               PANEL_KEY: PANEL_HASH},
               "restart": "unless-stopped", "depends_on": ["db"]},
    "db": {"image": "${SUITE_POSTGRES_IMAGE}", "pull_policy": "never", "environment": {"POSTGRES_PASSWORD_FILE": "/run/secrets/suite/postgres-password"},
           "volumes": ["/run/datasec-suite/db:/run/secrets/suite:ro", "/var/lib/datasec-suite/pg:/var/lib/postgresql/data"],
           "restart": "unless-stopped"}}}
# The planted query value the fake's 302 carries in its Location: it must be absent from every output file (the jp
# script prints scheme, host and path only); the fake's own served.log holds it (the positive control).
QUERY_PLANT = "x237PLANTEDqueryVALUEneverPRINTED"
# The fake instance metadata service's storage token: it must be absent from every lane file and every argv (the fnt
# script holds it in a shell variable and gives it to curl on standard input only); the fake's imds.log is the control
FAKE_TOKEN = "FAKEstorageTOKENx441" + "z" * 24

SHIMS = {
    "sha256sum": "#!/bin/sh\nexec /usr/bin/shasum -a 256 \"$@\"\n",
    "chown": "#!/bin/sh\nexit 0\n",
    "sleep": "#!/bin/sh\nexit 0\n",
    "stat": ("#!/usr/bin/env python3\nimport os,pwd,sys\na=sys.argv[1:]\nf=a[a.index('-c')+1]\np=a[-1]\ntry: s=os.stat(p)\nexcept OSError as e: print('stat: '+str(e)); sys.exit(1)\n"
             "r=f.replace('%a',oct(s.st_mode&0o777)[2:]).replace('%U','root').replace('%Y',str(int(s.st_mtime))).replace('%s',str(s.st_size))\nprint(r)\n"),
    "journalctl": "#!/usr/bin/env python3\nimport json,os\nprint('\\n'.join(json.load(open(os.path.join(os.environ['FAKEAZ_STATE'],'vmstate.json')))['journal']))\n",
    # docker: ps / image ls / inspect / compose stop|start server / run (secret-put only), from the fake VM's state;
    # every call is appended to docker.log. The store is one process at a time: a put while the server runs fails.
    "docker": r'''#!/usr/bin/env python3
import hashlib,json,os,sys
ST=os.environ['FAKEAZ_STATE']
P=os.path.join(ST,'vmstate.json')
v=json.load(open(P))
a=sys.argv[1:]
open(os.path.join(ST,'docker.log'),'a').write(json.dumps(a)+'\n')
fl=lambda n: os.path.exists(os.path.join(ST,n))
def save(): json.dump(v,open(P,'w'),indent=1)
st='running' if v['running'] else 'exited'
if a[0]=='ps':
    print('CTR datasec-suite-server-1 %s %s\nCTR datasec-suite-db-1 running datasec-suite-postgres:16-ce8115080264' % (st, v['server_image'])); sys.exit(0)
if a[0]=='image':
    print('IMG %s\nIMG datasec-suite-postgres:16-ce8115080264' % v['server_image']); sys.exit(0)
if a[0]=='inspect':
    c=a[-1]
    if c!='datasec-suite-server-1': print('Error: No such object: '+c,file=sys.stderr); sys.exit(1)
    f=a[a.index('-f')+1]
    print(f.replace('{{.State.Running}}','true' if v['running'] else 'false').replace('{{.State.Status}}',st).replace('{{.Config.Image}}',v['server_image']).replace('{{json .Config.Env}}',json.dumps(v['env']))); sys.exit(0)
if a[0]=='compose':
    if a[-1]!='server' or a[-2] not in ('stop','start') or a[a.index('--project-name')+1]!='datasec-suite':
        print('fake docker compose: '+' '.join(a),file=sys.stderr); sys.exit(1)
    if a[-2]=='stop':
        if fl('stop-fails'): print('Error response from daemon: stop failed',file=sys.stderr); sys.exit(1)
        if not fl('stop-noop'): v['running']=False
    else:
        if fl('start-fails'): print('Error response from daemon: start failed',file=sys.stderr); sys.exit(1)
        v['running']=True
    save(); sys.exit(0)
if a[0]!='run':
    print('fake docker: refused '+' '.join(a[:2]),file=sys.stderr); sys.exit(1)
for k in ('--rm','--read-only'):
    if k not in a: print('fake docker run: missing '+k,file=sys.stderr); sys.exit(125)
if a[a.index('--pull')+1]!='never' or a[a.index('--network')+1]!='host':
    print('fake docker run: not --pull never --network host',file=sys.stderr); sys.exit(125)
env=dict(l.split('=',1) for l in open(a[a.index('--env-file')+1]).read().splitlines() if '=' in l)
mounts={}
for i,x in enumerate(a):
    if x=='-v':
        src,dst=a[i+1].split(':')[:2]
        VMR=os.path.join(ST,'vm')
        mounts[dst[len(VMR):] if dst.startswith(VMR) else dst]=src
img=[x for x in a if x.startswith('datasec-suite-server:')]
img=img[0] if img else ''
argv=a[a.index(img)+1:] if img else []
if img!=v['server_image']:
    print('Unable to find image locally',file=sys.stderr); sys.exit(125)
def opt(k): return argv[argv.index(k)+1] if k in argv else None
if argv[:1]!=['secret-put']:
    print('fake docker run: no verb this fake serves',file=sys.stderr); sys.exit(2)
name=opt('--name')
if not name or not (name.startswith('oxpd1/admin/') or name=='entra/client-secret'): print('secret-put: refused: name'); sys.exit(2)
if sum(1 for k in env if k.startswith('Secrets__'))!=3: print('secret-put: refused: secret store'); sys.exit(2)
if v['running'] or fl('put-fail'): print('secret-put: failed'); sys.exit(8)
src=(opt('--from-file') or '').replace('/run/secrets/suite',mounts.get('/run/secrets/suite','/nonexistent'))
if not os.path.isfile(src): print('secret-put: refused: file'); sys.exit(2)
b=open(src,'rb').read()
if not b or len(b)>1024 or any(c<0x21 or c>0x7E for c in b): print('secret-put: refused: value shape'); sys.exit(2)
store=os.path.join(mounts.get('/var/lib/datasec-suite/server','/nonexistent'),'secrets','server','records')
os.makedirs(store,exist_ok=True)
json.dump({'format':1,'name':name,'version':1,'payload':'ENCRYPTED'},open(os.path.join(store,hashlib.sha256(name.encode()).hexdigest()+'.record'),'w'))
print('secret-put: stored '+name); sys.exit(0)
''',
    "systemctl": ("#!/usr/bin/env python3\nimport json,os,sys\nv=json.load(open(os.path.join(os.environ['FAKEAZ_STATE'],'vmstate.json')))\na=sys.argv[1:]\n"
                  "if a[0]=='is-active': print('active')\nelif 'MainPID' in a: print(4711+v['boot'])\nelse: print('AZB-T%d' % v['azb_started'])\n"),
    "date": ("#!/usr/bin/env python3\nimport json,os,sys\nv=json.load(open(os.path.join(os.environ['FAKEAZ_STATE'],'vmstate.json')))\n"
             "print(v['azb_started']) if '-d' in sys.argv else os.execv('/bin/date',['/bin/date']+sys.argv[1:])\n"),
    # curl: /health answers ok; /panel/entry and /oxpd1/signin answer as the image the fake VM runs: X226's image (and
    # the flag pages-old) the PREDICTED empty answers (405 with no type; 500 with no type); any other image the prompt
    # page, and /oxpd1/signin a 302 to Microsoft's authorize address WITH A QUERY when the server was created with both
    # Entra ids (flag signin-200: the prompt page anyway; flag loc-us: the .us host)
    "curl": r'''#!/usr/bin/env python3
import json,os,re,sys
ST=os.environ['FAKEAZ_STATE']
v=json.load(open(os.path.join(ST,'vmstate.json')))
a=sys.argv[1:]
c=a[a.index('--cacert')+1] if '--cacert' in a else ''
pem=open(c).read() if c and os.path.exists(c) else ''
H='https://printsuite.mock.datasec-rd.com'
url=a[-1]
hdr=[a[i+1] for i,x in enumerate(a) if x=='-H']
fl=lambda n: os.path.exists(os.path.join(ST,n))
TOKEN='@TOKEN@'
def emit(code,typ,body,loc=''):
    bb=body if isinstance(body,bytes) else body.encode()
    w=a[a.index('-w')+1] if '-w' in a else ''
    w=w.replace('\\n','\n').replace('%{http_code}',str(code)).replace('%{content_type}',typ).replace('%{size_download}',str(len(bb))).replace('%{redirect_url}',loc)
    o=a[a.index('-o')+1] if '-o' in a else None
    if o and not ('--fail' in a and code>=400): open(o,'wb').write(bb)
    elif not o and not ('--fail' in a and code>=400): sys.stdout.flush(); sys.stdout.buffer.write(bb); sys.stdout.buffer.flush()
    sys.stdout.write(w)
    if '--fail' in a and code>=400:
        sys.stderr.write('curl: (22) The requested URL returned error: %d\n' % code); sys.exit(22)
    sys.exit(0)
if any(TOKEN in x for x in a):
    sys.stderr.write('FAKE curl: the token is on argv\n'); sys.exit(3)
if url.startswith('http://169.254.169.254/'):
    open(os.path.join(ST,'imds.log'),'a').write(url+'\n')
    if hdr!=['Metadata: true'] or 'resource=https%3A%2F%2Fstorage.azure.com%2F' not in url or fl('imds-fail'):
        emit(400,'application/json','{"error":"invalid_request"}')
    emit(200,'application/json',json.dumps({'access_token':TOKEN,'token_type':'Bearer'}))
if url.startswith('https://sa.example.invalid/'):
    cfg=sys.stdin.read() if a[a.index('--config')+1:a.index('--config')+2]==['-'] else ''
    open(os.path.join(ST,'blobget.log'),'a').write(url+' bearer '+('yes' if cfg=='header = "Authorization: Bearer '+TOKEN+'"\n' else 'no')+'\n')
    if cfg!='header = "Authorization: Bearer '+TOKEN+'"\n' or '--proto' not in a or 'x-ms-version: 2021-08-06' not in hdr:
        emit(403,'application/xml','<Error>AuthorizationFailure</Error>')
    name=url[len('https://sa.example.invalid/images/'):]
    bl=json.load(open(os.path.join(ST,'blobs.json'))).get(name)
    if not bl or not bl.get('d'):
        emit(404,'application/xml','<Error>BlobNotFound</Error>')
    data=open(os.path.join(ST,'blobdata',bl['d']),'rb').read()
    emit(200,'application/octet-stream',data+(b'x' if fl('font-corrupt') else b''))
if pem.count('BEGIN CERTIFICATE')!=1 or 'printsuite.mock.datasec-rd.com:443:127.0.0.1' not in a or not url.startswith(H+'/'):
    sys.stderr.write('curl: (60) SSL certificate problem\n'); sys.exit(60)
if not v['running']:
    sys.stderr.write('curl: (7) Failed to connect\n'); sys.exit(7)
p=url[len(H):]
old=fl('pages-old')
prior=fl('texts-old')
post='--data-binary' in a
mk=lambda x: '<!DOCTYPE html>\n<html><head><meta charset="utf-8"></head><body>\n<p>'+x+'</p>\n</body></html>\n'
page=mk('Sign in to this printer' if prior or fl('pages-notitle') else '@START@')
again=mk('Your session has ended. Sign in again.' if prior or fl('again-old') else '@AGAIN@')
ht='text/html' if fl('pages-plaintype') else 'text/html; charset=utf-8'
loc=''
fd=[x.split('=',1)[1] for x in v['env'] if x.startswith('Suite__Panel__FontDirectory=')]
FORMA='@font-face { font-family: "HP Forma DJR Office"; font-style: normal; font-weight: 400; src: url("/panel/assets/forma-regular.ttf") format("truetype"); }\n@font-face { font-family: "HP Forma DJR Office"; font-style: normal; font-weight: 700; src: url("/panel/assets/forma-bold.ttf") format("truetype"); }\nbody, .v1 { font-family: "HP Forma DJR Office", sans-serif; }'
if p.startswith('/panel/') and hdr!=(['User-Agent:','Accept:','Content-Type: application/x-www-form-urlencoded'] if post else ['User-Agent:','Accept:']):
    code,typ,body=418,'','injected header'
elif post and p=='/panel/entry':
    code,typ,body=(303,'','') if fl('entry-changed') else (400,ht,again)
elif post and p=='/panel/entry/phone':
    code,typ,body=(404,'','') if fl('phone-absent') else (400,ht,again)
elif post:
    code,typ,body=404,'',''
elif p=='/panel/hub/phone/state':
    code,typ,body=(404,'','') if fl('state-absent') else (200,'image/png','P'*67)
elif p=='/health':
    code,typ,body=200,'text/plain','ok'
elif p=='/panel/assets/panel.css':
    code,typ,body=200,'text/css; charset=utf-8','body { margin: 0; }'+((FORMA+'\n') if fd and not fl('css-noforma') else '')
elif p in ('/panel/assets/forma-regular.ttf','/panel/assets/forma-bold.ttf'):
    fp=os.path.join(ST,'vm')+fd[0]+'/'+('HPFormaDJROffice-Regular.ttf' if p.endswith('regular.ttf') else 'HPFormaDJROffice-Bold.ttf') if fd else ''
    code,typ,body=(200,'font/ttf',open(fp,'rb').read()) if fp and os.path.isfile(fp) else (404,'','')
elif p=='/panel/entry':
    code,typ,body=(405,'','') if old else (200,ht,page)
elif p=='/panel/apps':
    code,typ,body=403,ht,again
elif p=='/oxpd1/signin':
    ids=[h.split(':',1)[1].strip() for h in hdr if h.lower().startswith('oxpd.authenticationcontextid:')]
    en=v.get('entra') or []
    if len(ids)!=1 or not re.fullmatch(r'[A-Za-z0-9]{32,128}',ids[0]):
        code,typ,body=400,'text/plain; charset=utf-8','refused'
    elif old:
        code,typ,body=500,'',''
    elif len(en)==2 and not fl('signin-200'):
        code,typ,body=302,'',''
        loc='https://login.microsoftonline.'+('us' if fl('loc-us') else 'com')+'/'+en[0]+'/oauth2/v2.0/authorize?client_id='+en[1]+'&response_type=code&state=@PLANT@&nonce=@PLANT@n&code_challenge=@PLANT@c&code_challenge_method=S256'
        open(os.path.join(ST,'served.log'),'a').write('LOCATION-SERVED '+loc+'\n')
    else:
        code,typ,body=200,ht,page
else:
    code,typ,body=404,'',''
open(os.path.join(ST,'http.log'),'a').write(('POST ' if post else '')+p+'\n')
emit(code,typ,body,loc)
'''.replace("@TOKEN@", FAKE_TOKEN).replace("@PLANT@", QUERY_PLANT).replace("@START@", START_TEXT).replace("@AGAIN@", AGAIN_TEXT).replace("@OLDIMG@", OLD["SUITE_SERVER_IMAGE"]),
}
FAKE_MARK = "FAKE az for vm2997.py"
FAKE_AZ_T = r'''#!/usr/bin/env python3
# FAKE az for vm2997.py (stamp prep B2999, re-cut from vm2995b.py's: X440's after state; the font blobs' bytes kept). Records every argv to $FAKEAZ_LOG (a run-command script by sha256 and
# size), answers from $FAKEAZ_STATE. NOT Azure. Its run-command RUNS the script under /bin/sh in $FAKEAZ_STATE/vm,
# the VM's absolute paths rewritten there, the VM shims of THIS build (vmshim/ beside this file, each checked against
# the pins below) first on PATH for the Linux-only programs. macOS /bin/sh, NOT Ubuntu.
import getpass, hashlib, json, os, re, subprocess, sys, time
SHIM_PINS = json.loads('@SHIM_PINS@')
COMPOSE_VM = json.loads('@COMPOSE_VM@')
a = sys.argv[1:]
ST = os.environ.get("FAKEAZ_STATE", "")
VMR = os.path.join(ST, "vm")
SHIMDIR = os.path.join(os.path.dirname(os.path.realpath(__file__)), "vmshim")
def sj(n, d=None):
    try: return json.load(open(os.path.join(ST, n)))
    except (OSError, ValueError): return d
def wj(n, v): json.dump(v, open(os.path.join(ST, n), "w"), indent=1)
def h(b): return hashlib.sha256(b).hexdigest()
def opt(k, d=None): return a[a.index(k) + 1] if k in a else d
def out(s, rc=0, err=""):
    sys.stdout.write(s + ("\n" if s and not s.endswith("\n") else "")); sys.stderr.write(err); sys.exit(rc)
def flag(n): return os.path.exists(os.path.join(ST, n))
def server_env(benv):
    """The server container's environment as compose creates it (from compose.json and the boot env)."""
    e = json.load(open(os.path.join(VMR, "etc/datasec-suite/compose.json")))["services"]["server"]["environment"]
    r = []
    for k, x in e.items():
        x = str(x).replace("${SUITE_HOST_NAME}", benv.get("SUITE_HOST_NAME", ""))
        r.append(k + "=" + x)
    en = [e.get("Suite__Entra__TenantId"), e.get("Suite__Entra__ClientId")]
    return r + ["PATH=/usr/local/sbin:/usr/bin", "DOTNET_RUNNING_IN_CONTAINER=true"], ([x for x in en] if all(en) else [])
def benv_of():
    return dict(l.split("=", 1) for l in open(os.path.join(VMR, "etc/datasec-suite/boot.env")).read().splitlines() if "=" in l)
logged = list(a)
if "--scripts" in a:
    i = a.index("--scripts"); logged[i + 1] = "<script sha256 %s %d chars>" % (h(a[i + 1].encode())[:12], len(a[i + 1]))
if a[:1] != ["__fake-init"]:
    open(os.environ["FAKEAZ_LOG"], "a").write(json.dumps(logged) + "\n")
if any(x in ("--password", "-p") or x.startswith("--password=") for x in a):
    out("ARGV-PASSWORD", 3)
if a[:1] == ["__fake-init"]:
    st, bootf = a[1], a[2]
    os.makedirs(st); ST = st; VMR = os.path.join(st, "vm")
    for d in ("usr/local/sbin", "etc/datasec-suite", "etc/azbridge", "var/lib/datasec-suite/backups/x226", "var/lib/datasec-suite/backups/x232",
              "var/lib/datasec-suite/backups/x307", "var/lib/datasec-suite/backups/x314", "var/lib/datasec-suite/backups/x325", "var/lib/datasec-suite/backups/x331", "var/lib/datasec-suite/backups/x349", "var/lib/datasec-suite/backups/x408", "var/lib/datasec-suite/backups/x420", "var/lib/datasec-suite/backups/x426",
              "var/lib/datasec-suite/backups/x440", "var/lib/datasec-suite/incoming",
              "var/lib/datasec-suite/server/secrets/server/records", "run/datasec-suite/kv", "run/datasec-suite/db", "proc/sys/kernel/random"):
        os.makedirs(os.path.join(VMR, d), exist_ok=True)
    for n in ("boot.env", "compose.json"):  # kit X237's backups (RELAYED X237 STATUS :69, :127): this kit writes x440, never x307
        open(os.path.join(VMR, "var/lib/datasec-suite/backups/x307", n), "w").write("synthetic X237 backup\n")
    open(os.path.join(VMR, "var/lib/datasec-suite/backups/x314", "boot.env"), "w").write("synthetic X314 backup\n")
    open(os.path.join(VMR, "var/lib/datasec-suite/backups/x325", "boot.env"), "w").write("synthetic X325 backup\n")
    open(os.path.join(VMR, "var/lib/datasec-suite/backups/x331", "boot.env"), "w").write("synthetic X331 backup\n")
    open(os.path.join(VMR, "var/lib/datasec-suite/backups/x349", "boot.env"), "w").write("synthetic X349 backup\n")
    open(os.path.join(VMR, "var/lib/datasec-suite/backups/x408", "boot.env"), "w").write("synthetic X408 backup\n")
    open(os.path.join(VMR, "var/lib/datasec-suite/backups/x420", "boot.env"), "w").write("synthetic X420 backup\n")
    open(os.path.join(VMR, "var/lib/datasec-suite/backups/x426", "boot.env"), "w").write("synthetic X426 backup\n")
    open(os.path.join(VMR, "var/lib/datasec-suite/backups/x440", "boot.env"), "w").write("synthetic X440 backup\n")
    bb = open(bootf, "rb").read()
    open(os.path.join(VMR, "usr/local/sbin/datasec-suite-boot"), "wb").write(bb); os.chmod(os.path.join(VMR, "usr/local/sbin/datasec-suite-boot"), 0o700)
    env = ["SUITE_KV_URI=https://kv.example.invalid", "SUITE_BLOB_ENDPOINT=https://sa.example.invalid",
           "SUITE_IMAGE_BLOB=suite-images-3a52f970d0bb.tar", "SUITE_IMAGE_SHA256=fe578abc399933fb5eccd721a65975f0a3a11a4d5d0be7bc1bf661ce2401a338",
           "SUITE_SERVER_IMAGE=datasec-suite-server:3a52f970d0bb", "SUITE_POSTGRES_IMAGE=datasec-suite-postgres:16-ce8115080264",
           "SUITE_AZBRIDGE_BLOB=azbridge.deb", "SUITE_AZBRIDGE_SHA256=" + "1" * 64, "SUITE_AZBRIDGE_SERVICE=azbridge.service",
           "SUITE_AZBRIDGE_CONFIG_PATH=" + VMR + "/etc/azbridge/azbridge_config.svc.yml", "SUITE_HOST_NAME=printsuite.mock.datasec-rd.com",
           "SUITE_APP_UID=1654", "SUITE_SECRET_NAMES=server-tls-cert-pem,server-tls-key-pem,postgres-password,secret-store-key,oxpd-m577-admin-password,entra-client-secret",
           "SUITE_DATA_DEVICE=/dev/disk/azure/scsi1/lun0"]
    open(os.path.join(VMR, "etc/datasec-suite/boot.env"), "w").write("\n".join(env) + "\n"); os.chmod(os.path.join(VMR, "etc/datasec-suite/boot.env"), 0o600)
    ser = COMPOSE_VM["services"]["server"]["environment"]["Suite__Devices__0__Serial"]
    open(os.path.join(VMR, "etc/datasec-suite/compose.json"), "w").write(json.dumps(COMPOSE_VM, indent=4) + "\n")
    q = os.path.join(VMR, "var/lib/datasec-suite/server/secrets/server/records")
    json.dump({"name": "oxpd1/admin/m577", "value": "SYNTHETIC-NOT-PRINTED"}, open(os.path.join(q, "a1.record"), "w"))
    json.dump({"name": "oxpd1/callback-hashes/" + h(ser.encode()), "value": "SYNTHETIC-NOT-PRINTED"}, open(os.path.join(q, "b2.record"), "w"))
    json.dump({"name": "entra/client-secret", "value": "SYNTHETIC-NOT-PRINTED"}, open(os.path.join(q, "c3.record"), "w"))
    for n in ("server-tls-cert-pem", "server-tls-key-pem", "secret-store-key", "oxpd-m577-admin-password"):
        open(os.path.join(VMR, "run/datasec-suite/kv", n), "w").write("SYNTHETIC-" + n)
    open(os.path.join(VMR, "run/datasec-suite/kv", "entra-client-secret"), "w").write("SYNTHx237EntraClientSecret" + "Q" * 14)
    open(os.path.join(VMR, "etc/azbridge/azbridge_config.svc.yml"), "w").write("synthetic\n")
    open(os.path.join(VMR, "proc/sys/kernel/random/boot_id"), "w").write("boot-1\n")
    wj("blobs.json", {"suite-images.tar": {"s": 277564928, "sha": "91017ae745b23b86b092091f154da4cec7d58578504d21302243f74911834dab"},
                      "suite-images-86a7a2f13df5.tar": {"s": 277890560, "sha": "227e67f5389014cfe1bc6a1768ca84d659e85f977c721238e0bba32a859ff611"},
                      "suite-images-3a52f970d0bb.tar": {"s": 278254592, "sha": "fe578abc399933fb5eccd721a65975f0a3a11a4d5d0be7bc1bf661ce2401a338"},
                      "suite-images-46522dcb2802.tar": {"s": 278240256, "sha": "8a39c3b4d6d83a478ae95801b7f5fde3a497effc6f59f0e529478480ef802e2b"},
                      "suite-images-dd17b4cfde65.tar": {"s": 278239744, "sha": "052ab3d267f639d3353081d2135a18fd368d4f66b1b8c1e7bd39600569a25cc1"},
                      "suite-images-da93e8ed1006.tar": {"s": 278237696, "sha": "8ee1df12f69c1f80ec10397941a1a8f9343824504d51c4944765631d8f765b48"},
                      "suite-images-a6245b774fd7.tar": {"s": 278133248, "sha": "28eb52df1eb6c9eb889d21eab3f3466c86d93c931f1c23f676249e413e55cfc0"},
                      "suite-images-afe5ebfa6e71.tar": {"s": 278092800, "sha": "5d140167e43fc5a59f969dd79a0584146584604f46fedb8293a1d57b93efc3ae"},
                      "suite-images-f25abc4c2a68.tar": {"s": 278092800, "sha": "2f6cf71d3b87076ab06ef81e652239e0e173067c1a371b1d6216f3baa6bb7009"},
                      "suite-images-c3f26116536e.tar": {"s": 278071808, "sha": "2d21cea5a5600573db0632c020a9f4f0754b437808029449c898fa29e2dcfd47"},
                      "suite-images-89f9a3b54745.tar": {"s": 278070272, "sha": "bfc464d98aaabf0dbb915ad61c1534acb67d2a059b53b4480106d9596e387b2a"},
                      "azbridge.deb": {"s": 25461876, "sha": "1" * 64}})
    se, en = server_env(dict(l.split("=", 1) for l in env))
    wj("vmstate.json", {"server_image": "datasec-suite-server:3a52f970d0bb", "running": True, "azb_started": 1000, "conf_epoch": 999,
                        "listeners": 1, "boot": 1, "journal": ["datasec-suite-boot: boot: ok done"], "env": se, "entra": en})
    out("FAKE-INIT %s" % st)
acct = sj("acct.json", {})
if a[:1] == ["login"]:
    s = getpass.getpass("Password: ")
    open(os.path.join(ST, "loggedin"), "w").write(h(s.encode()))
    out("[]")
if a[:1] == ["logout"]:
    if os.path.exists(os.path.join(ST, "loggedin")): os.replace(os.path.join(ST, "loggedin"), os.path.join(ST, "loggedout"))
    out("")
if a[:2] == ["account", "show"]:
    if not os.path.exists(os.path.join(ST, "loggedin")): out("", 1, "Please run 'az login' to setup account.\n")
    out(json.dumps(acct))
if a[:2] == ["group", "create"]:
    if flag("breach"): out(json.dumps({"name": opt("--name")}))
    out("", 1, "(AuthorizationFailed) The client does not have authorization to perform action 'Microsoft.Resources/subscriptions/resourcegroups/write'\n")
if a[:3] == ["role", "assignment", "list"]: out("[]")
if a[:2] == ["vm", "get-instance-view"]: out(json.dumps(["ProvisioningState/succeeded", "PowerState/running"]))
if a[:3] == ["storage", "blob", "list"]:
    out(json.dumps([{"n": k, "s": v["s"]} for k, v in sorted(sj("blobs.json").items())]))
if a[:3] == ["storage", "blob", "upload"]:
    b, n = sj("blobs.json"), opt("--name")
    if n in b and opt("--overwrite", "false") != "true":
        out("", 1, "ERROR: The specified blob already exists.\nRequestId:x\nErrorCode:BlobAlreadyExists\nIf you want to overwrite the existing one, please add --overwrite in your command.\n")
    data = open(opt("--file"), "rb").read()
    os.makedirs(os.path.join(ST, "blobdata"), exist_ok=True)
    if n.startswith("fonts-x441/"): open(os.path.join(ST, "blobdata", h(data)), "wb").write(data)
    b[n] = {"s": len(data), "sha": h(data), "d": h(data) if n.startswith("fonts-x441/") else ""}; wj("blobs.json", b)
    out(json.dumps({"etag": "\"0x1\"", "lastModified": "2026-12-05T00:00:00+00:00"}))
if a[:2] == ["resource", "show"]:
    out(json.dumps({"name": "lab-to-server", "properties": {"listenerCount": sj("vmstate.json")["listeners"], "requiresClientAuthorization": True}}))
if a[:2] == ["vm", "restart"]:
    v, b = sj("vmstate.json"), sj("blobs.json")
    env = benv_of()
    boot = open(os.path.join(VMR, "usr/local/sbin/datasec-suite-boot")).read()
    v["boot"] += 1
    open(os.path.join(VMR, "proc/sys/kernel/random/boot_id"), "w").write("boot-%d\n" % v["boot"])
    j = ["datasec-suite-boot: env: ok every key present", "datasec-suite-boot: disk: skipped already mounted"]
    names = env["SUITE_SECRET_NAMES"].split(",")
    kvd = os.path.join(VMR, "run/datasec-suite/kv")
    for f_ in os.listdir(kvd):
        os.replace(os.path.join(kvd, f_), os.path.join(VMR, "run", "kv-old-" + f_))  # /run is a memory file system: gone at a boot
    bad = None
    for n in names:
        if n == "entra-client-secret" and flag("kv-403-entra"):
            bad = "datasec-suite-boot: secrets: failed %s not readable after 30 tries (HTTP 403)" % n
            break
        if n == "postgres-password":
            continue
        val = ("SYNTHx237EntraClientSecret" + "Q" * 14 + ("\n" if flag("secret-lf") else "")) if n == "entra-client-secret" else "SYNTHETIC-" + n
        open(os.path.join(kvd, n), "w").write(val)
    if bad:
        # the boot stops at its first failed step; the old container comes back by its restart policy (unless-stopped)
        j.append(bad)
        v["journal"] = j
        wj("vmstate.json", v)
        out(json.dumps({}))
    j.append("datasec-suite-boot: secrets: ok %d staged" % len(names))
    if flag("wipe-store"):
        q = os.path.join(VMR, "var/lib/datasec-suite/server/secrets/server/records")
        os.replace(os.path.join(q, "b2.record"), os.path.join(VMR, "run", "b2.record.moved"))
    blob = b.get(env["SUITE_IMAGE_BLOB"])
    if not blob or blob["sha"] != env["SUITE_IMAGE_SHA256"]:
        j.append("datasec-suite-boot: image: failed digest mismatch, the file moved to quarantine"); v["running"] = False
    else:
        j.append("Loaded image: " + env["SUITE_SERVER_IMAGE"])
        j.append("datasec-suite-boot: image: ok loaded " + env["SUITE_IMAGE_BLOB"])
        v["conf_epoch"] = 2000 + 100 * v["boot"]
        fixed = 'systemctl restart "$SUITE_AZBRIDGE_SERVICE"' in boot
        v["azb_started"] = v["conf_epoch"] + 1 if fixed else v["conf_epoch"] - 1
        v["listeners"] = 1 if fixed else 0
        j += ["datasec-suite-boot: azbridge: ok installed and enabled", "datasec-suite-boot: containers: ok compose up", "datasec-suite-boot: boot: ok done"]
        v["server_image"], v["running"] = env["SUITE_SERVER_IMAGE"], True
        v["env"], v["entra"] = server_env(env)
    v["journal"] = j
    wj("vmstate.json", v)
    os.utime(os.path.join(VMR, "etc/azbridge/azbridge_config.svc.yml"), (v["conf_epoch"], v["conf_epoch"]))
    out(json.dumps({}))
if a[:3] == ["vm", "run-command", "invoke"]:
    for n, pin in sorted(SHIM_PINS.items()):
        try: got = h(open(os.path.join(SHIMDIR, n), "rb").read())
        except OSError: got = None
        if got != pin: out("", 2, "FAKE az: the VM shim %s is not this build's (%s)\n" % (n, (got or "missing")[:12]))
    sc = a[a.index("--scripts") + 1]
    # the VM's paths are rewritten into the fake's folder, except the font member's VALUE where a program holds it as a
    # JSON string ("/var/lib/datasec-suite/server/fonts" followed by its closing quote): compose.json keeps the VM's value
    rx = re.compile(r"(/usr/local/sbin/|/etc/datasec-suite/|/etc/azbridge/|/var/lib/datasec-suite(?!/server/fonts\")|/run/x237|/run/datasec-suite/|/proc/sys/kernel/random/boot_id)")
    sc2 = rx.sub(lambda m: VMR + m.group(1), sc)
    env = {"PATH": SHIMDIR + ":/usr/bin:/bin", "FAKEAZ_STATE": ST, "LANG": "C"}
    p = subprocess.run(["/bin/sh", "-c", sc2], capture_output=True, text=True, env=env, timeout=60)
    so = p.stdout.replace(VMR, "")
    se = p.stderr.replace(VMR, "")
    msg = ("Enable succeeded: \n[stdout]\n" + so + "\n[stderr]\n" + se)[-4096:]
    out(json.dumps({"value": [{"code": "ProvisioningState/succeeded", "displayStatus": "Provisioning succeeded", "level": "Info", "message": msg}]}))
out("", 2, "FAKE az: no answer for %s\n" % " ".join(a[:4]))
'''
SHIM_PINS = {n: sha(b) for n, b in SHIMS.items()}
FAKE_AZ = FAKE_AZ_T.replace("@SHIM_PINS@", json.dumps(SHIM_PINS, sort_keys=True)).replace("@COMPOSE_VM@", json.dumps(COMPOSE_VM, sort_keys=False))


def do_fakeaz(folder):
    if os.path.exists(folder):
        die(4, "FAKEAZ: REFUSED %s exists (a NEW folder only)" % folder)
    os.makedirs(os.path.join(folder, "vmshim"))
    p = os.path.join(folder, "az")
    open(p, "w").write(FAKE_AZ)
    os.chmod(p, 0o755)
    for n, body in sorted(SHIMS.items()):
        q = os.path.join(folder, "vmshim", n)
        open(q, "w").write(body)
        os.chmod(q, 0o755)
        print("FAKE-SHIM %-10s sha256 %s" % (n, sha(body)))
    try:
        tool = dep.sha_file(os.path.abspath(__file__))
    except OSError:
        tool = "UNREAD"
    print("FAKE-BUILD tool vm2997.py sha256 %s" % tool)
    print("FAKEAZ: %s (sha256 %s)" % (p, sha(FAKE_AZ)))
    return 0


def fake_az_ok(path):
    """The az first on PATH, for dryrun: it must exist, must NOT be the real az, and must be THIS build's fake with
    THIS build's VM shims beside it."""
    if not path or not os.path.isfile(path):
        return False, "no az on PATH"
    rp = os.path.realpath(path)
    if rp == os.path.realpath(dep.AZ) or "caskroom/azure-cli" in rp.lower() or "/azure-cli" in rp.lower():
        return False, "the az first on PATH is the REAL az (%s): dryrun runs only against a fake" % rp
    if FAKE_MARK not in open(rp, encoding="utf-8", errors="replace").read(4000):
        return False, "the az first on PATH is not this tool's fake az (%s)" % rp
    got = dep.sha_file(rp)
    if got != sha(FAKE_AZ):
        return False, "the az first on PATH is a fake of ANOTHER build of this tool (sha256 %s...): write a new one with `fakeaz <new folder>`" % got[:12]
    for n, pin in sorted(SHIM_PINS.items()):
        q = os.path.join(os.path.dirname(rp), "vmshim", n)
        g = dep.sha_file(q) if os.path.isfile(q) else None
        if g != pin:
            return False, "the VM shim %s beside the fake is not this build's (%s)" % (n, (g or "missing")[:12])
    return True, rp


# ---------- dryrun: Steps 3-6 of both modes against the fake az on PATH ----------

def grep_count(pattern, path):
    """`/usr/bin/grep -r -c -F` over a folder or file: the total count of matching lines (the instrument the kit names)."""
    p = subprocess.run(["/usr/bin/grep", "-r", "-c", "-F", "--", pattern, path], capture_output=True, text=True)
    tot = 0
    for l in p.stdout.splitlines():
        try:
            tot += int(l.rsplit(":", 1)[-1])
        except ValueError:
            pass
    return tot


def dryrun(work, path, new_boot, boot_pin=BOOT_PIN, pem=None, quiet=False):
    """Steps 3-6 of both modes against the fake az on PATH, with two SYNTHETIC font faces (the real files are never
    copied by this tool): fire = MODE ON in full, then MODE OFF in full on the same fake VM; refuse = the refusals."""
    import contextlib
    az = shutil.which("az")
    ok, why = fake_az_ok(az)
    if not ok:
        die(4, "DRYRUN: REFUSED " + why)
    if os.path.exists(work) or os.path.realpath(work).startswith(os.path.realpath(PROJECT)):
        die(4, "DRYRUN: REFUSED the work folder must be NEW and outside the project")
    os.makedirs(work)
    fdir, sfonts = synthetic_fonts(os.path.join(work, "fonts"))
    real_fonts = use_fonts(sfonts)
    try:
        return dryrun_(work, path, new_boot, boot_pin, pem, quiet, az, fdir, contextlib)
    finally:
        use_fonts(real_fonts)


def dryrun_(work, path, new_boot, boot_pin, pem, quiet, az, fdir, contextlib):
    log = os.path.join(work, "argv.log")
    os.environ["FAKEAZ_LOG"] = log
    open(log, "w").close()
    appid = "11111111-2222-3333-4444-555555555555"
    spf = os.path.join(work, "sp.json")
    json.dump({"appId": appid, "tenant": TENANT, "password": "SYNTH-dryrun-" + "q" * 24}, open(spf, "w"))
    good_acct = {"tenantId": TENANT, "id": SUB, "user": {"type": "servicePrincipal", "name": appid}}
    rec = os.path.join(work, "rec.md")
    open(rec, "w").write("x\n- tenantId %s, id %s\n" % (TENANT, SUB))
    if pem is None:
        pem = "-----BEGIN CERTIFICATE-----\nU1lOVEhFVElDIG1vY2sgcm9vdCBmb3IgdGhlIGRyeXJ1bg==\n-----END CERTIFICATE-----\n"
    rootp = os.path.join(work, "root.crt")
    open(rootp, "w").write(pem)
    GK = dict(pgrep_out="", azb_out="", panes_out="%0 tuesday\n%1 Datasec/OXPd2-X441\n%2 Datasec/OXPd2-X313\n")
    seen = [0]
    results = []
    W = {}

    def delta():
        lines = open(log).read().splitlines()
        new = lines[seen[0]:]
        seen[0] = len(lines)
        return [json.loads(l) for l in new]

    def step(title, want_rc, want_argv, fn, *a, want_out=None, **k):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            try:
                rc = fn(*a, **k)
            except SystemExit as ex:
                rc = ex.code
        d = delta()
        okk = rc == want_rc and (want_argv is None or ([" ".join(x[:len(w_.split())]) for x, w_ in zip(d, want_argv)] == want_argv and len(d) == len(want_argv)))
        if want_out is not None:
            okk = okk and all(s_ in buf.getvalue() for s_ in want_out)
        results.append(okk)
        print("==== %s %s: rc %s (want %s)" % ("PASS" if okk else "FAIL", title, rc, want_rc))
        if not quiet or not okk:
            for l in buf.getvalue().rstrip("\n").splitlines():
                print("   | " + l)
        for x in d:
            print("   AZ-ARGV " + " ".join(x))
        if not d:
            print("   AZ-ARGV (none: nothing reached az)")
        return rc

    def check(title, good):
        results.append(bool(good))
        print("==== %s %s" % ("PASS" if good else "FAIL", title))

    def lane_on(tag, off=False):
        """A new lane (MODE ON, or MODE OFF with off=True) on the current fake VM, through ids and login."""
        lane = os.path.join(work, "lane-" + tag + ("-off" if off else ""))
        os.makedirs(lane)
        open(os.path.join(lane, "beside.txt"), "w").write("Datasec/OXPd2-X313\n")
        K = dict(real=False, az=az, cfgs={"agent": os.path.join(work, "cfg-agent-" + tag + ("-off" if off else ""))}, spfile=spf, gate_kw=GK,
                 boot_pin=boot_pin, root=(rootp, sha(pem.encode())), font_dir=fdir)
        W.update(lane=lane, K=K)
        step("[%s%s] ids" % (tag, " OFF" if off else ""), 0, [], do_ids, lane, real=False, record_line=(rec, 2))
        step("[%s%s] login (secret on the pseudo-terminal)" % (tag, " OFF" if off else ""), 0, ["login --service-principal"], do_login, lane, real=False, az=az,
             cfgs=K["cfgs"], spfile=spf, gate_kw=GK)
        return lane, K

    def world(tag):
        """A new fake VM in X440's after state, and a new MODE ON lane on it."""
        st = os.path.join(work, "state-" + tag)
        os.environ["FAKEAZ_STATE"] = st
        r = subprocess.run([az, "__fake-init", st, new_boot], capture_output=True, text=True)
        if r.returncode != 0:
            die(4, "DRYRUN: the fake az's init failed: " + r.stderr[-300:])
        json.dump(good_acct, open(os.path.join(st, "acct.json"), "w"))
        W.update(st=st)
        lane, K = lane_on(tag)
        return st, lane, K

    A, RCI, UP = "account show", "vm run-command invoke", "storage blob upload"

    def run(title, want, argv, label, entry, want_out=None, **extra):
        kw = dict(W["K"])
        kw.update(extra)
        return step(title, want, argv, do_run, "agent", W["lane"], label, entry, want_out=want_out, **kw)

    def judge(title, want, fn, *a, want_out=None, **k):
        k.setdefault("real", False)
        return step(title, want, [], fn, W["lane"], *a, want_out=want_out, **k)

    def flag(n, on=True):
        p_ = os.path.join(W["st"], n)
        if on:
            open(p_, "w").write("1")
        elif os.path.exists(p_):
            os.replace(p_, p_ + ".moved")

    def vmf(rel):
        return os.path.join(W["st"], "vm", rel)

    def readb(rel):
        return open(vmf(rel), "rb").read()

    def before(tag, want_font):
        run("[%s] run account-show" % tag, 0, [A, A], "acct-1", "account-show")
        run("[%s] run outside (refused as required)" % tag, 0, [A, "group create"], "outside", "outside")
        for entry, label in (("jf", "jf-1"), ("blob-list", "blob-1"), ("js", "js-1"), ("jp", "jp-1")):
            run("[%s] run %s" % (tag, entry), 0, [A, "storage blob list" if entry == "blob-list" else RCI], label, entry)
        judge("[%s] pagecheck before" % tag, 0, do_pagecheck, "jp-1", want_out=["PAGES-BEFORE: PASS"])
        judge("[%s] fontcheck before: FONT: %s" % (tag, want_font), 0, do_fontcheck, "jp-1", want_out=["FONT: " + want_font])

    def through(tag, upto, setup=None):
        """A new world, MODE ON in the kit's order up to and including `upto`; returns (st, lane)."""
        st, lane, K = world(tag)
        if setup:
            setup()
        for sg in ("before", "precheck", "up-font", "fontblobcheck", "fnt", "fntcheck", "cmp", "cmpcheck", "restart", "bootcheck"):
            if sg == "before":
                before(tag, "OFF")
            elif sg == "precheck":
                judge("[%s] precheck" % tag, 0, do_precheck, "jf-1", "blob-1", "js-1", boot_pin=boot_pin, want_out=["PRECHECK: PASS (MODE ON"])
            elif sg == "up-font":
                run("[%s] run up-font (WRITE: two uploads)" % tag, 0, [A, UP, UP], "up-font", "up-font")
                run("[%s] run blob-list" % tag, 0, None, "blob-2", "blob-list")
            elif sg == "fontblobcheck":
                judge("[%s] fontblobcheck" % tag, 0, do_fontblobcheck, "blob-2", want_out=["FONTBLOB: PASS"])
            elif sg == "fnt":
                run("[%s] run fnt (WRITE)" % tag, 0, [A, RCI], "fnt", "fnt")
            elif sg == "fntcheck":
                judge("[%s] fntcheck" % tag, 0, do_fntcheck, "fnt", boot_pin=boot_pin, want_out=["FNT: PASS"])
            elif sg == "cmp":
                run("[%s] run cmp (WRITE)" % tag, 0, [A, RCI], "cmp", "cmp")
            elif sg == "cmpcheck":
                judge("[%s] cmpcheck" % tag, 0, do_cmpcheck, "cmp", boot_pin=boot_pin, want_out=["CMP: PASS"])
            elif sg == "restart":
                run("[%s] run restart (WRITE)" % tag, 0, [A, "vm restart"], "restart", "restart")
                run("[%s] run j1" % tag, 0, [A, RCI], "j1-1", "j1")
            elif sg == "bootcheck":
                judge("[%s] bootcheck" % tag, 0, do_bootcheck, "j1-1", want_out=["BOOT: DONE"])
            if sg == upto:
                break
        return st, lane

    def after(tag, font_want, store_n):
        for entry, label in (("j5", "j5-1"), ("jh", "jh-1"), ("jz", "jz-2")):
            run("[%s] run %s" % (tag, entry), 0, [A, RCI], label, entry)
        judge("[%s] svccheck" % tag, 0, do_svccheck, "j5-1", "jh-1", "jz-2", want_out=["SERVICES: PASS (server " + NEW_IMAGE])
        run("[%s] run hyco-show" % tag, 0, [A, "resource show"], "hyco-2", "hyco-show")
        judge("[%s] listencheck" % tag, 0, do_listencheck, "hyco-2")
        run("[%s] run jf (after)" % tag, 0, [A, RCI], "jf-2", "jf")
        judge("[%s] keepcheck" % tag, 0, do_keepcheck, "jf-2", boot_pin=boot_pin, want_out=["KEEP: PASS"])
        run("[%s] run js (after)" % tag, 0, [A, RCI], "js-2", "js")
        judge("[%s] storecheck" % tag, 0, do_storecheck, "js-1", "js-2", want_out=["STORE: PASS (RECORDS %d before, %d after" % (store_n, store_n)])
        run("[%s] run jp (after)" % tag, 0, [A, RCI], "jp-2", "jp")
        judge("[%s] pagecheck" % tag, 0, do_pagecheck, "jp-2", want_out=["PAGES: PASS"])
        judge("[%s] fontcheck after: FONT: %s" % (tag, font_want), 0, do_fontcheck, "jp-2", want_out=["FONT: " + font_want])

    if path == "fire":
        # MODE ON, the kit's order, with the refusals that must fire on the way
        st, lane, K = world("fire")
        seq = [("account-show", "acct-1", [A, A]), ("roles-rg", "roles", [A, "role assignment list"]),
               ("outside", "outside", [A, "group create"]), ("vm-iv", "vm-iv-1", [A, "vm get-instance-view"]),
               ("blob-list", "blob-1", [A, "storage blob list"]), ("hyco-show", "hyco-1", [A, "resource show"]),
               ("jf", "jf-1", [A, RCI]), ("jz", "jz-1", [A, RCI]), ("js", "js-1", [A, RCI]), ("jp", "jp-1", [A, RCI])]
        for entry, label, argv in seq:
            run("run %s" % entry, 0, argv, label, entry)
        run("REFUSE up-font before the before reads PASS -> exit 3, nothing reached az", 3, [], "up-early", "up-font")
        judge("pagecheck on the BEFORE read (X440's image)", 0, do_pagecheck, "jp-1", want_out=["PAGES-BEFORE: PASS", "PAGE /panel/hub/phone/state http 200 | type image/png | size 67"])
        judge("fontcheck on the BEFORE read: FONT: OFF (the control that must fire: css 0, both routes 404)", 0, do_fontcheck, "jp-1",
              want_out=["FONT: OFF", "FONT /panel/assets/forma-regular.ttf http 404", "FONT /panel/assets/forma-bold.ttf http 404", "FONT /panel/assets/panel.css http 200 | type text/css; charset=utf-8"])
        cmp0, env0 = readb("etc/datasec-suite/compose.json"), readb("etc/datasec-suite/boot.env")
        mode0 = os.stat(vmf("etc/datasec-suite/compose.json")).st_mode & 0o777
        judge("precheck (MODE ON: X440's after state)", 0, do_precheck, "jf-1", "blob-1", "js-1", boot_pin=boot_pin,
              want_out=["PRECHECK: PASS (MODE ON", "STORE BEFORE RECORDS 3", "BEFORE CMP-ENV-N 17", "BEFORE CMP-FONTDIR absent", "BEFORE FNT-DIR none", "BEFORE SUITE_SERVER_IMAGE=" + NEW_IMAGE])
        for nm in ("up-img", "upd", "up-font-2", "fnt-2", "cmp-2"):
            run("REFUSE %s by name -> exit 3, nothing reached az" % nm, 3, [], "never-" + nm, nm)
        run("REFUSE fnt before up-font -> exit 3", 3, [], "fnt-early", "fnt")
        run("REFUSE cmp before fnt -> exit 3", 3, [], "cmp-early", "cmp")
        run("REFUSE back (MODE ON, nothing restarted) -> exit 3", 3, [], "back-early", "back")
        run("run up-font (WRITE: the regular face, then the bold face)", 0, [A, UP, UP], "up-font", "up-font", want_out=["UP-FONT fonts-x441/HPFormaDJROffice-Regular.ttf rc 0", "UP-FONT fonts-x441/HPFormaDJROffice-Bold.ttf rc 0"])
        run("REFUSE fnt before fontblobcheck PASSes -> exit 3", 3, [], "fnt-noblob", "fnt")
        run("run blob-list", 0, [A, "storage blob list"], "blob-2", "blob-list")
        judge("fontblobcheck", 0, do_fontblobcheck, "blob-2", want_out=["FONTBLOB: PASS"])
        run("run fnt (WRITE: the VM fetches both by its own identity)", 0, [A, RCI], "fnt", "fnt")
        judge("fntcheck", 0, do_fntcheck, "fnt", boot_pin=boot_pin, want_out=["FNT: PASS"])
        fd_ = vmf(FONT_DIR.lstrip("/"))
        check("the fake VM after fnt: the font folder holds the two faces, each its synthetic pin and mode 444; compose.json and the boot env byte-equal",
              sorted(os.listdir(fd_)) == sorted(f for f, _, _ in FONTS) and all(dep.sha_file(os.path.join(fd_, f)) == s_ and oct(os.stat(os.path.join(fd_, f)).st_mode & 0o777) == "0o444" for f, _, s_ in FONTS)
              and readb("etc/datasec-suite/compose.json") == cmp0 and readb("etc/datasec-suite/boot.env") == env0)
        run("REFUSE the restart before cmp -> exit 3", 3, [], "rs-early", "restart")
        run("run cmp (WRITE)", 0, [A, RCI], "cmp", "cmp")
        judge("cmpcheck", 0, do_cmpcheck, "cmp", boot_pin=boot_pin, want_out=["CMP: PASS", "18 members"])
        cj0, cj1 = json.loads(cmp0), json.loads(readb("etc/datasec-suite/compose.json"))
        e1 = cj1["services"]["server"]["environment"]
        fdv = e1.pop(FONT_KEY, None)
        check("the fake VM after cmp: compose.json = the old one plus exactly %s=%s (canonical), the x441 backup byte-equal to the old file, mode 0600; the boot env byte-equal" % (FONT_KEY, FONT_DIR),
              fdv == FONT_DIR and json.dumps(cj0, sort_keys=True) == json.dumps(cj1, sort_keys=True) and readb("var/lib/datasec-suite/backups/x441/compose.json") == cmp0
              and oct(os.stat(vmf("var/lib/datasec-suite/backups/x441/compose.json")).st_mode & 0o777) == "0o600" and readb("etc/datasec-suite/boot.env") == env0)
        run("run restart (WRITE)", 0, [A, "vm restart"], "restart", "restart")
        run("run j1", 0, [A, RCI], "j1-1", "j1")
        judge("bootcheck", 0, do_bootcheck, "j1-1", want_out=["BOOT: DONE", "image: ok loaded " + NEW_BLOB])
        after("fire", "ON", 3)
        judge("result (MODE ON)", 0, do_result, want_out=["RESULT: MODE ON | FONT: ON | server " + NEW_IMAGE + " kept", "5 Azure writes (up-font (2 blobs), fnt, cmp, restart), A$0.00 new"])
        run("REFUSE back when every judge PASSed -> exit 3, nothing reached az", 3, [], "back-x", "back")
        for nm in ("up-font", "fnt", "cmp", "restart"):
            run("REFUSE a second %s -> exit 3" % nm, 3, [], nm + "-b", nm)
        run("run logout", 0, [A, "logout"], "logout", "logout")
        run("run acct-after", 0, [A], "acct-after", "acct-after", want_out=["LOGGED-OUT: PASS"])
        cmp_on = readb("etc/datasec-suite/compose.json")
        # MODE OFF on the same fake VM, in its own lane
        lane_on("fire", off=True)
        run("[OFF] REFUSE back before the before reads -> exit 3", 3, [], "back-early", "back")
        before("fire OFF", "ON")
        judge("[OFF] precheck (MODE OFF: MODE ON's after state)", 0, do_precheck, "jf-1", "blob-1", "js-1", boot_pin=boot_pin,
              want_out=["PRECHECK: PASS (MODE OFF", "BEFORE CMP-ENV-N 18", "BEFORE CMP-FONTDIR " + FONT_DIR])
        for nm in ("up-font", "fnt", "cmp", "restart"):
            run("[OFF] REFUSE %s in MODE OFF -> exit 3, nothing reached az" % nm, 3, [], "off-" + nm, nm, want_out=["MODE OFF"])
        run("[OFF] REFUSE restart-back before back -> exit 3", 3, [], "rb-early", "restart-back")
        run("[OFF] run back (WRITE)", 0, [A, RCI], "back", "back")
        run("[OFF] REFUSE restart-back before backcmpcheck PASSes -> exit 3", 3, [], "rb-nocheck", "restart-back")
        judge("[OFF] backcmpcheck", 0, do_backcmpcheck, "back", boot_pin=boot_pin, want_out=["BACKCMP: PASS"])
        check("[OFF] the fake VM after back: compose.json byte for byte the file before MODE ON (the backup), its mode kept; the fonts and the backup stay; the boot env byte-equal",
              readb("etc/datasec-suite/compose.json") == cmp0 and cmp_on != cmp0 and os.path.isdir(fd_) and len(os.listdir(fd_)) == 2
              and os.path.isfile(vmf("var/lib/datasec-suite/backups/x441/compose.json")) and readb("etc/datasec-suite/boot.env") == env0
              and os.stat(vmf("etc/datasec-suite/compose.json")).st_mode & 0o777 == mode0)
        run("[OFF] run restart-back (WRITE)", 0, [A, "vm restart"], "restart-back", "restart-back")
        run("[OFF] run j1", 0, [A, RCI], "j1-1", "j1")
        judge("[OFF] bootcheck (after restart-back)", 0, do_bootcheck, "j1-1", want_out=["BOOT: DONE"])
        after("fire OFF", "OFF", 3)
        judge("[OFF] result (MODE OFF)", 0, do_result, want_out=["RESULT: MODE OFF | FONT: OFF", "2 Azure writes (back, restart-back)"])
        for nm in ("back", "restart-back"):
            run("[OFF] REFUSE a second %s -> exit 3" % nm, 3, [], nm + "-b", nm)
        run("[OFF] run logout", 0, [A, "logout"], "logout", "logout")
        run("[OFF] run acct-after", 0, [A], "acct-after", "acct-after", want_out=["LOGGED-OUT: PASS"])
        allv = [json.loads(l) for l in open(log).read().splitlines()]
        ups = [x for x in allv if x[:3] == ["storage", "blob", "upload"]]
        rss = [x for x in allv if x[:2] == ["vm", "restart"]]
        check("each write reached az once: 2 uploads (the two font blob names, --overwrite false), 2 restarts (restart, restart-back); no image upload",
              len(ups) == 2 and sorted(x[x.index("--name") + 1] for x in ups) == sorted(FONT_BLOBS) and all(x[x.index("--overwrite") + 1] == "false" for x in ups) and len(rss) == 2)
        check("no argv holds a DNS verb, a delete, the secret or the storage token", not any(("dns" in x) or ("delete" in x) or any(("SYNTH-dryrun" in y) or (FAKE_TOKEN in y) for y in x) for x in allv))
        imds, gets = grep_count("resource=", os.path.join(st, "imds.log")), grep_count("bearer yes", os.path.join(st, "blobget.log"))
        tok_lane = sum(grep_count(FAKE_TOKEN, os.path.join(work, d_)) for d_ in os.listdir(work) if d_.startswith("lane-"))
        check("the storage token: the fake IMDS served it %d time(s) (control, want 1) and 2 blob GETs carried it on standard input (want 2, got %d); /usr/bin/grep -r -c finds it %d times in the lanes (want 0)" % (
            imds, gets, tok_lane), imds == 1 and gets == 2 and tok_lane == 0)
        served, leaked = grep_count(QUERY_PLANT, os.path.join(st, "served.log")), grep_count(QUERY_PLANT, lane)
        check("the Location's query: served %d times (control, want >= 1); in the lane %d (want 0)" % (served, leaked), served >= 1 and leaked == 0)
        blobs = json.load(open(os.path.join(st, "blobs.json")))
        check("the fake after: X440's blob kept, the two font blobs kept, the store's three records kept (none added)",
              NEW_BLOB in blobs and all(b_ in blobs for b_ in FONT_BLOBS) and len(os.listdir(vmf("var/lib/datasec-suite/server/secrets/server/records"))) == 3)
    else:
        # R1: identity, every entry's refuse path, the boundary, the refused names
        st, lane, K = world("r1")
        accp = os.path.join(st, "acct.json")
        runnable = [k for k, e in ENTRIES["agent"].items() if e["kind"] != "refused"]
        json.dump(dict(good_acct, tenantId="4012a4e8-0000-0000-0000-000000000000"), open(accp, "w"))
        for i, entry in enumerate(runnable):
            if ENTRIES["agent"][entry]["kind"] == "after":
                continue
            want = 3 if entry in WRITES else 5
            run("REFUSE %s under ANOTHER TENANT -> exit %d" % (entry, want), want, [] if want == 3 else [A], "idt-%d" % i, entry)
        json.dump(dict(good_acct, id="0c57ab37-349c-47ae-a10f-e284a380bbb9"), open(accp, "w"))
        run("REFUSE account-show under ANOTHER SUBSCRIPTION -> exit 5", 5, [A], "ids-x", "account-show")
        json.dump(dict(good_acct, user={"type": "user", "name": "someone@datasec-rd.com"}), open(accp, "w"))
        run("REFUSE roles-rg under a user sign-in, not the agent -> exit 5", 5, [A], "idu-x", "roles-rg")
        json.dump(good_acct, open(accp, "w"))
        run("REFUSE a read before the boundary proof -> exit 5, only `account show`", 5, [A], "vm-iv-0", "vm-iv")
        open(os.path.join(st, "breach"), "w").write("1")
        run("REFUSE the probe answered rc 0 -> BOUNDARY: BREACHED exit 8", 8, [A, "group create"], "outside", "outside")
        os.replace(os.path.join(st, "breach"), os.path.join(st, "breach.moved"))
        run("REFUSE the probe a second time -> exit 3", 3, [A], "outside-2", "outside")
        run("REFUSE a label ending -bold -> exit 3", 3, [], "x-bold", "vm-iv")
        step("REFUSE mode owner -> exit 3", 3, [], do_run, "owner", lane, "own-x", "vm-iv", **K)
        for nm in REFUSED_NAMES:
            run("REFUSE %s by name -> exit 3" % nm, 3, [], "never-" + nm, nm)
        # R2: the precheck's refusals (MODE ON), the font files beside the tool, the up-font forms
        st, lane, K = world("r2")
        before("r2", "OFF")
        cp_ = vmf("etc/datasec-suite/compose.json")
        c0 = open(cp_).read()
        for tag_, fn_, want_ in (("f", lambda e_: e_.__setitem__(FONT_KEY, FONT_DIR), "compose.json already holds " + FONT_KEY),
                                 ("m", lambda e_: e_.pop("Suite__Jobs__SpoolRoot"), "the environment holds 16 members, not X307's 17"),
                                 ("p", lambda e_: e_.__setitem__(PANEL_KEY, "0" * 64), "compose.json does not hold seat X307's " + PANEL_KEY)):
            cj = json.loads(c0)
            fn_(cj["services"]["server"]["environment"])
            open(cp_, "w").write(json.dumps(cj, indent=4) + "\n")
            run("run jf (compose.json: %s)" % want_, 0, None, "jf-" + tag_, "jf")
            judge("precheck FAILs: " + want_, 1, do_precheck, "jf-" + tag_, "blob-1", "js-1", boot_pin=boot_pin, want_out=[want_, "PRECHECK: FAIL"])
        open(cp_, "w").write(c0)
        envp = vmf("etc/datasec-suite/boot.env")
        e0 = open(envp).read()
        open(envp, "w").write(e0.replace(NEW_IMAGE, "datasec-suite-server:46522dcb2802"))
        run("run jf (the boot env on X426's image: X440 not done)", 0, None, "jf-i", "jf")
        judge("precheck FAILs when the VM is not on X440's image", 1, do_precheck, "jf-i", "blob-1", "js-1", boot_pin=boot_pin,
              want_out=["SUITE_SERVER_IMAGE is not on one line with X440's after value"])
        open(envp, "w").write(e0)
        os.makedirs(vmf(FONT_DIR.lstrip("/")))
        os.makedirs(vmf("var/lib/datasec-suite/backups/x441"))
        run("run jf (a font folder and an x441 backup folder there)", 0, None, "jf-d", "jf")
        judge("precheck FAILs on an existing font folder and x441 backup", 1, do_precheck, "jf-d", "blob-1", "js-1", boot_pin=boot_pin,
              want_out=["the font folder " + FONT_DIR + " already exists", "the backup folder x441 already exists"])
        os.replace(vmf(FONT_DIR.lstrip("/")), os.path.join(st, "fonts.moved"))
        os.replace(vmf("var/lib/datasec-suite/backups/x441"), os.path.join(st, "x441.moved"))
        b = json.load(open(os.path.join(st, "blobs.json")))
        b[FONT_BLOBS[1]] = {"s": 1, "sha": "0" * 64, "d": ""}
        json.dump(b, open(os.path.join(st, "blobs.json"), "w"))
        run("run blob-list (a font blob already there)", 0, None, "blob-x", "blob-list")
        judge("precheck FAILs on an existing font blob (never an overwrite)", 1, do_precheck, "jf-1", "blob-x", "js-1", boot_pin=boot_pin,
              want_out=["is already in images/"])
        del b[FONT_BLOBS[1]]
        b0 = dict(b)
        del b[NEW_BLOB]
        json.dump(b, open(os.path.join(st, "blobs.json"), "w"))
        run("run blob-list (X440's blob gone)", 0, None, "blob-y", "blob-list")
        judge("precheck FAILs when X440's blob (fetched again at the restart) is not listed", 1, do_precheck, "jf-1", "blob-y", "js-1", boot_pin=boot_pin,
              want_out=["is not listed"])
        json.dump(b0, open(os.path.join(st, "blobs.json"), "w"))
        judge("precheck PASS (everything restored)", 0, do_precheck, "jf-1", "blob-1", "js-1", boot_pin=boot_pin)
        bad_ = os.path.join(work, "fonts-bad")
        shutil.copytree(fdir, bad_)
        open(os.path.join(bad_, FONTS[0][0]), "ab").write(b"changed")
        run("REFUSE up-font when a font file beside the tool is off its pin -> exit 3, nothing reached az", 3, [], "up-bad", "up-font", font_dir=bad_,
            want_out=["a font file beside this tool is not its pinned size and sha256"])
        upi = ENTRIES["agent"]["up-font"]
        for nm, fn in (("--overwrite true", lambda a_: [("true" if x == "false" else x) for x in a_]),
                       ("no --overwrite", lambda a_: [x for x in a_ if x not in ("--overwrite", "false")]),
                       ("another storage account", lambda a_: [("oxpd2othersa" if x == SA else x) for x in a_]),
                       ("another blob name", lambda a_: [("fonts-x441/other.ttf" if x == "@FONTBLOB@" else x) for x in a_])):
            pl = {"agent": dict(ENTRIES["agent"], **{"up-font": dict(upi, args=fn(list(upi["args"])))})}
            run("REFUSE up-font with %s -> exit 3, nothing reached az" % nm, 3, [], "up-f%d" % len(results), "up-font", entries=pl)
        for ent in ("fnt", "cmp", "restart", "back"):
            ei = ENTRIES["agent"][ent]
            pl = {"agent": dict(ENTRIES["agent"], **{ent: dict(ei, args=[("oxpd2-ca-rg" if x == RG else x) for x in ei["args"]])})}
            run("REFUSE %s in ANOTHER RESOURCE GROUP -> exit 3" % ent, 3, [], "rg-" + ent, ent, entries=pl)
        run("run up-font (WRITE)", 0, [A, UP, UP], "up-font", "up-font")
        run("run blob-list", 0, None, "blob-2", "blob-list")
        judge("fontblobcheck", 0, do_fontblobcheck, "blob-2")
        run("REFUSE fnt rendered from a template off its pin -> exit 3", 3, [], "fnt-t", "fnt", templates={"fnt": T_FNT.replace("umask 022", "umask 000")})
        # R3: the font folder made after the precheck: fnt refuses ON THE VM, nothing written
        os.makedirs(vmf(FONT_DIR.lstrip("/")))
        run("run fnt (WRITE) on a VM whose font folder appeared after jf", 0, [A, RCI], "fnt", "fnt")
        judge("fntcheck FAILs (FNT-FAIL step 1)", 1, do_fntcheck, "fnt", boot_pin=boot_pin, want_out=["FNT-FAIL step 1: the font folder exists", "FNT: FAIL"])
        check("the fake VM after the refused fnt: no download folder, the folder empty", not os.path.exists(vmf("var/lib/datasec-suite/incoming/x441-fonts"))
              and os.listdir(vmf(FONT_DIR.lstrip("/"))) == [])
        run("REFUSE a second fnt -> exit 3", 3, [], "fnt-2b", "fnt")
        run("REFUSE cmp (fntcheck FAILED) -> exit 3", 3, [], "cmp-x", "cmp")
        # R4: a font blob that is not its pin on the VM's fetch: fnt refuses, the folder is not made
        st, lane = through("r4", "fontblobcheck")
        flag("font-corrupt")
        run("run fnt (WRITE) with a blob whose bytes are not the pin", 0, [A, RCI], "fnt", "fnt")
        judge("fntcheck FAILs (step 3: not its pinned sha256)", 1, do_fntcheck, "fnt", boot_pin=boot_pin, want_out=["is not its pinned sha256", "FNT: FAIL"])
        check("the font folder was not made", not os.path.exists(vmf(FONT_DIR.lstrip("/"))))
        # R5: no storage token from the instance metadata service
        st, lane = through("r5", "fontblobcheck")
        flag("imds-fail")
        run("run fnt (WRITE) with the instance metadata service refusing", 0, [A, RCI], "fnt", "fnt")
        judge("fntcheck FAILs (step 2: no storage token)", 1, do_fntcheck, "fnt", boot_pin=boot_pin, want_out=["FNT-FAIL step 2: no storage token"])
        # R6: compose.json changed after jf: cmp refuses ON THE VM, no backup folder, the file as it was
        st, lane = through("r6", "fntcheck")
        cp_ = vmf("etc/datasec-suite/compose.json")
        c6 = open(cp_).read().replace("07ae7bd7-6179-46fa-9a69-b523a9e7b625", "00000000-6179-46fa-9a69-b523a9e7b625")
        open(cp_, "w").write(c6)
        run("run cmp (WRITE) on a VM whose compose.json changed after jf", 0, [A, RCI], "cmp", "cmp")
        judge("cmpcheck FAILs (CMP-FAIL step 1)", 1, do_cmpcheck, "cmp", boot_pin=boot_pin, want_out=["CMP-FAIL step 1: compose.json is not the file jf read", "CMP: FAIL"])
        check("no x441 backup folder, compose.json as it was", not os.path.exists(vmf("var/lib/datasec-suite/backups/x441")) and open(cp_).read() == c6)
        run("REFUSE the restart (cmpcheck FAILED) -> exit 3", 3, [], "restart", "restart")
        # R7: a face gone between fnt and cmp: cmp refuses ON THE VM
        st, lane = through("r7", "fntcheck")
        os.replace(vmf(FONT_DIR.lstrip("/") + "/" + FONTS[1][0]), os.path.join(st, "bold.moved"))
        run("run cmp (WRITE) with the bold face gone", 0, [A, RCI], "cmp", "cmp")
        judge("cmpcheck FAILs (step 1: fnt first)", 1, do_cmpcheck, "cmp", boot_pin=boot_pin, want_out=["is not in the font folder on its pin (fnt first)"])
        # R8: the boot FAILs after cmp: the way back (back, restart-back), backcheck PASS
        st, lane = through("r8", "cmpcheck")
        c8 = open(vmf("var/lib/datasec-suite/backups/x441/compose.json"), "rb").read()
        flag("kv-403-entra")
        run("run restart (WRITE)", 0, [A, "vm restart"], "restart", "restart")
        run("run j1", 0, [A, RCI], "j1-1", "j1")
        judge("bootcheck FAILED (exit 1): STOP", 1, do_bootcheck, "j1-1", want_out=["BOOT: FAILED", "never a second restart"])
        run("REFUSE a second restart -> exit 3", 3, [], "restart-b", "restart")
        flag("kv-403-entra", on=False)
        run("REFUSE restart-back before back -> exit 3", 3, [], "rb-early", "restart-back")
        run("run back (WRITE: the way back, the boot FAILED)", 0, [A, RCI], "back", "back")
        check("compose.json byte for byte the file before cmp (the x441 backup)", open(vmf("etc/datasec-suite/compose.json"), "rb").read() == c8)
        run("run restart-back (WRITE)", 0, [A, "vm restart"], "restart-back", "restart-back")
        for entry, label in (("jf", "jf-b"), ("j5", "j5-b"), ("jh", "jh-b")):
            run("run %s" % entry, 0, None, label, entry)
        judge("backcheck PASS (X440's image runs, compose.json the file before cmp)", 0, do_backcheck, "jf-b", "j5-b", "jh-b", boot_pin=boot_pin,
              want_out=["BACK: PASS (server " + NEW_IMAGE])
        run("REFUSE a second restart-back -> exit 3", 3, [], "rb-2", "restart-back")
        # R9: a FONT FAIL after a good boot (the stylesheet without HP Forma): fontcheck FAILs, KEEP PASSes, no way back
        st, lane = through("r9", "bootcheck")
        flag("css-noforma")
        for entry, label in (("j5", "j5-1"), ("jh", "jh-1"), ("jz", "jz-2")):
            run("run %s" % entry, 0, [A, RCI], label, entry)
        judge("svccheck", 0, do_svccheck, "j5-1", "jh-1", "jz-2")
        run("run jf (after)", 0, [A, RCI], "jf-2", "jf")
        judge("keepcheck PASS", 0, do_keepcheck, "jf-2", boot_pin=boot_pin, want_out=["KEEP: PASS"])
        run("run jp (after)", 0, [A, RCI], "jp-2", "jp")
        judge("fontcheck FAILs on the stylesheet without HP Forma (css 0, routes 200)", 1, do_fontcheck, "jp-2", want_out=["FONT: FAIL", "MODE ON wants FONT: ON after the restart"])
        run("REFUSE back on a FONT FAIL after a good boot (no after judge FAILED) -> exit 3", 3, [], "back", "back")
        flag("css-noforma", on=False)
        os.replace(vmf(FONT_DIR.lstrip("/") + "/" + FONTS[0][0]), os.path.join(st, "reg.moved"))
        run("run jp (the regular face gone after the restart)", 0, [A, RCI], "jp-3", "jp")
        judge("fontcheck FAILs on the regular route 404 (the folder set, a file missing)", 1, do_fontcheck, "jp-3",
              want_out=["FONT /panel/assets/forma-regular.ttf http 404", "FONT: FAIL"])
        run("run jf (the regular face gone)", 0, [A, RCI], "jf-3", "jf")
        judge("keepcheck FAILs on the font folder", 1, do_keepcheck, "jf-3", boot_pin=boot_pin, want_out=["the font folder holds 1 entries, not 2", "KEEP: FAIL"])
        # R10: the store rule carried from vm2995b: a session record kept (4 -> 4) PASS; lost (4 -> 3) FAIL
        SID = "5e55" * 8

        def add_rec():
            json.dump({"name": "sessions/" + SID, "value": "SYNTHETIC-NOT-PRINTED"}, open(vmf("var/lib/datasec-suite/server/secrets/server/records/d4.record"), "w"))
        st, lane = through("r10", "bootcheck", setup=add_rec)
        run("run js (after)", 0, [A, RCI], "js-2", "js")
        judge("storecheck PASS on a kept session record (4 -> 4)", 0, do_storecheck, "js-1", "js-2", want_out=["STORE: PASS (RECORDS 4 before, 4 after"])
        os.replace(vmf("var/lib/datasec-suite/server/secrets/server/records/d4.record"), os.path.join(st, "d4.moved"))
        run("run js (the session record gone)", 0, [A, RCI], "js-3", "js")
        judge("storecheck FAILs on a record lost across the restart (4 -> 3)", 1, do_storecheck, "js-1", "js-3", want_out=["the count is not kept (4 -> 3)", "STORE: FAIL"])
        check("the session id is in no lane file (r10)", grep_count(SID, lane) == 0)
        # R11: MODE OFF on a VM where MODE ON never ran: the before reads FAIL, back refused
        st, lane, K = world("r11")
        lane_on("r11", off=True)
        run("[OFF] run account-show", 0, [A, A], "acct-1", "account-show")
        run("[OFF] run outside", 0, [A, "group create"], "outside", "outside")
        for entry, label in (("jf", "jf-1"), ("blob-list", "blob-1"), ("js", "js-1"), ("jp", "jp-1")):
            run("[OFF] run %s" % entry, 0, None, label, entry)
        judge("[OFF] fontcheck before FAILs: FONT: OFF where MODE OFF wants FONT: ON", 1, do_fontcheck, "jp-1", want_out=["FONT: OFF", "MODE OFF wants FONT: ON before any write"])
        judge("[OFF] precheck FAILs (17 members, the font member absent)", 1, do_precheck, "jf-1", "blob-1", "js-1", boot_pin=boot_pin,
              want_out=["the environment holds 17 members, not 18", "PRECHECK: FAIL (MODE OFF"])
        run("[OFF] REFUSE back -> exit 3", 3, [], "back", "back")
        # R12: MODE OFF, compose.json drifted after the precheck: back refuses ON THE VM, restart-back refused
        st, lane = through("r12", "bootcheck")
        lane_on("r12", off=True)
        before("r12 OFF", "ON")
        judge("[OFF] precheck", 0, do_precheck, "jf-1", "blob-1", "js-1", boot_pin=boot_pin, want_out=["PRECHECK: PASS (MODE OFF"])
        cp_ = vmf("etc/datasec-suite/compose.json")
        c12 = open(cp_).read().replace("07ae7bd7-6179-46fa-9a69-b523a9e7b625", "00000000-6179-46fa-9a69-b523a9e7b625")
        open(cp_, "w").write(c12)
        run("[OFF] run back (WRITE) on a compose.json that is not the backup plus the member", 0, [A, RCI], "back", "back")
        judge("[OFF] backcmpcheck FAILs (BACK-FAIL step 1)", 1, do_backcmpcheck, "back", boot_pin=boot_pin,
              want_out=["BACK-FAIL step 1: the live compose.json is not the backup plus exactly the one font member", "BACKCMP: FAIL"])
        check("[OFF] compose.json untouched by the refused back", open(cp_).read() == c12)
        run("[OFF] REFUSE restart-back (backcmpcheck FAILED) -> exit 3", 3, [], "restart-back", "restart-back")
        # R13: the second login (vm2995b's rule, kept)
        st, lane, K = world("r13")
        step("REFUSE a second login before any LOGGED-OUT read -> exit 3", 3, [], do_login, lane, real=False, az=K["az"], cfgs=K["cfgs"], spfile=spf, gate_kw=GK)
        run("run logout", 0, [A, "logout"], "logout", "logout")
        run("run acct-after", 0, [A], "acct-after", "acct-after", want_out=["LOGGED-OUT: PASS"])
        step("the second login after LOGGED-OUT: PASS and no write -> rc 0, saved as login-2", 0, ["login --service-principal"], do_login, lane, real=False,
             az=K["az"], cfgs=K["cfgs"], spfile=spf, gate_kw=GK, want_out=["LOGIN: the second login of this lane"])
        step("REFUSE a third login -> exit 3", 3, [], do_login, lane, real=False, az=K["az"], cfgs=K["cfgs"], spfile=spf, gate_kw=GK)
        # R14: after a good boot the pages are judged as before (the sign-in start 200: the settings not taken)
        st, lane = through("r14", "bootcheck")
        for entry, label in (("j5", "j5-1"), ("jh", "jh-1"), ("jz", "jz-2")):
            run("run %s" % entry, 0, [A, RCI], label, entry)
        judge("svccheck", 0, do_svccheck, "j5-1", "jh-1", "jz-2")
        flag("signin-200")
        run("run jp (the sign-in start renders the prompt page)", 0, None, "jp-2", "jp")
        judge("pagecheck FAILs on /oxpd1/signin 200", 1, do_pagecheck, "jp-2", want_out=["/oxpd1/signin answered with no Location", "PAGES: FAIL"])
    allv = [json.loads(l) for l in open(log).read().splitlines()]
    check("no argv the fake recorded holds the login secret", not any("SYNTH-dryrun" in y for x in allv for y in x))
    verdict = "PASS" if all(results) else "FAIL"
    print("DRYRUN-ARGV-LOG: %s (%d argv lines)" % (log, len(allv)))
    print("DRYRUN %s: %s (%d of %d steps as wanted; NEVER RUN ON AZURE)" % (path, verdict, sum(results), len(results)))
    return 0 if all(results) else 1


# ---------- selftest ----------

def selftest():
    import contextlib
    res = []

    def case(name, good):
        res.append(bool(good))
        print(("PASS " if good else "FAIL ") + name)

    def code(fn, *a, **k):
        try:
            return fn(*a, **k)
        except SystemExit as e:
            return e.code

    def quiet(fn, *a, **k):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc_ = code(fn, *a, **k)
        return rc_, buf.getvalue()

    root = tempfile.mkdtemp(prefix="b2997a-vm2997-selftest-")
    off = os.path.join(root, "dep2339.py")
    open(off, "wb").write(open(DEP_PATH, "rb").read() + b"\n# changed\n")
    case("control: load_dep refuses a dep2339.py off its pin (exit 4)", code(load_dep, off) == 4)
    case("the lanes are .tools/b2997a-x441 (MODE ON) and .tools/b2997a-x441-off (MODE OFF), the pane Datasec/OXPd2-X441; never beside: vm2995b's nineteen plus X440; a code seat (X313) allowed beside",
         LANE.endswith("/.tools/b2997a-x441") and LANE_OFF.endswith("/.tools/b2997a-x441-off") and OWN_PANE == "Datasec/OXPd2-X441" and NEVER_BESIDE == (
             "Datasec/OXPd2-X238", "Datasec/OXPd2-X233", "Datasec/OXPd2-X232", "Datasec/OXPd2-X228", "Datasec/OXPd2-X227",
             "Datasec/OXPd2-X237", "Datasec/OXPd2-X297", "Datasec/OXPd2-X307", "Datasec/OXPd2-X308", "Datasec/OXPd2-X315",
             "Datasec/OXPd2-X314", "Datasec/OXPd2-X326", "Datasec/OXPd2-X325", "Datasec/OXPd2-X332", "Datasec/OXPd2-X331", "Datasec/OXPd2-X349", "Datasec/OXPd2-X408", "Datasec/OXPd2-X420", "Datasec/OXPd2-X426", "Datasec/OXPd2-X440") and "Datasec/OXPd2-X313" not in NEVER_BESIDE)
    case("the mode is the lane's: ...-off is MODE OFF, every other lane MODE ON; restart in ON, restart-back in OFF",
         mode_of(LANE) == "on" and mode_of(LANE_OFF) == "off" and mode_of(LANE_OFF + "/") == "off" and restart_entry(LANE) == "restart" and restart_entry(LANE_OFF) == "restart-back")
    case("control: a real run refuses a lane that is neither (exit 4)", quiet(check_lane, PROJECT + "/.tools/b2995a-x440", True)[0] == 4)
    case("tenant, subscription, group and VM are dep2339's pins; the agent state folder is .azure-oxpd2-sp", (TENANT, SUB, RG, VMNAME) == (
        "ec01829b-fdcb-4503-9834-eb2ffbd99169", "a6b8fe11-d1b5-4293-8727-b34aba08a705", "oxpd2-dev-rg", "oxpd2-mock-vm-server")
         and dep.CFG["agent"] == AGENT_CFG and AGENT_CFG.endswith("/4_Credentials/.azure-oxpd2-sp"))
    case("OLD is X440's four AFTER values (image 3a52f970d0bb, kept: the image svccheck and pagecheck judge on); the boot env is never written",
         OLD == {"SUITE_IMAGE_BLOB": "suite-images-3a52f970d0bb.tar",
                 "SUITE_IMAGE_SHA256": "fe578abc399933fb5eccd721a65975f0a3a11a4d5d0be7bc1bf661ce2401a338",
                 "SUITE_SERVER_IMAGE": "datasec-suite-server:3a52f970d0bb",
                 "SUITE_SECRET_NAMES": "server-tls-cert-pem,server-tls-key-pem,postgres-password,secret-store-key,oxpd-m577-admin-password,entra-client-secret"}
         and OLD_SHA12 == "3a52f970d0bb" and OLD_BYTES == 278254592 and NEW_IMAGE == OLD["SUITE_SERVER_IMAGE"] and NEW_BLOB == OLD["SUITE_IMAGE_BLOB"]
         and STAMP["base"][:12] == OLD_SHA12 and "upd" in REFUSED_NAMES and "up-img" in REFUSED_NAMES)
    case("THE FONTS: Suite__Panel__FontDirectory = /var/lib/datasec-suite/server/fonts; the two faces at their pinned sizes and sha256 (70003708..., d4a9a851...); the blobs fonts-x441/<name>; the routes and the stylesheet",
         FONT_KEY == "Suite__Panel__FontDirectory" and FONT_DIR == "/var/lib/datasec-suite/server/fonts"
         and FONTS == (("HPFormaDJROffice-Regular.ttf", 118868, "70003708676c0777eeecf0a9e58026e3f716d65684093d1467576a508a507984"),
                       ("HPFormaDJROffice-Bold.ttf", 117536, "d4a9a8514d2505c2554d3e669d4de18ec2f4f66ad20f9e5ac4c3ffeaeeed908f"))
         and FONT_BLOBS == ("fonts-x441/HPFormaDJROffice-Regular.ttf", "fonts-x441/HPFormaDJROffice-Bold.ttf")
         and [r_ for r_, _ in FONT_ROUTES] == ["/panel/assets/forma-regular.ttf", "/panel/assets/forma-bold.ttf"] and CSS_PATH == "/panel/assets/panel.css"
         and (FORMA_NAME, FORMA_N) == ("HP Forma DJR Office", 3) and ENV_N == 17)
    good_, lines_ = font_files_ok(HERE)
    case("the two font files beside this tool are on their pins (read, never copied): " + "; ".join(lines_), good_)
    case("KEPT pins: BOOT_PIN dcaece3c..., POSTGRES_IMAGE 16-ce8115080264, the mock root 650c9e06..., EXISTING A$116.37 (X440's BOARD)",
         BOOT_PIN.startswith("dcaece3cbaf7") and POSTGRES_IMAGE == "datasec-suite-postgres:16-ce8115080264" and ROOT_SHA.startswith("650c9e060a5d")
         and EXISTING == 116.37 and CEILING == 120.0)
    bad = os.path.join(root, "bad-stamp.json")
    for nm, d_ in (("no file", None), ("a 39-character base", dict(STAMP, base=NEW_BASE[:39])), ("an upper-case base", dict(STAMP, base="A" * 40)),
                   ("X426's main (not the image the VM runs since X440)", dict(STAMP, base="46522dcb28021c1a1ffbdf882fd57670449430db")),
                   ("a sixth member", dict(STAMP, more="x")), ("no font sha", {k: v for k, v in STAMP.items() if k != "font_bold_sha256"}),
                   ("a font sha off the pin", dict(STAMP, font_regular_sha256="0" * 64)),
                   ("a text with a quote", dict(STAMP, start_text="it isn't a plain text")), ("a short text", dict(STAMP, again_text="short")),
                   ("the same text twice", dict(STAMP, again_text=START_TEXT))):
        if d_ is not None:
            json.dump(d_, open(bad, "w"))
        case("control: the stamp refuses " + nm, quiet(load_stamp, bad if d_ is not None else bad + ".none")[0] == 4)
    case("the stamp beside the tool loads (base 3a52f970..., the texts of stamp2995.json, the two font pins)", quiet(load_stamp)[0] == STAMP
         and STAMP["start_text"] == "Sign-in does not start on this page" and STAMP["again_text"] == "You need to sign in to use the apps.")
    case("the two Entra ids and the authorize path", ENTRA_TENANT == TENANT and ENTRA_CLIENT == "07ae7bd7-6179-46fa-9a69-b523a9e7b625"
         and LOC_PATH == "/ec01829b-fdcb-4503-9834-eb2ffbd99169/oauth2/v2.0/authorize" and LOC_HOST == "login.microsoftonline.com")
    case("the panel key member and seat X307's hash; the serial key; the store's 3 names and at most 1 session record (vm2995b's rule)",
         PANEL_KEY == "Suite__Devices__0__PanelKeySha256" and SERIAL_KEY == "Suite__Devices__0__Serial" and PANEL_HASH.startswith("d648997455ec")
         and STORE_NAMES == ["entra/client-secret", "oxpd1/admin/m577", "oxpd1/callback-hashes/<64 hex, not printed> SERIAL-HASH-MATCH yes"]
         and SESSION_NAME == "sessions/<32 hex, not printed> ID-SHAPE yes" and MAX_SESSION_RECORDS == 1)
    # the pins
    for j, s_ in all_scripts():
        case("the %s script equals its literal pin %s..." % (j, PINS[j][:12]), sha(s_) == PINS[j])
    js95 = JS_BODY
    for a_, b_ in JS_B3000_EDITS:
        js95 = js95.replace(b_, a_)
    case("the js body is vm2995b's (its pin b1e66cd2...), and vm2995's once B3000's four edits are taken out",
         sha(JS_BODY) == JS_BODY_PIN and JS_BODY_PIN.startswith("b1e66cd2f64a") and sha(js95) == JS_BODY_2995
         and sha(js95.replace('elif n.startswith("oxpd1/admin/") or n == "entra/client-secret":', 'elif n.startswith("oxpd1/admin/"):').replace(JS_DIGEST, "")) == JS_BODY_X233)
    # the js body run by /bin/sh on a planted store (vm2995b's cases, kept)
    jsd = os.path.join(root, "js-store")
    os.makedirs(jsd)
    cfp = os.path.join(root, "js-compose.json")
    json.dump({"services": {"server": {"environment": {"Suite__Devices__0__Serial": "SYNTHSERIAL1"}}}}, open(cfp, "w"))
    SID = "5e55" * 8
    for f_, nm_ in (("a1", "oxpd1/admin/m577"), ("b2", "oxpd1/callback-hashes/" + sha(b"SYNTHSERIAL1")), ("c3", "entra/client-secret"),
                    ("d4", "sessions/" + SID)):
        json.dump({"name": nm_, "value": "SYNTHETIC-NOT-PRINTED"}, open(os.path.join(jsd, f_ + ".record"), "w"))
    p_ = subprocess.run(["/bin/sh", "-c", "Q=\"$1\"\nC=\"$2\"\n" + JS_BODY, "js", jsd, cfp], capture_output=True, text=True)
    o_ = p_.stdout + p_.stderr
    case("the js body on X307's three plus a session record: RECORDS 4, the session by its class, no id or hash printed, the rule PASSes",
         p_.returncode == 0 and "RECORDS 4\n" in o_ and SID not in o_ and sha(b"SYNTHSERIAL1") not in o_ and store_rule(store_of(o_)[1]) == (1, None))
    # the jc body run by /bin/sh on planted compose files: the font member's value only when it is the pinned folder
    cd_ = os.path.join(root, "jc")
    os.makedirs(os.path.join(cd_, "k"))
    env17 = dict(COMPOSE_VM["services"]["server"]["environment"])
    for nm_, env_, bk_, want_ in (
            ("17 members, the font member absent, no backup", env17, None, ["CMP-ENV-N 17", "CMP-FONTDIR absent", "CMP-BACKUP none"]),
            ("18 with the font member, the backup without it", dict(env17, **{FONT_KEY: FONT_DIR}), env17,
             ["CMP-ENV-N 18", "CMP-FONTDIR " + FONT_DIR, "CMP-BACKUP-FONTDIR 0"]),
            ("18 with the font member of another value", dict(env17, **{FONT_KEY: "/tmp/elsewhere"}), None, ["CMP-FONTDIR <another value, not printed>"])):
        c_ = json.loads(json.dumps(COMPOSE_VM))
        c_["services"]["server"]["environment"] = env_
        open(os.path.join(cd_, "c.json"), "w").write(json.dumps(c_, indent=4) + "\n")
        bp_ = os.path.join(cd_, "k", "compose.json")
        if os.path.exists(bp_):
            os.replace(bp_, os.path.join(cd_, "old-%d.json" % len(res)))
        if bk_ is not None:
            b_ = json.loads(json.dumps(COMPOSE_VM))
            b_["services"]["server"]["environment"] = bk_
            open(bp_, "w").write(json.dumps(b_, indent=2) + "\n")
        p_ = subprocess.run(["/bin/sh", "-c", "C=\"$1\"\nK=\"$2\"\n" + JC_BODY, "jc", os.path.join(cd_, "c.json"), os.path.join(cd_, "k")], capture_output=True, text=True)
        o_ = p_.stdout + p_.stderr
        fj = jf_fields(o_)
        extra = True
        if bk_ is not None:
            extra = fj["CMP-REST-CANON"] == fj["CMP-BACKUP-CANON"]
        case("the jc body on %s: %s%s" % (nm_, ", ".join(want_), "; the rest without the member equals the backup (canonical)" if bk_ is not None else ""),
             p_.returncode == 0 and all(w_ + "\n" in o_ for w_ in want_) and "/tmp/elsewhere" not in o_ and extra)
    # the templates
    for nm_, tp_ in (("fnt", T_FNT), ("cmp", T_CMP), ("back", T_BACK)):
        case("the %s template writes neither the boot env nor the boot script nor the store (no `> \"$E`, no `mv -f \"$E`, no `\"$B` write, no secret-put)" % nm_,
             '> "$E' not in tp_ and 'mv -f "$E' not in tp_ and 'mv -f "$B' not in tp_ and '> "$B' not in tp_ and "secret-put" not in tp_ and "records" not in tp_.split("printf '" + {"fnt": "FNT", "cmp": "CMP", "back": "BACK"}[nm_] + "-OK", 1)[0])
    case("the fnt template: refuses if the folder exists; the token from the instance metadata service with Metadata: true, kept in a shell variable and given to curl ONLY on standard input (--config -); each face checked against its pin before the folder is made; 0444; compose.json never written",
         "[ ! -e \"$D\" ] || no 'step 1: the font folder exists" in T_FNT and "-H 'Metadata: true'" in T_FNT and T_FNT.count('"$T"') == 2
         and "printf 'header = \"Authorization: Bearer %s\"\\n' \"$T\" | curl --config - " in T_FNT and T_FNT.count("@REG_SHA@") == 1 and T_FNT.count("@BOLD_SHA@") == 1
         and T_FNT.index("is not its pinned sha256") < T_FNT.index("mkdir -m 0755 \"$D\"") and "chmod 0444" in T_FNT and '"$C' not in T_FNT.split("printf 'FNT-OK", 1)[0]
         and "--proto =https" in T_FNT and "x-ms-version: 2021-08-06" in T_FNT)
    case("the cmp template is vm2717's form re-pointed: one add of exactly Suite__Panel__FontDirectory=/var/lib/datasec-suite/server/fonts, 17 members required, the backup made in x441, the canonical judge on the VM, one move",
         T_CMP.count('add = (("Suite__Panel__FontDirectory", "/var/lib/datasec-suite/server/fonts"),)') == 1 and "if len(e) != 17:" in T_CMP
         and T_CMP.count('mv -f "$C.x441new" "$C"') == 1 and T_CMP.count("mv -f") == 1 and 'mkdir -m 0700 "$K"' in T_CMP and "O_EXCL" in T_CMP
         and "ok = e.get(\"Suite__Panel__FontDirectory\") == \"/var/lib/datasec-suite/server/fonts\"" in T_CMP and "PanelKeySha256\", \"@" not in T_CMP)
    case("the back template: the live file must be the backup plus exactly the font member; the copy by a program keeping the live mode and owner; one move; no sed",
         T_BACK.count("mv -f") == 1 and 'mv -f "$C.x441new" "$C"' in T_BACK and "not in o[\"services\"][\"server\"][\"environment\"]" in T_BACK
         and "os.chmod(n, st.st_mode & 0o7777)" in T_BACK and not re.search(r"(^|[\s;|&(])sed ", T_BACK.split("printf 'BACK-OK", 1)[0], re.M) and "@BACKUP_RAW@" in T_BACK)
    hs = re.findall(r"-H '([^']*)'", T_JP)
    case("the jp template: x440's six reads as they were, then the stylesheet and the two font routes, each with no header of its own, the body never printed (status line by -o /dev/null; the count by grep; the sha256 by sha256sum)",
         T_JP.count("@START@") == 1 and T_JP.count("@AGAIN@") == 1 and hs[:4] == ["Content-Type: application/x-www-form-urlencoded", "OXPd.AuthenticationContextId: @CTX@", "User-Agent:", "Accept:"]
         and hs[4:] == ["User-Agent:", "Accept:"] * 3 and T_JP.count("--data-binary ''") == 1 and "for p in /panel/assets/panel.css /panel/assets/forma-regular.ttf /panel/assets/forma-bold.ttf; do" in T_JP
         and "grep -o -F 'HP Forma DJR Office' | grep -c ''" in T_JP and "| sha256sum | cut -d ' ' -f 1" in T_JP and not re.search(r"printf[^\n]*\$[LWO]", T_JP)
         and 'printf \'%s\' "$O"' not in T_JP and "-o /dev/null -w '%{http_code}|%{content_type}|%{size_download}'" in T_JP)
    case("the context id is x237 and 28 digits (32 characters: HP's nonce rule)", re.fullmatch(r"x237[0-9]{28}", CTX_ID) is not None and len(CTX_ID) == 32)
    case("control: a one-character change to a read script is off its pin", sha(S_JS.replace("RECORDS %d", "RECORDS %i")) != PINS["js"])
    case("list: 6 writes (up-font, fnt, cmp, restart, back, restart-back), 1 probe, 22 refused, every entry on its form, every script on its pin",
         code(lambda: quiet(do_list)[0]) == 0 and len(REFUSED_NAMES) == 22 and WRITES == ("up-font", "fnt", "cmp", "restart", "back", "restart-back"))
    # the closed form: a refusal path for EVERY runnable entry, and the named plants
    for k, e in ENTRIES["agent"].items():
        if e["kind"] == "refused":
            case("control: %s is refused by name (entry_ok)" % k, not entry_ok(k, e)[0])
            continue
        case("form: %s on its form" % k, entry_ok(k, e)[0])
        case("control: the form refuses %s with a second --subscription of another subscription" % k,
             not args_ok(k, e, list(e["args"]) + ["--subscription", "0c57ab37-349c-47ae-a10f-e284a380bbb9"])[0])
    plants = {
        "another resource group": ("vm-iv", lambda a: [("oxpd2-ca-rg" if x == RG else x) for x in a]),
        "another resource group (fnt)": ("fnt", lambda a: [("oxpd2-ca-rg" if x == RG else x) for x in a]),
        "another resource group (cmp)": ("cmp", lambda a: [("oxpd2-ca-rg" if x == RG else x) for x in a]),
        "another resource group (back)": ("back", lambda a: [("oxpd2-ca-rg" if x == RG else x) for x in a]),
        "another resource group (restart)": ("restart", lambda a: [("oxpd2-ca-rg" if x == RG else x) for x in a]),
        "another subscription (cmp)": ("cmp", lambda a: [("0c57ab37-349c-47ae-a10f-e284a380bbb9" if x == SUB else x) for x in a]),
        "no subscription": ("vm-iv", lambda a: [x for x in a if x not in ("--subscription", SUB)]),
        "--debug": ("fnt", lambda a: a + ["--debug"]),
        "a delete verb": ("vm-iv", lambda a: ["vm", "delete"] + a[2:]),
        "another storage account": ("up-font", lambda a: [("othersa" if x == SA else x) for x in a]),
        "another container": ("up-font", lambda a: [("othercontainer" if x == CONTAINER else x) for x in a]),
        "another VM (cmp)": ("cmp", lambda a: [("oxpd2-mock-vm-other" if x == VMNAME else x) for x in a]),
        "another VM (restart)": ("restart", lambda a: [("oxpd2-mock-vm-other" if x == VMNAME else x) for x in a]),
        "--overwrite true": ("up-font", lambda a: [("true" if x == "false" else x) for x in a]),
        "no --overwrite": ("up-font", lambda a: [x for x in a if x not in ("--overwrite", "false")]),
        "an image blob name": ("up-font", lambda a: [(OLD["SUITE_IMAGE_BLOB"] if x == "@FONTBLOB@" else x) for x in a]),
        "another font name": ("up-font", lambda a: [("fonts-x441/HPFormaDJROffice-Italic.ttf" if x == "@FONTBLOB@" else x) for x in a]),
        "the regular blob with the bold file": ("up-font", lambda a: [{"@FONTBLOB@": FONT_BLOBS[0], "@FONTFILE@": "/x/" + FONTS[1][0]}.get(x, x) for x in a]),
        "a restart with --no-wait": ("restart", lambda a: a + ["--no-wait"]),
        "a short -g": ("vm-iv", lambda a: [("-g" if x == "--resource-group" else x) for x in a]),
        "account set": ("account-show", lambda a: ["account", "set", "--subscription", SUB]),
        "a keyvault secret show": ("vm-iv", lambda a: ["keyvault", "secret", "show"] + a[2:]),
        "two scripts (cmp)": ("cmp", lambda a: a + ["--scripts", "x"]),
    }
    for nm, (ent, fn) in plants.items():
        e = ENTRIES["agent"][ent]
        case("control: the form refuses %s in %s" % (nm, ent), not args_ok(ent, e, fn(list(e["args"])))[0])
    case("the form allows up-font with each blob and its own file", all(args_ok("up-font", ENTRIES["agent"]["up-font"], [{"@FONTBLOB@": b_, "@FONTFILE@": "/x/" + f_}.get(x, x) for x in ENTRIES["agent"]["up-font"]["args"]])[0]
                                                                         for b_, (f_, _, _) in zip(FONT_BLOBS, FONTS)))
    case("control: a write kind under another name is refused", not args_ok("w9", dict(ENTRIES["agent"]["restart"]))[0])
    for w_ in ("fnt", "cmp", "back"):
        case("control: %s as a read is refused" % w_, not args_ok(w_, dict(ENTRIES["agent"][w_], kind="read"))[0])
    # render_fnt, render_cmp, render_back, render_jh, render_jp
    F0 = {"before_cmp": "a" * 64, "backup_raw": "b" * 64}
    s0 = render_fnt(F0)[0]
    case("render_fnt fills BOOT_PIN and the two font pins", s0 is not None and not re.search(r"@[A-Z_]+@", s0) and BOOT_PIN in s0 and FONTS[0][2] in s0 and FONTS[1][2] in s0)
    s1 = render_cmp(F0)[0]
    case("render_cmp fills BOOT_PIN, compose.json's before sha256 and the two font pins", s1 is not None and not re.search(r"@[A-Z_]+@", s1) and "a" * 64 in s1 and FONTS[1][2] in s1)
    s2 = render_back(F0)[0]
    case("render_back fills BOOT_PIN and the backup's sha256", s2 is not None and not re.search(r"@[A-Z_]+@", s2) and "b" * 64 in s2)
    for fn_, t_ in ((render_fnt, T_FNT), (render_cmp, T_CMP), (render_back, T_BACK)):
        case("control: %s refuses a template off its pin" % fn_.__name__, fn_(F0, t_.replace("set -u", "set -u; true"))[0] is None)
        case("control: %s refuses a boot pin that is not 64 hex" % fn_.__name__, fn_(F0, t_, "x")[0] is None)
    case("control: render_cmp refuses no before sha256 (no precheck)", render_cmp(dict(F0, before_cmp=""))[0] is None)
    case("control: render_cmp refuses a template adding another member (off its pin)", render_cmp(F0, T_CMP.replace('"/var/lib/datasec-suite/server/fonts"),)', '"/tmp"),)'))[0] is None)
    case("control: render_back refuses no backup sha256 (no precheck)", render_back(dict(F0, backup_raw="x"))[0] is None)
    pem = "-----BEGIN CERTIFICATE-----\nQUJD\n-----END CERTIFICATE-----\n"
    case("render_jh fills one certificate", render_jh(pem)[0] is not None)
    case("render_jp fills one certificate, the context id and both texts", (render_jp(pem)[0] or "").count(CTX_ID) == 1 and START_TEXT in render_jp(pem)[0] and AGAIN_TEXT in render_jp(pem)[0])
    for fn_ in (render_jh, render_jp):
        case("control: %s refuses a key block" % fn_.__name__, fn_(pem + "-----BEGIN PRIVATE KEY-----\nQUJD\n-----END PRIVATE KEY-----\n")[0] is None)
        case("control: %s refuses two certificates" % fn_.__name__, fn_(pem + pem)[0] is None)
    case("control: render_jp refuses a template off its pin", render_jp(pem, T_JP.replace("2>/dev/null", "2>&1"))[0] is None)
    # plan sends nothing
    dep.SPAWNED.clear()
    rc_, o_ = quiet(do_plan)
    wl = [l.split()[3] for l in o_.splitlines() if l.endswith("[WRITE, once]")]
    case("plan rc 0, spawns nothing, MODE ON's writes up-font (two lines), fnt, cmp, restart and MODE OFF's back, restart-back, in the kit's order; no image upload, no upd",
         rc_ == 0 and not dep.SPAWNED and wl == ["up-font", "up-font-bold", "fnt", "cmp", "restart", "back", "restart-back"] and "suite-images" not in o_ and " upd " not in o_
         and "(5 writes: 2 font uploads, fnt, cmp, restart)" in o_ and "(2 writes: back, restart-back)" in o_)
    # gate
    lane = os.path.join(root, "lane")
    os.makedirs(os.path.join(lane, "logs"))
    open(os.path.join(lane, "beside.txt"), "w").write("Datasec/OXPd2-X313\n")
    P0 = "%0 tuesday\n%1 Datasec/OXPd2-X441\n%2 Datasec/OXPd2-X313\n%3 Datasec/NexusAI-N1\n"
    GQ = dict(pgrep_out="", azb_out="")
    case("gate OPEN: no az, no azbridge, a listed code seat (X313) beside", quiet(do_gate, lane, real=False, panes_out=P0, **GQ)[0] == 0)
    for nb in NEVER_BESIDE:
        case("control: gate SHUT on %s's pane" % nb, quiet(do_gate, lane, real=False, panes_out=P0 + "%4 " + nb + "\n", **GQ)[0] == 7)
    case("control: gate SHUT on an unlisted OXPd2 pane (a forwarder seat)", quiet(do_gate, lane, real=False, panes_out=P0 + "%4 Datasec/OXPd2-X442\n", **GQ)[0] == 7)
    case("control: gate SHUT on two panes of this seat", quiet(do_gate, lane, real=False, panes_out=P0 + "%5 Datasec/OXPd2-X441\n", **GQ)[0] == 7)
    case("control: gate SHUT when an az process runs", quiet(do_gate, lane, real=False, pgrep_out="9 /opt/homebrew/Caskroom/azure-cli/x\n", azb_out="", panes_out=P0)[0] == 7)
    case("control: gate SHUT when an azbridge process runs", quiet(do_gate, lane, real=False, pgrep_out="", azb_out="77 azbridge -L\n", panes_out=P0)[0] == 7)
    open(os.path.join(lane, "beside.txt"), "w").write("Datasec/OXPd2-X313\nDatasec/OXPd2-X440\n")
    case("control: gate SHUT when beside.txt lists X440", quiet(do_gate, lane, real=False, panes_out=P0, **GQ)[0] == 7)
    open(os.path.join(lane, "beside.txt"), "w").write("Datasec/OXPd2-X313\n")
    case("control: run refuses mode owner (exit 3)", quiet(do_run, "owner", lane, "x1", "vm-iv", real=False, cfgs={"agent": "x"})[0] == 3)
    case("control: a real run refuses an Azure state folder that is not the agent login's (exit 4)",
         quiet(cfg_ok, {"agent": PROJECT + "/4_Credentials/.azure"}, True)[0] == 4)
    case("control: the real lane is required outside the selftest", quiet(do_gate, lane)[0] == 4)
    # the judges on planted answers, both modes
    boot = b"#!/bin/bash\necho synthetic boot\nsystemctl restart \"$SUITE_AZBRIDGE_SERVICE\"\n"
    pin = sha(boot)
    clock = [1_800_000_000.0]

    def mklane(name):
        l_ = os.path.join(root, name)
        os.makedirs(os.path.join(l_, "logs"))
        return l_
    jl, jo = mklane("judge-lane"), mklane("judge-lane-off")
    case("the planted lanes: judge-lane is MODE ON, judge-lane-off MODE OFF", mode_of(jl) == "on" and mode_of(jo) == "off")
    W_ = {"l": jl}

    def plant(label, entry, stdout, rc="0"):
        msg = "Enable succeeded: \n[stdout]\n" + stdout + "\n[stderr]\n"
        ld = os.path.join(W_["l"], "logs")
        open(os.path.join(ld, label + ".out"), "w").write(json.dumps({"value": [{"message": msg}]}))
        open(os.path.join(ld, label + ".rc"), "w").write(rc + "\n")
        open(os.path.join(ld, label + ".entry"), "w").write(entry + "\n")
        clock[0] += 10
        os.utime(os.path.join(ld, label + ".rc"), (clock[0], clock[0]))

    def plain(label, entry, stdout):
        ld = os.path.join(W_["l"], "logs")
        open(os.path.join(ld, label + ".out"), "w").write(stdout)
        open(os.path.join(ld, label + ".rc"), "w").write("0\n")
        open(os.path.join(ld, label + ".entry"), "w").write(entry + "\n")
        clock[0] += 10
        os.utime(os.path.join(ld, label + ".rc"), (clock[0], clock[0]))

    def ledger(*entries):
        json.dump([{"label": e_, "entry": e_, "monthly": 0.0, "undo": "", "board": ""} for e_ in entries],
                  open(os.path.join(W_["l"], "ledger.json"), "w"))
    H2 = "RECORD-NAME oxpd1/callback-hashes/<64 hex, not printed> SERIAL-HASH-MATCH yes"
    STORE3 = "RECORDS 3\nRECORDS-SHA " + "8" * 64 + "\nRECORD-NAME entra/client-secret\nRECORD-NAME oxpd1/admin/m577\n" + H2 + "\nRECORDS-NAMES-SHA " + "6" * 64 + "\n"
    SESS = "RECORD-NAME " + SESSION_NAME + "\n"
    STORE4S = STORE3.replace("RECORDS 3", "RECORDS 4").replace("6" * 64, "5" * 64) + SESS
    FNT0 = "FNT-DIR none\n"
    FNT2 = "FNT-DIR 755\nFNT-N 2\n" + "".join("FNT %s 444 %d %s\n" % (f_, s_, h_) for f_, s_, h_ in FONTS)

    def CMP(n=17, fd="absent", raw="1" * 64, canon="2" * 64, backup=None):
        b_ = ["CMP-BACKUP none"] if backup is None else ["CMP-BACKUP-RAW-SHA " + backup[0], "CMP-BACKUP-CANON " + backup[1], "CMP-BACKUP-PANEL 1", "CMP-BACKUP-FONTDIR " + backup[2]]
        return "\n".join(["CMP-PARSE yes", "CMP-RAW-SHA " + raw, "CMP-ENV-N %d" % n, "CMP-SERIAL present", "CMP-KEY " + PANEL_KEY + " " + PANEL_HASH,
                          "CMP-FONTDIR " + fd, "CMP-REST-CANON " + canon] + b_) + "\n"

    def JF(boot="boot-1", backups="BACKUPS none\n", fnt=FNT0, cmp_=None, env_raw="e" * 64):
        return "\n".join(["BOOT-ID " + boot, "BOOT-SHA " + pin, "BOOT-MODE 700 root", "ENV-MODE 600 root", "CMP-MODE 644 root"] +
                         sum([["KEYN %s 1" % k, "KEY %s=%s" % (k, OLD[k])] for k in KEYS], []) +
                         ["ENV-LINES 14", "ENV-REST-SHA " + "d" * 64, "ENV-RAW-SHA " + env_raw]) + "\n" + backups + fnt + (cmp_ or CMP())
    BK = "BACKUP total 4\nBACKUP -rw------- 1 0 0 1430 Dec 11 09:00 compose.json\n"
    JF_ON = JF()
    JF_OFF = JF(backups=BK, fnt=FNT2, cmp_=CMP(18, FONT_DIR, raw="3" * 64, canon="2" * 64, backup=("1" * 64, "2" * 64, "0")))
    BL = json.dumps([{"n": OLD["SUITE_IMAGE_BLOB"], "s": OLD_BYTES}, {"n": "suite-images-46522dcb2802.tar", "s": 278240256}])
    for W_["l"], jf_, mode_ in ((jl, JF_ON, "ON"), (jo, JF_OFF, "OFF")):
        plant("jf-1", "jf", jf_)
        plain("blob-1", "blob-list", BL)
        plant("js-1", "js", STORE3)
        rc_, o_ = quiet(do_precheck, W_["l"], "jf-1", "blob-1", "js-1", real=False, boot_pin=pin)
        case("precheck PASS on planted answers (MODE %s)" % mode_, rc_ == 0 and "PRECHECK: PASS (MODE %s" % mode_ in o_)
    W_["l"] = jl
    pre_on = [
        ("a boot sha that is not BOOT_PIN", JF_ON.replace("BOOT-SHA " + pin, "BOOT-SHA " + "f" * 64)),
        ("X426's image (X440 not done)", JF_ON.replace("KEY SUITE_SERVER_IMAGE=" + OLD["SUITE_SERVER_IMAGE"], "KEY SUITE_SERVER_IMAGE=datasec-suite-server:46522dcb2802")),
        ("an image sha that is not X440's", JF_ON.replace("KEY SUITE_IMAGE_SHA256=" + OLD["SUITE_IMAGE_SHA256"], "KEY SUITE_IMAGE_SHA256=" + "9" * 64)),
        ("no ENV-RAW-SHA line", JF_ON.replace("ENV-RAW-SHA " + "e" * 64 + "\n", "")),
        ("the x441 backup folder existing", JF_ON.replace("BACKUPS none\n", BK)),
        ("the font folder existing", JF_ON.replace(FNT0, FNT2)),
        ("the font member already set (the lab already serves HP Forma)", JF(cmp_=CMP(18, FONT_DIR))),
        ("the font member of another value", JF(cmp_=CMP(18, "<another value, not printed>"))),
        ("compose.json of 16 members", JF(cmp_=CMP(16))),
        ("compose.json of 18 members without the font member", JF(cmp_=CMP(18))),
        ("another panel key hash", JF_ON.replace(PANEL_HASH, "7" * 64)),
        ("compose.json not parsing", JF_ON.replace(CMP(), "CMP-PARSE no ValueError\n")),
    ]
    for i, (nm, txt) in enumerate(pre_on):
        plant("jf-p%d" % i, "jf", txt)
        case("control: precheck (MODE ON) FAILs on " + nm, quiet(do_precheck, jl, "jf-p%d" % i, "blob-1", "js-1", real=False, boot_pin=pin)[0] == 1)
    plain("blob-e", "blob-list", json.dumps([{"n": OLD["SUITE_IMAGE_BLOB"], "s": OLD_BYTES}, {"n": FONT_BLOBS[0], "s": 1}]))
    case("control: precheck (MODE ON) FAILs on an existing font blob", quiet(do_precheck, jl, "jf-1", "blob-e", "js-1", real=False, boot_pin=pin)[0] == 1)
    plain("blob-w", "blob-list", json.dumps([{"n": "suite-images-46522dcb2802.tar", "s": 278240256}]))
    case("control: precheck FAILs when X440's blob is not listed", quiet(do_precheck, jl, "jf-1", "blob-w", "js-1", real=False, boot_pin=pin)[0] == 1)
    for i, (nm, txt) in enumerate((("a foreign record (PREFIX other)", STORE3.replace("RECORDS 3", "RECORDS 4") + "RECORD-NAME <another name, not printed> PREFIX other\n"),
                                   ("two session records", STORE3.replace("RECORDS 3", "RECORDS 5") + SESS + SESS), ("RECORDS absent", "RECORDS absent\n"))):
        plant("js-f%d" % i, "js", txt)
        case("control: precheck FAILs on the store: " + nm, quiet(do_precheck, jl, "jf-1", "blob-1", "js-f%d" % i, real=False, boot_pin=pin)[0] == 1)
    plant("js-s4", "js", STORE4S)
    case("precheck PASS on X307's three plus one session record (vm2995b's rule)", quiet(do_precheck, jl, "jf-1", "blob-1", "js-s4", real=False, boot_pin=pin)[0] == 0)
    W_["l"] = jo
    pre_off = [
        ("17 members, the font member absent (MODE ON never ran)", JF(backups=BK, fnt=FNT2, cmp_=CMP(17, "absent", backup=("1" * 64, "2" * 64, "0")))),
        ("no x441 backup", JF(fnt=FNT2, cmp_=CMP(18, FONT_DIR, raw="3" * 64))),
        ("a backup whose canon is not the live rest", JF(backups=BK, fnt=FNT2, cmp_=CMP(18, FONT_DIR, raw="3" * 64, backup=("1" * 64, "4" * 64, "0")))),
        ("a backup holding the font member", JF(backups=BK, fnt=FNT2, cmp_=CMP(18, FONT_DIR, raw="3" * 64, backup=("1" * 64, "2" * 64, "1")))),
        ("the font folder gone", JF_OFF.replace(FNT2, FNT0)),
        ("a face off its pin", JF_OFF.replace(FONTS[1][2], "0" * 64)),
        ("a face of mode 644", JF_OFF.replace("FNT %s 444" % FONTS[0][0], "FNT %s 644" % FONTS[0][0])),
        ("a third file in the font folder", JF_OFF.replace("FNT-N 2", "FNT-N 3")),
        ("a second backup file", JF_OFF.replace(BK, BK + "BACKUP -rw------- 1 0 0 911 Dec 11 09:00 boot.env\n")),
    ]
    for i, (nm, txt) in enumerate(pre_off):
        plant("jf-q%d" % i, "jf", txt)
        case("control: precheck (MODE OFF) FAILs on " + nm, quiet(do_precheck, jo, "jf-q%d" % i, "blob-1", "js-1", real=False, boot_pin=pin)[0] == 1)
    case("precheck (MODE OFF) PASS again", quiet(do_precheck, jo, "jf-1", "blob-1", "js-1", real=False, boot_pin=pin)[0] == 0)
    W_["l"] = jl
    case("precheck (MODE ON) PASS again (the record the writes need)", quiet(do_precheck, jl, "jf-1", "blob-1", "js-1", real=False, boot_pin=pin)[0] == 0)
    # fontcheck BEFORE, both modes, on planted jp answers
    JPB = ("JP /panel/entry rc 0 | http 200 | type text/html; charset=utf-8 | size 1232 | text yes\nJP /panel/apps rc 0 | http 403 | type text/html; charset=utf-8 | size 609 | text yes\n"
           "JP /oxpd1/signin rc 0 | http 302 | type  | size 0 | text no (0)\nJP post:/panel/entry rc 0 | http 400 | type text/html; charset=utf-8 | size 609 | text yes\n"
           "JP post:/panel/entry/phone rc 0 | http 400 | type text/html; charset=utf-8 | size 609 | text yes\n"
           "JP /panel/hub/phone/state rc 0 | http 200 | type image/png | size 67 | text no (0)\n")
    FOFF = ("FONT /panel/assets/panel.css rc 0 | http 200 | type text/css; charset=utf-8 | size 46000 | forma 0\n"
            "FONT /panel/assets/forma-regular.ttf rc 0 | http 404 | type  | size 0 | sha256 " + sha(b"") + "\n"
            "FONT /panel/assets/forma-bold.ttf rc 0 | http 404 | type  | size 0 | sha256 " + sha(b"") + "\n")
    FON = ("FONT /panel/assets/panel.css rc 0 | http 200 | type text/css; charset=utf-8 | size 46420 | forma 3\n"
           "FONT /panel/assets/forma-regular.ttf rc 0 | http 200 | type font/ttf | size %d | sha256 %s\n"
           "FONT /panel/assets/forma-bold.ttf rc 0 | http 200 | type font/ttf | size %d | sha256 %s\n") % (FONTS[0][1], FONTS[0][2], FONTS[1][1], FONTS[1][2])
    font_cases = [
        ("OFF (css 0, both 404)", FOFF, "OFF"), ("ON (css 3, both 200 font/ttf, pinned size and sha256)", FON, "ON"),
        ("css 3 with both routes 404 (the folder set, the files missing)", FON.split("FONT /panel/assets/forma-regular")[0] + FOFF.split("forma 0\n", 1)[1], None),
        ("css 0 with both routes 200", FOFF.split("FONT /panel/assets/forma-regular")[0] + FON.split("forma 3\n", 1)[1], None),
        ("the bold route 200 of another sha256", FON.replace(FONTS[1][2], "0" * 64), None),
        ("the regular route 200 of another size", FON.replace("size %d" % FONTS[0][1], "size 1"), None),
        ("the regular route 200 text/plain", FON.replace("type font/ttf | size %d" % FONTS[0][1], "type text/plain | size %d" % FONTS[0][1]), None),
        ("css 2 mentions", FON.replace("forma 3", "forma 2"), None),
        ("the stylesheet 403", FOFF.replace("http 200 | type text/css; charset=utf-8", "http 403 | type "), None),
        ("a route line missing", "".join(FON.splitlines(True)[:2]), None),
        ("a route answered twice", FON + FON.splitlines(True)[1], None),
        ("a FONT line of another path", FON + "FONT /panel/assets/panel.js rc 0 | http 200 | type text/javascript | size 1 | sha256 " + "0" * 64 + "\n", None),
        ("no FONT line", "", None),
    ]
    for W_["l"], want_b in ((jl, "OFF"), (jo, "ON")):
        for i, (nm, txt, st_) in enumerate(font_cases):
            plant("jp-f%d" % i, "jp", JPB + txt)
            rc_, o_ = quiet(do_fontcheck, W_["l"], "jp-f%d" % i, real=False)
            if st_ is None:
                case("control: fontcheck before (MODE %s) FAILs on %s" % (mode_of(W_["l"]).upper(), nm), rc_ == 1 and "FONT: FAIL" in o_)
            else:
                case("fontcheck before (MODE %s) on %s: FONT: %s, rc %d" % (mode_of(W_["l"]).upper(), nm, st_, 0 if st_ == want_b else 1),
                     ("FONT: " + st_) in o_ and rc_ == (0 if st_ == want_b else 1))
        plant("jp-b", "jp", JPB + (FOFF if want_b == "OFF" else FON))
        case("pagecheck and fontcheck before (MODE %s): PAGES-BEFORE: PASS and FONT: %s, recorded" % (mode_of(W_["l"]).upper(), want_b),
             quiet(do_pagecheck, W_["l"], "jp-b", real=False)[0] == 0 and quiet(do_fontcheck, W_["l"], "jp-b", real=False)[0] == 0
             and (load_rec(W_["l"], "font-before") or {}).get("ok") is True)
    # the order of the writes (ON): planted ledgers, judges recorded
    W_["l"] = jl
    inp = load_inputs(jl)
    fdir_, sf_ = synthetic_fonts(os.path.join(root, "synthfonts"))
    case("order: up-font allowed once the before judges PASSed and the font files beside are on their pins", quiet(order_ok, "up-font", jl, inp)[0][0] is True)
    rf_ = use_fonts(sf_)
    case("control: order refuses up-font when the files beside are not the pinned faces (synthetic pins swapped in)", quiet(order_ok, "up-font", jl, inp, font_dir=HERE)[0][0] is False)
    use_fonts(rf_)
    for nm in ("fnt", "cmp", "restart", "back", "restart-back"):
        case("control: order refuses %s before up-font (MODE ON)" % nm, quiet(order_ok, nm, jl, inp)[0][0] is False)
    for nm in ("up-font", "fnt", "cmp", "restart"):
        case("control: order refuses %s in MODE OFF" % nm, "MODE OFF" in quiet(order_ok, nm, jo, inp)[0][1])
    case("order: back allowed in MODE OFF once the before judges PASSed (FONT: ON before)", quiet(order_ok, "back", jo, inp)[0][0] is True)
    case("control: order refuses restart-back in MODE OFF before back", quiet(order_ok, "restart-back", jo, inp)[0][0] is False)
    # fontblobcheck
    plain("up-font", "up-font", "{}")
    plain("up-font-bold", "up-font", "{}")
    ledger("up-font")
    for i, (nm, rows, want) in enumerate((
            ("both font blobs at their pinned sizes, X440's still listed", [{"n": FONT_BLOBS[0], "s": FONTS[0][1]}, {"n": FONT_BLOBS[1], "s": FONTS[1][1]}, {"n": OLD["SUITE_IMAGE_BLOB"], "s": OLD_BYTES}], 0),
            ("the bold blob of another size", [{"n": FONT_BLOBS[0], "s": FONTS[0][1]}, {"n": FONT_BLOBS[1], "s": 1}, {"n": OLD["SUITE_IMAGE_BLOB"], "s": OLD_BYTES}], 1),
            ("the regular blob absent", [{"n": FONT_BLOBS[1], "s": FONTS[1][1]}, {"n": OLD["SUITE_IMAGE_BLOB"], "s": OLD_BYTES}], 1),
            ("X440's blob gone", [{"n": FONT_BLOBS[0], "s": FONTS[0][1]}, {"n": FONT_BLOBS[1], "s": FONTS[1][1]}], 1))):
        plain("blob-a%d" % i, "blob-list", json.dumps(rows))
        rc_, o_ = quiet(do_fontblobcheck, jl, "blob-a%d" % i, real=False)
        case(("fontblobcheck PASS on " if want == 0 else "control: fontblobcheck FAILs on ") + nm, rc_ == want and ("FONTBLOB: " + ("PASS" if want == 0 else "FAIL")) in o_)
    case("control: fontblobcheck refuses a blob-list read before the upload (exit 4)", quiet(do_fontblobcheck, jl, "blob-1", real=False)[0] == 4)
    quiet(do_fontblobcheck, jl, "blob-a0", real=False)
    # fntcheck
    plain("fnt", "fnt", "{}")
    ledger("up-font", "fnt")
    FNT_OK = "FNT-OK\n" + JF(fnt=FNT2)
    for i, (nm, txt, want) in enumerate((
            ("the two faces in place, compose.json and the boot env unchanged", FNT_OK, 0),
            ("an FNT-FAIL line", "FNT-FAIL step 3: HPFormaDJROffice-Bold.ttf is not its pinned sha256 (the folder is not made)\n" + JF(), 1),
            ("a face off its pin", FNT_OK.replace(FONTS[0][2], "0" * 64), 1),
            ("one face only", FNT_OK.replace("FNT-N 2", "FNT-N 1"), 1),
            ("compose.json changed", FNT_OK.replace("CMP-RAW-SHA " + "1" * 64, "CMP-RAW-SHA " + "3" * 64), 1),
            ("the boot env changed", FNT_OK.replace("ENV-RAW-SHA " + "e" * 64, "ENV-RAW-SHA " + "f" * 64), 1))):
        plant("fnt-a%d" % i, "fnt", txt)
        rc_, o_ = quiet(do_fntcheck, jl, "fnt-a%d" % i, real=False, boot_pin=pin)
        case(("fntcheck PASS on " if want == 0 else "control: fntcheck FAILs on ") + nm, rc_ == want and ("FNT: " + ("PASS" if want == 0 else "FAIL")) in o_)
    plant("fnt-ok", "fnt", FNT_OK)
    quiet(do_fntcheck, jl, "fnt-ok", real=False, boot_pin=pin)
    # cmpcheck
    plain("cmp", "cmp", "{}")
    ledger("up-font", "fnt", "cmp")
    CMP_OK = "CMP-OK\n" + JF(backups=BK, fnt=FNT2, cmp_=CMP(18, FONT_DIR, raw="3" * 64, backup=("1" * 64, "2" * 64, "0")))
    for i, (nm, txt, want) in enumerate((
            ("the file jf read plus exactly the font member, the backup 0600 equal to it, the boot env byte-equal", CMP_OK, 0),
            ("a CMP-FAIL line", "CMP-FAIL step 1: compose.json is not the file jf read\n" + JF(fnt=FNT2), 1),
            ("another member changed (the rest's canon differs)", CMP_OK.replace("CMP-REST-CANON " + "2" * 64, "CMP-REST-CANON " + "4" * 64), 1),
            ("two members added (19)", CMP_OK.replace("CMP-ENV-N 18", "CMP-ENV-N 19"), 1),
            ("the wrong value", CMP_OK.replace("CMP-FONTDIR " + FONT_DIR, "CMP-FONTDIR <another value, not printed>"), 1),
            ("the panel key hash gone", CMP_OK.replace(PANEL_HASH, "absent"), 1),
            ("the backup not the file jf read", CMP_OK.replace("CMP-BACKUP-RAW-SHA " + "1" * 64, "CMP-BACKUP-RAW-SHA " + "5" * 64), 1),
            ("the backup holding the member", CMP_OK.replace("CMP-BACKUP-FONTDIR 0", "CMP-BACKUP-FONTDIR 1"), 1),
            ("the backup 0644", CMP_OK.replace("BACKUP -rw------- 1 0 0 1430", "BACKUP -rw-r--r-- 1 0 0 1430"), 1),
            ("nothing written (the raw sha the file jf read)", CMP_OK.replace("CMP-RAW-SHA " + "3" * 64, "CMP-RAW-SHA " + "1" * 64), 1),
            ("compose.json's mode changed", CMP_OK.replace("CMP-MODE 644 root", "CMP-MODE 600 root"), 1),
            ("boot.env written", CMP_OK.replace("ENV-RAW-SHA " + "e" * 64, "ENV-RAW-SHA " + "f" * 64), 1),
            ("the fonts gone", CMP_OK.replace(FNT2, FNT0), 1))):
        plant("cmp-a%d" % i, "cmp", txt)
        rc_, o_ = quiet(do_cmpcheck, jl, "cmp-a%d" % i, real=False, boot_pin=pin)
        case(("cmpcheck PASS on " if want == 0 else "control: cmpcheck FAILs on ") + nm, rc_ == want and ("CMP: " + ("PASS" if want == 0 else "FAIL")) in o_)
    plant("cmp-ok", "cmp", CMP_OK)
    quiet(do_cmpcheck, jl, "cmp-ok", real=False, boot_pin=pin)
    case("cmp's result recorded for KEEP (after_raw)", (load_rec(jl, "cmp") or {}).get("after_raw") == "3" * 64)
    # the restart, the boot, keep, the way back's rule (ON)
    plain("restart", "restart", "{}")
    ledger("up-font", "fnt", "cmp", "restart")
    case("control: precheck refuses once a write is in the ledger (exit 4)", quiet(do_precheck, jl, "jf-1", "blob-1", "js-1", real=False, boot_pin=pin)[0] == 4)
    case("control: storecheck refuses an after read from before the restart (exit 4)", quiet(do_storecheck, jl, "js-1", "js-1", real=False)[0] == 4)
    J_DONE = ("BOOT-ID boot-2\ndatasec-suite-boot: env: ok every key present\ndatasec-suite-boot: secrets: ok 6 staged\n"
              "datasec-suite-boot: image: ok loaded " + NEW_BLOB + "\ndatasec-suite-boot: azbridge: ok installed and enabled\n"
              "datasec-suite-boot: containers: ok compose up\ndatasec-suite-boot: boot: ok done\n")
    plant("j1-f", "j1", "BOOT-ID boot-2\ndatasec-suite-boot: secrets: failed entra-client-secret not readable after 30 tries (HTTP 403)\n")
    case("control: bootcheck FAILED (exit 1) on a secrets failure: a STOP, never a second restart", quiet(do_bootcheck, jl, "j1-f", real=False)[0] == 1)
    case("the way back is open once the boot FAILED (MODE ON)", quiet(order_ok, "back", jl, inp)[0][0] is True)
    plant("j1-y", "j1", "BOOT-ID boot-2\ndatasec-suite-boot: secrets: ok 6 staged\n")
    case("bootcheck NOT YET (exit 2)", quiet(do_bootcheck, jl, "j1-y", real=False)[0] == 2)
    plant("j1-x", "j1", J_DONE.replace(NEW_BLOB, "suite-images-46522dcb2802.tar"))
    case("control: bootcheck FAILED when the boot loaded another image blob", quiet(do_bootcheck, jl, "j1-x", real=False)[0] == 1)
    plant("j1-d", "j1", J_DONE)
    case("bootcheck DONE (X440's blob loaded again)", quiet(do_bootcheck, jl, "j1-d", real=False)[0] == 0)
    KA = JF(boot="boot-2", backups=BK, fnt=FNT2, cmp_=CMP(18, FONT_DIR, raw="3" * 64, backup=("1" * 64, "2" * 64, "0")))
    for i, (nm, txt, want) in enumerate((
            ("compose.json = cmp's result, boot.env byte-equal, the fonts in place", KA, 0),
            ("the old boot id", KA.replace("boot-2", "boot-1"), 1),
            ("compose.json not cmp's result", KA.replace("CMP-RAW-SHA " + "3" * 64, "CMP-RAW-SHA " + "1" * 64), 1),
            ("the font member gone", KA.replace("CMP-FONTDIR " + FONT_DIR, "CMP-FONTDIR absent"), 1),
            ("boot.env changed", KA.replace("ENV-RAW-SHA " + "e" * 64, "ENV-RAW-SHA " + "f" * 64), 1),
            ("an image key changed", KA.replace("KEY SUITE_SERVER_IMAGE=" + OLD["SUITE_SERVER_IMAGE"], "KEY SUITE_SERVER_IMAGE=datasec-suite-server:46522dcb2802"), 1),
            ("the panel key hash gone", KA.replace(PANEL_HASH, "absent"), 1),
            ("a face gone", KA.replace("FNT-N 2", "FNT-N 1"), 1))):
        plant("jf-k%d" % i, "jf", txt)
        rc_, o_ = quiet(do_keepcheck, jl, "jf-k%d" % i, real=False, boot_pin=pin)
        case(("keepcheck (MODE ON) PASS on " if want == 0 else "control: keepcheck (MODE ON) FAILs on ") + nm, rc_ == want and ("KEEP: " + ("PASS" if want == 0 else "FAIL")) in o_)
    case("the way back is open once a judge after the restart FAILED", quiet(order_ok, "back", jl, inp)[0][0] is True)
    quiet(do_keepcheck, jl, "jf-k0", real=False, boot_pin=pin)
    case("control: the way back is shut when no judge FAILED (a FONT FAIL is no way back)", quiet(order_ok, "back", jl, inp)[0][0] is False)
    plain("back", "back", json.dumps({"value": [{"message": "Enable succeeded: \n[stdout]\nBACK-OK\n" + JF(boot="boot-2", backups=BK, fnt=FNT2) + "\n[stderr]\n"}]}))
    ledger("up-font", "fnt", "cmp", "restart", "back")
    case("the way back (MODE ON): restart-back allowed once back ended BACK-OK with the font member absent", quiet(order_ok, "restart-back", jl, inp)[0][0] is True)
    plain("restart-back", "restart-back", "{}")
    ledger("up-font", "fnt", "cmp", "restart", "back", "restart-back")
    J5B = "CTR datasec-suite-server-1 running %s\nCTR datasec-suite-db-1 running %s\n" % (OLD["SUITE_SERVER_IMAGE"], POSTGRES_IMAGE)
    JHB = "HEALTH-RC 0\nHEALTH-BODY ok\n"
    JFB = JF(boot="boot-3", backups=BK, fnt=FNT2)
    for i, (nm, f_, c_, h_, want) in enumerate((
            ("X440's image running, health ok, compose.json the file before any write", JFB, J5B, JHB, 0),
            ("compose.json still holding the member", KA.replace("boot-2", "boot-3"), J5B, JHB, 1),
            ("the server exited", JFB, J5B.replace("server-1 running", "server-1 exited"), JHB, 1),
            ("health not ok", JFB, J5B, JHB.replace("BODY ok", "BODY 503"), 1))):
        for l_, e_, x_ in (("jf-w%d", "jf", f_), ("j5-w%d", "j5", c_), ("jh-w%d", "jh", h_)):
            plant(l_ % i, e_, x_)
        rc_, o_ = quiet(do_backcheck, jl, "jf-w%d" % i, "j5-w%d" % i, "jh-w%d" % i, real=False, boot_pin=pin)
        case(("backcheck PASS on " if want == 0 else "control: backcheck FAILs on ") + nm, rc_ == want and ("BACK: " + ("PASS" if want == 0 else "FAIL")) in o_)
    ledger("up-font", "fnt", "cmp", "restart")
    # MODE OFF: backcmpcheck, keep after restart-back
    W_["l"] = jo
    plain("back", "back", "{}")
    ledger("back")
    BC_OK = "BACK-OK\n" + JF(backups=BK, fnt=FNT2, cmp_=CMP(17, "absent", raw="1" * 64, backup=("1" * 64, "2" * 64, "0")))
    for i, (nm, txt, want) in enumerate((
            ("compose.json = the backup byte for byte, the fonts and the backup stay, boot.env byte-equal", BC_OK, 0),
            ("a BACK-FAIL line", "BACK-FAIL step 1: the live compose.json is not the backup plus exactly the one font member (refused)\n" + JF_OFF, 1),
            ("compose.json still holding the member", BC_OK.replace("CMP-FONTDIR absent", "CMP-FONTDIR " + FONT_DIR).replace("CMP-ENV-N 17", "CMP-ENV-N 18"), 1),
            ("compose.json not the backup's bytes", BC_OK.replace("CMP-RAW-SHA " + "1" * 64, "CMP-RAW-SHA " + "9" * 64), 1),
            ("another member changed", BC_OK.replace("CMP-REST-CANON " + "2" * 64, "CMP-REST-CANON " + "4" * 64), 1),
            ("the mode changed", BC_OK.replace("CMP-MODE 644 root", "CMP-MODE 600 root"), 1),
            ("the fonts gone", BC_OK.replace(FNT2, FNT0), 1),
            ("boot.env written", BC_OK.replace("ENV-RAW-SHA " + "e" * 64, "ENV-RAW-SHA " + "f" * 64), 1))):
        plant("bc-a%d" % i, "back", txt)
        rc_, o_ = quiet(do_backcmpcheck, jo, "bc-a%d" % i, real=False, boot_pin=pin)
        case(("backcmpcheck PASS on " if want == 0 else "control: backcmpcheck FAILs on ") + nm, rc_ == want and ("BACKCMP: " + ("PASS" if want == 0 else "FAIL")) in o_)
    case("control: backcmpcheck refuses in MODE ON (exit 4)", quiet(do_backcmpcheck, jl, "cmp-ok", real=False, boot_pin=pin)[0] == 4)
    case("control: restart-back still refused (the last backcmpcheck FAILED)", quiet(order_ok, "restart-back", jo, inp)[0][0] is False)
    plant("bc-ok", "back", BC_OK)
    quiet(do_backcmpcheck, jo, "bc-ok", real=False, boot_pin=pin)
    case("restart-back allowed in MODE OFF once backcmpcheck PASSed", quiet(order_ok, "restart-back", jo, inp)[0][0] is True)
    plain("restart-back", "restart-back", "{}")
    ledger("back", "restart-back")
    plant("j1-d", "j1", J_DONE)
    case("bootcheck DONE after restart-back (MODE OFF)", quiet(do_bootcheck, jo, "j1-d", real=False)[0] == 0)
    KO = JF(boot="boot-2", backups=BK, fnt=FNT2, cmp_=CMP(17, "absent", raw="1" * 64, backup=("1" * 64, "2" * 64, "0")))
    for i, (nm, txt, want) in enumerate((("compose.json = the backup byte for byte, the member absent", KO, 0),
                                         ("compose.json still holding the member", KA, 1))):
        plant("jf-o%d" % i, "jf", txt)
        rc_, o_ = quiet(do_keepcheck, jo, "jf-o%d" % i, real=False, boot_pin=pin)
        case(("keepcheck (MODE OFF) PASS on " if want == 0 else "control: keepcheck (MODE OFF) FAILs on ") + nm, rc_ == want and ("KEEP: " + ("PASS" if want == 0 else "FAIL")) in o_)
    W_["l"] = jl
    # svccheck (after the restart and BOOT: DONE): X440's server and the database running, health ok, azbridge fresh
    img = inp["image"]
    J5 = "CTR datasec-suite-server-1 running %s\nCTR datasec-suite-db-1 running %s\n" % (img, POSTGRES_IMAGE)
    JH = "HEALTH-RC 0\nHEALTH-BODY ok\n"
    JZ = "AZB-ACTIVE active\nAZB-PID 4712\nAZB-STARTED AZB-T2201\nAZB-STARTED-EPOCH 2201\nCONF-EPOCH 2200\n"
    for i, (nm, a5, ah, az_, want) in enumerate((
            ("X440's server and the database running, health ok, azbridge fresh", J5, JH, JZ, 0),
            ("X426's server image running", J5.replace(img, "datasec-suite-server:46522dcb2802"), JH, JZ, 1),
            ("health not ok", J5, JH.replace("HEALTH-BODY ok", "HEALTH-BODY 503"), JZ, 1),
            ("azbridge started before its configuration", J5, JH, JZ.replace("CONF-EPOCH 2200", "CONF-EPOCH 2300"), 1))):
        plant("j5-a%d" % i, "j5", a5)
        plant("jh-a%d" % i, "jh", ah)
        plant("jz-a%d" % i, "jz", az_)
        rc_, o_ = quiet(do_svccheck, jl, "j5-a%d" % i, "jh-a%d" % i, "jz-a%d" % i, real=False)
        case(("svccheck PASS on " if want == 0 else "control: svccheck FAILs on ") + nm, rc_ == want and ("SERVICES: " + ("PASS" if want == 0 else "FAIL")) in o_)
    plant("j5-ok", "j5", J5)
    plant("jh-ok", "jh", JH)
    plant("jz-ok", "jz", JZ)
    case("svccheck PASS again (the record fontcheck and pagecheck need)", quiet(do_svccheck, jl, "j5-ok", "jh-ok", "jz-ok", real=False)[0] == 0)
    # fontcheck AFTER (ON wants ON); a FONT FAIL after a good boot
    for i, (nm, txt, want) in enumerate((("FONT: ON", FON, 0), ("FONT: OFF (the member not taken)", FOFF, 1), ("the bold route 404", FON.replace("forma-bold.ttf rc 0 | http 200", "forma-bold.ttf rc 0 | http 404"), 1))):
        plant("jp-o%d" % i, "jp", JPB + txt)
        rc_, o_ = quiet(do_fontcheck, jl, "jp-o%d" % i, real=False)
        case(("fontcheck after (MODE ON) PASS on " if want == 0 else "control: fontcheck after (MODE ON) FAILs on ") + nm, rc_ == want and (want == 1 or "FONT: ON (css 3" in o_))
    case("the after read recorded as `font`, the before read kept as `font-before`", (load_rec(jl, "font") or {}).get("want") == "ON" and (load_rec(jl, "font-before") or {}).get("want") == "OFF")
    # storecheck (vm2995b's rule, kept): the before read the precheck PASSed on, after the restart
    STORE2 = "RECORDS 2\nRECORDS-SHA " + "8" * 64 + "\nRECORD-NAME oxpd1/admin/m577\n" + H2 + "\nRECORDS-NAMES-SHA " + "4" * 64 + "\n"
    for i, (nm, txt, want) in enumerate((("X307's three records kept", STORE3, 0), ("a record lost (RECORDS 2)", STORE2, 1),
                                         ("a session record added (3 -> 4)", STORE4S, 1), ("the same names with other bytes", STORE3.replace("8" * 64, "9" * 64), 1),
                                         ("another names set (RECORDS-NAMES-SHA differs)", STORE3.replace("6" * 64, "7" * 64), 1))):
        plant("js-a%d" % i, "js", txt)
        rc_, o_ = quiet(do_storecheck, jl, "js-1", "js-a%d" % i, real=False)
        case(("storecheck PASS on " if want == 0 else "control: storecheck FAILs on ") + nm, rc_ == want and ("STORE: " + ("PASS" if want == 0 else "FAIL")) in o_)
    case("control: storecheck refuses a before read that is not the precheck's (exit 4)", quiet(do_storecheck, jl, "js-a0", "js-a0", real=False)[0] == 4)
    # pagecheck, both sides: the after shape (entry 200 titled; sign-in 302 to Microsoft) PASSes; the PREDICTED before
    # shapes and the old after shape (sign-in 200 titled: what holds WITHOUT the settings) FAIL; a query never printed
    G403 = "rc 0 | http 403 | type text/html; charset=utf-8 | size 600 | text yes"
    P400 = "rc 0 | http 400 | type text/html; charset=utf-8 | size 609 | text yes"
    ST200 = "rc 0 | http 200 | type image/png | size 67 | text no (0)"
    jp = lambda e_, s_, loc_="", a_=G403, pe_=P400, pp_=P400, st_=ST200: ("JP /panel/entry %s\nJP /panel/apps %s\nJP /oxpd1/signin %s\n%sJP post:/panel/entry %s\nJP post:/panel/entry/phone %s\nJP /panel/hub/phone/state %s\nROOT-FILE /run/x237-root.ab (on /run)\n" % (e_, a_, s_, loc_, pe_, pp_, st_))
    G200 = "rc 0 | http 200 | type text/html; charset=utf-8 | size 2345 | text yes"
    G302 = "rc 0 | http 302 | type  | size 0 | text no (0)"
    LOK = "JP-LOC /oxpd1/signin scheme https | host login.microsoftonline.com | path " + LOC_PATH + "\n"
    page_cases = [
        ("entry 200 titled; sign-in 302 to https://login.microsoftonline.com/<tenant>/oauth2/v2.0/authorize", jp(G200, G302, LOK), 0),
        ("the PREDICTED before shapes (405 with no type; 500)", jp("rc 0 | http 405 | type  | size 0 | text no (0)", "rc 0 | http 500 | type  | size 0 | text no (0)"), 1),
        ("the sign-in 200 titled (the prompt page: the settings NOT taken; vm2570's PASS shape)", jp(G200, G200), 1),
        ("the sign-in 302 with no Location line", jp(G200, G302), 1),
        ("the sign-in 302 to another host", jp(G200, G302, LOK.replace("login.microsoftonline.com", "login.microsoftonline.us")), 1),
        ("the sign-in 302 to another tenant's path", jp(G200, G302, LOK.replace(ENTRA_TENANT, ENTRA_CLIENT)), 1),
        ("the sign-in 302 to the token path", jp(G200, G302, LOK.replace("/authorize", "/token")), 1),
        ("the sign-in 302 over http", jp(G200, G302, LOK.replace("scheme https", "scheme http")), 1),
        ("a Location whose path carries the query (printed: a STOP)", jp(G200, G302, LOK.replace("/authorize\n", "/authorize?client_id=x&state=" + QUERY_PLANT + "\n")), 1),
        ("a Location line off its form", jp(G200, G302, "JP-LOC /oxpd1/signin https://login.microsoftonline.com" + LOC_PATH + "?state=" + QUERY_PLANT + "\n"), 1),
        ("two Location lines", jp(G200, G302, LOK + LOK), 1),
        ("the entry page answering with a Location", jp(G200, G302, LOK + LOK.replace("/oxpd1/signin", "/panel/entry")), 1),
        ("the sign-in 303 to the right address", jp(G200, G302.replace("302", "303"), LOK), 1),
        ("the sign-in 302 with curl rc 28", jp(G200, G302.replace("rc 0", "rc 28"), LOK), 1),
        ("the sign-in 400 (the header refused)", jp(G200, "rc 0 | http 400 | type text/plain; charset=utf-8 | size 7 | text no (0)"), 1),
        ("the sign-in 503 (try later)", jp(G200, "rc 0 | http 503 | type text/html; charset=utf-8 | size 900 | text no (0)"), 1),
        ("the entry 405 with no type", jp("rc 0 | http 405 | type  | size 0 | text no (0)", G302, LOK), 1),
        ("the entry 200 text/plain", jp(G200.replace("text/html", "text/plain"), G302, LOK), 1),
        ("the entry 200 text/html without the charset", jp(G200.replace("text/html; charset=utf-8", "text/html"), G302, LOK), 1),
        ("the entry without the title", jp(G200.replace("text yes", "text no (0)"), G302, LOK), 1),
        ("the entry's title twice", jp(G200.replace("text yes", "text no (2)"), G302, LOK), 1),
        ("the entry curl rc 7", jp("rc 7 | http 000 | type  | size 0 | text no (0)", G302, LOK), 1),
        ("the entry 500 whose body holds the title", jp(G200.replace("http 200", "http 500"), G302, LOK), 1),
        ("one path missing", "JP /panel/entry " + G200 + "\n", 1),
        ("a path answered twice", jp(G200, G302, LOK) + "JP /panel/entry " + G200 + "\n", 1),
        ("no JP line", "JP-RC mktemp\n", 1),
        ("the old sign-in-again text", jp(G200, G302, LOK, G403.replace("text yes", "text no (0)")), 1),
        ("the apps page 200 with the text", jp(G200, G302, LOK, G403.replace("http 403", "http 200")), 1),
        ("the apps page missing", jp(G200, G302, LOK).replace("JP /panel/apps " + G403 + "\n", ""), 1),
        ("the apps page answering with a Location", jp(G200, G302, LOK + LOK.replace("/oxpd1/signin", "/panel/apps")), 1),
        ("the phone entry 404 (absent after the deploy)", jp(G200, G302, LOK, pp_="rc 0 | http 404 | type  | size 0 | text no (0)"), 1),
        ("the phone entry 400 without the text", jp(G200, G302, LOK, pp_=P400.replace("text yes", "text no (0)")), 1),
        ("the phone entry 303 (a start: never for an empty form)", jp(G200, G302, LOK, pp_="rc 0 | http 303 | type  | size 0 | text no (0)"), 1),
        ("the phone entry line missing", jp(G200, G302, LOK).replace("JP post:/panel/entry/phone " + P400 + "\n", ""), 1),
        ("the existing entry 303 (unlike before)", jp(G200, G302, LOK, pe_="rc 0 | http 303 | type  | size 0 | text no (0)"), 1),
        ("the existing entry 400 text/plain (unlike before)", jp(G200, G302, LOK, pe_=P400.replace("text/html", "text/plain")), 1),
        ("the existing entry line missing", jp(G200, G302, LOK).replace("JP post:/panel/entry " + P400 + "\n", ""), 1),
        ("the phone entry answering with a Location", jp(G200, G302, LOK + LOK.replace("/oxpd1/signin", "post:/panel/entry/phone")), 1),
        ("the state route 404 (the route absent: the image before)", jp(G200, G302, LOK, st_="rc 0 | http 404 | type  | size 0 | text no (0)"), 1),
        ("the state route 403 (not over https)", jp(G200, G302, LOK, st_="rc 0 | http 403 | type  | size 0 | text no (0)"), 1),
        ("the state route 200 text/html", jp(G200, G302, LOK, st_=ST200.replace("image/png", "text/html; charset=utf-8")), 1),
        ("the state route 200 image/png of another size", jp(G200, G302, LOK, st_=ST200.replace("size 67", "size 390")), 1),
        ("the state route rc 28", jp(G200, G302, LOK, st_=ST200.replace("rc 0", "rc 28")), 1),
        ("the state route line missing", jp(G200, G302, LOK).replace("JP /panel/hub/phone/state " + ST200 + "\n", ""), 1),
        ("the state route answering with a Location", jp(G200, G302, LOK + LOK.replace("/oxpd1/signin", "/panel/hub/phone/state")), 1),
    ]
    for i, (nm, txt, want) in enumerate(page_cases):
        plant("jp-a%d" % i, "jp", txt)
        rc_, o_ = quiet(do_pagecheck, jl, "jp-a%d" % i, real=False)
        case(("pagecheck PASS on " if want == 0 else "control: pagecheck FAILs on ") + nm,
             rc_ == want and (("PAGES: PASS" in o_) if want == 0 else ("PAGES: FAIL" in o_)) and QUERY_PLANT not in o_)
    case("control: a judge refuses an answer of another entry (exit 4)", quiet(do_pagecheck, jl, "js-1", real=False)[0] == 4)
    plant("j5-x", "j5", J5.replace(img, "datasec-suite-server:46522dcb2802"))
    quiet(do_svccheck, jl, "j5-x", "jh-ok", "jz-ok", real=False)
    plant("jp-x", "jp", jp(G200, G302, LOK))
    rc_, o_ = quiet(do_pagecheck, jl, "jp-x", real=False)
    case("control: pagecheck FAILs on the PASS shapes when svccheck has not PASSed on %s (the image the pages are judged on)" % NEW_IMAGE,
         rc_ == 1 and "svccheck has not PASSed on the server image " + NEW_IMAGE in o_)
    # the fake az of this build, and the refusals of the real az and of a fake of another build
    fk = os.path.join(root, "fakebin")
    rc_, o_ = quiet(do_fakeaz, fk)
    case("fakeaz writes the fake and its %d VM shims, printing each hash and the tool's" % len(SHIMS),
         rc_ == 0 and os.access(os.path.join(fk, "az"), os.X_OK) and o_.count("FAKE-SHIM ") == len(SHIMS) and "FAKE-BUILD tool vm2997.py sha256 " in o_)
    case("control: fakeaz refuses an existing folder", quiet(do_fakeaz, fk)[0] == 4)
    case("control: dryrun's check refuses the real az path", not fake_az_ok(dep.AZ)[0] if os.path.exists(dep.AZ) else not fake_az_ok("/nonexistent/az")[0])
    case("control: dryrun's check refuses an az that is not the fake", not fake_az_ok(off)[0])
    case("dryrun's check accepts the fake of this build", fake_az_ok(os.path.join(fk, "az"))[0])
    old_fake = os.path.join(root, "oldfake")
    os.makedirs(os.path.join(old_fake, "vmshim"))
    open(os.path.join(old_fake, "az"), "w").write(FAKE_AZ.replace("BlobAlreadyExists", "BlobAlreadyExist"))
    os.chmod(os.path.join(old_fake, "az"), 0o755)
    for n_, body in SHIMS.items():
        open(os.path.join(old_fake, "vmshim", n_), "w").write(body)
        os.chmod(os.path.join(old_fake, "vmshim", n_), 0o755)
    case("control: dryrun's check refuses a fake az of another build (marker present, bytes differ)", not fake_az_ok(os.path.join(old_fake, "az"))[0])
    old_shim = os.path.join(root, "oldshim")
    os.makedirs(os.path.join(old_shim, "vmshim"))
    open(os.path.join(old_shim, "az"), "w").write(FAKE_AZ)
    for n_, body in SHIMS.items():
        open(os.path.join(old_shim, "vmshim", n_), "w").write(body.replace("charset=utf-8", "charset=UTF-8") if n_ == "curl" else body)
    case("control: dryrun's check refuses VM shims of another build beside this build's az", not fake_az_ok(os.path.join(old_shim, "az"))[0])
    case("the fake of this build models seat X440's after state (compose.json of 17 members, the boot env on 3a52f970d0bb, the blob, the 3-record store, the x307 and x440 backups), a 302 Location with a query, the instance metadata token and the font routes",
         "Suite__Devices__0__AdminPasswordSecret" in FAKE_AZ and "Suite__Entra__ClientId" in FAKE_AZ and "SUITE_SERVER_IMAGE=datasec-suite-server:3a52f970d0bb" in FAKE_AZ
         and "backups/x440" in FAKE_AZ and "169.254.169.254" in SHIMS["curl"] and "/panel/assets/forma-bold.ttf" in SHIMS["curl"] and FAKE_TOKEN in SHIMS["curl"]
         and "c3.record" in FAKE_AZ and "backups/x307" in FAKE_AZ and len(COMPOSE_VM["services"]["server"]["environment"]) == 17
         and "code,typ,body=302" in SHIMS["curl"] and "?client_id=" in SHIMS["curl"] and QUERY_PLANT in SHIMS["curl"])
    oldpath = os.environ.get("PATH", "")
    bootf = os.path.join(root, "boot-new.sh")
    open(bootf, "wb").write(boot)
    os.environ["PATH"] = os.path.join(old_fake) + ":" + oldpath
    try:
        rc0 = quiet(dryrun, os.path.join(root, "dr0"), "fire", bootf, boot_pin=pin)[0]
    except Exception as ex:  # a crash is a FAIL of this case, never a pass
        rc0 = "CRASHED %s" % type(ex).__name__
    case("control: dryrun refuses when the az first on PATH is a fake of another build (exit 4, the work folder not made)",
         rc0 == 4 and not os.path.exists(os.path.join(root, "dr0")))
    os.environ["PATH"] = fk + ":" + oldpath
    try:
        for pth in ("fire", "refuse"):
            try:
                rc_, o_ = quiet(dryrun, os.path.join(root, "dr-" + pth), pth, bootf, boot_pin=pin)
            except Exception as ex:  # a crash of the dryrun is a FAIL of this case, never a pass
                rc_, o_ = 99, "DRYRUN CRASHED: %s: %s" % (type(ex).__name__, ex)
            outp = os.path.join(root, "dryrun-%s.out" % pth)
            open(outp, "w").write(o_)
            case("DRYRUN %s against the fake az of this build on PATH: PASS" % pth, rc_ == 0 and o_.rstrip().splitlines()[-1].startswith("DRYRUN %s: PASS" % pth))
            for l in o_.splitlines():
                if l.startswith("==== FAIL") or l.startswith("DRYRUN CRASHED"):
                    print("   " + l)
            if pth == "fire":
                lanef = os.path.join(root, "dr-fire", "lane-fire")
                n_out, n_lane = grep_count(QUERY_PLANT, outp), grep_count(QUERY_PLANT, lanef)
                n_srv = grep_count(QUERY_PLANT, os.path.join(root, "dr-fire", "state-fire", "served.log"))
                n_path = grep_count(LOC_PATH, outp) + grep_count(LOC_PATH, lanef)
                case("the Location's query is never printed: /usr/bin/grep -c of the planted value: dryrun output %d, lane %d (want 0 and 0); served by the fake %d, the path in the outputs %d (controls, want >= 1)" % (
                    n_out, n_lane, n_srv, n_path), n_out == 0 and n_lane == 0 and n_srv >= 1 and n_path >= 1)
    finally:
        os.environ["PATH"] = oldpath
    print("SELFTEST-TMP: " + root + " (left in place; never deleted)")
    print("SELFTEST: %d of %d PASS" % (sum(res), len(res)))
    return 0 if all(res) else 1


def do_dry_run():
    """--dry-run: the PLAN of both modes and then MODE ON's way back, which the plan leaves out because it runs only
    on the kit's condition. Prints only; no az, no file read beyond the stamp."""
    rc = do_plan()
    if rc != 0:
        return rc
    k = 0
    for entry in ("back", "restart-back"):
        e = ENTRIES["agent"][entry]
        args = list(e["args"])
        if "@SCRIPT@" in args:
            args[args.index("@SCRIPT@")] = "<the back template sha256 %s... : /var/lib/datasec-suite/backups/x441/compose.json put back>" % PINS["back-template"][:12]
        print("DRY-RUN ON 6 %-12s az account show --output json   (identity check before the call)" % (entry + "-id"))
        print("DRY-RUN ON 6 %-12s az %s   [WRITE, once, WAY BACK ONLY: on the kit's Step 6 condition]" % (entry, " ".join(args)))
        k += 2
    print("DRY-RUN: the plan above plus %d MODE ON way-back az commands (2 writes, conditional); nothing sent, no az called" % k)
    return 0


def main(a):
    if a == ["--dry-run"]:
        return do_dry_run()
    if a == ["--selftest"]:
        return selftest()
    if a == ["list"]:
        return do_list()
    if a == ["plan"]:
        return do_plan()
    if len(a) == 2 and a[0] == "fakeaz":
        return do_fakeaz(a[1])
    if len(a) == 4 and a[0] == "dryrun" and a[2] in ("fire", "refuse"):
        return dryrun(a[1], a[2], a[3])
    one = {"gate": do_gate, "ids": do_ids, "login": do_login, "result": do_result}
    if len(a) == 2 and a[0] in one:
        return one[a[0]](a[1])
    if len(a) == 5 and a[0] == "run":
        return do_run(a[1], a[2], a[3], a[4])
    if len(a) == 5 and a[0] == "precheck":
        return do_precheck(a[1], a[2], a[3], a[4])
    one2 = {"fontblobcheck": do_fontblobcheck, "fntcheck": do_fntcheck, "cmpcheck": do_cmpcheck, "backcmpcheck": do_backcmpcheck,
            "keepcheck": do_keepcheck, "bootcheck": do_bootcheck, "listencheck": do_listencheck, "pagecheck": do_pagecheck,
            "fontcheck": do_fontcheck}
    if len(a) == 3 and a[0] in one2:
        return one2[a[0]](a[1], a[2])
    if len(a) == 4 and a[0] == "storecheck":
        return do_storecheck(a[1], a[2], a[3])
    if len(a) == 5 and a[0] == "backcheck":
        return do_backcheck(a[1], a[2], a[3], a[4])
    if len(a) == 5 and a[0] == "svccheck":
        return do_svccheck(a[1], a[2], a[3], a[4])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

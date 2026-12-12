#!/usr/bin/env python3
"""vm3135.py (kit B3135A, seat X465, re-cut B3135 from vm3048.py, kit B3048A's tool, cut B3050B) -- the OXPd mock client's server VM brought from seat X440's image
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
THE SWITCH (cut B3050B; Tuesday's call on kit B3135A Q-3): stamp3135.json's `lab_held_jobs`, "off" (the default) or "on".
OFF: every script, entry and judge is vm2995b.py's (renamed one seat on). ON: upd ALSO backs up compose.json into the
same backup folder (x465) and adds EXACTLY ONE member, Suite__UniversalPrint__LabHeldJobs = "on", to
services.server.environment by a program (vm2717.py's cmp program, kit X307's, re-pointed as vm2997.py's was); back ALSO
puts compose.json back from that backup. Why compose.json and not boot.env (MEASURED at main b5569e92): boot.sh:272
`docker compose --project-name datasec-suite --env-file "$ENV_FILE" -f "$COMPOSE_FILE" up -d` takes boot.env for the
${...} interpolation only (packaging/linux/compose.json has no env_file), and boot.sh:86-91 FAIL the boot on a boot.env
key with a lower-case letter ("a line that is not KEY=value") or one not in ENV_KEYS ("unknown key"). UP2 (kit B3039B,
PanelHeldJobSource.Read): absent, empty or "off" = no lab source, exactly "on" = the lab source, any other value = the
host refuses to start; an image without UP2 ignores the member. No other write is added: still up-img, upd, restart.

THE CARD TAP SWITCH (re-cut B3135; Tuesday's call on kit B3135A Q-3 and Q-5): stamp3135.json's `card_tap` ("off", the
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
`lab_held_jobs` ("off" or "on", above), `card_tap` and `card_tap_agent_id` (above). The image
tag, the blob name and every judge derive from `base`; `prep` and `plan` refuse another main. THE PHONE ENTRY: it is ON the image the VM
runs (3a52f970, seat X440's). Before any write `POST /panel/entry/phone` and `POST /panel/entry`, each with an empty form, must answer 400 with
again_text (the baseline, recorded); after the restart both answer that same 400 and the existing entry answers as it did
before. THE STATE ROUTE (PR 239): GET /panel/hub/phone/state over HTTPS with no cookie
(no binder) answers 200 image/png, 67 bytes, on the new image (PanelPhoneSignIn.cs StateAsync; cell C14 no-binder), and
the image the VM runs (seat X440's 3a52f970) serves it the same (X440 READY: state route 200 png 67). Before any write it
must answer 200 | image/png | 67 (recorded); after the restart it must answer the same. svccheck tells the image apart as well. A missing or malformed file
is exit 4. BOOT_PIN stays a literal: a boot.sh that differs at the stamped main is refused by `prep`.

WRITES: up-img, upd, restart, each once. `upd` rewrites ONLY the three image keys of /etc/datasec-suite/boot.env (one
backup, /var/lib/datasec-suite/backups/x465/boot.env). compose.json, the boot script and the store are never written.
THE WAY BACK: `back` (upd's own backup of boot.env put back) and `restart-back`, each once, refused unless the restart is
in the ledger and a judge after it FAILED or the boot never read DONE; `backcheck` judges them.
No script prints a secret, a body or the sign-in address's query.

Usage (absolute paths; the project path holds '!', so single-quote it):
  vm3135.py --selftest | list | plan <BASE sha40> <mac> | --dry-run <BASE sha40> <mac> | fakeaz <new folder>
  vm3135.py dryrun <new work folder> fire|refuse <main boot.sh>
  vm3135.py ids|gate|login|result <lane>
  vm3135.py prep <lane> <BASE sha40> <mac>
  vm3135.py run agent <lane> <label> <entry>
  vm3135.py pagecheck <lane> <jp label>      before up-img: PAGES-BEFORE: PASS | FAIL; after the restart: PAGES: PASS | FAIL
  vm3135.py precheck <lane> <jf label> <blob-list label> <js label>        PRECHECK: PASS | FAIL
  vm3135.py blobcheck <lane> <blob-list label>                             BLOB: PASS | FAIL
  vm3135.py updcheck <lane> <upd label>                                    UPD: PASS | FAIL
  vm3135.py bootcheck <lane> <j1 label>             BOOT: DONE | NOT YET (exit 2) | FAILED (exit 1)
  vm3135.py svccheck <lane> <j5 label> <jh label> <jz label>               SERVICES: PASS | FAIL
  vm3135.py listencheck <lane> <hyco-show label>    LISTENER: PASS | NOT YET (exit 2)
  vm3135.py keepcheck <lane> <jf label>                                    KEEP: PASS | FAIL   (settings unchanged)
  vm3135.py storecheck <lane> <js before label> <js after label>           STORE: PASS | FAIL
  vm3135.py backcheck <lane> <jf label> <j5 label> <jh label>              BACK: PASS | FAIL   (after restart-back)
Order (enforced): pagecheck BEFORE and precheck PASS -> up-img -> blobcheck -> upd -> updcheck -> restart -> bootcheck
DONE -> svccheck, listencheck, keepcheck, storecheck, pagecheck.
Exit codes: az's own rc for an allowed entry; 1 a judge FAIL; 2 usage or NOT YET; 3 refused (entry, label, form, order,
second write); 4 bad file or pin; 5 identity or boundary proof; 6 ceiling; 7 gate shut; 8 the boundary probe was NOT
refused as required; 9 token-shaped text in an answer (masked before save; a STOP).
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
LANE = PROJECT + "/.tools/b3135a-x465"
OWN_PANE = "Datasec/OXPd2-X465"
# never beside this seat: vm2995b.py's list (X349, X408, X420 and X426 in it) plus X440 (the seat before X465) and X454 (the forwarder window on X440's image)
NEVER_BESIDE = ("Datasec/OXPd2-X238", "Datasec/OXPd2-X233", "Datasec/OXPd2-X232", "Datasec/OXPd2-X228", "Datasec/OXPd2-X227",
                "Datasec/OXPd2-X237", "Datasec/OXPd2-X297", "Datasec/OXPd2-X307", "Datasec/OXPd2-X308", "Datasec/OXPd2-X315",
                "Datasec/OXPd2-X314", "Datasec/OXPd2-X326", "Datasec/OXPd2-X325", "Datasec/OXPd2-X332", "Datasec/OXPd2-X331", "Datasec/OXPd2-X349", "Datasec/OXPd2-X408", "Datasec/OXPd2-X420", "Datasec/OXPd2-X426", "Datasec/OXPd2-X440", "Datasec/OXPd2-X454")
TENANT, SUB, RG, VMNAME = dep.TENANT, dep.SUB, dep.RG, dep.VMNAME
# the identity is pinned per mode: this tool has ONE mode, agent, and ONE Azure state folder, the agent login's
AGENT_CFG = PROJECT + "/4_Credentials/.azure-oxpd2-sp"
if dep.CFG.get("agent") != AGENT_CFG:
    print("REFUSED: dep2339.py's agent state folder is not %s" % AGENT_CFG)
    sys.exit(4)
SA, CONTAINER = "oxpd2mocksrvbkp", "images"
HOST = "printsuite.mock.datasec-rd.com"
POSTGRES_IMAGE = "datasec-suite-postgres:16-ce8115080264"  # KEPT (vm2570.py :91; unchanged since seat X129, RELAYED)
# The four before values = seat X440's AFTER values (RELAYED X440 STATUS, its UPD; jf reads
# them LIVE and the precheck FAILs on any other value). upd rewrites the THREE image keys only; SUITE_SECRET_NAMES is
# checked unchanged (its after value IS its before value).
OLD = {"SUITE_IMAGE_BLOB": "suite-images-3a52f970d0bb.tar",
       "SUITE_IMAGE_SHA256": "fe578abc399933fb5eccd721a65975f0a3a11a4d5d0be7bc1bf661ce2401a338",
       "SUITE_SERVER_IMAGE": "datasec-suite-server:3a52f970d0bb",
       "SUITE_SECRET_NAMES": "server-tls-cert-pem,server-tls-key-pem,postgres-password,secret-store-key,oxpd-m577-admin-password,entra-client-secret"}
NEW_SECRET_NAMES = OLD["SUITE_SECRET_NAMES"]  # checked, never written
OLD_SHA12 = "3a52f970d0bb"
OLD_BYTES = 278254592  # X440 STATUS:39 (docker save) and :122 (BLOB: PASS) (RELAYED)
STAMP_PATH = os.path.join(HERE, "stamp3135.json")


GUID_D = r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"


def load_stamp(path=STAMP_PATH):
    """The stamp: exactly base, start_text, again_text. A text is 12 to 120 plain characters that the page's encoding and
    a single-quoted shell word keep as they are."""
    try:
        d = json.load(open(path, encoding="utf-8"))
    except (OSError, ValueError):
        die(4, "REFUSED: stamp3135.json is missing beside this tool or is not JSON (%s)" % path)
    if not isinstance(d, dict) or sorted(d) != ["again_text", "base", "card_tap", "card_tap_agent_id", "lab_held_jobs", "start_text"] or not re.fullmatch(r"[0-9a-f]{40}", str(d["base"])):
        die(4, "REFUSED: stamp3135.json does not hold exactly base (40 lower-case hex), start_text, again_text, lab_held_jobs, card_tap and card_tap_agent_id")
    if d["lab_held_jobs"] not in ("off", "on"):
        die(4, "REFUSED: stamp3135.json's lab_held_jobs is not \"off\" or \"on\"")
    if d["card_tap"] not in ("off", "on"):
        die(4, "REFUSED: stamp3135.json's card_tap is not \"off\" or \"on\"")
    if d["card_tap"] == "on" and d["lab_held_jobs"] != "on":
        die(4, "REFUSED: stamp3135.json's card_tap \"on\" needs lab_held_jobs \"on\" (the card tap members ride the lab compose part)")
    if d["card_tap"] == "on" and (not re.fullmatch(GUID_D, str(d["card_tap_agent_id"])) or d["card_tap_agent_id"] == "00000000-0000-0000-0000-000000000000"):
        die(4, "REFUSED: stamp3135.json's card_tap_agent_id is not a GUID in lower-case D form other than the empty one (card_tap \"on\")")
    if d["card_tap"] == "off" and d["card_tap_agent_id"] != "":
        die(4, "REFUSED: stamp3135.json's card_tap_agent_id is not \"\" with card_tap \"off\"")
    if d["base"][:12] == OLD_SHA12:
        die(4, "REFUSED: the stamped base is the main the VM already runs (%s)" % OLD_SHA12)
    if not all(re.fullmatch(r"[A-Za-z0-9 .,:-]{12,120}", str(d[k])) for k in ("start_text", "again_text")) or d["start_text"] == d["again_text"]:
        die(4, "REFUSED: a stamped text is not 12 to 120 letters, digits, spaces or .,:- or the two are the same")
    return d


def die(code, msg):
    print(msg)
    sys.exit(code)


STAMP = load_stamp()
NEW_BASE, START_TEXT, AGAIN_TEXT = STAMP["base"], STAMP["start_text"], STAMP["again_text"]
NEW_SHA12 = NEW_BASE[:12]
NEW_BLOB = "suite-images-%s.tar" % NEW_SHA12
NEW_IMAGE = "datasec-suite-server:" + NEW_SHA12
# THE SWITCH (B3050B): "on" adds ONE compose member in upd (and back takes it out); "off" is vm2995b's behaviour
LAB = STAMP["lab_held_jobs"] == "on"
LAB_KEY, LAB_VALUE = "Suite__UniversalPrint__LabHeldJobs", "on"  # UP2 kit B3039B: PanelHeldJobSource.Key "Suite:UniversalPrint:LabHeldJobs"
# THE CARD TAP SWITCH (re-cut B3135): main ea74931e CardTapWiring.cs:21 SwitchKey, :24 AgentIdKey (MEASURED by GET)
TAP = STAMP["card_tap"] == "on"
TAP_KEY, TAP_AGENT_KEY = "Suite__Oxpd1__CardTap", "Suite__Oxpd1__CardTapAgentId"
TAP_AGENT = STAMP["card_tap_agent_id"]
RESPONSE_KEY_NAME = "oxpd1/security-response-key"  # ea74931e SecretStoreSecurityKeyStore.cs:21
VERB_PREFIXES = ("oxpd1/security-response-key", "oxpd1/security-secrets/", "oxpd1/security-clients/", "oxpd1/action-tokens/")
MEMBERS = ([(LAB_KEY, LAB_VALUE)] if LAB else []) + ([(TAP_KEY, "on"), (TAP_AGENT_KEY, TAP_AGENT)] if TAP else [])
KEYS = ("SUITE_IMAGE_BLOB", "SUITE_IMAGE_SHA256", "SUITE_SERVER_IMAGE", "SUITE_SECRET_NAMES")
# packaging/linux/boot.sh at 1f21ed82, a1c8eadc and 2e356dc0 (B2660T: shasum -a 256 of `gh api` raw at 2e356dc0)
BOOT_PIN = "dcaece3cbaf7e7724e095801aa9e1be2da0d03817bc3c27f5b674febff5bae0d"
ROOT_PATH = PROJECT + "/.tools/ca-ceremony-20261201/public/root.crt"  # the mock root's PUBLIC certificate (KEPT)
ROOT_SHA = "650c9e060a5d6d9e8d985531c598ae39bd537ae170c150bff88da13ca43b177c"
# START_TEXT and AGAIN_TEXT are the stamp's (stamp3135.json), taken from the landed HubStrings.cs and PanelStrings.cs
HTML_TYPE = "text/html; charset=utf-8"
# kit X237's two members (ids, not secrets; README :383, :384 at 2e356dc0): on the VM before this kit, part of the
# rest that cmp keeps byte-equal
ENTRA_TENANT = "ec01829b-fdcb-4503-9834-eb2ffbd99169"
ENTRA_CLIENT = "07ae7bd7-6179-46fa-9a69-b523a9e7b625"
ENTRA_KEYS = ("Suite__Entra__TenantId", "Suite__Entra__ClientId")
# the member seat X307 added (17 members since): read before and after, never written by this tool
PANEL_KEY = "Suite__Devices__0__PanelKeySha256"
SERIAL_KEY = "Suite__Devices__0__Serial"
ENV_N = 17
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
EXISTING, CEILING = 116.37, 120.0  # X440 STATUS:121, :161-169, BOARD LINES (RELAYED)
S, G, VM = dep.S, dep.G, dep.VM
HCID = dep.HCID
RG_PREFIX = "/subscriptions/%s/resourcegroups/%s/" % (SUB, RG)

# ---------- the run-command scripts (POSIX sh; each pinned by sha256 below; none prints a secret or a body) ----------

# jc: compose.json read by a program (the member count, the serial present or absent, the panel key's hash if present,
# canonical sha256 values; never a value of any other member). Appended to jf and to cmp.
JC_BODY = r"""python3 -I -c '
import hashlib, json, os, re, sys
c, k = sys.argv[1], sys.argv[2]
P, S = "Suite__Devices__0__PanelKeySha256", "Suite__Devices__0__Serial"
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
r = json.loads(json.dumps(d))
env_of(r).pop(P, None)
print("CMP-REST-CANON %s" % canon(r))
b = os.path.join(k, "compose.json")
if os.path.exists(b):
    try:
        braw = open(b, "rb").read()
        bd = json.loads(braw.decode("utf-8"))
        print("CMP-BACKUP-RAW-SHA %s" % hashlib.sha256(braw).hexdigest())
        print("CMP-BACKUP-CANON %s" % canon(bd))
        print("CMP-BACKUP-PANEL %d" % (1 if P in env_of(bd) else 0))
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
if [ -e "$K" ]; then ls -ln "$K" | sed 's/^/BACKUP /'; else printf 'BACKUPS none\n'; fi
""" + JC_BODY
FILES = """B=/usr/local/sbin/datasec-suite-boot
E=/etc/datasec-suite/boot.env
C=/etc/datasec-suite/compose.json
K=/var/lib/datasec-suite/backups/x465
"""
S_JF = "# x237 jf (read: the boot script's sha256, the four keys, the rest of the env by sha256 only, compose.json by names and canonical sha256)\n" + FILES + JF_BODY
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
        print("RECORD-NAME <another name, not printed> PREFIX %s" % next((p for p in ("universalprint/auto-release/", "oxpd1/panel-key-hashes/", "oxpd2/solution-refresh/", "oxpd2/callback-hash/", "uprint/", "oxpd1/security-response-key", "oxpd1/security-secrets/", "oxpd1/security-clients/", "oxpd1/action-tokens/") if n.startswith(p)), "other"))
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
T_JP = r"""# x465 jp (read: GET /panel/entry, GET /panel/apps with no session and GET /oxpd1/signin, GET /panel/hub/phone/state with no cookie, then POST /panel/entry and POST /panel/entry/phone each with an EMPTY urlencoded form (no token, no device: each route's own 400 SignInAgain; nothing is started), by the server's name on this VM, under the mock root; no header but Host, on /oxpd1/signin the printer's own OXPd.AuthenticationContextId, on the two POSTs the form's Content-Type; status, type, size and the page's text yes/no only, NEVER the body; for a redirect the Location's scheme, host and path ONLY, NEVER its query or fragment)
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
printf 'ROOT-FILE %s (on /run, a memory file system: gone at the next boot)\n' "$F"
"""
UPD_SRC = r"""# x465 upd (THE write: back up boot.env, then rewrite ONLY its three image keys; SUITE_SECRET_NAMES is checked unchanged, never written; the boot script is NOT written)
set -u
umask 077
""" + FILES + r"""KEYS='^(SUITE_IMAGE_BLOB|SUITE_IMAGE_SHA256|SUITE_SERVER_IMAGE|SUITE_SECRET_NAMES)='
no() { printf 'UPD-FAIL %s\n' "$1"; exit 1; }
h() { sha256sum "$1" | cut -d ' ' -f 1; }
[ "$(h "$B")" = '@BOOT_PIN@' ] || no 'step 1: the boot script is not BOOT_PIN'
for kv in 'SUITE_IMAGE_BLOB=@OLD_BLOB@' 'SUITE_IMAGE_SHA256=@OLD_IMGSHA@' 'SUITE_SERVER_IMAGE=@OLD_IMAGE@' 'SUITE_SECRET_NAMES=@OLD_NAMES@'; do
  k="${kv%%=*}"
  [ "$(grep -c "^$k=" "$E")" = 1 ] || no "step 1: $k is not on exactly one line"
  grep -q -x -F "$kv" "$E" || no "step 1: $k is not its before value"
done
R0="$(grep -v -E "$KEYS" "$E" | sha256sum | cut -d ' ' -f 1)"
[ "$R0" = '@BEFORE_REST@' ] || no 'step 1: the rest of the boot env is not the one jf read'
[ ! -e "$K" ] || no 'step 1: the backup folder x465 exists (this script runs once)'
[ ! -e "$E.x237new" ] || no 'step 1: a .x237new file exists'
N0="$(grep -c '' "$E")"
mkdir -m 0700 "$K" || no 'step 2: mkdir'
cp -p "$E" "$K/boot.env" || no 'step 2: copy the boot env'
chmod 0600 "$K/boot.env" || no 'step 2: chmod'
chown root:root "$K" "$K/boot.env" || no 'step 2: chown'
cmp -s "$E" "$K/boot.env" || no 'step 2: the backup differs from its file'
sed -e 's|^SUITE_IMAGE_BLOB=.*$|SUITE_IMAGE_BLOB=@NEW_BLOB@|' -e 's|^SUITE_IMAGE_SHA256=.*$|SUITE_IMAGE_SHA256=@NEW_IMGSHA@|' -e 's|^SUITE_SERVER_IMAGE=.*$|SUITE_SERVER_IMAGE=@NEW_IMAGE@|' "$E" > "$E.x237new" || no 'step 3: sed'
[ "$(grep -v -E "$KEYS" "$E.x237new" | sha256sum | cut -d ' ' -f 1)" = "$R0" ] || no 'step 3: a line other than the four keys changed'
[ "$(grep -c '' "$E.x237new")" = "$N0" ] || no 'step 3: the line count changed'
for kv in 'SUITE_IMAGE_BLOB=@NEW_BLOB@' 'SUITE_IMAGE_SHA256=@NEW_IMGSHA@' 'SUITE_SERVER_IMAGE=@NEW_IMAGE@' 'SUITE_SECRET_NAMES=@NEW_NAMES@'; do
  grep -q -x -F "$kv" "$E.x237new" || no "step 3: ${kv%%=*} was not written"
done
chown root:root "$E.x237new" && chmod 0600 "$E.x237new" || no 'step 3: owner and mode'
mv -f "$E.x237new" "$E" || no 'step 3: move the boot env'
printf 'UPD-OK\n'
""" + JF_BODY
T_UPD = (UPD_SRC.replace("@OLD_BLOB@", OLD["SUITE_IMAGE_BLOB"]).replace("@OLD_IMGSHA@", OLD["SUITE_IMAGE_SHA256"])
         .replace("@OLD_IMAGE@", OLD["SUITE_SERVER_IMAGE"]).replace("@OLD_NAMES@", OLD["SUITE_SECRET_NAMES"])
         .replace("@NEW_NAMES@", NEW_SECRET_NAMES))
BACK_SRC = r"""# x465 back (THE way back: upd's own backup of boot.env put back in place; nothing else is written)
set -u
umask 077
""" + FILES + r"""no() { printf 'BACK-FAIL %s\n' "$1"; exit 1; }
h() { sha256sum "$1" | cut -d ' ' -f 1; }
[ "$(h "$B")" = '@BOOT_PIN@' ] || no 'step 1: the boot script is not BOOT_PIN'
grep -q -x -F 'SUITE_SERVER_IMAGE=@NEW_IMAGE@' "$E" || no 'step 1: the boot env does not hold the new image (nothing to take back)'
[ -f "$K/boot.env" ] && [ ! -L "$K/boot.env" ] || no 'step 1: the backup is not there'
for kv in 'SUITE_IMAGE_BLOB=@OLD_BLOB@' 'SUITE_IMAGE_SHA256=@OLD_IMGSHA@' 'SUITE_SERVER_IMAGE=@OLD_IMAGE@' 'SUITE_SECRET_NAMES=@OLD_NAMES@'; do
  grep -q -x -F "$kv" "$K/boot.env" || no "step 1: the backup does not hold the before value of ${kv%%=*}"
done
[ "$(grep -v -E '^(SUITE_IMAGE_BLOB|SUITE_IMAGE_SHA256|SUITE_SERVER_IMAGE|SUITE_SECRET_NAMES)=' "$K/boot.env" | sha256sum | cut -d ' ' -f 1)" = '@BEFORE_REST@' ] || no 'step 1: the rest of the backup is not the one jf read'
[ ! -e "$E.x237new" ] || no 'step 1: a .x237new file exists'
cp -p "$K/boot.env" "$E.x237new" || no 'step 2: copy'
cmp -s "$K/boot.env" "$E.x237new" || no 'step 2: the copy differs'
chown root:root "$E.x237new" && chmod 0600 "$E.x237new" || no 'step 2: owner and mode'
mv -f "$E.x237new" "$E" || no 'step 3: move the boot env'
printf 'BACK-OK\n'
""" + JF_BODY
T_BACK = (BACK_SRC.replace("@OLD_BLOB@", OLD["SUITE_IMAGE_BLOB"]).replace("@OLD_IMGSHA@", OLD["SUITE_IMAGE_SHA256"])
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
    f.write(json.dumps(d, indent=2, ensure_ascii=True) + "\n")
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
printf 'UPD-LAB %s=%s added\\n' 'Suite__UniversalPrint__LabHeldJobs' 'on'
"""))
T_BACK_LAB = (T_BACK.replace("# x465 back (THE way back: upd's own backup of boot.env put back in place;",
                             "# x465 back, lab held jobs ON (THE way back: upd's own backups of boot.env and compose.json put back in place;", 1)
              .replace(_mvE, LAB_BACK_PART + _mvE + """mv -f "$C.x465lab" "$C" || no 'step 4: move compose.json (the boot env is already put back)'
"""))
assert T_UPD_LAB != T_UPD and T_BACK_LAB != T_BACK and "LabHeldJobs" not in T_UPD + T_BACK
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
READ_SCRIPTS = {"jf": S_JF, "j1": S_J1, "j5": S_J5, "jz": S_JZ, "js": S_JS}
WRITE_TEMPLATES = {"upd": UPD_PIN, "back": BACK_PIN}
PINS = {  # literal pins, written by drafter B2717T from this file's own text; --selftest and list check each
    "jf": "680d764fd8f5f25a47def2a6706b5cf36c4c44979be179186b854d99dfad3dc2",
    "j1": "2b0133a92b292ea97a5ec762ccc638e4d45d5a1e4e9186b117af2ced59743d31",
    "j5": "105701f871210b2605db38af3576a8c7d39ed06d02bc31bca084a927e0058917",
    "jz": "709872aeeb7b7077dedcd85e738e06cd3c45c20c8b45a7a847a399322509c816",
    "js": "dcf849204305afc64f4fe78f575b438f7f6e4cafb4616141a0da8df91ec75ed7",
    "jh-template": "a68d6e5a01fd0326ca5fed7f5ce017e242f8b59cc41fe00337e1fbfea9753743",
    "jp-template": "4ba45d43b536f2a22a1ae8ef5264017f6c8026c22adf58cf6858ae285ac6394b",
    "upd-template": "1d3a9d78a62868642fa5001c6ed9536fe6581f2089f6c8983ab12046d18631d6",
    "back-template": "4f268bf52246b845b7fe252f30742024785bfe11afe67be9d4fabfbb37ca274a",
    "upd-lab-template": "0e85a54b49ef617ac4bec318751bf741d472089c53a3fefbe73e92faee84067c",
    "back-lab-template": "939b691bae5dd93c5134c44336396d3d94753420fd6f1da932c362636852ea63",
    "upd-tap-template": "0a776cd330696a72e786bce590f3a8e6a72c24512bc591d8f559311ba45cef71",
}
JS_BODY_PIN = "24ff6ed2ef9df20ec0ea798ea26baae7861c4630ecb17d8b1bec31d9971808b7"  # B3135: vm3048's JS_BODY (B3000's) with the card reader verb's four prefixes in the PREFIX list
JS_BODY_2995 = "77dd602230af3030826b274dd5d1e92d349048e25cd19f686c74509b81fc620a"  # vm2995's JS_BODY (X233's plus the entra/client-secret branch)
JS_B3000_EDITS = [('import hashlib, json, os, sys\nq, c = sys.argv[1], sys.argv[2]\n', 'import hashlib, json, os, re, sys\nq, c = sys.argv[1], sys.argv[2]\n'), ('print("RECORDS-SHA %s" % w.hexdigest())\nfor f in files:\n', 'print("RECORDS-SHA %s" % w.hexdigest())\nns = []\nfor f in files:\n'), ('        print("RECORD-NAME <unreadable>")\n        continue\n', '        print("RECORD-NAME <unreadable>")\n        ns.append("<unreadable>")\n        continue\n    ns.append(n)\n'), ('    else:\n        print("RECORD-NAME <another name, not printed>")\n', '    elif n.startswith("sessions/"):\n        print("RECORD-NAME sessions/<32 hex, not printed> ID-SHAPE %s" % ("yes" if re.fullmatch("[0-9a-f]{32}", n[9:]) else "no"))\n    else:\n        print("RECORD-NAME <another name, not printed> PREFIX %s" % next((p for p in ("universalprint/auto-release/", "oxpd1/panel-key-hashes/", "oxpd2/solution-refresh/", "oxpd2/callback-hash/", "uprint/", "oxpd1/security-response-key", "oxpd1/security-secrets/", "oxpd1/security-clients/", "oxpd1/action-tokens/") if n.startswith(p)), "other"))\nprint("RECORDS-NAMES-SHA %s" % hashlib.sha256("\\n".join(sorted(ns)).encode("utf-8")).hexdigest())\n')]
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


def render_upd(f, template=T_UPD, boot_pin=BOOT_PIN):
    """THE boot-env write: the template on its pin (the four before values are in its text), the fills checked."""
    if sha(template) != PINS[UPD_PIN]:
        return None, "the upd template is not its pin %s..." % PINS[UPD_PIN][:12]
    why = fills_bad(f, boot_pin)
    if why:
        return None, why
    if not re.fullmatch(r"[0-9a-f]{64}", f.get("before_rest") or ""):
        return None, "the before value of the rest of the env is not 64 hex (precheck first)"
    s = (template.replace("@BOOT_PIN@", boot_pin).replace("@BEFORE_REST@", f["before_rest"]).replace("@NEW_BLOB@", f["blob"])
         .replace("@NEW_IMGSHA@", f["imgsha"]).replace("@NEW_IMAGE@", f["image"]))
    s, why = lab_fill(s, f)
    if s is None:
        return None, why
    if re.search(r"@[A-Z_]+@", s):
        return None, "a placeholder is left in the script"
    return s, "ok"


def fills_bad(f, boot_pin):
    """The fills every write script shares (inputs.json and the boot pin): None when good, else the reason."""
    sha12 = f.get("sha12", "")
    if not re.fullmatch(r"[0-9a-f]{12}", sha12):
        return "sha12 is not 12 lower-case hex"
    if sha12 == OLD_SHA12:
        return "sha12 is the image the VM already runs (%s)" % OLD_SHA12
    if not re.fullmatch(r"[0-9a-f]{64}", boot_pin or ""):
        return "BOOT_PIN is not 64 hex"
    if f.get("bootsha") != boot_pin:
        return "BOOTSHA %s... is not the pin %s..." % (str(f.get("bootsha"))[:12], boot_pin[:12])
    if f.get("blob") != "suite-images-%s.tar" % sha12 or f.get("image") != "datasec-suite-server:%s" % sha12:
        return "the blob or image name is not of sha12 %s" % sha12
    if not re.fullmatch(r"[0-9a-f]{64}", f.get("imgsha") or "") or f["imgsha"] == "0" * 64 or f["imgsha"] == OLD["SUITE_IMAGE_SHA256"]:
        return "IMGSHA is not 64 hex, or is X307's"
    return None


def render_back(f, template=T_BACK, boot_pin=BOOT_PIN):
    """THE way back: the template on its pin (the four before values are in its text), the fills checked as upd's."""
    if sha(template) != PINS[BACK_PIN]:
        return None, "the back template is not its pin %s..." % PINS[BACK_PIN][:12]
    why = fills_bad(f, boot_pin)
    if why:
        return None, why
    if not re.fullmatch(r"[0-9a-f]{64}", f.get("before_rest") or ""):
        return None, "the before value of the rest of the env is not 64 hex (precheck first)"
    s = template.replace("@BOOT_PIN@", boot_pin).replace("@BEFORE_REST@", f["before_rest"]).replace("@NEW_IMAGE@", f["image"])
    s, why = lab_fill(s, f)
    if s is None:
        return None, why
    if re.search(r"@[A-Z_]+@", s):
        return None, "a placeholder is left in the script"
    return s, "ok"


def lab_fill(s, f, agent=None):
    """B3050B: a lab template carries @BEFORE_CMP@ (compose.json's raw sha256 as the precheck's jf read it); a plain
    template does not, and is returned as it is. B3135: a card tap template also carries @TAP_AGENT@ (three places),
    filled with the stamped agent id, which must be a GUID in lower-case D form other than the empty one."""
    if "@TAP_AGENT@" in s:
        agent = TAP_AGENT if agent is None else agent
        if not re.fullmatch(GUID_D, agent or "") or agent == "00000000-0000-0000-0000-000000000000":
            return None, "the card tap agent id is not a GUID (stamp3135.json card_tap_agent_id)"
        s = s.replace("@TAP_AGENT@", agent)
    if "@BEFORE_CMP@" not in s:
        return s, "ok"
    if not re.fullmatch(r"[0-9a-f]{64}", f.get("before_cmp") or ""):
        return None, "compose.json's before sha256 is not 64 hex (precheck first)"
    return s.replace("@BEFORE_CMP@", f["before_cmp"]), "ok"


RENDER = {"upd": render_upd, "back": render_back}
TEMPLATE_OF = {"upd": T_UPD, "back": T_BACK}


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
    "up-img": {"kind": "write", "args": ["storage", "blob", "upload", "--auth-mode", "login", "--account-name", SA, "--container-name",
                                         CONTAINER, "--name", "@BLOB@", "--file", "@FILE@", "--overwrite", "false", "--no-progress", *S, "--output", "json"],
               "cost": 0.01,
               "undo": "the blob stays (soft delete is Tuesday's word only; NOT run by this kit)",
               "board": "OXPd mock client: blob images/@BLOB@ (@GB@ GB, sha256 @IMG12@...) uploaded by the agent login (new name, no overwrite); about A$0.01/month ESTIMATE"},
    "upd": dict(RCX("upd", kind="write"), cost=0.0,
                undo="one run-command copying /var/lib/datasec-suite/backups/x465/boot.env" + (" and compose.json" if LAB else "") + " back into place, then one restart: entries back and restart-back (seat X440's image 3a52f970d0bb returns" + (", " + " and ".join(k_ for k_, v_ in MEMBERS) + " absent again" if LAB else "") + "), run only on the kit's condition",
                board="OXPd mock client: the server VM's boot env (the three image keys; the secret list checked unchanged) rewritten by one run-command (backup on the VM in /var/lib/datasec-suite/backups/x465; the boot script unchanged)" + ("; compose.json gained %d member(s), %s, in the same run-command (backup x465/compose.json)" % (len(MEMBERS), ", ".join("%s=%s" % m_ for m_ in MEMBERS)) if LAB else "") + "; A$0"),
    "restart": {"kind": "write", "args": ["vm", "restart", *G, *VM, *S, "--output", "json"], "cost": 0.0,
                "undo": "(none: a restart)", "board": "OXPd mock client: " + VMNAME + " restarted once, to serve main @SHA12@; A$0"},
    "back": dict(RCX("back", kind="write"), cost=0.0, undo="(none: the way back itself)",
                 board="OXPd mock client: the server VM's boot env put back to seat X440's image " + OLD["SUITE_SERVER_IMAGE"] + " from the x465 backup; A$0"),
    "restart-back": {"kind": "write", "args": ["vm", "restart", *G, *VM, *S, "--output", "json"], "cost": 0.0,
                     "undo": "(none: a restart)", "board": "OXPd mock client: " + VMNAME + " restarted to serve seat X440's image again; A$0"},
    "cmp": NO("no compose write in this kit: no setting is added; seat X307's 17 members are read, never written"),
    "sput-entra": NO("no store import in this kit: kit X237 imported entra/client-secret; the store's 3 records are read, never written"),
    "dns-a": NO("no DNS write in this kit (the A record printsuite is X226's and stays)"),
    "dns-remove": NO("never a delete; no DNS write"),
    "deploy": NO("no template deploy: the VM's custom data is not changed by this kit"),
    "vm-create": NO("no VM create or re-create"), "vm-delete": NO("never a delete"),
    "blob-delete": NO("never a delete; X440's blob is the way back"),
    "role-create": NO("no role write"), "kv-set": NO("no secret write"), "account-set": NO("never `account set`"),
    "restart-2": NO("one VM restart per kit; a second is Tuesday's next kit"),
    "up-img-2": NO("one upload per kit"), "upd-2": NO("one boot-env rewrite per kit; the undo is Tuesday's"),
    "cmp-2": NO("one compose edit per kit; the undo is Tuesday's"),
    "sput-entra-2": NO("one store import per kit; a second is Tuesday's next kit"),
    "kv-show": NO("never a vault read of a secret (the value goes vault -> boot staging -> secret-put on the VM, never through this tool)"),
    "secret-put": NO("no secret-put of any name in this kit"),
    "sput": NO("kit X233's admin-password import is not this kit's: no secret-put of another name"),
    "logout": {"kind": "logout", "args": ["logout"]},
    "acct-after": {"kind": "after", "args": ["account", "show", "--output", "json"]},
}}
REFUSED_NAMES = ("dns-a", "dns-remove", "deploy", "vm-create", "vm-delete", "blob-delete", "role-create", "kv-set", "account-set",
                 "restart-2", "up-img-2", "upd-2", "cmp-2", "sput-entra-2", "kv-show", "secret-put", "sput", "sput-entra", "cmp")
WRITES = ("up-img", "upd", "restart", "back", "restart-back")
PRE_PROOF = {"account-show", "roles-rg", "outside", "logout", "acct-after"}
RUN_KINDS = ("read", "write", "probe", "logout", "after")
# the command path (leading words) each kind may hold; anything else is refused before the gate
PATHS = {
    "read": [["account", "show"], ["role", "assignment", "list"], ["vm", "get-instance-view"], ["storage", "blob", "list"],
             ["resource", "show"], ["vm", "run-command", "invoke"]],
    "write": [["storage", "blob", "upload"], ["vm", "run-command", "invoke"], ["vm", "restart"]],
    "probe": [["group", "create"]], "logout": [["logout"]], "after": [["account", "show"]],
}
WRITE_PATH = {"up-img": ["storage", "blob", "upload"], "upd": ["vm", "run-command", "invoke"], "back": ["vm", "run-command", "invoke"],
              "restart": ["vm", "restart"], "restart-back": ["vm", "restart"]}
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
    if name == "up-img":
        if args.count("--overwrite") != 1:
            return False, "the upload does not say --overwrite false"
        n = args[args.index("--name") + 1]
        if n != "@BLOB@" and (not re.fullmatch(r"suite-images-[0-9a-f]{12}\.tar", n) or n == OLD["SUITE_IMAGE_BLOB"]):
            return False, "the blob name is not a new suite-images-<sha12>.tar"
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


def script_ok(name, e, sc, upd_template=T_UPD, boot_pin=BOOT_PIN, fills=None, pem=None, templates=None):
    """A run-command script: a read is one of the pinned read scripts (or jh/jp rendered from its pinned template and
    the pinned root); a write is upd or back rendered from its pinned template and the lane's fills."""
    tpl = dict(TEMPLATE_OF, upd=upd_template)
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
    return False, "a run-command script that is neither a pinned read nor one of the two pinned write scripts"


def entry_ok(name, e, args=None):
    if e["kind"] == "refused":
        return False, "refused"
    if e["kind"] not in RUN_KINDS:
        return False, "kind %s is not one this tool sends" % e["kind"]
    return args_ok(name, e, args)


# ---------- small helpers ----------

def check_lane(lane, real):
    if real and os.path.realpath(lane) != os.path.realpath(LANE):
        die(4, "REFUSED: the lane folder must be " + LANE + ": " + lane)
    return LANE if real else lane


def record(lane, name, d):
    dep.atomic_write(os.path.join(lane, "judged", name + ".json"), json.dumps(d, sort_keys=True) + "\n")


def load_rec(lane, name):
    try:
        return json.load(open(os.path.join(lane, "judged", name + ".json"), encoding="utf-8"))
    except (OSError, ValueError):
        return None


def load_inputs(lane):
    try:
        return json.load(open(os.path.join(lane, "inputs.json"), encoding="utf-8"))
    except (OSError, ValueError):
        return None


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
        return False, "<lane>/beside.txt is missing (Step 0 writes it from Stamp S2's live OXPd2 panes)"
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


def tar_tags(path):
    try:
        with tarfile.open(path, "r:") as t:
            m = json.load(t.extractfile("manifest.json"))
        return sorted(x for e in m for x in (e.get("RepoTags") or []))
    except (OSError, KeyError, ValueError, tarfile.TarError, AttributeError, TypeError):
        return None


def do_prep(lane, base, mac, real=True, boot_pin=BOOT_PIN, en0=None):
    lane = check_lane(lane, real)
    if os.path.exists(os.path.join(lane, "inputs.json")):
        die(3, "PREP: REFUSED this lane prepared before (once)")
    if not re.fullmatch(r"[0-9a-f]{40}", base):
        die(4, "PREP: REFUSED BASE is not 40 lower-case hex")
    sha12 = base[:12]
    if sha12 == OLD_SHA12:
        die(4, "PREP: REFUSED BASE is the main the VM already runs (%s)" % OLD_SHA12)
    if base != NEW_BASE:
        die(4, "PREP: REFUSED BASE is not the stamped main %s (this kit deploys that main only: a moved main is a STOP for Tuesday)" % NEW_BASE)
    if not mac_ok(mac):
        die(4, "PREP: REFUSED <mac> %s is not one private IPv4 address" % mac)
    if en0 is None:
        en0 = dep.spawn(["/usr/sbin/ipconfig", "getifaddr", "en0"], capture_output=True, text=True).stdout.strip()
    if en0 != mac:
        die(4, "PREP: REFUSED <mac> %s is not this Mac's en0 address now (%s)" % (mac, en0 or "none"))
    bp = os.path.join(lane, "out", "boot.sh")
    try:
        boot = open(bp, "rb").read()
    except OSError:
        die(4, "PREP: REFUSED <lane>/out/boot.sh is missing (Part A, A5)")
    bootsha = sha(boot)
    print("PREP boot.sh sha256 %s (pin %s...)" % (bootsha, boot_pin[:16]))
    if bootsha != boot_pin:
        die(4, "PREP: REFUSED <lane>/out/boot.sh is not BOOT_PIN (a boot-script change needs its own kit: a STOP for Tuesday)")
    blob = "suite-images-%s.tar" % sha12
    image = "datasec-suite-server:%s" % sha12
    tp = os.path.join(lane, "out", blob)
    if not os.path.isfile(tp):
        die(4, "PREP: REFUSED <lane>/out/%s is missing (Part A, A4)" % blob)
    tags = tar_tags(tp)
    print("PREP tarball tags %s" % tags)
    if tags != sorted([image, POSTGRES_IMAGE]):
        die(4, "PREP: REFUSED the tarball's manifest does not name exactly %s and %s" % (image, POSTGRES_IMAGE))
    imgsha = dep.sha_file(tp)
    if imgsha == OLD["SUITE_IMAGE_SHA256"]:
        die(4, "PREP: REFUSED the tarball is X440's (sha256 %s...)" % imgsha[:12])
    size = os.path.getsize(tp)
    d = {"base": base, "sha12": sha12, "blob": blob, "image": image, "file": tp, "imgsha": imgsha, "imgbytes": size,
         "bootsha": bootsha, "mac": mac}
    dep.atomic_write(os.path.join(lane, "inputs.json"), json.dumps(d, sort_keys=True) + "\n")
    print("PREP: OK blob %s (%d bytes, sha256 %s) | image %s | boot.sh %s... | mac %s" % (blob, size, imgsha, image, bootsha[:12], mac))
    return 0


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

def fill_args(name, e, lane, inputs, pem=None, upd_template=T_UPD, boot_pin=BOOT_PIN, templates=None):
    """The argv to send, fills applied, and the script check. Returns (args, why) with args None on a refusal."""
    args = list(e["args"])
    if name == "up-img":
        args = [{"@BLOB@": inputs["blob"], "@FILE@": inputs["file"]}.get(a, a) for a in args]
    pre = load_rec(lane, "pre") or {}
    fills = dict(inputs or {}, before_rest=pre.get("rest_sha", ""), before_cmp=pre.get("cmp_raw", ""))
    tpl = dict(TEMPLATE_OF, upd=upd_template)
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


JUDGE_NAME = {"pages-before": "pagecheck (PAGES-BEFORE: PASS)", "pre": "precheck", "blob": "blobcheck", "upd": "updcheck", "boot": "bootcheck (BOOT: DONE)"}
ORDER = {"up-img": ("pages-before", "pre"), "upd": ("pre", "blob"), "restart": ("pre", "blob", "upd"), "back": ("pre", "upd"), "restart-back": ("pre", "upd")}
WRITE_BEFORE = {"upd": "up-img", "restart": "upd", "back": "restart", "restart-back": "back"}
AFTER_JUDGES = ("boot", "svc", "keep", "store", "pages")


def order_ok(name, lane, inputs):
    """The kit's order: each write needs every judge before it PASSED (the one in front of it last), and runs once."""
    led = ledger_load(lane)
    if name in WRITES and (os.path.exists(os.path.join(lane, "attempt-%s.json" % name)) or any(x["entry"] == name for x in led)):
        return False, "%s was attempted before in this lane (each write once; a second is Tuesday's next kit)" % name
    need_ = ORDER.get(name, ())
    if name in WRITES and inputs is None:
        return False, "run `prep` first (inputs.json)"
    for r in need_:
        rec = load_rec(lane, r)
        if not rec or not rec.get("ok"):
            return False, "the judge `%s` has not PASSED in this lane" % JUDGE_NAME[r]
    if name in WRITE_BEFORE and not any(x["entry"] == WRITE_BEFORE[name] for x in led):
        return False, "%s is not in the ledger" % WRITE_BEFORE[name]
    if name == "back" and (load_rec(lane, "boot") or {}).get("ok") and not any((load_rec(lane, j) or {"ok": True}).get("ok") is False for j in AFTER_JUDGES):
        return False, "no judge after the restart FAILED (the way back is for a FAIL or a boot that never read DONE)"
    if name == "back" and load_rec(lane, "boot") is None and time.time() - rc_clock(lane, [x for x in led if x["entry"] == "restart"][0]["label"]) < 1200:
        return False, "no boot read FAILED and the restart is under 20 minutes old: read j1 again"
    if name == "restart-back":
        t = vm_msg(lane, [x for x in led if x["entry"] == "back"][0]["label"], "back")
        if "BACK-OK" not in t.splitlines() or "KEY SUITE_SERVER_IMAGE=" + OLD["SUITE_SERVER_IMAGE"] not in t.splitlines():
            return False, "back did not end BACK-OK with seat X440's image"
    if name == "up-img":
        got = dep.sha_file(inputs["file"]) if os.path.isfile(inputs["file"]) else None
        print("UP-IMG file sha256 %s (prep %s)" % (got, inputs["imgsha"]))
        if got != inputs["imgsha"]:
            return False, "the tarball's sha256 is not prep's IMGSHA"
    return True, "ok"


def board_of(e, inputs):
    b, u = e.get("board", ""), e.get("undo", "")
    if inputs:
        for k, v in (("@BLOB@", inputs["blob"]), ("@SHA12@", inputs["sha12"]),
                     ("@GB@", "%.2f" % (inputs["imgbytes"] / 1e9)), ("@IMG12@", inputs["imgsha"][:12])):
            b, u = b.replace(k, v), u.replace(k, v)
    return b, u


def write_records(lane, ledger):
    dep.atomic_write(os.path.join(lane, "ledger.json"), json.dumps(ledger, indent=2) + "\n")
    tot = sum(x["monthly"] for x in ledger)
    undo = ["# UNDO B3135A-X465 (newest first; the way back is the entries back and restart-back, on the kit's condition only)", ""]
    board = ["# BOARD LINES B3135A-X465 (Tuesday posts them from STATUS; the seat never posts)", ""]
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
           upd_template=T_UPD, boot_pin=BOOT_PIN, root=(ROOT_PATH, ROOT_SHA), templates=None):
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
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,40}", label) or label.endswith("-id") or label in ("login", "login-2"):
        die(3, "REFUSED: bad label " + label)
    logdir = os.path.join(lane, "logs")
    if os.path.exists(os.path.join(logdir, label + ".rc")):
        die(3, "REFUSED: label used before: " + label)
    if not os.path.exists(os.path.join(lane, "ids.json")):
        die(4, "REFUSED: run `ids` first")
    inputs = load_inputs(lane)
    if name in WRITES:
        good, why = order_ok(name, lane, inputs)
        if not good:
            die(3, "REFUSED: %s (%s); nothing was sent" % (name, why))
    pem = read_root(*root) if e.get("script") in ("jh", "jp") else None
    args, why = fill_args(name, e, lane, inputs, pem=pem, upd_template=upd_template, boot_pin=boot_pin, templates=templates)
    if args is None:
        die(3, "REFUSED: %s (%s); nothing was sent" % (name, why))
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
    p = dep.spawn([az] + args, env=dep.env_for(cfg), capture_output=True, text=True)
    tok = save(lane, label, p, shown_of(name, args), values)
    dep.atomic_write(os.path.join(logdir, label + ".entry"), name + "\n")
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
         "ENV-LINES": kv(t, "ENV-LINES"), "ENV-REST-SHA": kv(t, "ENV-REST-SHA"), "BACKUPS": kv(t, "BACKUPS"),
         "CMP-MODE": kv(t, "CMP-MODE"), "CMP-PARSE": kv(t, "CMP-PARSE"), "CMP-RAW-SHA": kv(t, "CMP-RAW-SHA"), "CMP-ENV-N": kv(t, "CMP-ENV-N"),
         "CMP-REST-CANON": kv(t, "CMP-REST-CANON"), "CMP-BACKUP-RAW-SHA": kv(t, "CMP-BACKUP-RAW-SHA"),
         "CMP-BACKUP-CANON": kv(t, "CMP-BACKUP-CANON"), "CMP-BACKUP-PANEL": kv(t, "CMP-BACKUP-PANEL"), "CMP-BACKUP": kv(t, "CMP-BACKUP"),
         "CMP-SERIAL": kv(t, "CMP-SERIAL")}
    for k in KEYS:
        d["KEYN " + k] = None
        d[k] = None
    d["CMP-KEY " + PANEL_KEY] = None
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
    d["backup_names"] = sorted(l.split()[-1] for l in t.splitlines() if l.startswith("BACKUP ") and not l.startswith("BACKUP total"))
    return d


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


def store_rule(names, tap=None):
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
    foreign = sorted(set(hexmask(x) for x in left if x != SESSION_NAME))
    if foreign:
        return None, "%d record(s) outside sessions/<32 hex>: %s" % (sum(1 for x in left if x != SESSION_NAME), "; ".join(foreign))
    if len(left) > MAX_SESSION_RECORDS:
        return None, "%d session records (at most %d: one device, one session)" % (len(left), MAX_SESSION_RECORDS)
    return len(left), None


def rc_clock(lane, label):
    return os.path.getmtime(os.path.join(lane, "logs", label + ".rc"))


def do_precheck(lane, ljf, lbl, ljs, real=True, boot_pin=BOOT_PIN):
    lane = check_lane(lane, real)
    inputs = load_inputs(lane)
    if inputs is None:
        die(4, "REFUSED: run `prep` first")
    if ledger_load(lane):
        die(4, "REFUSED: the precheck reads the VM BEFORE any write (the ledger holds a write)")
    f = jf_fields(vm_msg(lane, ljf, "jf"))
    for k in ("BOOT-ID", "BOOT-SHA", "BOOT-MODE", "ENV-MODE", "ENV-LINES", "ENV-REST-SHA", "BACKUPS", "CMP-MODE", "CMP-PARSE",
              "CMP-RAW-SHA", "CMP-ENV-N", "CMP-SERIAL", "CMP-REST-CANON", "CMP-BACKUP"):
        print("BEFORE %s %s" % (k, f[k] if f[k] is not None else "UNREAD"))
    for k in KEYS:
        print("BEFORE %s=%s (lines %s)" % (k, f[k], f["KEYN " + k]))
    print("BEFORE COMPOSE %s %s" % (PANEL_KEY, f["CMP-KEY " + PANEL_KEY]))
    why = []
    if f["BOOT-SHA"] != boot_pin:
        why.append("the boot script's sha256 %s is not BOOT_PIN %s... (a boot-script change needs its own kit)" % (f["BOOT-SHA"], boot_pin[:12]))
    for k in KEYS:
        if f["KEYN " + k] != "1" or f[k] != OLD[k]:
            why.append("%s is not on one line with its before value" % k)
    if not re.fullmatch(r"[0-9a-f]{64}", str(f["ENV-REST-SHA"])) or not re.fullmatch(r"\d+", str(f["ENV-LINES"])):
        why.append("ENV-REST-SHA or ENV-LINES is UNREAD")
    if f["BACKUPS"] != "none":
        why.append("the backup folder x465 already exists on the VM")
    if f["CMP-PARSE"] != "yes" or not re.fullmatch(r"[0-9a-f]{64}", str(f["CMP-RAW-SHA"])) \
            or not re.fullmatch(r"[0-9a-f]{64}", str(f["CMP-REST-CANON"])) or not re.fullmatch(r"\d+", str(f["CMP-ENV-N"])):
        why.append("compose.json does not parse with a services.server.environment mapping (CMP-PARSE %s)" % f["CMP-PARSE"])
    if f["CMP-KEY " + PANEL_KEY] != PANEL_HASH:
        why.append("compose.json does not hold seat X307's %s (a STOP before any write)" % PANEL_KEY)
    if f["CMP-SERIAL"] != "present":
        why.append("compose.json has no %s (a STOP before any write)" % SERIAL_KEY)
    if f["CMP-ENV-N"] != str(ENV_N):
        why.append("the environment holds %s members, not X307's %d (a STOP before any write)" % (f["CMP-ENV-N"], ENV_N))
    rows = json.loads(need(lane, lbl, "blob-list") or "[]")
    names = {r.get("n"): r.get("s") for r in rows}
    for n_, s_ in sorted(names.items()):
        print("BLOB %s %s" % (n_, s_))
    if inputs["blob"] in names:
        why.append("the blob %s is already in images/ (a STOP: never an overwrite)" % inputs["blob"])
    if OLD["SUITE_IMAGE_BLOB"] not in names:
        why.append("seat X440's blob %s (the way back) is not listed" % OLD["SUITE_IMAGE_BLOB"])
    elif names[OLD["SUITE_IMAGE_BLOB"]] != OLD_BYTES:
        print("NOTE seat X440's blob is %s bytes, X307 read %d (printed, not a FAIL)" % (names[OLD["SUITE_IMAGE_BLOB"]], OLD_BYTES))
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
        why.append("store before: not X307's three records (entra/client-secret, oxpd1/admin/m577, one callback hash matching the device entry)%s plus at most %d server sign-in session record: RECORDS %s (%s)" % (
            " and, card tap ON, the card reader verb's records with exactly one response key" if TAP else "", MAX_SESSION_RECORDS, n, bad or "the count is not the name lines"))
    ok = not why
    record(lane, "pre", {"ok": ok, "why": why, "boot_id": f["BOOT-ID"], "rest_sha": f["ENV-REST-SHA"], "env_lines": f["ENV-LINES"],
                         "cmp_raw": f["CMP-RAW-SHA"], "cmp_canon": f["CMP-REST-CANON"], "cmp_n": f["CMP-ENV-N"],
                         "store_label": ljs, "store_n": n, "store_names": rn, "store_names_sha": nsha, "store_sessions": sess})
    print("PRECHECK: %s" % ("PASS (boot script = BOOT_PIN; the VM holds X440's four values, no x465 backup; compose.json parses, %d members, the serial present, %s = seat X307's hash; %s absent, %s listed; store RECORDS %s: X307's three names plus %s server sign-in session record(s), names sha256 %s...)" % (
        ENV_N, PANEL_KEY, inputs["blob"], OLD["SUITE_IMAGE_BLOB"], n, sess, str(nsha)[:12]) if ok else "FAIL (" + "; ".join(why) + ")"))
    return 0 if ok else 1


def do_blobcheck(lane, lbl, real=True):
    lane = check_lane(lane, real)
    inputs = load_inputs(lane)
    led = ledger_load(lane)
    up = [x for x in led if x["entry"] == "up-img"]
    if not up:
        die(4, "REFUSED: up-img is not in the ledger")
    if rc_clock(lane, lbl) <= rc_clock(lane, up[0]["label"]):
        die(4, "REFUSED: %s was not read after the upload" % lbl)
    names = {r.get("n"): r.get("s") for r in json.loads(need(lane, lbl, "blob-list") or "[]")}
    got = names.get(inputs["blob"])
    ok = got == inputs["imgbytes"] and OLD["SUITE_IMAGE_BLOB"] in names
    record(lane, "blob", {"ok": ok, "bytes": got})
    print("BLOB: %s (%s %s bytes, prep %d; %s still listed: %s)" % ("PASS" if ok else "FAIL", inputs["blob"], got, inputs["imgbytes"],
                                                                     OLD["SUITE_IMAGE_BLOB"], OLD["SUITE_IMAGE_BLOB"] in names))
    return 0 if ok else 1


def new_values(inputs):
    return {"SUITE_IMAGE_BLOB": inputs["blob"], "SUITE_IMAGE_SHA256": inputs["imgsha"], "SUITE_SERVER_IMAGE": inputs["image"],
            "SUITE_SECRET_NAMES": NEW_SECRET_NAMES}


def do_updcheck(lane, lu, real=True, boot_pin=BOOT_PIN):
    lane = check_lane(lane, real)
    inputs, pre = load_inputs(lane), load_rec(lane, "pre")
    if not pre or not pre.get("ok"):
        die(4, "REFUSED: PRECHECK: PASS first")
    t = vm_msg(lane, lu, "upd")
    for l in t.splitlines():
        if l.strip():
            print("VM " + l)
    why = []
    fails = [l for l in t.splitlines() if l.startswith("UPD-FAIL")]
    if fails or "UPD-OK" not in t.splitlines():
        why.append("the script did not end UPD-OK (%s)" % ("; ".join(fails) or "no UPD-OK line"))
    after = t.split("UPD-OK\n", 1)[-1] if "UPD-OK" in t.splitlines() else ""
    f = jf_fields(after)
    if f["BOOT-SHA"] != boot_pin:
        why.append("the boot script after is not BOOT_PIN (it is never written)")
    if f["ENV-MODE"] != "600 root":
        why.append("owner or mode of the env after: %s" % f["ENV-MODE"])
    want = new_values(inputs)
    for k in KEYS:
        if f["KEYN " + k] != "1" or f[k] != want[k]:
            why.append("%s after is not %s" % (k, want[k]))
    print("ENV-REST-SHA before %s after %s" % (pre["rest_sha"], f["ENV-REST-SHA"]))
    if f["ENV-REST-SHA"] != pre["rest_sha"] or f["ENV-LINES"] != pre["env_lines"]:
        why.append("the rest of the boot env changed (ENV-REST-SHA or ENV-LINES): a key other than the four was written")
    if f["backup_names"] != (["boot.env", "compose.json"] if LAB else ["boot.env"]):
        why.append("the backups listed are %s (want exactly %s)" % (f["backup_names"], "boot.env and compose.json" if LAB else "boot.env"))
    bl = [l for l in after.splitlines() if l.startswith("BACKUP ") and l.split()[-1] == "boot.env"]
    if len(bl) != 1 or not bl[0].startswith("BACKUP -rw------- "):
        why.append("the backup's mode is not 0600 (%s)" % (bl[0] if bl else "no line"))
    else:
        print("BACKUP OWNER uid gid %s (the script chowns root:root; the fake's chown is a no-op, so the fake prints its own ids)" % " ".join(bl[0].split()[3:5]))
    if not LAB and f["CMP-RAW-SHA"] != pre.get("cmp_raw"):
        why.append("compose.json changed during upd (it is cmp's, after updcheck)")
    if LAB:
        why += lab_upd_bad(t, after, f, pre)
    ok = not why
    record(lane, "upd", dict({"ok": ok, "why": why}, **({"cmp_after": f["CMP-RAW-SHA"]} if LAB else {})))
    print("UPD: %s" % ("PASS (%s; SUITE_SECRET_NAMES unchanged; ENV-REST-SHA %s... unchanged; boot script BOOT_PIN unchanged; 1 backup)" % (
        ", ".join("%s=%s" % (k, want[k]) for k in KEYS[:3]), pre["rest_sha"][:12]) + (
        "; and the switch ON: compose.json gained %s member(s) %s, %d members, a 2nd backup (compose.json) = the file jf read" % (
            len(MEMBERS), ", ".join("%s=%s" % m_ for m_ in MEMBERS), ENV_N + len(MEMBERS)) if LAB else "")
        if ok else "FAIL (" + "; ".join(why) + "): STOP before the restart"))
    return 0 if ok else 1


def lab_upd_bad(t, after, f, pre):
    """B3050B, the switch ON: upd's compose part, from upd's own answer: the script's UPD-LAB line (printed only after its
    check program proved the new file is the old one plus exactly the member), the compose backup byte-equal to the file
    jf read before any write and mode 0600, compose.json changed, ENV_N + 1 members, the panel key's hash kept."""
    why = []
    for k_, v_ in MEMBERS:
        if "UPD-LAB %s=%s added" % (k_, v_) not in t.splitlines():
            why.append("no UPD-LAB line for %s=%s" % (k_, v_))
    if len([l for l in t.splitlines() if l.startswith("UPD-LAB ")]) != len(MEMBERS):
        why.append("UPD-LAB lines are not exactly the %d member(s)" % len(MEMBERS))
    cl = [l for l in after.splitlines() if l.startswith("BACKUP ") and l.split()[-1] == "compose.json"]
    if len(cl) != 1 or not cl[0].startswith("BACKUP -rw------- "):
        why.append("the compose backup's mode is not 0600 (%s)" % (cl[0] if cl else "no line"))
    if f["CMP-BACKUP-RAW-SHA"] != pre.get("cmp_raw"):
        why.append("the compose backup is not the file jf read before any write")
    if f["CMP-RAW-SHA"] == pre.get("cmp_raw") or not re.fullmatch(r"[0-9a-f]{64}", str(f["CMP-RAW-SHA"])):
        why.append("compose.json did not change (the member was not added)")
    if f["CMP-ENV-N"] != str(ENV_N + len(MEMBERS)):
        why.append("the environment holds %s members after, not %d" % (f["CMP-ENV-N"], ENV_N + len(MEMBERS)))
    if f["CMP-KEY " + PANEL_KEY] != PANEL_HASH:
        why.append("%s after is not seat X307's hash" % PANEL_KEY)
    return why


def do_keepcheck(lane, lf, real=True, boot_pin=BOOT_PIN):
    """KEEP: PASS only when, read after the restart, compose.json is byte-equal to the file jf read before any write (so
    the Entra ids and every device member are), it holds the M577's panel-key hash, the rest of the boot env and the
    secret list are unchanged, and the boot script is BOOT_PIN. No value of a setting is printed but the hash."""
    lane = check_lane(lane, real)
    inputs, pre = load_inputs(lane), load_rec(lane, "pre")
    if not (load_rec(lane, "boot") or {}).get("ok"):
        die(4, "REFUSED: BOOT: DONE first")
    after_restart(lane, lf)
    f = jf_fields(vm_msg(lane, lf, "jf"))
    cmp_after = (load_rec(lane, "upd") or {}).get("cmp_after") if LAB else None
    why = settings_bad(f, pre, new_values(inputs), boot_pin, cmp_raw=cmp_after or ("UNREAD" if LAB else None))
    ok = not why
    record(lane, "keep", {"ok": ok, "why": why})
    print("KEEP: %s" % (("PASS (compose.json %s... byte-equal before and after, %d members, %s=%s; the rest of the boot env %s... and the secret list unchanged; boot script BOOT_PIN)" % (
        pre["cmp_raw"][:12], ENV_N, PANEL_KEY, PANEL_HASH, pre["rest_sha"][:12]) if not LAB else
        "PASS (compose.json %s... byte-equal to upd's after: the file before plus %s, %d members, %s=%s; the rest of the boot env %s... and the secret list unchanged; boot script BOOT_PIN)" % (
        str(cmp_after)[:12], ", ".join("%s=%s" % m_ for m_ in MEMBERS), ENV_N + len(MEMBERS), PANEL_KEY, PANEL_HASH, pre["rest_sha"][:12])) if ok else "FAIL (" + "; ".join(why) + ")"))
    return 0 if ok else 1


def settings_bad(f, pre, want, boot_pin, cmp_raw=None):
    """The kept settings of a jf read taken after a restart, against the precheck's read: the reasons they differ.
    B3050B: cmp_raw, when given, is the compose.json sha256 wanted (the switch ON: upd's after) in place of the before."""
    why = []
    if not f["BOOT-ID"] or f["BOOT-ID"] == pre["boot_id"]:
        why.append("the boot id is the one before the restart")
    if f["BOOT-SHA"] != boot_pin:
        why.append("the boot script is not BOOT_PIN")
    if f["ENV-MODE"] != "600 root":
        why.append("owner or mode of the env: %s" % f["ENV-MODE"])
    for k in KEYS:
        if f["KEYN " + k] != "1" or f[k] != want[k]:
            why.append("%s is not %s" % (k, want[k]))
    if f["ENV-REST-SHA"] != pre["rest_sha"] or f["ENV-LINES"] != pre["env_lines"]:
        why.append("the rest of the boot env changed")
    if cmp_raw is None and f["CMP-RAW-SHA"] != pre["cmp_raw"]:
        why.append("compose.json is not byte-equal to the file jf read before any write")
    if cmp_raw is not None and f["CMP-RAW-SHA"] != cmp_raw:
        why.append("compose.json is not byte-equal to the file upd left (the file before plus %s)" % LAB_KEY)
    if f["CMP-KEY " + PANEL_KEY] != PANEL_HASH:
        why.append("%s is not seat X307's hash" % PANEL_KEY)
    return why


def do_backcheck(lane, lf, l5, lh, real=True, boot_pin=BOOT_PIN):
    """BACK: PASS only when, read after restart-back, the boot env holds seat X440's four values, every other setting is
    unchanged, and one server of seat X440's image and one database run with health ok."""
    lane = check_lane(lane, real)
    pre = load_rec(lane, "pre")
    rs = [x for x in ledger_load(lane) if x["entry"] == "restart-back"]
    if not rs:
        die(4, "REFUSED: restart-back is not in the ledger")
    for l in (lf, l5, lh):
        if rc_clock(lane, l) <= rc_clock(lane, rs[0]["label"]):
            die(4, "REFUSED: %s was not read after restart-back" % l)
    why = settings_bad(jf_fields(vm_msg(lane, lf, "jf")), pre, OLD, boot_pin)
    ctr = [l.split() for l in vm_msg(lane, l5, "j5").splitlines() if l.startswith("CTR ")]
    for img in (OLD["SUITE_SERVER_IMAGE"], POSTGRES_IMAGE):
        if len([c for c in ctr if len(c) >= 4 and c[3] == img and c[2] == "running"]) != 1:
            why.append("not one running container of %s" % img)
    th = vm_msg(lane, lh, "jh")
    if kv(th, "HEALTH-RC") != "0" or kv(th, "HEALTH-BODY") != "ok":
        why.append("health is not ok")
    ok = not why
    record(lane, "back", {"ok": ok, "why": why})
    print("BACK: %s" % ("PASS (server %s running again, health ok, the settings unchanged)" % OLD["SUITE_SERVER_IMAGE"] if ok else "FAIL (" + "; ".join(why) + ")"))
    return 0 if ok else 1


def do_bootcheck(lane, l1, real=True):
    lane = check_lane(lane, real)
    inputs, pre = load_inputs(lane), load_rec(lane, "pre")
    rs = [x for x in ledger_load(lane) if x["entry"] == "restart"]
    if not rs:
        die(4, "REFUSED: the restart is not in the ledger")
    if rc_clock(lane, l1) <= rc_clock(lane, rs[0]["label"]):
        die(4, "REFUSED: %s was not read after the restart" % l1)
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
    """The measurements are read AFTER the restart (its new boot): the restart in the ledger, each read after it."""
    rs = [x for x in ledger_load(lane) if x["entry"] == "restart"]
    if not rs:
        die(4, "REFUSED: the restart is not in the ledger (the measurements come after it)")
    for l in labels:
        if rc_clock(lane, l) <= rc_clock(lane, rs[0]["label"]):
            die(4, "REFUSED: %s was not read after the restart" % l)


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
    """STORE: PASS only when the after read names exactly the before read's records, the count kept (kit X237's 3; this
    kit writes no record), the before read being the one the precheck judged (before any write) and the after read after
    the restart."""
    lane = check_lane(lane, real)
    pre = load_rec(lane, "pre")
    led = ledger_load(lane)
    rs = [x for x in led if x["entry"] == "restart"]
    up = [x for x in led if x["entry"] == "up-img"]
    if not pre or not pre.get("ok") or pre.get("store_label") != lb:
        die(4, "REFUSED: %s is not the js read the precheck PASSED on" % lb)
    if not rs:
        die(4, "REFUSED: the restart is not in the ledger")
    if up and rc_clock(lane, lb) >= rc_clock(lane, up[0]["label"]):
        die(4, "REFUSED: %s was not read before the first write" % lb)
    if rc_clock(lane, la) <= rc_clock(lane, rs[0]["label"]):
        die(4, "REFUSED: %s was not read after the restart" % la)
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
    already answer 400 SignInAgain on the image the VM runs (main 3a52f970 has the phone entry)."""
    lane = check_lane(lane, real)
    rs = [x for x in ledger_load(lane) if x["entry"] == "restart"]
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
            have.append("%s is not 200 image/png 67 before the deploy (seat X440's image serves it: X440 READY; got %s)" % (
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


def do_result(lane, real=True):
    lane = check_lane(lane, real)
    inputs = load_inputs(lane)
    have = {n: load_rec(lane, n) for n in ("pages-before", "pre", "blob", "upd", "boot", "svc", "listen", "keep", "store", "pages")}
    missing = [n for n, v in have.items() if not v or not v.get("ok")]
    if missing:
        die(1, "RESULT: INCOMPLETE OR FAILED (%s)" % ", ".join(missing))
    led = ledger_load(lane)
    sec = (have["boot"].get("secrets") or ["none"])[0]
    m = re.search(r"secrets: ok (\d+) staged", sec)
    line = ("server %s | boot ok done secrets %s | %s kept | health ok | listener %d | store %d kept | phone entry kept | entry unchanged | state route 200 png 67 | signin 302 to %s | %d Azure writes (%s), A$%.2f new" % (
        inputs["image"], m.group(1) if m else "UNREAD", PANEL_KEY, have["listen"]["n"], have["store"]["kept"], LOC_HOST, len(led),
        ", ".join(x["entry"] for x in led), sum(x["monthly"] for x in led))) + "".join(" | %s=%s added" % m_ for m_ in MEMBERS)
    record(lane, "result", {"line": line})
    print("RESULT: " + line)
    return 0


# ---------- list and plan (dry run: nothing sent) ----------

def all_scripts():
    return sorted(list(READ_SCRIPTS.items()) + [("jh-template", T_JH), ("jp-template", T_JP), (UPD_PIN, T_UPD),
                                                (BACK_PIN, T_BACK)])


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
    print("SCRIPT js body sha256 %s %s (kit X233's body %s... plus the entra/client-secret branch)" % (
        sha(JS_BODY), "= pin" if sha(JS_BODY) == JS_BODY_PIN else "NOT THE PIN", JS_BODY_X233[:8]))
    print("LIST: %d entries, %d write entries (%s), %d probe, %d refused entries, %d entries off their form, %d of %d read scripts on "
          "their pins, %d of %d write templates on their pins" % (n, w, ", ".join(k for k, e in entries["agent"].items() if e["kind"] == "write"),
                                                                 pr, refused, bad, sp, len(reads), up, len(wt)))
    return 0 if (w == len(WRITES) and pr == 1 and bad == 0 and refused == len(REFUSED_NAMES) and sp == len(reads) and up == len(wt)
                 and sha(JS_BODY) == JS_BODY_PIN) else 1


PLAN = [  # (kit step, label, entry) in THE WORK's order (kit B3135A Step 5, then Step 6); back and restart-back are not in the plan; the judge lines are the tool's, not az
    ("5", "acct-1", "account-show"), ("5", "roles", "roles-rg"), ("5", "outside", "outside"),
    ("5", "vm-iv-1", "vm-iv"), ("5", "blob-1", "blob-list"), ("5", "hyco-1", "hyco-show"), ("5", "jf-1", "jf"), ("5", "jz-1", "jz"),
    ("5", "js-1", "js"), ("5", "jp-1", "jp"), ("5", "pagecheck", None), ("5", "precheck", None),
    ("5", "up-img", "up-img"), ("5", "blob-2", "blob-list"), ("5", "blobcheck", None),
    ("5", "upd", "upd"), ("5", "updcheck", None),
    ("5", "restart", "restart"), ("5", "j1-1", "j1"), ("5", "bootcheck", None),
    ("5", "j5-1", "j5"), ("5", "jh-1", "jh"), ("5", "jz-2", "jz"), ("5", "svccheck", None), ("5", "hyco-2", "hyco-show"),
    ("5", "listencheck", None), ("5", "jf-2", "jf"), ("5", "keepcheck", None), ("5", "js-2", "js"), ("5", "storecheck", None), ("5", "jp-2", "jp"), ("5", "pagecheck", None),
    ("6", "logout", "logout"), ("6", "acct-after", "acct-after"),
]


def do_plan(base, mac):
    if not re.fullmatch(r"[0-9a-f]{40}", base) or not mac_ok(mac) or base != NEW_BASE:
        die(2, "PLAN: REFUSED BASE must be the stamped main %s and <mac> one private IPv4 address" % NEW_BASE)
    sha12 = base[:12]
    inputs = {"blob": "suite-images-%s.tar" % sha12, "file": LANE + "/out/suite-images-%s.tar" % sha12, "mac": mac}
    print("PLAN 5   login      az login --service-principal --username <appId from the login file> --tenant %s --output json   (the secret on az's own prompt, never on argv)" % TENANT)
    n, w = 1, 0
    for step, label, entry in PLAN:
        if entry is None:
            print("PLAN %-3s judge  vm3135.py %s <lane> ... (reads saved answers; sends nothing)" % (step, label))
            continue
        e = ENTRIES["agent"][entry]
        args = list(e["args"])
        if entry == "up-img":
            args = [{"@BLOB@": inputs["blob"], "@FILE@": inputs["file"]}.get(a, a) for a in args]
        if "@SCRIPT@" in args:
            sid = e["script"]
            if sid in READ_SCRIPTS:
                txt = "<the %s script, %d characters, sha256 %s...>" % (sid, len(READ_SCRIPTS[sid]), PINS[sid][:12])
            elif sid in ("jh", "jp"):
                txt = "<the %s template sha256 %s... with the mock root's PEM (file sha256 %s...)>" % (sid, PINS[sid + "-template"][:12], ROOT_SHA[:12])
            else:
                txt = "<the upd template sha256 %s... filled from inputs.json and the precheck: BOOT_PIN %s..., blob %s, image datasec-suite-server:%s, IMGSHA from prep, ENV-REST-SHA from jf; the three image keys only, SUITE_SECRET_NAMES checked unchanged%s>" % (
                    PINS[UPD_PIN][:12], BOOT_PIN[:12], inputs["blob"], sha12,
                    "; and the switch ON: compose.json gains %d member(s) %s, its sha256 before from jf, backup x465/compose.json%s" % (
                        len(MEMBERS), ", ".join("%s=%s" % m_ for m_ in MEMBERS), "; card tap: the store's response key checked first" if TAP else "") if LAB else "")
            args[args.index("@SCRIPT@")] = txt
        if e["kind"] != "after":
            print("PLAN %-3s %-10s az account show --output json   (identity check before the call)" % (step, label + "-id"))
            n += 1
        print("PLAN %-3s %-10s az %s%s" % (step, label, " ".join(args), "   [WRITE, once]" if e["kind"] == "write" else "   [PROBE: must be refused]" if e["kind"] == "probe" else ""))
        n += 1
        w += e["kind"] == "write"
    print("PLAN: %d az commands (%d writes), nothing sent; NEVER RUN ON AZURE" % (n, w))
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
if pem.count('BEGIN CERTIFICATE')!=1 or 'printsuite.mock.datasec-rd.com:443:127.0.0.1' not in a or not url.startswith(H+'/'):
    sys.stderr.write('curl: (60) SSL certificate problem\n'); sys.exit(60)
if not v['running']:
    sys.stderr.write('curl: (7) Failed to connect\n'); sys.exit(7)
p=url[len(H):]
fl=lambda n: os.path.exists(os.path.join(ST,n))
old=fl('pages-old')
prior=fl('texts-old')
post='--data-binary' in a
mk=lambda x: '<!DOCTYPE html>\n<html><head><meta charset="utf-8"></head><body>\n<p>'+x+'</p>\n</body></html>\n'
page=mk('Sign in to this printer' if prior or fl('pages-notitle') else '@START@')
again=mk('Your session has ended. Sign in again.' if prior or fl('again-old') else '@AGAIN@')
ht='text/html' if fl('pages-plaintype') else 'text/html; charset=utf-8'
hdr=[a[i+1] for i,x in enumerate(a) if x=='-H']
loc=''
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
w=a[a.index('-w')+1] if '-w' in a else ''
w=w.replace('\\n','\n').replace('%{http_code}',str(code)).replace('%{content_type}',typ).replace('%{size_download}',str(len(body.encode()))).replace('%{redirect_url}',loc)
sys.stdout.write(body+w)
'''.replace("@PLANT@", QUERY_PLANT).replace("@START@", START_TEXT).replace("@AGAIN@", AGAIN_TEXT).replace("@OLDIMG@", OLD["SUITE_SERVER_IMAGE"]),
}
FAKE_MARK = "FAKE az for vm3135.py"
FAKE_AZ_T = r'''#!/usr/bin/env python3
# FAKE az for vm3135.py (drafter B2717T, re-cut from vm2659.py's, drafter B2660T). Records every argv to $FAKEAZ_LOG (a run-command script by sha256 and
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
              "var/lib/datasec-suite/backups/x307", "var/lib/datasec-suite/backups/x314", "var/lib/datasec-suite/backups/x325", "var/lib/datasec-suite/backups/x331", "var/lib/datasec-suite/backups/x349", "var/lib/datasec-suite/backups/x408", "var/lib/datasec-suite/backups/x420", "var/lib/datasec-suite/backups/x426", "var/lib/datasec-suite/backups/x440",
              "var/lib/datasec-suite/server/secrets/server/records", "run/datasec-suite/kv", "run/datasec-suite/db", "proc/sys/kernel/random"):
        os.makedirs(os.path.join(VMR, d), exist_ok=True)
    for n in ("boot.env", "compose.json"):  # kit X237's backups (RELAYED X237 STATUS :69, :127): this kit writes x465, never x307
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
    b[n] = {"s": len(data), "sha": h(data)}; wj("blobs.json", b)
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
    rx = re.compile(r"(/usr/local/sbin/|/etc/datasec-suite/|/etc/azbridge/|/var/lib/datasec-suite|/run/x237|/run/datasec-suite/|/proc/sys/kernel/random/boot_id)")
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
    print("FAKE-BUILD tool vm3135.py sha256 %s" % tool)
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


# ---------- dryrun: Part B against the fake az on PATH ----------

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
    import contextlib
    az = shutil.which("az")
    ok, why = fake_az_ok(az)
    if not ok:
        die(4, "DRYRUN: REFUSED " + why)
    if os.path.exists(work) or os.path.realpath(work).startswith(os.path.realpath(PROJECT)):
        die(4, "DRYRUN: REFUSED the work folder must be NEW and outside the project")
    os.makedirs(work)
    log = os.path.join(work, "argv.log")
    os.environ["FAKEAZ_LOG"] = log
    open(log, "w").close()
    appid = "11111111-2222-3333-4444-555555555555"
    spf = os.path.join(work, "sp.json")
    json.dump({"appId": appid, "tenant": TENANT, "password": "SYNTH-dryrun-" + "q" * 24}, open(spf, "w"))
    good_acct = {"tenantId": TENANT, "id": SUB, "user": {"type": "servicePrincipal", "name": appid}}
    rec = os.path.join(work, "rec.md")
    open(rec, "w").write("x\n- tenantId %s, id %s\n" % (TENANT, SUB))
    base = NEW_BASE
    sha12 = base[:12]
    if pem is None:
        pem = "-----BEGIN CERTIFICATE-----\nU1lOVEhFVElDIG1vY2sgcm9vdCBmb3IgdGhlIGRyeXJ1bg==\n-----END CERTIFICATE-----\n"
    rootp = os.path.join(work, "root.crt")
    open(rootp, "w").write(pem)
    GK = dict(pgrep_out="", azb_out="", panes_out="%0 tuesday\n%1 Datasec/OXPd2-X465\n%2 Datasec/OXPd2-X313\n")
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
        if not quiet:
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

    def world(tag):
        """A new fake VM state and a new lane, through ids, prep and login."""
        st = os.path.join(work, "state-" + tag)
        os.environ["FAKEAZ_STATE"] = st
        r = subprocess.run([az, "__fake-init", st, new_boot], capture_output=True, text=True)
        if r.returncode != 0:
            die(4, "DRYRUN: the fake az's init failed: " + r.stderr[-300:])
        json.dump(good_acct, open(os.path.join(st, "acct.json"), "w"))
        if TAP:  # B3135: the card reader verb's response key in the fake store (as the registration would leave it)
            json.dump({"name": RESPONSE_KEY_NAME, "value": "SYNTHETIC-NOT-PRINTED"}, open(os.path.join(st, "vm/var/lib/datasec-suite/server/secrets/server/records", "r9.record"), "w"))
        lane = os.path.join(work, "lane-" + tag)
        os.makedirs(os.path.join(lane, "out"))
        open(os.path.join(lane, "beside.txt"), "w").write("Datasec/OXPd2-X313\n")
        shutil.copyfile(new_boot, os.path.join(lane, "out", "boot.sh"))
        tp = os.path.join(lane, "out", "suite-images-%s.tar" % sha12)
        with tarfile.open(tp, "w") as t:
            for n_, body in (("manifest.json", json.dumps([{"RepoTags": ["datasec-suite-server:" + sha12]}, {"RepoTags": [POSTGRES_IMAGE]}]).encode()),
                             ("layer.bin", (b"synthetic layer %s " % tag.encode()) * 4096)):
                ti = tarfile.TarInfo(n_)
                ti.size = len(body)
                t.addfile(ti, io.BytesIO(body))
        K = dict(real=False, az=az, cfgs={"agent": os.path.join(work, "cfg-agent-" + tag)}, spfile=spf, gate_kw=GK, boot_pin=boot_pin,
                 root=(rootp, sha(pem.encode())))
        W.update(st=st, lane=lane, K=K)
        step("[%s] ids" % tag, 0, [], do_ids, lane, real=False, record_line=(rec, 2))
        step("[%s] prep" % tag, 0, [], do_prep, lane, base, "192.168.20.220", real=False, boot_pin=boot_pin, en0="192.168.20.220")
        step("[%s] login (secret on the pseudo-terminal)" % tag, 0, ["login --service-principal"], do_login, lane, real=False, az=az,
             cfgs=K["cfgs"], spfile=spf, gate_kw=GK)
        return st, lane, K

    A, RCI = "account show", "vm run-command invoke"

    def run(title, want, argv, label, entry, want_out=None, **extra):
        kw = dict(W["K"])
        kw.update(extra)
        return step(title, want, argv, do_run, "agent", W["lane"], label, entry, want_out=want_out, **kw)

    def flag(n, on=True):
        p_ = os.path.join(W["st"], n)
        if on:
            open(p_, "w").write("1")
        elif os.path.exists(p_):
            os.replace(p_, p_ + ".moved")

    def vmf(rel):
        return os.path.join(W["st"], "vm", rel)

    def env_text(st=None):
        return open(os.path.join(st or W["st"], "vm/etc/datasec-suite/boot.env")).read()

    def vmstate():
        return json.load(open(os.path.join(W["st"], "vmstate.json")))

    def dlog():
        p_ = os.path.join(W["st"], "docker.log")
        return [json.loads(l) for l in open(p_).read().splitlines()] if os.path.exists(p_) else []

    def through(tag, upto, quietly=False, setup=None):
        """A new world, run in the kit's order up to and including `upto` (a stage name); returns (st, lane).
        B3000: `setup`, if given, runs on the new fake VM before the first read."""
        st, lane, K = world(tag)
        if setup:
            setup()
        stages = ["before", "precheck", "up-img", "blobcheck", "upd", "updcheck", "restart", "bootcheck"]
        for sg in stages:
            if sg == "before":
                run("[%s] run account-show" % tag, 0, [A, A], "acct-1", "account-show")
                run("[%s] run outside (refused as required)" % tag, 0, [A, "group create"], "outside", "outside")
                for entry, label in (("jf", "jf-1"), ("blob-list", "blob-1"), ("js", "js-1"), ("jp", "jp-0")):
                    run("[%s] run %s" % (tag, entry), 0, None, label, entry)
                step("[%s] pagecheck before" % tag, 0, [], do_pagecheck, lane, "jp-0", real=False, want_out=["PAGES-BEFORE: PASS"])
            elif sg == "precheck":
                step("[%s] precheck" % tag, 0, [], do_precheck, lane, "jf-1", "blob-1", "js-1", real=False, boot_pin=boot_pin, want_out=["PRECHECK: PASS"])
            elif sg == "up-img":
                run("[%s] run up-img (WRITE)" % tag, 0, [A, "storage blob upload"], "up-img", "up-img")
                run("[%s] run blob-list" % tag, 0, None, "blob-2", "blob-list")
            elif sg == "blobcheck":
                step("[%s] blobcheck" % tag, 0, [], do_blobcheck, lane, "blob-2", real=False)
            elif sg == "upd":
                run("[%s] run upd (WRITE)" % tag, 0, [A, RCI], "upd", "upd")
            elif sg == "updcheck":
                step("[%s] updcheck" % tag, 0, [], do_updcheck, lane, "upd", real=False, boot_pin=boot_pin, want_out=["UPD: PASS"])
            elif sg == "restart":
                run("[%s] run restart (WRITE)" % tag, 0, [A, "vm restart"], "restart", "restart")
                run("[%s] run j1" % tag, 0, [A, RCI], "j1-1", "j1")
            elif sg == "bootcheck":
                step("[%s] bootcheck" % tag, 0, [], do_bootcheck, lane, "j1-1", real=False, want_out=["BOOT: DONE"])
            if sg == upto:
                break
        return st, lane

    if path == "fire":
        st, lane, K = world("fire")
        seq = [("account-show", "acct-1", [A, A]), ("roles-rg", "roles", [A, "role assignment list"]),
               ("outside", "outside", [A, "group create"]), ("vm-iv", "vm-iv-1", [A, "vm get-instance-view"]),
               ("blob-list", "blob-1", [A, "storage blob list"]), ("hyco-show", "hyco-1", [A, "resource show"]),
               ("jf", "jf-1", [A, RCI]), ("jz", "jz-1", [A, RCI]), ("js", "js-1", [A, RCI]), ("jp", "jp-1", [A, RCI])]
        for entry, label, argv in seq:
            run("run %s" % entry, 0, argv, label, entry)
        run("REFUSE up-img before the pages' before read PASSes -> exit 3, nothing reached az", 3, [], "up-early", "up-img")
        step("pagecheck on the BEFORE read: the phone entry and the existing entry each 400 on seat X440's image", 0, [], do_pagecheck, lane, "jp-1", real=False,
             want_out=["PAGE /panel/entry http 200 | type text/html; charset=utf-8", "PAGE /panel/apps http 403", "PAGE post:/panel/entry/phone http 400 | type text/html; charset=utf-8",
                       "PAGE post:/panel/entry http 400 | type text/html; charset=utf-8", "PAGE /panel/hub/phone/state http 200 | type image/png | size 67", "PAGES-BEFORE: PASS"])
        env0 = env_text(st)
        cmp0 = open(vmf("etc/datasec-suite/compose.json"), "rb").read()
        ctr0 = sorted(vmstate()["env"])  # B3050B: the server container's environment before the deploy
        step("precheck", 0, [], do_precheck, lane, "jf-1", "blob-1", "js-1", real=False, boot_pin=boot_pin,
             want_out=["PRECHECK: PASS", "STORE BEFORE RECORDS %d" % (3 + TAP), "BEFORE COMPOSE " + PANEL_KEY + " " + PANEL_HASH, "BEFORE CMP-ENV-N 17", "BEFORE CMP-SERIAL present"])
        pb = os.path.join(lane, "judged", "pages-before.json")
        os.replace(pb, pb + ".aside")
        run("REFUSE up-img with precheck PASSed and no PAGES-BEFORE -> exit 3, nothing reached az", 3, [], "up-nopb", "up-img")
        os.replace(pb + ".aside", pb)
        run("run up-img (WRITE)", 0, [A, "storage blob upload"], "up-img", "up-img")
        run("run blob-list", 0, [A, "storage blob list"], "blob-2", "blob-list")
        step("blobcheck", 0, [], do_blobcheck, lane, "blob-2", real=False)
        run("run upd (WRITE)", 0, [A, RCI], "upd", "upd")
        step("updcheck", 0, [], do_updcheck, lane, "upd", real=False, boot_pin=boot_pin,
             want_out=["UPD: PASS", "SUITE_SECRET_NAMES unchanged"])
        env1 = env_text(st)
        rest3 = lambda t: [l for l in t.splitlines() if not re.match(r"(SUITE_IMAGE_BLOB|SUITE_IMAGE_SHA256|SUITE_SERVER_IMAGE)=", l)]
        bk = sorted(os.listdir(vmf("var/lib/datasec-suite/backups/x465")))
        check("the fake VM after upd: only the three image keys changed (every other line, SUITE_SECRET_NAMES included, line for line), one backup in x465 equal to the old env (switch ON: and compose.json's backup equal to the old file), seat X307's x307 backups untouched, the boot script unchanged",
              rest3(env0) == rest3(env1) and env0 != env1 and "SUITE_IMAGE_BLOB=suite-images-%s.tar\n" % sha12 in env1
              and "SUITE_SECRET_NAMES=%s\n" % OLD["SUITE_SECRET_NAMES"] in env1 and bk == (["boot.env", "compose.json"] if LAB else ["boot.env"])
              and (not LAB or open(vmf("var/lib/datasec-suite/backups/x465/compose.json"), "rb").read() == cmp0)
              and open(vmf("var/lib/datasec-suite/backups/x465/boot.env")).read() == env0
              and sorted(os.listdir(vmf("var/lib/datasec-suite/backups/x307"))) == ["boot.env", "compose.json"]
              and sha(open(vmf("usr/local/sbin/datasec-suite-boot"), "rb").read()) == boot_pin)
        run("run restart (WRITE)", 0, [A, "vm restart"], "restart", "restart")
        run("REFUSE cmp by name (no setting is added) -> exit 3, nothing reached az", 3, [], "cmp-never", "cmp")
        run("REFUSE sput-entra by name (no store import in this kit) -> exit 3, nothing reached az", 3, [], "sp-never", "sput-entra")
        run("run j1", 0, [A, RCI], "j1-1", "j1")
        step("bootcheck", 0, [], do_bootcheck, lane, "j1-1", real=False, want_out=["BOOT: DONE", "secrets `secrets: ok 6 staged`"])
        check("the fake VM saw no docker run and no compose stop or start (no store import, no one-off container in this kit)",
              not [x for x in dlog() if x[:1] in (["run"], ["compose"])])
        for entry, label in (("j5", "j5-1"), ("jh", "jh-1"), ("jz", "jz-2")):
            run("run %s" % entry, 0, [A, RCI], label, entry)
        step("svccheck", 0, [], do_svccheck, lane, "j5-1", "jh-1", "jz-2", real=False, want_out=["SERVICES: PASS (server " + NEW_IMAGE + " and database running"])
        run("run hyco-show", 0, [A, "resource show"], "hyco-2", "hyco-show")
        step("listencheck", 0, [], do_listencheck, lane, "hyco-2", real=False)
        run("run jf (after)", 0, [A, RCI], "jf-2", "jf")
        step("keepcheck", 0, [], do_keepcheck, lane, "jf-2", real=False, boot_pin=boot_pin, want_out=["KEEP: PASS", PANEL_KEY + "=" + PANEL_HASH])
        if not LAB:
            check("the fake VM after: compose.json byte for byte the file before", open(vmf("etc/datasec-suite/compose.json"), "rb").read() == cmp0)
        else:
            cj1 = json.loads(open(vmf("etc/datasec-suite/compose.json"), "rb").read())
            lv1 = [cj1["services"]["server"]["environment"].pop(k_, None) for k_, v_ in MEMBERS]
            check("the fake VM after (switch ON): compose.json is the file before plus exactly %s (canonical), %d members" % (", ".join("%s=%s" % m_ for m_ in MEMBERS), ENV_N + len(MEMBERS)),
                  lv1 == [v_ for k_, v_ in MEMBERS] and json.dumps(cj1, sort_keys=True) == json.dumps(json.loads(cmp0), sort_keys=True))
        ctr1 = sorted(vmstate()["env"])
        check("the server container's environment after the restart (as compose makes it): %s" % (
            "the one before plus exactly %d line(s), %s" % (len(MEMBERS), ", ".join("%s=%s" % m_ for m_ in MEMBERS)) if LAB else "the one before, line for line"),
              sorted(x for x in ctr1 if x not in ctr0) == sorted("%s=%s" % m_ for m_ in MEMBERS) and [x for x in ctr0 if x not in ctr1] == []
              and len(ctr1) == len(ctr0) + len(MEMBERS))
        run("run js (after)", 0, [A, RCI], "js-2", "js")
        step("storecheck", 0, [], do_storecheck, lane, "js-1", "js-2", real=False, want_out=["STORE: PASS (RECORDS %d before, %d after" % (3 + TAP, 3 + TAP)])
        run("run jp (after)", 0, [A, RCI], "jp-2", "jp")
        step("pagecheck", 0, [], do_pagecheck, lane, "jp-2", real=False,
             want_out=["PAGES: PASS", "PAGE /panel/hub/phone/state http 200 | type image/png | size 67", "PAGE /oxpd1/signin Location scheme https | host login.microsoftonline.com | path " + LOC_PATH,
                       "PAGE post:/panel/entry/phone http 400 | type text/html; charset=utf-8", "PAGE post:/panel/entry http 400"])
        step("result", 0, [], do_result, lane, real=False,
             want_out=["RESULT: server " + NEW_IMAGE + " | boot ok done secrets 6 | " + PANEL_KEY + " kept | health ok | listener 1 | store " + str(3 + TAP) + " kept | phone entry kept | entry unchanged | state route 200 png 67 | signin 302 to login.microsoftonline.com | 3 Azure writes (up-img, upd, restart), A$0.01 new"])
        kp = os.path.join(lane, "judged", "keep.json")
        os.replace(kp, kp + ".aside")
        step("REFUSE result without keepcheck's PASS -> exit 1", 1, [], do_result, lane, real=False)
        os.replace(kp + ".aside", kp)
        run("REFUSE back when every judge PASSed -> exit 3, nothing reached az", 3, [], "back-x", "back")
        run("run logout", 0, [A, "logout"], "logout", "logout")
        run("run acct-after", 0, [A], "acct-after", "acct-after")
        blobs = json.load(open(os.path.join(st, "blobs.json")))
        check("the fake after: X440's blob kept, the new blob, the store's three records kept (none added)",
              OLD["SUITE_IMAGE_BLOB"] in blobs and "suite-images-%s.tar" % sha12 in blobs
              and len(os.listdir(vmf("var/lib/datasec-suite/server/secrets/server/records"))) == 3 + TAP)
        allv = [json.loads(l) for l in open(log).read().splitlines()]
        writes = [x for x in allv if x[:3] == ["storage", "blob", "upload"] or x[:2] == ["vm", "restart"]]
        led = ledger_load(lane)
        fills = dict(load_inputs(lane), before_rest=load_rec(lane, "pre")["rest_sha"], before_cmp=load_rec(lane, "pre")["cmp_raw"])
        nscr = {w_: sum(1 for x in allv if x[:3] == ["vm", "run-command", "invoke"] and sha(RENDER[w_](fills, boot_pin=boot_pin)[0])[:12] in " ".join(x))
                for w_ in ("upd",)}
        hl = open(os.path.join(st, "http.log")).read().splitlines()
        check("each write reached az exactly once (upload, restart: %d; upd by sha256: %s); the ledger names the three in order; the fake served each page twice" % (
            len(writes), nscr), len(writes) == 2 and nscr == {"upd": 1} and hl.count("/panel/apps") == 2
            and [x["entry"] for x in led] == list(WRITES[:3]) and hl.count("/panel/entry") == 2 and hl.count("/oxpd1/signin") == 2
            and hl.count("POST /panel/entry") == 2 and hl.count("POST /panel/entry/phone") == 2)
        check("no argv holds a DNS verb, a delete or the secret", not any(("dns" in x) or ("delete" in x) or any("SYNTH-dryrun" in y for y in x) for x in allv))
        served = grep_count(QUERY_PLANT, os.path.join(st, "served.log"))
        leaked = grep_count(QUERY_PLANT, lane)
        ctl = grep_count(LOC_PATH, lane)
        check("the Location's query: the fake served it %d times (positive control, want >= 1); /usr/bin/grep -r -c finds it %d times in the lane (want 0) and the path %d times (control, want >= 1)" % (
            served, leaked, ctl), served >= 1 and leaked == 0 and ctl >= 1)
        sec = grep_count("SYNTHx237EntraClientSecret", lane)
        check("the staged client secret's synthetic value: /usr/bin/grep -r -c finds it %d times in the lane (want 0); the fake staged it (control %d)" % (
            sec, grep_count("SYNTHx237EntraClientSecret", vmf("run/datasec-suite/kv"))), sec == 0 and grep_count("SYNTHx237EntraClientSecret", vmf("run/datasec-suite/kv")) >= 1)
    else:
        # R1: identity, every entry's refuse path, the boundary
        st, lane, K = world("r1")
        accp = os.path.join(st, "acct.json")
        runnable = [k for k, e in ENTRIES["agent"].items() if e["kind"] != "refused"]
        json.dump(dict(good_acct, tenantId="4012a4e8-0000-0000-0000-000000000000"), open(accp, "w"))
        for i, entry in enumerate(runnable):
            if ENTRIES["agent"][entry]["kind"] == "after":
                continue
            want = 3 if entry in WRITES else 5
            run("REFUSE %s under ANOTHER TENANT -> exit %d, %s" % (entry, want, "nothing reached az (order first)" if want == 3 else "only `account show` reached az"),
                want, [] if want == 3 else [A], "idt-%d" % i, entry)
        json.dump(dict(good_acct, id="0c57ab37-349c-47ae-a10f-e284a380bbb9"), open(accp, "w"))
        run("REFUSE account-show under ANOTHER SUBSCRIPTION -> exit 5", 5, [A], "ids-x", "account-show")
        json.dump(dict(good_acct, user={"type": "user", "name": "someone@datasec-rd.com"}), open(accp, "w"))
        run("REFUSE roles-rg under a user sign-in, not the agent -> exit 5", 5, [A], "idu-x", "roles-rg")
        json.dump(dict(good_acct, user={"type": "servicePrincipal", "name": "99999999-2222-3333-4444-555555555555"}), open(accp, "w"))
        run("REFUSE vm-iv under another service principal -> exit 5", 5, [A], "idp-x", "vm-iv")
        json.dump(good_acct, open(accp, "w"))
        run("REFUSE a read before the boundary proof -> exit 5, only `account show`", 5, [A], "vm-iv-0", "vm-iv")
        R1 = os.path.join(work, "lane-r1b")
        os.makedirs(R1)
        for f_ in ("ids.json", "beside.txt", "inputs.json"):
            shutil.copyfile(os.path.join(lane, f_), os.path.join(R1, f_))
        open(os.path.join(st, "breach"), "w").write("1")
        step("REFUSE the probe answered rc 0 -> BOUNDARY: BREACHED exit 8", 8, [A, "group create"], do_run, "agent", R1, "outside", "outside", **K)
        step("REFUSE every later entry in that lane (no proof on record) -> exit 5", 5, [A], do_run, "agent", R1, "vm-iv-1", "vm-iv", **K)
        os.replace(os.path.join(st, "breach"), os.path.join(st, "breach.moved"))
        run("run outside (refused as required)", 0, [A, "group create"], "outside", "outside")
        run("REFUSE the probe a second time -> exit 3, only `account show`", 3, [A], "outside-2", "outside")
        run("REFUSE a label used before -> exit 3, nothing sent", 3, [], "outside", "vm-iv")
        run("REFUSE acct-after with a label used before -> exit 3, nothing sent", 3, [], "outside", "acct-after")
        step("REFUSE mode owner -> exit 3", 3, [], do_run, "owner", lane, "own-x", "vm-iv", **K)
        for nm in REFUSED_NAMES:
            run("REFUSE %s by name -> exit 3" % nm, 3, [], "never-" + nm, nm)
        # R2: the precheck's refusals, the forms, the order, the upd on a VM whose keys changed after jf
        st, lane, K = world("r2")
        run("REFUSE up-img before a PASSed precheck -> exit 3, nothing reached az", 3, [], "up-x", "up-img")
        run("REFUSE back before anything -> exit 3, nothing reached az", 3, [], "back-x", "back")
        run("REFUSE sput-entra by name before anything -> exit 3, nothing reached az", 3, [], "sp-x", "sput-entra")
        run("run account-show", 0, [A, A], "acct-1", "account-show")
        run("run outside", 0, [A, "group create"], "outside", "outside")
        for entry, label in (("jf", "jf-1"), ("blob-list", "blob-1"), ("js", "js-1"), ("jp", "jp-0")):
            run("run %s" % entry, 0, None, label, entry)
        step("pagecheck before", 0, [], do_pagecheck, lane, "jp-0", real=False, want_out=["PAGES-BEFORE: PASS"])
        b = json.load(open(os.path.join(st, "blobs.json")))
        b["suite-images-%s.tar" % sha12] = {"s": 1, "sha": "0" * 64}
        json.dump(b, open(os.path.join(st, "blobs.json"), "w"))
        run("run blob-list (the new blob already there)", 0, None, "blob-x", "blob-list")
        step("precheck FAILs on an existing suite-images-<sha12>.tar", 1, [], do_precheck, lane, "jf-1", "blob-x", "js-1", real=False, boot_pin=boot_pin,
             want_out=["is already in images/"])
        run("REFUSE up-img (precheck FAILED) -> exit 3", 3, [], "up-y", "up-img")
        del b["suite-images-%s.tar" % sha12]
        json.dump(b, open(os.path.join(st, "blobs.json"), "w"))
        envp = vmf("etc/datasec-suite/boot.env")
        e0 = open(envp).read()
        open(envp, "w").write(e0.replace(OLD["SUITE_SERVER_IMAGE"], "datasec-suite-server:ca735b72b521"))
        run("run jf (an image before value differs)", 0, None, "jf-x", "jf")
        step("precheck FAILs when an image before value is not X307's", 1, [], do_precheck, lane, "jf-x", "blob-1", "js-1", real=False, boot_pin=boot_pin,
             want_out=["SUITE_SERVER_IMAGE is not on one line with its before value"])
        open(envp, "w").write(e0.replace(",entra-client-secret\n", "\n"))
        run("run jf (SUITE_SECRET_NAMES differs from X237's: entra-client-secret dropped)", 0, None, "jf-n", "jf")
        step("precheck FAILs when SUITE_SECRET_NAMES is not X440's value", 1, [], do_precheck, lane, "jf-n", "blob-1", "js-1", real=False, boot_pin=boot_pin,
             want_out=["SUITE_SECRET_NAMES is not on one line with its before value"])
        open(envp, "w").write(e0)
        bootp = vmf("usr/local/sbin/datasec-suite-boot")
        b0 = open(bootp, "rb").read()
        open(bootp, "ab").write(b"# drift\n")
        run("run jf (the boot script differs)", 0, None, "jf-y", "jf")
        step("precheck FAILs when the boot script is not BOOT_PIN", 1, [], do_precheck, lane, "jf-y", "blob-1", "js-1", real=False, boot_pin=boot_pin,
             want_out=["is not BOOT_PIN"])
        open(bootp, "wb").write(b0)
        cp_ = vmf("etc/datasec-suite/compose.json")
        c0 = open(cp_).read()
        for tag_, fn_, want_ in (("c", lambda e_: e_.__setitem__(PANEL_KEY, "0" * 64), "compose.json does not hold seat X307's " + PANEL_KEY),
                                 ("s", lambda e_: (e_.pop(SERIAL_KEY), e_.__setitem__("Suite__X", "1")), "compose.json has no " + SERIAL_KEY),
                                 ("m", lambda e_: e_.pop("Suite__Jobs__SpoolRoot"), "the environment holds 16 members, not X307's 17")):
            cj = json.loads(c0)
            fn_(cj["services"]["server"]["environment"])
            open(cp_, "w").write(json.dumps(cj, indent=4) + "\n")
            run("run jf (compose.json: %s)" % want_, 0, None, "jf-" + tag_, "jf")
            step("precheck FAILs: " + want_, 1, [], do_precheck, lane, "jf-" + tag_, "blob-1", "js-1", real=False, boot_pin=boot_pin, want_out=[want_])
        open(cp_, "w").write(c0)
        q = vmf("var/lib/datasec-suite/server/secrets/server/records")
        os.replace(q, q + ".moved")
        run("run js (the store folder absent)", 0, None, "js-x", "js")
        step("precheck FAILs when the store reads RECORDS absent", 1, [], do_precheck, lane, "jf-1", "blob-1", "js-x", real=False, boot_pin=boot_pin,
             want_out=["RECORDS absent"])
        os.replace(q + ".moved", q)
        os.replace(os.path.join(q, "c3.record"), os.path.join(st, "c3.record.moved"))
        run("run js (entra/client-secret not in the store: RECORDS 2)", 0, None, "js-e", "js")
        step("precheck FAILs when the store is not X307's three records", 1, [], do_precheck, lane, "jf-1", "blob-1", "js-e", real=False, boot_pin=boot_pin,
             want_out=["store before: not X307's three records"])
        os.replace(os.path.join(st, "c3.record.moved"), os.path.join(q, "c3.record"))
        step("precheck PASS (everything restored)", 0, [], do_precheck, lane, "jf-1", "blob-1", "js-1", real=False, boot_pin=boot_pin)
        upi = ENTRIES["agent"]["up-img"]
        for nm, fn in (("--overwrite true", lambda a_: [("true" if x == "false" else x) for x in a_]),
                       ("no --overwrite", lambda a_: [x for x in a_ if x not in ("--overwrite", "false")]),
                       ("another storage account", lambda a_: [("oxpd2othersa" if x == SA else x) for x in a_]),
                       ("another subscription", lambda a_: [("0c57ab37-349c-47ae-a10f-e284a380bbb9" if x == SUB else x) for x in a_]),
                       ("X440's blob name", lambda a_: [(OLD["SUITE_IMAGE_BLOB"] if x == "@BLOB@" else x) for x in a_])):
            pl = {"agent": dict(ENTRIES["agent"], **{"up-img": dict(upi, args=fn(list(upi["args"])))})}
            run("REFUSE up-img with %s -> exit 3, nothing reached az" % nm, 3, [], "up-f%d" % len(results), "up-img", entries=pl)
        for ent in ("vm-iv", "restart", "back", "upd"):
            ei = ENTRIES["agent"][ent]
            pl = {"agent": dict(ENTRIES["agent"], **{ent: dict(ei, args=[("oxpd2-ca-rg" if x == RG else x) for x in ei["args"]])})}
            run("REFUSE %s in ANOTHER RESOURCE GROUP -> exit 3, nothing reached az" % ent, 3, [], "rg-" + ent, ent, entries=pl)
        run("REFUSE upd before the upload -> exit 3", 3, [], "upd-early", "upd")
        tarp = load_inputs(lane)["file"]
        t0 = open(tarp, "rb").read()
        open(tarp, "ab").write(b"changed after prep")
        run("REFUSE up-img when the tarball changed after prep -> exit 3, nothing reached az", 3, [], "up-chg", "up-img",
            want_out=["the tarball's sha256 is not prep's IMGSHA"])
        open(tarp, "wb").write(t0)
        run("run up-img (WRITE)", 0, [A, "storage blob upload"], "up-img", "up-img")
        run("REFUSE a second up-img -> exit 3, nothing reached az", 3, [], "up-img-b", "up-img")
        run("REFUSE upd before blobcheck PASSes -> exit 3, nothing reached az", 3, [], "upd-noblob", "upd")
        run("run blob-list", 0, None, "blob-2", "blob-list")
        step("blobcheck", 0, [], do_blobcheck, lane, "blob-2", real=False)
        run("REFUSE upd rendered from a template off its pin -> exit 3", 3, [], "upd-t", "upd",
            upd_template=T_UPD.replace("mkdir -m 0700", "mkdir -m 0777"))
        pl2 = {"agent": dict(ENTRIES["agent"], upd=dict(ENTRIES["agent"]["upd"], kind="read"))}
        run("REFUSE upd planted as a read -> exit 3", 3, [], "upd-r", "upd", entries=pl2)
        run("REFUSE the restart before updcheck PASSes -> exit 3", 3, [], "rs-early", "restart")
        open(envp, "w").write(e0.replace("SUITE_IMAGE_BLOB=" + OLD["SUITE_IMAGE_BLOB"], "SUITE_IMAGE_BLOB=suite-images.tar"))
        run("run upd (WRITE) on a VM whose before values changed after jf: the script refuses ON THE VM", 0, [A, RCI], "upd", "upd")
        step("updcheck FAILs (UPD-FAIL step 1; nothing moved)", 1, [], do_updcheck, lane, "upd", real=False, boot_pin=boot_pin,
             want_out=["UPD-FAIL step 1: SUITE_IMAGE_BLOB is not its before value", "UPD: FAIL"])
        check("the fake VM after the refused upd: no x465 backup folder, the env as it was", not os.path.exists(vmf("var/lib/datasec-suite/backups/x465"))
              and "SUITE_IMAGE_BLOB=suite-images.tar\n" in open(envp).read())
        run("REFUSE a second upd -> exit 3", 3, [], "upd-2b", "upd")
        run("REFUSE back (updcheck FAILED, nothing restarted) -> exit 3", 3, [], "back", "back")
        run("REFUSE the restart (updcheck FAILED) -> exit 3", 3, [], "restart", "restart")
        run("run logout", 0, [A, "logout"], "logout", "logout")
        run("run acct-after (LOGGED-OUT: PASS)", 0, [A], "acct-after", "acct-after", want_out=["LOGGED-OUT: PASS"])
        # R3: the boot script changed after jf
        st, lane = through("r3", "blobcheck")
        open(vmf("usr/local/sbin/datasec-suite-boot"), "ab").write(b"# drift after jf\n")
        run("run upd (WRITE) on a VM whose boot script changed after jf", 0, [A, RCI], "upd", "upd")
        step("updcheck FAILs (UPD-FAIL step 1: the boot script is not BOOT_PIN)", 1, [], do_updcheck, lane, "upd", real=False, boot_pin=boot_pin,
             want_out=["UPD-FAIL step 1: the boot script is not BOOT_PIN"])
        check("the fake VM after: no x465 backup, the env as it was", not os.path.exists(vmf("var/lib/datasec-suite/backups/x465"))
              and "SUITE_SERVER_IMAGE=" + OLD["SUITE_SERVER_IMAGE"] + "\n" in env_text())
        # R4: a fifth key: a line other than the four changed after jf (the upd script refuses on the VM)
        st, lane = through("r4", "blobcheck")
        e4 = env_text()
        open(vmf("etc/datasec-suite/boot.env"), "w").write(e4.replace("SUITE_APP_UID=1654", "SUITE_APP_UID=1655"))
        run("run upd (WRITE) on a VM whose fifth key changed after jf", 0, [A, RCI], "upd", "upd")
        step("updcheck FAILs (UPD-FAIL step 1: the rest of the env is not the one jf read)", 1, [], do_updcheck, lane, "upd", real=False, boot_pin=boot_pin,
             want_out=["UPD-FAIL step 1: the rest of the boot env is not the one jf read"])
        # R5: a setting changed across the restart: keepcheck FAILs, the way back is open, and a changed compose.json stays a FAIL
        st, lane = through("r5", "bootcheck")
        cp_ = vmf("etc/datasec-suite/compose.json")
        c5 = open(cp_).read()
        run("REFUSE back while no judge FAILED -> exit 3", 3, [], "back-early", "back")
        run("REFUSE restart-back before back -> exit 3", 3, [], "rb-early", "restart-back")
        open(cp_, "w").write(c5.replace("07ae7bd7-6179-46fa-9a69-b523a9e7b625", "00000000-6179-46fa-9a69-b523a9e7b625"))
        run("run jf (an Entra id changed)", 0, None, "jf-e", "jf")
        step("keepcheck FAILs on a changed compose.json", 1, [], do_keepcheck, lane, "jf-e", real=False, boot_pin=boot_pin, want_out=["KEEP: FAIL", "not byte-equal"])
        step("REFUSE keepcheck on the read from before the restart -> exit 4", 4, [], do_keepcheck, lane, "jf-1", real=False, boot_pin=boot_pin)
        step("result refuses (keep FAILED)", 1, [], do_result, lane, real=False)
        open(cp_, "w").write(c5)
        bkp = vmf("var/lib/datasec-suite/backups/x465/boot.env")
        b5 = open(bkp).read()
        open(bkp, "w").write(b5.replace("SUITE_APP_UID=1654", "SUITE_APP_UID=0"))
        e5 = env_text()
        run("run back (WRITE) on a VM whose backup changed: the script refuses ON THE VM", 0, [A, RCI], "back", "back")
        check("the env is untouched by the refused back", env_text() == e5)
        run("REFUSE restart-back (back did not end BACK-OK) -> exit 3, nothing reached az", 3, [], "rb-x", "restart-back")
        run("REFUSE a second back -> exit 3", 3, [], "back-b", "back")
        # R6: the boot FAILs on secrets (the vault read of entra-client-secret refused): a STOP, never a second restart
        st, lane = through("r6", "updcheck")
        flag("kv-403-entra")
        run("run restart (WRITE)", 0, [A, "vm restart"], "restart", "restart")
        run("run j1", 0, [A, RCI], "j1-1", "j1")
        step("bootcheck FAILED on secrets (exit 1): STOP", 1, [], do_bootcheck, lane, "j1-1", real=False,
             want_out=["BOOT: FAILED (datasec-suite-boot: secrets: failed entra-client-secret", "never a second restart"])
        run("REFUSE a second restart -> exit 3", 3, [], "restart-b", "restart")
        run("REFUSE restart-2 by name -> exit 3", 3, [], "restart-c", "restart-2")
        flag("kv-403-entra", on=False)
        run("run back (WRITE: the way back, the boot FAILED)", 0, [A, RCI], "back", "back")
        check("the boot env is byte for byte the one before upd (the backup)", env_text() == open(vmf("var/lib/datasec-suite/backups/x465/boot.env")).read()
              and "SUITE_SERVER_IMAGE=" + OLD["SUITE_SERVER_IMAGE"] + "\n" in env_text())
        run("run jf (before restart-back)", 0, None, "jf-b0", "jf")
        run("run restart-back (WRITE)", 0, [A, "vm restart"], "restart-back", "restart-back")
        for entry, label in (("jf", "jf-b"), ("j5", "j5-b"), ("jh", "jh-b")):
            run("run %s" % entry, 0, None, label, entry)
        step("REFUSE backcheck on a read from before restart-back -> exit 4", 4, [], do_backcheck, lane, "jf-b0", "j5-b", "jh-b", real=False, boot_pin=boot_pin)
        step("backcheck PASS (seat X440's image runs again)", 0, [], do_backcheck, lane, "jf-b", "j5-b", "jh-b", real=False, boot_pin=boot_pin,
             want_out=["BACK: PASS (server " + OLD["SUITE_SERVER_IMAGE"]])
        run("REFUSE a second restart-back -> exit 3", 3, [], "rb-2", "restart-back")
        run("REFUSE sput-entra by name (no store import in this kit) -> exit 3, nothing reached az", 3, [], "sput-entra", "sput-entra")
        # B3000 R15-R19: the store rule "unchanged across the deploy" on the fake VM, js run for real on its store
        SID = "5e55" * 8
        FOREIGN = "universalprint/auto-release/" + "f0e1" * 16

        def add_rec(fn_, nm_):
            json.dump({"name": nm_, "value": "SYNTHETIC-NOT-PRINTED"}, open(vmf("var/lib/datasec-suite/server/secrets/server/records/" + fn_), "w"))
        # R15: X307's three plus a session record before; kept across the deploy: PASS 4 -> 4
        st, lane = through("r15", "bootcheck", setup=lambda: add_rec("d4.record", "sessions/" + SID))
        run("run js (after)", 0, [A, RCI], "js-2", "js")
        step("storecheck PASS on a kept session record (4 -> 4)", 0, [], do_storecheck, lane, "js-1", "js-2", real=False,
             want_out=["STORE: PASS (RECORDS %d before, %d after" % (4 + TAP, 4 + TAP), "RECORDS-NAMES-SHA kept"])
        check("the session id is in no lane file (r15)", grep_count(SID, lane) == 0 and grep_count(SID, st) >= 1)
        # R16: the session record lost across the deploy (as TokenBroker's restore would erase a stale one): FAIL 4 -> 3
        st, lane = through("r16", "bootcheck", setup=lambda: add_rec("d4.record", "sessions/" + SID))
        os.replace(vmf("var/lib/datasec-suite/server/secrets/server/records/d4.record"), os.path.join(st, "d4.record.moved"))
        run("run js (after)", 0, [A, RCI], "js-2", "js")
        step("storecheck FAILs on a record lost across the deploy (4 -> 3)", 1, [], do_storecheck, lane, "js-1", "js-2", real=False,
             want_out=["STORE: FAIL", "the count is not kept (%d -> %d)" % (4 + TAP, 3 + TAP), "RECORDS-NAMES-SHA differs"])
        # R17: a record added across the deploy (3 -> 4): FAIL
        st, lane = through("r17", "bootcheck")
        add_rec("d4.record", "sessions/" + SID)
        run("run js (after)", 0, [A, RCI], "js-2", "js")
        step("storecheck FAILs on a record added across the deploy (3 -> 4)", 1, [], do_storecheck, lane, "js-1", "js-2", real=False,
             want_out=["STORE: FAIL", "the count is not kept (%d -> %d)" % (3 + TAP, 4 + TAP), "RECORDS-NAMES-SHA differs"])
        # R18: a foreign record before: the precheck FAILs and up-img is refused; the name is never printed
        st, lane, K = world("r18")
        add_rec("e5.record", FOREIGN)
        run("run account-show", 0, [A, A], "acct-1", "account-show")
        run("run outside", 0, [A, "group create"], "outside", "outside")
        for entry, label in (("jf", "jf-1"), ("blob-list", "blob-1"), ("js", "js-1"), ("jp", "jp-0")):
            run("run %s" % entry, 0, None, label, entry)
        step("pagecheck before", 0, [], do_pagecheck, lane, "jp-0", real=False, want_out=["PAGES-BEFORE: PASS"])
        step("precheck FAILs on a foreign record (RECORDS 4, universalprint/auto-release/)", 1, [], do_precheck, lane, "jf-1", "blob-1", "js-1", real=False,
             boot_pin=boot_pin, want_out=["STORE BEFORE RECORDS %d" % (4 + TAP), "PREFIX universalprint/auto-release/", "outside sessions/<32 hex>", "PRECHECK: FAIL"])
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
        st, lane = through("r12", "updcheck")
        flag("wipe-store")
        run("run restart (WRITE)", 0, [A, "vm restart"], "restart", "restart")
        run("run j1", 0, [A, RCI], "j1-1", "j1")
        step("bootcheck DONE", 0, [], do_bootcheck, lane, "j1-1", real=False, want_out=["BOOT: DONE"])
        run("run js (after)", 0, [A, RCI], "js-2", "js")
        step("storecheck FAILs (a record lost across the restart: 3 -> 2)", 1, [], do_storecheck, lane, "js-1", "js-2", real=False,
             want_out=["STORE: FAIL", "the count is not kept (%d -> %d)" % (3 + TAP, 2 + TAP)])
        step("result refuses (store FAILED)", 1, [], do_result, lane, real=False)
        # R13: a record file rewritten across the restart (same names, other bytes): storecheck FAILs
        st, lane = through("r13", "bootcheck")
        rp = vmf("var/lib/datasec-suite/server/secrets/server/records/a1.record")
        json.dump({"name": "oxpd1/admin/m577", "value": "SYNTHETIC-OTHER"}, open(rp, "w"))
        run("run js (a record's bytes changed)", 0, [A, RCI], "js-2", "js")
        step("storecheck FAILs on changed bytes under the same names", 1, [], do_storecheck, lane, "js-1", "js-2", real=False, want_out=["RECORDS-SHA differs", "STORE: FAIL"])
        # R14: the phone entry is ABSENT on the image the VM runs (an image older than f25abc4c): the before read FAILs, up-img refused
        st, lane, K = world("r14")
        run("run account-show", 0, [A, A], "acct-1", "account-show")
        run("run outside", 0, [A, "group create"], "outside", "outside")
        flag("phone-absent")
        run("run jp (the phone entry absent before)", 0, None, "jp-0", "jp")
        step("pagecheck before FAILs when the phone entry is absent on the image the VM runs", 1, [], do_pagecheck, lane, "jp-0", real=False,
             want_out=["post:/panel/entry/phone with an empty form is not 400 SignInAgain on the image the VM runs", "PAGES-BEFORE: FAIL"])
        flag("phone-absent", on=False)
        st, lane, K = world("r14b")
        run("run account-show", 0, [A, A], "acct-1", "account-show")
        run("run outside", 0, [A, "group create"], "outside", "outside")
        flag("entry-changed")
        run("run jp (the existing entry not 400 before)", 0, None, "jp-0", "jp")
        step("pagecheck before FAILs when the existing entry's empty form is not 400 SignInAgain", 1, [], do_pagecheck, lane, "jp-0", real=False,
             want_out=["post:/panel/entry with an empty form is not 400 SignInAgain", "PAGES-BEFORE: FAIL"])
        flag("entry-changed", on=False)
        # R10: after a good boot: the store's reads in order, the pages judged only after svccheck PASSed on the new image
        st, lane = through("r10", "bootcheck")
        step("REFUSE storecheck with an after read from before the restart -> exit 4", 4, [], do_storecheck, lane, "js-1", "js-1", real=False)
        run("run js (after)", 0, [A, RCI], "js-2", "js")
        step("REFUSE storecheck with a before read the precheck did not judge -> exit 4", 4, [], do_storecheck, lane, "js-2", "js-2", real=False)
        step("storecheck PASS (3 -> 3)", 0, [], do_storecheck, lane, "js-1", "js-2", real=False, want_out=["STORE: PASS (RECORDS %d before, %d after" % (3 + TAP, 3 + TAP)])
        run("run jp (after; svccheck not yet run)", 0, [A, RCI], "jp-1b", "jp")
        step("pagecheck FAILs on the PASS shapes before svccheck PASSed on " + NEW_IMAGE, 1, [], do_pagecheck, lane, "jp-1b", real=False,
             want_out=["svccheck has not PASSed on the server image " + NEW_IMAGE, "PAGES: FAIL"])
        for entry, label in (("j5", "j5-1"), ("jh", "jh-1"), ("jz", "jz-2")):
            run("run %s" % entry, 0, [A, RCI], label, entry)
        step("svccheck PASS on " + NEW_IMAGE, 0, [], do_svccheck, lane, "j5-1", "jh-1", "jz-2", real=False, want_out=["SERVICES: PASS (server " + NEW_IMAGE])
        flag("signin-200")
        run("run jp (the sign-in start renders the prompt page: the settings not taken)", 0, None, "jp-2", "jp")
        step("pagecheck FAILs on /oxpd1/signin 200 titled (what holds without the settings)", 1, [], do_pagecheck, lane, "jp-2", real=False,
             want_out=["/oxpd1/signin: rc 0 | http 200", "/oxpd1/signin answered with no Location", "PAGES: FAIL"])
        flag("signin-200", on=False)
        flag("loc-us")
        run("run jp (302 to the .us host)", 0, None, "jp-3", "jp")
        step("pagecheck FAILs on a Location of another host", 1, [], do_pagecheck, lane, "jp-3", real=False,
             want_out=["host login.microsoftonline.us", "PAGES: FAIL"])
        flag("loc-us", on=False)
        flag("pages-old")
        run("run jp (the old empty answers)", 0, None, "jp-4", "jp")
        step("pagecheck FAILs on 405 and 500 after the restart", 1, [], do_pagecheck, lane, "jp-4", real=False,
             want_out=["http 405 | type (none)", "http 500", "PAGES: FAIL"])
        flag("pages-old", on=False)
        flag("pages-notitle")
        run("run jp (200 html without the title)", 0, None, "jp-5", "jp")
        step("pagecheck FAILs on an entry page without the title", 1, [], do_pagecheck, lane, "jp-5", real=False, want_out=["text no (0)"])
        flag("pages-notitle", on=False)
        flag("again-old")
        run("run jp (the old sign-in-again text)", 0, None, "jp-6", "jp")
        step("pagecheck FAILs on the old sign-in-again page", 1, [], do_pagecheck, lane, "jp-6", real=False, want_out=["/panel/apps: rc 0 | http 403", "text no (0)", "PAGES: FAIL"])
        flag("again-old", on=False)
        flag("phone-absent")
        run("run jp (the phone entry absent after the restart)", 0, None, "jp-7", "jp")
        step("pagecheck FAILs when the phone entry is absent after the restart", 1, [], do_pagecheck, lane, "jp-7", real=False,
             want_out=["post:/panel/entry/phone: rc 0 | http 404", "PAGES: FAIL"])
        flag("phone-absent", on=False)
        flag("entry-changed")
        run("run jp (the existing entry answers otherwise after the restart)", 0, None, "jp-8", "jp")
        step("pagecheck FAILs when the existing entry answers otherwise after the restart", 1, [], do_pagecheck, lane, "jp-8", real=False,
             want_out=["post:/panel/entry: rc 0 | http 303", "the existing entry changed", "PAGES: FAIL"])
        flag("entry-changed", on=False)
        run("run jp (all good again)", 0, None, "jp-9", "jp")
        step("pagecheck PASS once the flags are off", 0, [], do_pagecheck, lane, "jp-9", real=False, want_out=["PAGES: PASS"])
        run("run logout", 0, [A, "logout"], "logout", "logout")
        run("run acct-after", 0, [A], "acct-after", "acct-after")
        leaked = grep_count(QUERY_PLANT, work)
        served = sum(grep_count(QUERY_PLANT, os.path.join(work, d_, "served.log")) for d_ in os.listdir(work) if d_.startswith("state-")
                     and os.path.exists(os.path.join(work, d_, "served.log")))
        check("the Location's query: served %d times by the fakes (control, want >= 1); /usr/bin/grep -r -c over the work folder finds it %d times, all in the fakes' served.log (want equal)" % (
            served, leaked), served >= 1 and leaked == served)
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

    root = tempfile.mkdtemp(prefix="b3135a-vm3135-selftest-")
    off = os.path.join(root, "dep2339.py")
    open(off, "wb").write(open(DEP_PATH, "rb").read() + b"\n# changed\n")
    case("control: load_dep refuses a dep2339.py off its pin (exit 4)", code(load_dep, off) == 4)
    case("the lane is .tools/b3135a-x465, the pane Datasec/OXPd2-X465; never beside: vm2717's seven plus X307, X308, X315, X314, X326, X325, X332, X331, X349, X408, X420, X426, X440 and X454; a code seat (X313) allowed beside",
         LANE.endswith("/.tools/b3135a-x465") and OWN_PANE == "Datasec/OXPd2-X465" and NEVER_BESIDE == (
             "Datasec/OXPd2-X238", "Datasec/OXPd2-X233", "Datasec/OXPd2-X232", "Datasec/OXPd2-X228", "Datasec/OXPd2-X227",
             "Datasec/OXPd2-X237", "Datasec/OXPd2-X297", "Datasec/OXPd2-X307", "Datasec/OXPd2-X308", "Datasec/OXPd2-X315",
             "Datasec/OXPd2-X314", "Datasec/OXPd2-X326", "Datasec/OXPd2-X325", "Datasec/OXPd2-X332", "Datasec/OXPd2-X331", "Datasec/OXPd2-X349", "Datasec/OXPd2-X408", "Datasec/OXPd2-X420", "Datasec/OXPd2-X426", "Datasec/OXPd2-X440", "Datasec/OXPd2-X454") and "Datasec/OXPd2-X313" not in NEVER_BESIDE)
    case("tenant, subscription, group and VM are dep2339's pins; the agent state folder is .azure-oxpd2-sp", (TENANT, SUB, RG, VMNAME) == (
        "ec01829b-fdcb-4503-9834-eb2ffbd99169", "a6b8fe11-d1b5-4293-8727-b34aba08a705", "oxpd2-dev-rg", "oxpd2-mock-vm-server")
         and dep.CFG["agent"] == AGENT_CFG and AGENT_CFG.endswith("/4_Credentials/.azure-oxpd2-sp"))
    case("OLD is X440's four AFTER values (kit B2717A); SUITE_SECRET_NAMES is checked unchanged (its after value is its before value, 6 names); the image deployed is the stamp's",
         OLD == {"SUITE_IMAGE_BLOB": "suite-images-3a52f970d0bb.tar",
                 "SUITE_IMAGE_SHA256": "fe578abc399933fb5eccd721a65975f0a3a11a4d5d0be7bc1bf661ce2401a338",
                 "SUITE_SERVER_IMAGE": "datasec-suite-server:3a52f970d0bb",
                 "SUITE_SECRET_NAMES": "server-tls-cert-pem,server-tls-key-pem,postgres-password,secret-store-key,oxpd-m577-admin-password,entra-client-secret"}
         and NEW_SECRET_NAMES == OLD["SUITE_SECRET_NAMES"] and len(NEW_SECRET_NAMES.split(",")) == 6 and OLD_SHA12 == "3a52f970d0bb"
         and NEW_IMAGE == "datasec-suite-server:" + STAMP["base"][:12] and NEW_IMAGE != OLD["SUITE_SERVER_IMAGE"])
    case("KEPT pins: BOOT_PIN dcaece3c..., POSTGRES_IMAGE 16-ce8115080264, the mock root 650c9e06..., no old title literal in jp",
         BOOT_PIN.startswith("dcaece3cbaf7") and POSTGRES_IMAGE == "datasec-suite-postgres:16-ce8115080264" and ROOT_SHA.startswith("650c9e060a5d")
         and "Sign in to this printer" not in T_JP)
    bad = os.path.join(root, "bad-stamp.json")
    for nm, d_ in (("no file", None), ("a 39-character base", dict(STAMP, base=NEW_BASE[:39])), ("an upper-case base", dict(STAMP, base="A" * 40)),
                   ("the main the VM runs", dict(STAMP, base="3a52f970d0bbe6315aac50847598fd912cd51de0")), ("a fourth member", dict(STAMP, more="x")),
                   ("a text with a quote", dict(STAMP, start_text="it isn't a plain text")), ("a short text", dict(STAMP, again_text="short")),
                   ("the same text twice", dict(STAMP, again_text=START_TEXT))):
        if d_ is not None:
            json.dump(d_, open(bad, "w"))
        case("control: the stamp refuses " + nm, quiet(load_stamp, bad if d_ is not None else bad + ".none")[0] == 4)
    case("the stamp beside the tool loads", quiet(load_stamp)[0] == STAMP)
    case("the two Entra ids and the authorize path (D3, D7)", ENTRA_TENANT == TENANT and ENTRA_CLIENT == "07ae7bd7-6179-46fa-9a69-b523a9e7b625"
         and LOC_PATH == "/ec01829b-fdcb-4503-9834-eb2ffbd99169/oauth2/v2.0/authorize" and LOC_HOST == "login.microsoftonline.com")
    case("the panel key member and seat X307's hash; the serial key; X307's 17 members; the store's 3 names",
         PANEL_KEY == "Suite__Devices__0__PanelKeySha256" and SERIAL_KEY == "Suite__Devices__0__Serial" and ENV_N == 17 and PANEL_HASH.startswith("d648997455ec") and len(PANEL_HASH) == 64
         and STORE_NAMES == ["entra/client-secret", "oxpd1/admin/m577", "oxpd1/callback-hashes/<64 hex, not printed> SERIAL-HASH-MATCH yes"])
    # the pins
    for j, s_ in all_scripts():
        case("the %s script equals its literal pin %s..." % (j, PINS[j][:12]), sha(s_) == PINS[j])
    js95 = JS_BODY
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
        p_ = subprocess.run(["/bin/sh", "-c", "Q=\"$1\"\nC=\"$2\"\n" + JS_BODY, "js", jsd, cfp], capture_output=True, text=True)
        return p_.returncode, p_.stdout + p_.stderr
    rc_, o_ = js_run()
    want4 = hashlib.sha256("\n".join(sorted(["oxpd1/admin/m577", "oxpd1/callback-hashes/" + sha(b"SYNTHSERIAL1"), "entra/client-secret", "sessions/" + SID])).encode()).hexdigest()
    case("the js body on a store of X307's three plus a session record: RECORDS 4, the session line by its class, RECORDS-NAMES-SHA of the sorted names, no id or hash printed",
         rc_ == 0 and "RECORDS 4\n" in o_ and "RECORD-NAME " + SESSION_NAME + "\n" in o_ and "RECORDS-NAMES-SHA " + want4 + "\n" in o_
         and SID not in o_ and sha(b"SYNTHSERIAL1") not in o_ and store_rule(store_of(o_)[1], tap=False) == (1, None) and not store_of(o_)[2])
    json.dump({"name": FOREIGN, "value": "SYNTHETIC-NOT-PRINTED"}, open(os.path.join(jsd, "e5.record"), "w"))
    rc_, o_ = js_run()
    case("control: the js body on a store with a foreign name: printed as its prefix class only (never the name), and the rule FAILs it",
         rc_ == 0 and "RECORD-NAME <another name, not printed> PREFIX universalprint/auto-release/\n" in o_ and "f0e1" not in o_ and SID not in o_
         and store_rule(store_of(o_)[1], tap=False)[0] is None)
    os.replace(os.path.join(jsd, "e5.record"), os.path.join(root, "e5.record.moved"))
    json.dump({"name": "sessions/NOT-AN-ID", "value": "SYNTHETIC-NOT-PRINTED"}, open(os.path.join(jsd, "d4.record"), "w"))
    rc_, o_ = js_run()
    case("control: the js body on a sessions/ name that is not 32 lower-case hex: ID-SHAPE no, and the rule FAILs it",
         rc_ == 0 and "ID-SHAPE no" in o_ and "NOT-AN-ID" not in o_ and store_rule(store_of(o_)[1], tap=False)[0] is None)
    case("the upd template checks the four before values, writes the three image keys only (no sed of SUITE_SECRET_NAMES; its line checked unchanged), and no boot-script write",
         all(("%s=%s" % (k, OLD[k])) in T_UPD_PLAIN for k in KEYS) and ("SUITE_SECRET_NAMES=" + OLD["SUITE_SECRET_NAMES"]) in T_UPD_PLAIN
         and "s|^SUITE_SECRET_NAMES=" not in T_UPD_PLAIN and T_UPD_PLAIN.count("s|^SUITE_") == 3
         and "base64" not in T_UPD_PLAIN and 'mv -f "$B' not in T_UPD_PLAIN and '> "$B' not in T_UPD_PLAIN)
    case("the back template puts the backup back by a copy and a mv, checks the four before values, and writes nothing else",
         all(("%s=%s" % (k, OLD[k])) in T_BACK_PLAIN for k in KEYS) and T_BACK_PLAIN.count("mv -f") == 1 and 'mv -f "$E.x237new" "$E"' in T_BACK_PLAIN
         and not re.search(r"(^|[\s;|&(])sed ", T_BACK_PLAIN.split("printf 'BACK-OK", 1)[0], re.M) and '> "$' not in T_BACK_PLAIN)
    case("no plain template writes compose.json or the store: cmp and sput-entra are refused by name; 2 write templates (upd, back)",
         all(ENTRIES["agent"][x]["kind"] == "refused" and x in REFUSED_NAMES and x not in WRITES for x in ("cmp", "sput-entra"))
         and "secret-put" not in T_UPD_PLAIN + T_BACK_PLAIN and not any(x in T_UPD_PLAIN + T_BACK_PLAIN for x in ('> "$C', '"$C.', 'mv -f "$C')) and sorted(WRITE_TEMPLATES) == ["back", "upd"])
    # B3050B: the switch
    case("THE SWITCH: the stamp's lab_held_jobs is %r; the active templates are %s (%s, %s); the writes are still up-img, upd, restart" % (
        STAMP["lab_held_jobs"], "the lab ones" if LAB else "vm2995b's plain ones", UPD_PIN, BACK_PIN),
         LAB == (STAMP["lab_held_jobs"] == "on") and TAP == (STAMP["card_tap"] == "on") and (T_UPD, T_BACK) == ((((T_UPD_TAP if TAP else T_UPD_LAB), T_BACK_LAB)) if LAB else (T_UPD_PLAIN, T_BACK_PLAIN))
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
         and T_UPD_LAB.split("\n", 1)[1] == T_UPD_PLAIN.split("\n", 1)[1].replace(_mvE, LAB_UPD_PART + _mvE + """mv -f "$C.x465lab" "$C" || no 'step 5: move compose.json (the boot env is already the new one)'
printf 'UPD-LAB %s=%s added\\n' 'Suite__UniversalPrint__LabHeldJobs' 'on'
""")
         and T_BACK_LAB.split("\n", 1)[1] == T_BACK_PLAIN.split("\n", 1)[1].replace(_mvE, LAB_BACK_PART + _mvE + """mv -f "$C.x465lab" "$C" || no 'step 4: move compose.json (the boot env is already put back)'
""")
         and T_UPD_LAB.count(LAB_KEY) == 5 and T_UPD_LAB.count('add = (("%s", "%s"),)' % (LAB_KEY, LAB_VALUE)) == 1 and T_UPD_LAB.count("add = (") == 1
         and "Suite__Entra__" not in T_UPD_LAB and T_UPD_LAB.count("s|^SUITE_") == 3 and "LabHeldJobs" not in T_BACK_LAB)
    # the configuration the server container takes, both ways, by the templates themselves run on a synthetic VM tree
    def cfg_run(tpl_, tag_, mutate=None, stale=False, nokey=False):
        """upd rendered from tpl_ and run by /bin/sh on a new synthetic VM tree (the fake's path rewrite); returns
        (rc, out, boot.env bytes, compose.json bytes, the server container's environment lines as compose makes them)."""
        vr = os.path.join(root, "cfg-" + tag_)
        for d_ in ("usr/local/sbin", "etc/datasec-suite", "var/lib/datasec-suite/backups", "var/lib/datasec-suite/server/secrets/server/records"):
            os.makedirs(os.path.join(vr, d_))
        if not nokey:  # B3135: the card reader verb's response key in the synthetic store (the card tap check reads names only)
            json.dump({"name": RESPONSE_KEY_NAME, "value": "SYNTHETIC-NOT-PRINTED"}, open(os.path.join(vr, "var/lib/datasec-suite/server/secrets/server/records", "r9.record"), "w"))
        open(os.path.join(vr, "usr/local/sbin/datasec-suite-boot"), "w").write("synthetic boot\n")
        envl = ["SUITE_KV_URI=https://kv.example.invalid", "SUITE_IMAGE_BLOB=" + OLD["SUITE_IMAGE_BLOB"], "SUITE_IMAGE_SHA256=" + OLD["SUITE_IMAGE_SHA256"],
                "SUITE_SERVER_IMAGE=" + OLD["SUITE_SERVER_IMAGE"], "SUITE_HOST_NAME=printsuite.mock.datasec-rd.com", "SUITE_SECRET_NAMES=" + OLD["SUITE_SECRET_NAMES"]]
        open(os.path.join(vr, "etc/datasec-suite/boot.env"), "w").write("\n".join(envl) + "\n")
        open(os.path.join(vr, "boot.env.before"), "w").write("\n".join(envl) + "\n")
        open(os.path.join(vr, "etc/datasec-suite/compose.json"), "w").write(json.dumps(COMPOSE_VM, indent=2, ensure_ascii=True) + "\n")
        bcmp = sha(open(os.path.join(vr, "etc/datasec-suite/compose.json"), "rb").read())
        if mutate:
            mutate(os.path.join(vr, "etc/datasec-suite/compose.json"))
        bsha = sha(open(os.path.join(vr, "usr/local/sbin/datasec-suite-boot"), "rb").read())
        rest = sha("".join(l + "\n" for l in envl if not re.match(r"(SUITE_IMAGE_BLOB|SUITE_IMAGE_SHA256|SUITE_SERVER_IMAGE|SUITE_SECRET_NAMES)=", l)))
        f_ = dict(sha12=NEW_SHA12, bootsha=bsha, blob=NEW_BLOB, image=NEW_IMAGE, imgsha="b" * 64, before_rest=rest,
                  before_cmp=bcmp if stale else sha(open(os.path.join(vr, "etc/datasec-suite/compose.json"), "rb").read()))
        s_ = tpl_.replace("@BOOT_PIN@", bsha).replace("@BEFORE_REST@", f_["before_rest"]).replace("@NEW_BLOB@", f_["blob"]).replace(
            "@NEW_IMGSHA@", f_["imgsha"]).replace("@NEW_IMAGE@", f_["image"]).replace("@BEFORE_CMP@", f_["before_cmp"]).replace("@TAP_AGENT@", SYNTH_AGENT)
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
    SYNTH_AGENT = "5a5a5a5a-1b1b-4c4c-8d8d-9e9e9e9e9e9e"  # B3135: a synthetic agent id for the card tap template's cases
    rp_, op_, bp_, cp_, ep_ = cfg_run(T_UPD_PLAIN, "plain")
    rl_, ol_, bl_, cl_, el_ = cfg_run(T_UPD_LAB, "lab")
    c0_ = (json.dumps(COMPOSE_VM, indent=2, ensure_ascii=True) + "\n").encode()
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
    # ---- B3135: the card tap switch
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
        def m_(p_):
            d_ = json.load(open(p_))
            fn_(d_["services"]["server"]["environment"])
            open(p_, "w").write(json.dumps(d_, indent=2, ensure_ascii=True) + "\n")
        return m_
    for nm_, mu_ in (("a compose.json that already holds the member (17 + 1)", cmut(lambda e_: e_.__setitem__(LAB_KEY, LAB_VALUE))),
                     ("a 16-member environment", cmut(lambda e_: e_.pop("Suite__Devices__0__SoapPort"))),
                     ("an environment with no device serial", cmut(lambda e_: (e_.pop("Suite__Devices__0__Serial"), e_.__setitem__("Suite__X", "1")))),
                     ("a compose.json other than the file jf read (the same members, one more newline)", lambda p_: open(p_, "a").write("\n"))):
        def mu2_(p_, mu_=mu_):
            mu_(p_)
            open(p_ + ".want", "wb").write(open(p_, "rb").read())
        rx_, ox_, bx_, cx_, ex_ = cfg_run(T_UPD_LAB, "bad%d" % len(nm_), mutate=mu2_, stale=nm_.startswith("a compose.json other"))
        vx_ = os.path.join(root, "cfg-bad%d" % len(nm_))
        case("control: the lab upd refuses %s (UPD-FAIL, rc 1); boot.env and compose.json stay as they were" % nm_,
             rx_ == 1 and "UPD-FAIL" in ox_ and "UPD-OK" not in ox_ and bx_ == open(os.path.join(vx_, "boot.env.before"), "rb").read()
             and cx_ == open(os.path.join(vx_, "etc/datasec-suite/compose.json.want"), "rb").read())
    case("the jp template carries each text slot once, sends no header of its own (User-Agent and Accept taken out, the context id on the sign-in start only, the form type on the two POSTs only), two POSTs with an empty body and no form field, never prints the body, and strips the query and fragment before printing a Location",
         T_JP.count("@START@") == 1 and T_JP.count("@AGAIN@") == 1 and re.findall(r"-H '([^']*)'", T_JP) == ["Content-Type: application/x-www-form-urlencoded", "OXPd.AuthenticationContextId: @CTX@", "User-Agent:", "Accept:"]
         and T_JP.count("--data-binary ''") == 1 and "--data " not in T_JP and not any(w_ in T_JP.split("\n", 1)[1] for w_ in ("token", "device", "panelkey", "-X "))
         and "'POST /panel/entry' 'POST /panel/entry/phone'" in T_JP and 'printf \'%s\\n\' "$D"' not in T_JP and 'printf \'%s\' "$O"' not in T_JP
         and T_JP.index('L="${L%%\\?*}"') < T_JP.index("JP-LOC") and not re.search(r"printf[^\n]*\$[LWO]", T_JP) and "redirect_url" in T_JP)
    case("the context id is x237 and 28 digits (32 characters: HP's nonce rule)", re.fullmatch(r"x237[0-9]{28}", CTX_ID) is not None and len(CTX_ID) == 32)
    case("control: a one-character change to a read script is off its pin", sha(S_JS.replace("RECORDS %d", "RECORDS %i")) != PINS["js"])
    case("list: 5 writes (2 of them the way back), 1 probe, 19 refused, every entry on its form, every script on its pin", code(lambda: quiet(do_list)[0]) == 0)
    case("the refused names are vm2570's 12 plus cmp-2, sput-entra-2, kv-show, secret-put, sput, and sput-entra (this kit: no store import)",
         REFUSED_NAMES[:12] == ("dns-a", "dns-remove", "deploy", "vm-create", "vm-delete", "blob-delete", "role-create", "kv-set",
                                "account-set", "restart-2", "up-img-2", "upd-2") and REFUSED_NAMES[12:] == ("cmp-2", "sput-entra-2", "kv-show", "secret-put", "sput", "sput-entra", "cmp"))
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
        "another resource group (run-command)": ("jf", lambda a: [("oxpd2-ca-rg" if x == RG else x) for x in a]),
        "another resource group (restart)": ("restart", lambda a: [("oxpd2-ca-rg" if x == RG else x) for x in a]),
        "another resource group (back)": ("back", lambda a: [("oxpd2-ca-rg" if x == RG else x) for x in a]),
        "another resource group (upd)": ("upd", lambda a: [("oxpd2-ca-rg" if x == RG else x) for x in a]),
        "another subscription": ("vm-iv", lambda a: [("0c57ab37-349c-47ae-a10f-e284a380bbb9" if x == SUB else x) for x in a]),
        "another subscription (back)": ("back", lambda a: [("0c57ab37-349c-47ae-a10f-e284a380bbb9" if x == SUB else x) for x in a]),
        "no subscription": ("vm-iv", lambda a: [x for x in a if x not in ("--subscription", SUB)]),
        "--debug": ("vm-iv", lambda a: a + ["--debug"]),
        "a delete verb": ("vm-iv", lambda a: ["vm", "delete"] + a[2:]),
        "a role create": ("roles-rg", lambda a: ["role", "assignment", "create"] + a[3:]),
        "another storage account": ("blob-list", lambda a: [("othersa" if x == SA else x) for x in a]),
        "another VM": ("restart", lambda a: [("oxpd2-mock-vm-other" if x == VMNAME else x) for x in a]),
        "another VM (run-command)": ("upd", lambda a: [("oxpd2-mock-vm-other" if x == VMNAME else x) for x in a]),
        "another VM (back)": ("back", lambda a: [("oxpd2-mock-vm-other" if x == VMNAME else x) for x in a]),
        "another VM (jp)": ("jp", lambda a: [("oxpd2-mock-vm-other" if x == VMNAME else x) for x in a]),
        "--overwrite true": ("up-img", lambda a: [("true" if x == "false" else x) for x in a]),
        "no --overwrite": ("up-img", lambda a: [x for x in a if x not in ("--overwrite", "false")]),
        "X440's blob name": ("up-img", lambda a: [(OLD["SUITE_IMAGE_BLOB"] if x == "@BLOB@" else x) for x in a]),
        "another blob name": ("up-img", lambda a: [("suite-images.tar" if x == "@BLOB@" else x) for x in a]),
        "--ids outside the group": ("hyco-show", lambda a: [x.replace("oxpd2-dev-rg", "oxpd2-ca-rg") for x in a]),
        "a restart with --no-wait": ("restart", lambda a: a + ["--no-wait"]),
        "a short -g": ("vm-iv", lambda a: [("-g" if x == "--resource-group" else x) for x in a]),
        "account set": ("account-show", lambda a: ["account", "set", "--subscription", SUB]),
        "a dns add-record": ("blob-list", lambda a: ["network", "dns", "record-set", "a", "add-record"] + a[3:]),
        "a deployment": ("vm-iv", lambda a: ["deployment", "group", "create"] + a[2:]),
        "a keyvault secret set": ("vm-iv", lambda a: ["keyvault", "secret", "set"] + a[2:]),
        "a keyvault secret show": ("vm-iv", lambda a: ["keyvault", "secret", "show"] + a[2:]),
        "two scripts": ("jf", lambda a: a + ["--scripts", "x"]),
        "two scripts (back)": ("back", lambda a: a + ["--scripts", "x"]),
    }
    for nm, (ent, fn) in plants.items():
        e = ENTRIES["agent"][ent]
        case("control: the form refuses %s in %s" % (nm, ent), not args_ok(ent, e, fn(list(e["args"])))[0])
    case("control: a write kind under another name is refused", not args_ok("w9", dict(ENTRIES["agent"]["restart"]))[0])
    case("control: upd as a read is refused", not args_ok("upd", dict(ENTRIES["agent"]["upd"], kind="read"))[0])
    case("control: back as a read is refused", not args_ok("back", dict(ENTRIES["agent"]["back"], kind="read"))[0])
    case("control: a refused entry planted as a read is refused by its kind", not entry_ok("dns-a", dict(ENTRIES["agent"]["dns-a"]))[0])
    # render_upd, render_cmp, render_jh, render_jp
    F0 = {"sha12": NEW_SHA12, "before_rest": "a" * 64, "bootsha": BOOT_PIN, "blob": NEW_BLOB, "image": NEW_IMAGE, "imgsha": "b" * 64, "before_cmp": "d" * 64}
    s0, w0 = render_upd(F0)
    case("render_upd fills the pinned template (BOOT_PIN, the rest's before value, the four new values)",
         s0 is not None and not re.search(r"@[A-Z_]+@", s0) and BOOT_PIN in s0 and "a" * 64 in s0 and "b" * 64 in s0 and NEW_SECRET_NAMES in s0)
    for nm, ch in (("a boot sha off the pin", dict(F0, bootsha="c" * 64)), ("a blob of another sha12", dict(F0, blob="suite-images-000000000000.tar")),
                   ("an image of another sha12", dict(F0, image="datasec-suite-server:latest")), ("a rest value not hex", dict(F0, before_rest="x")),
                   ("no rest value (no precheck)", dict(F0, before_rest="")), ("IMGSHA of zeros", dict(F0, imgsha="0" * 64)),
                   ("X440's IMGSHA", dict(F0, imgsha=OLD["SUITE_IMAGE_SHA256"])),
                   ("X440's sha12", dict(F0, sha12=OLD_SHA12, blob=OLD["SUITE_IMAGE_BLOB"], image=OLD["SUITE_SERVER_IMAGE"]))):
        case("control: render_upd refuses " + nm, render_upd(ch)[0] is None)
    case("control: render_upd refuses a template off its pin", render_upd(F0, T_UPD.replace("set -u", "set -u; true"))[0] is None)
    case("control: render_upd refuses a template writing a fifth key (off its pin)",
         render_upd(F0, T_UPD.replace(" \"$E\" > \"$E.x237new\"", " -e 's|^SUITE_APP_UID=.*$|SUITE_APP_UID=0|' \"$E\" > \"$E.x237new\""))[0] is None)
    s1, w1 = render_back(F0)
    case("render_back fills the pinned template (BOOT_PIN, the rest's before value, the new image it takes back)",
         s1 is not None and not re.search(r"@[A-Z_]+@", s1) and BOOT_PIN in s1 and "a" * 64 in s1 and NEW_IMAGE in s1)
    for nm, ch in (("a boot sha off the pin", dict(F0, bootsha="c" * 64)), ("no rest value (no precheck)", dict(F0, before_rest=""))):
        case("control: render_back refuses " + nm, render_back(ch)[0] is None)
    case("control: render_back refuses a template off its pin", render_back(F0, T_BACK.replace("set -u", "set -u; true"))[0] is None)
    if LAB:  # B3050B
        case("render_upd and render_back (switch ON) fill compose.json's before sha256 once each, and refuse without it",
             (s0 or "").count("d" * 64) == 1 and (s1 or "").count("d" * 64) == 1 and render_upd(dict(F0, before_cmp=""))[0] is None
             and render_upd(dict(F0, before_cmp="x"))[0] is None and render_back(dict(F0, before_cmp=""))[0] is None)
        case("control: render_upd and render_back (switch ON) refuse the plain templates (not the active pins)",
             render_upd(F0, T_UPD_PLAIN)[0] is None and render_back(F0, T_BACK_PLAIN)[0] is None)
    else:
        case("control: render_upd and render_back (switch OFF) refuse the lab templates (not the active pins); their scripts hold no compose fill",
             render_upd(F0, T_UPD_LAB)[0] is None and render_back(F0, T_BACK_LAB)[0] is None and "d" * 64 not in (s0 or "") + (s1 or ""))
    pem = "-----BEGIN CERTIFICATE-----\nQUJD\n-----END CERTIFICATE-----\n"
    case("render_jh fills one certificate", render_jh(pem)[0] is not None)
    case("render_jp fills one certificate and the context id", (render_jp(pem)[0] or "").count(CTX_ID) == 1 and START_TEXT in render_jp(pem)[0] and AGAIN_TEXT in render_jp(pem)[0] and "@ROOT_PEM@" not in (render_jp(pem)[0] or "@ROOT_PEM@"))
    for fn_ in (render_jh, render_jp):
        case("control: %s refuses a key block" % fn_.__name__, fn_(pem + "-----BEGIN PRIVATE KEY-----\nQUJD\n-----END PRIVATE KEY-----\n")[0] is None)
        case("control: %s refuses two certificates" % fn_.__name__, fn_(pem + pem)[0] is None)
    case("control: render_jh refuses a template off its pin", render_jh(pem, T_JH + "\n")[0] is None)
    case("control: render_jp refuses a template off its pin", render_jp(pem, T_JP.replace("2>/dev/null", "2>&1"))[0] is None)
    # plan sends nothing
    dep.SPAWNED.clear()
    rc_, o_ = quiet(do_plan, NEW_BASE, "192.168.20.220")
    case("plan rc 0, spawns nothing, names 3 writes and every one of them in the kit's order, no dns, no sput-entra",
         rc_ == 0 and not dep.SPAWNED and "(3 writes), nothing sent" in o_ and "sput" not in o_ and " dns " not in o_
         and [l.split()[2] for l in o_.splitlines() if l.endswith("[WRITE, once]")] == list(WRITES[:3]))
    case("control: plan refuses a public address", quiet(do_plan, NEW_BASE, "8.8.8.8")[0] == 2)
    case("control: plan refuses X440's main", quiet(do_plan, "3a52f970d0bbe6315aac50847598fd912cd51de0", "192.168.20.220")[0] == 2)
    case("control: plan refuses another main (2e356dc0)", quiet(do_plan, "2e356dc0c4570c70170fd4663e94a055497db1f0", "192.168.20.220")[0] == 2)
    # gate
    lane = os.path.join(root, "lane")
    os.makedirs(os.path.join(lane, "logs"))
    open(os.path.join(lane, "beside.txt"), "w").write("Datasec/OXPd2-X313\n")
    P0 = "%0 tuesday\n%1 Datasec/OXPd2-X465\n%2 Datasec/OXPd2-X313\n%3 Datasec/NexusAI-N1\n"
    GQ = dict(pgrep_out="", azb_out="")
    case("gate OPEN: no az, no azbridge, a listed code seat (X313) beside", quiet(do_gate, lane, real=False, panes_out=P0, **GQ)[0] == 0)
    for nb in NEVER_BESIDE:
        case("control: gate SHUT on %s's pane" % nb, quiet(do_gate, lane, real=False, panes_out=P0 + "%4 " + nb + "\n", **GQ)[0] == 7)
    case("control: gate SHUT on an unlisted OXPd2 pane", quiet(do_gate, lane, real=False, panes_out=P0 + "%4 Datasec/OXPd2-X240\n", **GQ)[0] == 7)
    case("control: gate SHUT on two panes of this seat", quiet(do_gate, lane, real=False, panes_out=P0 + "%5 Datasec/OXPd2-X465\n", **GQ)[0] == 7)
    case("control: gate SHUT when an az process runs", quiet(do_gate, lane, real=False, pgrep_out="9 /opt/homebrew/Caskroom/azure-cli/x\n", azb_out="", panes_out=P0)[0] == 7)
    case("control: gate SHUT when an azbridge process runs", quiet(do_gate, lane, real=False, pgrep_out="", azb_out="77 azbridge -L\n", panes_out=P0)[0] == 7)
    open(os.path.join(lane, "beside.txt"), "w").write("Datasec/OXPd2-X313\nDatasec/OXPd2-X238\n")
    case("control: gate SHUT when beside.txt lists X238", quiet(do_gate, lane, real=False, panes_out=P0, **GQ)[0] == 7)
    open(os.path.join(lane, "beside.txt"), "w").write("Datasec/OXPd2-X313\n")
    # the identity pinned per mode
    case("control: run refuses mode owner (exit 3)", quiet(do_run, "owner", lane, "x1", "vm-iv", real=False, cfgs={"agent": "x"})[0] == 3)
    case("control: a real run refuses an Azure state folder that is not the agent login's (exit 4)",
         quiet(cfg_ok, {"agent": PROJECT + "/4_Credentials/.azure"}, True)[0] == 4)
    case("control: a real run refuses the owner's folder planted as agent in dep's own map (exit 4)",
         quiet(cfg_ok, dict(dep.CFG, agent=dep.CFG["owner"]), True)[0] == 4)
    # prep
    boot = b"#!/bin/bash\necho synthetic boot\nsystemctl restart \"$SUITE_AZBRIDGE_SERVICE\"\n"
    pin = sha(boot)
    os.makedirs(os.path.join(lane, "out"))
    open(os.path.join(lane, "out", "boot.sh"), "wb").write(boot)
    B40 = NEW_BASE
    tp = os.path.join(lane, "out", NEW_BLOB)

    def mktar(tags):
        with tarfile.open(tp, "w") as t:
            body = json.dumps([{"RepoTags": [x]} for x in tags]).encode()
            ti = tarfile.TarInfo("manifest.json")
            ti.size = len(body)
            t.addfile(ti, io.BytesIO(body))
    mktar(["datasec-suite-server:latest", POSTGRES_IMAGE])
    PK = dict(real=False, boot_pin=pin, en0="192.168.20.220")
    case("control: prep refuses a tarball without the server tag of sha12", quiet(do_prep, lane, B40, "192.168.20.220", **PK)[0] == 4)
    mktar([NEW_IMAGE, POSTGRES_IMAGE])
    case("control: prep refuses boot.sh off the pin", quiet(do_prep, lane, B40, "192.168.20.220", real=False, boot_pin="d" * 64, en0="192.168.20.220")[0] == 4)
    case("control: prep refuses a public address", quiet(do_prep, lane, B40, "20.1.2.3", real=False, boot_pin=pin, en0="20.1.2.3")[0] == 4)
    case("control: prep refuses a mac that is not en0's", quiet(do_prep, lane, B40, "192.168.20.220", real=False, boot_pin=pin, en0="192.168.20.221")[0] == 4)
    case("control: prep refuses a BASE that is not 40 hex", quiet(do_prep, lane, "2e356dc0", "192.168.20.220", **PK)[0] == 4)
    case("control: prep refuses X440's main", quiet(do_prep, lane, "3a52f970d0bbe6315aac50847598fd912cd51de0", "192.168.20.220", **PK)[0] == 4)
    l2 = os.path.join(root, "lane-other-main")
    os.makedirs(os.path.join(l2, "out"))
    open(os.path.join(l2, "out", "boot.sh"), "wb").write(boot)
    with tarfile.open(os.path.join(l2, "out", "suite-images-2e356dc0c457.tar"), "w") as t2:
        b2 = json.dumps([{"RepoTags": ["datasec-suite-server:2e356dc0c457"]}, {"RepoTags": [POSTGRES_IMAGE]}]).encode()
        ti2 = tarfile.TarInfo("manifest.json")
        ti2.size = len(b2)
        t2.addfile(ti2, io.BytesIO(b2))
    rc_, o_ = quiet(do_prep, l2, "2e356dc0c4570c70170fd4663e94a055497db1f0", "192.168.20.220", **PK)
    case("control: prep refuses another main (2e356dc0) whose Part A outputs are all in place (exit 4, `is not the stamped main`, no inputs.json)",
         rc_ == 4 and "is not the stamped main" in o_ and not os.path.exists(os.path.join(l2, "inputs.json")))
    case("prep OK", quiet(do_prep, lane, B40, "192.168.20.220", **PK)[0] == 0 and load_inputs(lane)["imgbytes"] == os.path.getsize(tp))
    case("control: a second prep is refused", quiet(do_prep, lane, B40, "192.168.20.220", **PK)[0] == 3)
    case("control: the real lane is required outside the selftest", quiet(do_gate, lane)[0] == 4)
    # the judges on planted answers, both sides
    jl = os.path.join(root, "judge-lane")
    os.makedirs(os.path.join(jl, "logs"))
    shutil.copyfile(os.path.join(lane, "inputs.json"), os.path.join(jl, "inputs.json"))
    clock = [1_800_000_000.0]

    def plant(label, entry, stdout, rc="0"):
        if TAP and entry == "js" and re.search(r"^RECORDS \d+$", stdout, re.M):  # B3135: the verb's response key, as the fake worlds hold it
            stdout = re.sub(r"^RECORDS (\d+)$", lambda m_: "RECORDS %d" % (int(m_.group(1)) + 1), stdout, count=1, flags=re.M) + "RECORD-NAME <another name, not printed> PREFIX " + RESPONSE_KEY_NAME + "\n"
        msg = "Enable succeeded: \n[stdout]\n" + stdout + "\n[stderr]\n"
        ld = os.path.join(jl, "logs")
        open(os.path.join(ld, label + ".out"), "w").write(json.dumps({"value": [{"message": msg}]}))
        open(os.path.join(ld, label + ".rc"), "w").write(rc + "\n")
        open(os.path.join(ld, label + ".entry"), "w").write(entry + "\n")
        clock[0] += 10
        os.utime(os.path.join(ld, label + ".rc"), (clock[0], clock[0]))

    def plain(label, entry, stdout):
        ld = os.path.join(jl, "logs")
        open(os.path.join(ld, label + ".out"), "w").write(stdout)
        open(os.path.join(ld, label + ".rc"), "w").write("0\n")
        open(os.path.join(ld, label + ".entry"), "w").write(entry + "\n")
        clock[0] += 10
        os.utime(os.path.join(ld, label + ".rc"), (clock[0], clock[0]))

    def ledger(*entries):
        json.dump([{"label": e_, "entry": e_, "monthly": 0.01 if e_ == "up-img" else 0.0, "undo": "", "board": ""} for e_ in entries],
                  open(os.path.join(jl, "ledger.json"), "w"))
    H2 = "RECORD-NAME oxpd1/callback-hashes/<64 hex, not printed> SERIAL-HASH-MATCH yes"
    STORE2 = "RECORDS 2\nRECORDS-SHA " + "8" * 64 + "\nRECORD-NAME oxpd1/admin/m577\n" + H2 + "\nRECORDS-NAMES-SHA " + "4" * 64 + "\n"
    STORE3 = "RECORDS 3\nRECORDS-SHA " + "8" * 64 + "\nRECORD-NAME entra/client-secret\nRECORD-NAME oxpd1/admin/m577\n" + H2 + "\nRECORDS-NAMES-SHA " + "6" * 64 + "\n"
    SESS = "RECORD-NAME " + SESSION_NAME + "\n"
    STORE4S = STORE3.replace("RECORDS 3", "RECORDS 4").replace("6" * 64, "5" * 64) + SESS
    CMP0 = "\n".join(["CMP-PARSE yes", "CMP-RAW-SHA " + "1" * 64, "CMP-ENV-N 17", "CMP-SERIAL present",
                      "CMP-KEY Suite__Devices__0__PanelKeySha256 " + PANEL_HASH, "CMP-REST-CANON " + "2" * 64, "CMP-BACKUP none"]) + "\n"
    JF_OK = "\n".join(["BOOT-ID boot-1", "BOOT-SHA " + pin, "BOOT-MODE 700 root", "ENV-MODE 600 root", "CMP-MODE 644 root"] +
                      sum([["KEYN %s 1" % k, "KEY %s=%s" % (k, OLD[k])] for k in KEYS], []) +
                      ["ENV-LINES 14", "ENV-REST-SHA " + "e" * 64, "BACKUPS none"]) + "\n" + CMP0
    plant("jf-1", "jf", JF_OK)
    plain("blob-1", "blob-list", json.dumps([{"n": OLD["SUITE_IMAGE_BLOB"], "s": OLD_BYTES}, {"n": "suite-images.tar", "s": 277564928}]))
    plant("js-1", "js", STORE3)
    case("precheck PASS on planted answers (BOOT_PIN, X440's four values, compose of 17 members with the serial and seat X307's panel key hash, blob absent, RECORDS 3)",
         quiet(do_precheck, jl, "jf-1", "blob-1", "js-1", real=False, boot_pin=pin)[0] == 0)
    X232_NAMES = "server-tls-cert-pem,server-tls-key-pem,postgres-password,secret-store-key,oxpd-m577-admin-password"
    pre_cases = [
        ("a boot sha that is not BOOT_PIN", "jf", JF_OK.replace("BOOT-SHA " + pin, "BOOT-SHA " + "f" * 64)),
        ("an image before value that is not X307's", "jf", JF_OK.replace("KEY SUITE_IMAGE_SHA256=" + OLD["SUITE_IMAGE_SHA256"], "KEY SUITE_IMAGE_SHA256=" + "9" * 64)),
        ("SUITE_SECRET_NAMES without entra-client-secret (X232's value)", "jf", JF_OK.replace("KEY SUITE_SECRET_NAMES=" + OLD["SUITE_SECRET_NAMES"], "KEY SUITE_SECRET_NAMES=" + X232_NAMES)),
        ("SUITE_SECRET_NAMES on two lines", "jf", JF_OK.replace("KEYN SUITE_SECRET_NAMES 1", "KEYN SUITE_SECRET_NAMES 2")),
        ("a key on two lines", "jf", JF_OK.replace("KEYN SUITE_IMAGE_BLOB 1", "KEYN SUITE_IMAGE_BLOB 2")),
        ("the x465 backup folder existing", "jf", JF_OK.replace("BACKUPS none", "BACKUP -rw------- 1 0 0 765 Dec  4 09:01 boot.env")),
        ("compose.json holding another panel key hash", "jf", JF_OK.replace(PANEL_HASH, "7" * 64)),
        ("compose.json holding no panel key hash", "jf", JF_OK.replace(PANEL_HASH, "absent")),
        ("compose.json without the serial", "jf", JF_OK.replace("CMP-SERIAL present", "CMP-SERIAL absent")),
        ("compose.json of 16 members", "jf", JF_OK.replace("CMP-ENV-N 17", "CMP-ENV-N 16")),
        ("compose.json of 18 members", "jf", JF_OK.replace("CMP-ENV-N 17", "CMP-ENV-N 18")),
        ("compose.json not parsing", "jf", JF_OK.replace(CMP0, "CMP-PARSE no ValueError\n")),
    ]
    for i, (nm, ent, txt) in enumerate(pre_cases):
        plant("jf-p%d" % i, ent, txt)
        case("control: precheck FAILs on " + nm, quiet(do_precheck, jl, "jf-p%d" % i, "blob-1", "js-1", real=False, boot_pin=pin)[0] == 1)
    plain("blob-e", "blob-list", json.dumps([{"n": OLD["SUITE_IMAGE_BLOB"], "s": OLD_BYTES}, {"n": NEW_BLOB, "s": 1}]))
    case("control: precheck FAILs on an existing suite-images-<sha12>.tar", quiet(do_precheck, jl, "jf-1", "blob-e", "js-1", real=False, boot_pin=pin)[0] == 1)
    plain("blob-w", "blob-list", json.dumps([{"n": "suite-images.tar", "s": 277564928}]))
    case("control: precheck FAILs when X440's blob (the way back) is not listed", quiet(do_precheck, jl, "jf-1", "blob-w", "js-1", real=False, boot_pin=pin)[0] == 1)
    plant("js-a", "js", "RECORDS absent\n")
    case("control: precheck FAILs on RECORDS absent", quiet(do_precheck, jl, "jf-1", "blob-1", "js-a", real=False, boot_pin=pin)[0] == 1)
    plant("js-e", "js", STORE2)
    case("control: precheck FAILs on RECORDS 2 (entra/client-secret missing: not X307's store)", quiet(do_precheck, jl, "jf-1", "blob-1", "js-e", real=False, boot_pin=pin)[0] == 1)
    plant("js-f", "js", STORE3.replace("RECORDS 3", "RECORDS 4") + "RECORD-NAME <another name, not printed>\n")
    case("control: precheck FAILs on RECORDS 4 (a name beyond X307's three)", quiet(do_precheck, jl, "jf-1", "blob-1", "js-f", real=False, boot_pin=pin)[0] == 1)
    plant("js-g", "js", STORE3.replace("MATCH yes", "MATCH no"))
    case("control: precheck FAILs when the callback hash does not match the device entry", quiet(do_precheck, jl, "jf-1", "blob-1", "js-g", real=False, boot_pin=pin)[0] == 1)
    plant("js-h", "js", STORE3.replace("RECORDS-SHA " + "8" * 64 + "\n", ""))
    case("control: precheck FAILs on a store read with no RECORDS-SHA line", quiet(do_precheck, jl, "jf-1", "blob-1", "js-h", real=False, boot_pin=pin)[0] == 1)
    plant("js-s4", "js", STORE4S)
    rc_, o_ = quiet(do_precheck, jl, "jf-1", "blob-1", "js-s4", real=False, boot_pin=pin)
    case("precheck PASS on X307's three plus one server sign-in session record (RECORDS 4, names sha recorded, no name printed)",
         rc_ == 0 and "PRECHECK: PASS" in o_ and "plus 1 server sign-in session record(s)" in o_ and "STORE BEFORE RECORDS-NAMES-SHA " + "5" * 64 in o_
         and (load_rec(jl, "pre") or {}).get("store_names_sha") == "5" * 64)
    for i, (nm, txt) in enumerate((
            ("a foreign prefix (RECORDS 4, universalprint/auto-release/)", STORE3.replace("RECORDS 3", "RECORDS 4") + "RECORD-NAME <another name, not printed> PREFIX universalprint/auto-release/\n"),
            ("a name of no known prefix (RECORDS 4, other)", STORE3.replace("RECORDS 3", "RECORDS 4") + "RECORD-NAME <another name, not printed> PREFIX other\n"),
            ("a sessions/ name not of the id shape", STORE3.replace("RECORDS 3", "RECORDS 4") + "RECORD-NAME sessions/<32 hex, not printed> ID-SHAPE no\n"),
            ("two session records (RECORDS 5)", STORE3.replace("RECORDS 3", "RECORDS 5") + SESS + SESS),
            ("a session record in place of entra/client-secret (RECORDS 3)", STORE3.replace("RECORD-NAME entra/client-secret\n", SESS)),
            ("RECORDS 4 with three name lines", STORE3.replace("RECORDS 3", "RECORDS 4")),
            ("no RECORDS-NAMES-SHA line", STORE4S.replace("RECORDS-NAMES-SHA " + "5" * 64 + "\n", "")),
            ("a name line showing 32 hex", STORE3.replace("RECORDS 3", "RECORDS 4") + "RECORD-NAME sessions/" + "ab" * 16 + "\n"))):
        plant("js-sf%d" % i, "js", txt)
        rc_, o_ = quiet(do_precheck, jl, "jf-1", "blob-1", "js-sf%d" % i, real=False, boot_pin=pin)
        case("control: precheck FAILs on " + nm, rc_ == 1 and "PRECHECK: FAIL" in o_ and "ab" * 16 not in o_)
    case("precheck PASS again (the last precheck is the one on record)", quiet(do_precheck, jl, "jf-1", "blob-1", "js-1", real=False, boot_pin=pin)[0] == 0)
    inp = load_inputs(jl)
    NEWK = new_values(inp)
    AFTER_ENV = sum([["KEYN %s 1" % k, "KEY %s=%s" % (k, NEWK[k])] for k in KEYS], [])
    UPD_OK = "UPD-OK\n" + "\n".join(["BOOT-ID boot-1", "BOOT-SHA " + pin, "BOOT-MODE 700 root", "ENV-MODE 600 root", "CMP-MODE 644 root"] + AFTER_ENV +
                                    ["ENV-LINES 14", "ENV-REST-SHA " + "e" * 64, "BACKUP total 4",
                                     "BACKUP -rw------- 1 0 0 911 Dec  5 15:36 boot.env"]) + "\n" + CMP0
    upd_cases = [
        ("the three new image keys, SUITE_SECRET_NAMES unchanged, the rest unchanged, one 0600 backup", UPD_OK, 0),
        ("an UPD-FAIL line", "UPD-FAIL step 1: SUITE_IMAGE_BLOB is not its before value\n", 1),
        ("a fifth key written (the rest of the env changed)", UPD_OK.replace("ENV-REST-SHA " + "e" * 64, "ENV-REST-SHA " + "d" * 64), 1),
        ("the line count changed", UPD_OK.replace("ENV-LINES 14", "ENV-LINES 15"), 1),
        ("an image key left at X440's value", UPD_OK.replace("KEY SUITE_SERVER_IMAGE=" + inp["image"], "KEY SUITE_SERVER_IMAGE=" + OLD["SUITE_SERVER_IMAGE"]), 1),
        ("SUITE_SECRET_NAMES changed (entra-client-secret dropped)", UPD_OK.replace("KEY SUITE_SECRET_NAMES=" + NEW_SECRET_NAMES, "KEY SUITE_SECRET_NAMES=" + X232_NAMES), 1),
        ("a key on two lines", UPD_OK.replace("KEYN SUITE_IMAGE_SHA256 1", "KEYN SUITE_IMAGE_SHA256 2"), 1),
        ("the boot script not BOOT_PIN after", UPD_OK.replace("BOOT-SHA " + pin, "BOOT-SHA " + "c" * 64), 1),
        ("the env's mode 644", UPD_OK.replace("ENV-MODE 600 root", "ENV-MODE 644 root"), 1),
        ("the backup's mode 0644", UPD_OK.replace("BACKUP -rw------- 1", "BACKUP -rw-r--r-- 1"), 1),
        ("two backups", UPD_OK.replace("CMP-PARSE yes", "BACKUP -rw------- 1 0 0 10607 Dec  5 15:36 compose.json\nCMP-PARSE yes"), 1),
        ("compose.json changed during upd", UPD_OK.replace("CMP-RAW-SHA " + "1" * 64, "CMP-RAW-SHA " + "3" * 64), 1),
    ]
    if LAB:  # B3050B: the switch ON: upd's answer carries the compose part (UPD-LAB, the compose backup, 18 members)
        UPD_OK = (UPD_OK.replace("BACKUP -rw------- 1 0 0 911 Dec  5 15:36 boot.env", "BACKUP -rw------- 1 0 0 911 Dec  5 15:36 boot.env\nBACKUP -rw------- 1 0 0 10607 Dec  5 15:36 compose.json")
                  .replace("CMP-RAW-SHA " + "1" * 64, "CMP-RAW-SHA " + "3" * 64).replace("CMP-ENV-N 17", "CMP-ENV-N %d" % (ENV_N + len(MEMBERS)))
                  .replace("CMP-BACKUP none", "CMP-BACKUP-RAW-SHA " + "1" * 64 + "\nCMP-BACKUP-CANON " + "5" * 64 + "\nCMP-BACKUP-PANEL 1")
                  .replace("UPD-OK\n", "".join("UPD-LAB %s=%s added\n" % m_ for m_ in MEMBERS) + "UPD-OK\n", 1))
        upd_cases = [
            ("the three new image keys and the one compose member, SUITE_SECRET_NAMES unchanged, the rest unchanged, two 0600 backups", UPD_OK, 0),
            ("an UPD-FAIL line", "UPD-FAIL step 4: Suite__UniversalPrint__LabHeldJobs already exists (refused)\n", 1),
            ("a fifth key written (the rest of the env changed)", UPD_OK.replace("ENV-REST-SHA " + "e" * 64, "ENV-REST-SHA " + "d" * 64), 1),
            ("the line count changed", UPD_OK.replace("ENV-LINES 14", "ENV-LINES 15"), 1),
            ("an image key left at X440's value", UPD_OK.replace("KEY SUITE_SERVER_IMAGE=" + inp["image"], "KEY SUITE_SERVER_IMAGE=" + OLD["SUITE_SERVER_IMAGE"]), 1),
            ("SUITE_SECRET_NAMES changed (entra-client-secret dropped)", UPD_OK.replace("KEY SUITE_SECRET_NAMES=" + NEW_SECRET_NAMES, "KEY SUITE_SECRET_NAMES=" + X232_NAMES), 1),
            ("the boot script not BOOT_PIN after", UPD_OK.replace("BOOT-SHA " + pin, "BOOT-SHA " + "c" * 64), 1),
            ("the boot env backup's mode 0644", UPD_OK.replace("BACKUP -rw------- 1 0 0 911", "BACKUP -rw-r--r-- 1 0 0 911"), 1),
            ("the compose backup's mode 0644", UPD_OK.replace("BACKUP -rw------- 1 0 0 10607", "BACKUP -rw-r--r-- 1 0 0 10607"), 1),
            ("no compose backup (boot.env only)", UPD_OK.replace("\nBACKUP -rw------- 1 0 0 10607 Dec  5 15:36 compose.json", ""), 1),
            ("no UPD-LAB line", UPD_OK.replace("UPD-LAB %s=%s added\n" % (LAB_KEY, LAB_VALUE), ""), 1),
            ("the member's value other than on", UPD_OK.replace("UPD-LAB %s=%s added" % (LAB_KEY, LAB_VALUE), "UPD-LAB %s=yes added" % LAB_KEY), 1),
            ("the compose backup not the file jf read", UPD_OK.replace("CMP-BACKUP-RAW-SHA " + "1" * 64, "CMP-BACKUP-RAW-SHA " + "4" * 64), 1),
            ("compose.json unchanged (the member not added)", UPD_OK.replace("CMP-RAW-SHA " + "3" * 64, "CMP-RAW-SHA " + "1" * 64), 1),
            ("one member short after", UPD_OK.replace("CMP-ENV-N %d" % (ENV_N + len(MEMBERS)), "CMP-ENV-N %d" % (ENV_N + len(MEMBERS) - 1)), 1),
            ("one member more after", UPD_OK.replace("CMP-ENV-N %d" % (ENV_N + len(MEMBERS)), "CMP-ENV-N %d" % (ENV_N + len(MEMBERS) + 1)), 1),
            ("an extra UPD-LAB line", UPD_OK.replace("UPD-OK\n", "UPD-LAB Suite__Other=on added\nUPD-OK\n", 1), 1),
            ("the panel key hash gone", UPD_OK.replace("CMP-KEY Suite__Devices__0__PanelKeySha256 " + PANEL_HASH, "CMP-KEY Suite__Devices__0__PanelKeySha256 absent"), 1),
        ] + ([("no UPD-LAB line for the card tap agent id", UPD_OK.replace("UPD-LAB %s=%s added\n" % (TAP_AGENT_KEY, TAP_AGENT), ""), 1),
              ("the card tap switch's value other than on", UPD_OK.replace("UPD-LAB %s=on added" % TAP_KEY, "UPD-LAB %s=yes added" % TAP_KEY), 1),
              ("an UPD-FAIL line for the response key", "UPD-FAIL step 1: card tap ON: the store does not hold exactly one oxpd1/security-response-key record\n", 1)] if TAP else [])
    for i, (nm, txt, want) in enumerate(upd_cases):
        plant("upd-a%d" % i, "upd", txt)
        rc_, o_ = quiet(do_updcheck, jl, "upd-a%d" % i, real=False, boot_pin=pin)
        case(("updcheck PASS on " if want == 0 else "control: updcheck FAILs on ") + nm,
             rc_ == want and (("UPD: PASS" in o_) if want == 0 else ("UPD: FAIL" in o_)))
    plant("upd-ok", "upd", UPD_OK)
    quiet(do_updcheck, jl, "upd-ok", real=False, boot_pin=pin)
    case("control: storecheck refuses before the restart is in the ledger (exit 4)", quiet(do_storecheck, jl, "js-1", "js-1", real=False)[0] == 4)
    JPB = ("JP /panel/entry rc 0 | http 200 | type text/html; charset=utf-8 | size 1232 | text yes\nJP /panel/apps rc 0 | http 403 | type text/html; charset=utf-8 | size 609 | text yes\n"
           "JP /oxpd1/signin rc 0 | http 302 | type  | size 0 | text no (0)\nJP post:/panel/entry rc 0 | http 400 | type text/html; charset=utf-8 | size 609 | text yes\n"
           "JP post:/panel/entry/phone rc 0 | http 400 | type text/html; charset=utf-8 | size 609 | text yes\n"
           "JP /panel/hub/phone/state rc 0 | http 200 | type image/png | size 67 | text no (0)\n")
    for i_, (nm_, txt_) in enumerate((("the state route 404 before (seat X440's image serves it)", JPB.replace("state rc 0 | http 200 | type image/png | size 67", "state rc 0 | http 404 | type  | size 0")),
                                     ("the state route 200 of another size before", JPB.replace("state rc 0 | http 200 | type image/png | size 67", "state rc 0 | http 200 | type image/png | size 390")),
                                     ("the state route 200 text/html before", JPB.replace("state rc 0 | http 200 | type image/png | size 67", "state rc 0 | http 200 | type text/html; charset=utf-8 | size 67")),
                                     ("the state route line missing", JPB.split("JP /panel/hub/phone/state")[0]),
                                     ("the state route rc 7", JPB.replace("state rc 0 | http 200", "state rc 7 | http 000")),
                                     ("the phone entry 404 (absent)", JPB.replace("phone rc 0 | http 400 | type text/html; charset=utf-8 | size 609 | text yes", "phone rc 0 | http 404 | type  | size 0 | text no (0)")),
                                     ("the phone entry 400 without the text (a route answers)", JPB.replace("phone rc 0 | http 400 | type text/html; charset=utf-8 | size 609 | text yes", "phone rc 0 | http 400 | type text/html; charset=utf-8 | size 300 | text no (0)")),
                                     ("the phone entry line missing", JPB.split("JP post:/panel/entry/phone")[0]),
                                     ("the phone entry rc 7", JPB.replace("phone rc 0 | http 400", "phone rc 7 | http 000")),
                                     ("the existing entry 303", JPB.replace("JP post:/panel/entry rc 0 | http 400", "JP post:/panel/entry rc 0 | http 303")),
                                     ("the existing entry without the text", JPB.replace("size 609 | text yes\nJP post:/panel/entry/phone", "size 609 | text no (0)\nJP post:/panel/entry/phone")),
                                     ("the existing entry line missing", JPB.replace("JP post:/panel/entry rc 0 | http 400 | type text/html; charset=utf-8 | size 609 | text yes\n", "")),
                                     ("the phone entry line missing (the state line kept)", JPB.replace("JP post:/panel/entry/phone rc 0 | http 400 | type text/html; charset=utf-8 | size 609 | text yes\n", "")))):
        plant("jp-bf%d" % i_, "jp", txt_)
        rc_, o_ = quiet(do_pagecheck, jl, "jp-bf%d" % i_, real=False)
        case("control: pagecheck before FAILs on " + nm_, rc_ == 1 and "PAGES-BEFORE: FAIL" in o_)
    plant("jp-b", "jp", JPB)
    rc_, o_ = quiet(do_pagecheck, jl, "jp-b", real=False)
    case("pagecheck before any write: PASS when the phone entry and the existing entry each answer 400 SignInAgain", rc_ == 0 and "PAGES-BEFORE: PASS" in o_)
    ledger("up-img")
    case("control: pagecheck refuses a before read once a write is in the ledger (exit 4)", quiet(do_pagecheck, jl, "jp-b", real=False)[0] == 4)
    plain("up-img", "up-img", "{}")
    plain("restart", "restart", "{}")
    ledger("up-img", "upd", "restart")
    case("control: precheck refuses once a write is in the ledger (exit 4)", quiet(do_precheck, jl, "jf-1", "blob-1", "js-1", real=False, boot_pin=pin)[0] == 4)
    # bootcheck
    J_DONE = ("BOOT-ID boot-2\ndatasec-suite-boot: env: ok every key present\ndatasec-suite-boot: secrets: ok 6 staged\n"
              "datasec-suite-boot: image: ok loaded " + NEW_BLOB + "\ndatasec-suite-boot: azbridge: ok installed and enabled\n"
              "datasec-suite-boot: containers: ok compose up\ndatasec-suite-boot: boot: ok done\n")
    plant("j1-f", "j1", "BOOT-ID boot-2\ndatasec-suite-boot: env: ok every key present\n"
          "datasec-suite-boot: secrets: failed entra-client-secret not readable after 30 tries (HTTP 403)\n")
    rc_, o_ = quiet(do_bootcheck, jl, "j1-f", real=False)
    case("control: bootcheck FAILED (exit 1) on a secrets failure (the vault read of entra-client-secret refused): a STOP, never a second restart",
         rc_ == 1 and "BOOT: FAILED (datasec-suite-boot: secrets: failed" in o_ and "never a second restart" in o_)
    plant("j1-s", "j1", J_DONE.replace("BOOT-ID boot-2", "BOOT-ID boot-1"))
    case("control: bootcheck FAILED on the boot id read before the restart", quiet(do_bootcheck, jl, "j1-s", real=False)[0] == 1)
    plant("j1-y", "j1", "BOOT-ID boot-2\ndatasec-suite-boot: secrets: ok 6 staged\n")
    case("bootcheck NOT YET (exit 2) with no `boot: ok done` and no `failed`", quiet(do_bootcheck, jl, "j1-y", real=False)[0] == 2)
    case("control: svccheck refuses before BOOT: DONE (exit 4)", quiet(do_svccheck, jl, "j1-y", "j1-y", "j1-y", real=False)[0] == 4)
    plant("j1-d", "j1", J_DONE)
    rc_, o_ = quiet(do_bootcheck, jl, "j1-d", real=False)
    case("bootcheck DONE, the secrets line printed beside its PREDICTED value", rc_ == 0 and "secrets `secrets: ok 6 staged` (PREDICTED `secrets: ok 6 staged`" in o_)
    # keepcheck and the way back's rule
    JF_AFTER = UPD_OK.split("UPD-OK\n", 1)[1].replace("BOOT-ID boot-1", "BOOT-ID boot-2")
    keep_cases = [
        ("every setting kept", JF_AFTER, 0),
        ("the old boot id", JF_AFTER.replace("boot-2", "boot-1"), 1),
        ("compose.json's bytes changed", JF_AFTER.replace("CMP-RAW-SHA " + ("3" if LAB else "1") * 64, "CMP-RAW-SHA " + "4" * 64), 1),
        ("the panel key hash gone", JF_AFTER.replace(PANEL_HASH, "absent"), 1),
        ("another line of the boot env changed", JF_AFTER.replace("ENV-REST-SHA " + "e" * 64, "ENV-REST-SHA " + "d" * 64), 1),
        ("the secret list changed", JF_AFTER.replace("KEY SUITE_SECRET_NAMES=" + NEW_SECRET_NAMES, "KEY SUITE_SECRET_NAMES=" + X232_NAMES), 1),
        ("the old image key", JF_AFTER.replace("KEY SUITE_SERVER_IMAGE=" + inp["image"], "KEY SUITE_SERVER_IMAGE=" + OLD["SUITE_SERVER_IMAGE"]), 1),
        ("the boot script changed", JF_AFTER.replace("BOOT-SHA " + pin, "BOOT-SHA " + "c" * 64), 1),
        ("the env's mode 644", JF_AFTER.replace("ENV-MODE 600 root", "ENV-MODE 644 root"), 1),
    ] + ([("compose.json back at the file before upd (the member gone)", JF_AFTER.replace("CMP-RAW-SHA " + "3" * 64, "CMP-RAW-SHA " + "1" * 64), 1)] if LAB else [])
    for i, (nm, txt, want) in enumerate(keep_cases):
        plant("jf-k%d" % i, "jf", txt)
        rc_, o_ = quiet(do_keepcheck, jl, "jf-k%d" % i, real=False, boot_pin=pin)
        case(("keepcheck PASS on " if want == 0 else "control: keepcheck FAILs on ") + nm, rc_ == want and ("KEEP: PASS" if want == 0 else "KEEP: FAIL") in o_)
    case("the way back is open once a judge after the restart FAILED", quiet(order_ok, "back", jl, inp)[0][0] is True)
    quiet(do_keepcheck, jl, "jf-k0", real=False, boot_pin=pin)
    case("control: the way back is shut when no judge FAILED", quiet(order_ok, "back", jl, inp)[0][0] is False)
    bp_, rp_ = os.path.join(jl, "judged", "boot.json"), os.path.join(jl, "logs", "restart.rc")
    mt_ = os.path.getmtime(rp_)
    os.replace(bp_, bp_ + ".aside")
    os.utime(rp_, (time.time() - 1100, time.time() - 1100))
    case("control: the way back is shut 1100 s after a restart with no boot judged", quiet(order_ok, "back", jl, inp)[0][0] is False)
    os.utime(rp_, (time.time() - 1300, time.time() - 1300))
    case("the way back is open 1300 s after a restart whose boot never read DONE", quiet(order_ok, "back", jl, inp)[0][0] is True)
    os.utime(rp_, (mt_, mt_))
    os.replace(bp_ + ".aside", bp_)
    plain("restart-back", "restart-back", "{}")
    ledger("up-img", "upd", "restart", "back", "restart-back")
    JFB = JF_OK.replace("BOOT-ID boot-1", "BOOT-ID boot-3")
    J5B = "CTR datasec-suite-server-1 running %s\nCTR datasec-suite-db-1 running %s\n" % (OLD["SUITE_SERVER_IMAGE"], POSTGRES_IMAGE)
    JHB = "HEALTH-RC 0\nHEALTH-BODY ok\n"
    for i, (nm, f_, c_, h_, want) in enumerate((
            ("seat X440's image running, health ok, the settings unchanged", JFB, J5B, JHB, 0),
            ("the new image still running", JFB, J5B.replace(OLD["SUITE_SERVER_IMAGE"], NEW_IMAGE), JHB, 1),
            ("the server exited", JFB, J5B.replace("server-1 running", "server-1 exited"), JHB, 1),
            ("the database exited", JFB, J5B.replace("db-1 running", "db-1 exited"), JHB, 1),
            ("health not ok", JFB, J5B, JHB.replace("BODY ok", "BODY 503"), 1),
            ("no health answer", JFB, J5B, "HEALTH-RC 7\nHEALTH-BODY \n", 1),
            ("the boot env still on the new image", JF_AFTER.replace("boot-2", "boot-3"), J5B, JHB, 1),
            ("compose.json's bytes changed", JFB.replace("CMP-RAW-SHA " + "1" * 64, "CMP-RAW-SHA " + "3" * 64), J5B, JHB, 1))):
        for l_, e_, x_ in (("jf-w%d", "jf", f_), ("j5-w%d", "j5", c_), ("jh-w%d", "jh", h_)):
            plant(l_ % i, e_, x_)
        rc_, o_ = quiet(do_backcheck, jl, "jf-w%d" % i, "j5-w%d" % i, "jh-w%d" % i, real=False, boot_pin=pin)
        case(("backcheck PASS on " if want == 0 else "control: backcheck FAILs on ") + nm, rc_ == want and ("BACK: PASS" if want == 0 else "BACK: FAIL") in o_)
    ledger("up-img", "upd", "restart")
    # svccheck (after the restart and BOOT: DONE): the server of the stamped main and the database running, health ok, azbridge fresh
    img = inp["image"]
    J5 = "CTR datasec-suite-server-1 running %s\nCTR datasec-suite-db-1 running %s\n" % (img, POSTGRES_IMAGE)
    JH = "HEALTH-RC 0\nHEALTH-BODY ok\n"
    JZ = "AZB-ACTIVE active\nAZB-PID 4712\nAZB-STARTED AZB-T2201\nAZB-STARTED-EPOCH 2201\nCONF-EPOCH 2200\n"
    svc_cases = [
        ("the server of %s and the database running, health ok, azbridge started after its configuration" % NEW_IMAGE, J5, JH, JZ, 0),
        ("X440's server image running (the restart did not take the new image)", J5.replace(img, OLD["SUITE_SERVER_IMAGE"]), JH, JZ, 1),
        ("the server exited", J5.replace("server-1 running", "server-1 exited"), JH, JZ, 1),
        ("health not ok", J5, JH.replace("HEALTH-BODY ok", "HEALTH-BODY 503"), JZ, 1),
        ("azbridge started before its configuration", J5, JH, JZ.replace("CONF-EPOCH 2200", "CONF-EPOCH 2300"), 1),
    ]
    for i, (nm, a5, ah, az_, want) in enumerate(svc_cases):
        plant("j5-a%d" % i, "j5", a5)
        plant("jh-a%d" % i, "jh", ah)
        plant("jz-a%d" % i, "jz", az_)
        rc_, o_ = quiet(do_svccheck, jl, "j5-a%d" % i, "jh-a%d" % i, "jz-a%d" % i, real=False)
        case(("svccheck PASS on " if want == 0 else "control: svccheck FAILs on ") + nm,
             rc_ == want and ((("SERVICES: PASS (server " + NEW_IMAGE) in o_) if want == 0 else ("SERVICES: FAIL" in o_)))
    ip_ = os.path.join(jl, "inputs.json")
    i0_ = open(ip_).read()
    open(ip_, "w").write(i0_.replace('"' + img + '"', '"datasec-suite-server:2e356dc0c457"'))
    plant("j5-o", "j5", J5.replace(img, "datasec-suite-server:2e356dc0c457"))
    rc_, o_ = quiet(do_svccheck, jl, "j5-o", "jh-a0", "jz-a0", real=False)
    open(ip_, "w").write(i0_)
    case("control: svccheck FAILs when prep's image is not %s (even with that other image running)" % NEW_IMAGE,
         rc_ == 1 and "prep's image is datasec-suite-server:2e356dc0c457, not " + NEW_IMAGE in o_)
    case("control: svccheck refuses a read from before the restart (exit 4)", quiet(do_svccheck, jl, "jf-1", "jh-a0", "jz-a0", real=False)[0] == 4)
    plant("j5-ok", "j5", J5)
    plant("jh-ok", "jh", JH)
    plant("jz-ok", "jz", JZ)
    case("svccheck PASS again (the record pagecheck needs)", quiet(do_svccheck, jl, "j5-ok", "jh-ok", "jz-ok", real=False)[0] == 0)
    store_cases = [
        ("X307's three records kept", STORE3, 0),
        ("a record lost (RECORDS 2)", STORE2, 1),
        ("a name added (RECORDS 4)", STORE3.replace("RECORDS 3", "RECORDS 4") + "RECORD-NAME <another name, not printed>\n", 1),
        ("a record swapped for another name", "RECORDS 3\nRECORD-NAME oxpd1/admin/m577\n" + H2 + "\nRECORD-NAME <another name, not printed>\n", 1),
        ("the callback hash no longer matching the device entry", STORE3.replace("MATCH yes", "MATCH no"), 1),
        ("RECORDS absent", "RECORDS absent\n", 1),
        ("an unreadable record", "RECORDS 3\nRECORD-NAME entra/client-secret\nRECORD-NAME <unreadable>\n" + H2 + "\n", 1),
        ("RECORDS 3 with two name lines", "RECORDS 3\nRECORD-NAME oxpd1/admin/m577\nRECORD-NAME entra/client-secret\n", 1),
        ("no answer at all", "", 1),
        ("the same names with other bytes", STORE3.replace("8" * 64, "9" * 64), 1),
        ("no RECORDS-SHA line", STORE3.replace("RECORDS-SHA " + "8" * 64 + "\n", ""), 1),
        ("a server sign-in session record added across the deploy (3 -> 4)", STORE4S, 1),
        ("the same count and bytes with another set of names (RECORDS-NAMES-SHA differs)", STORE3.replace("6" * 64, "7" * 64), 1),
        ("no RECORDS-NAMES-SHA line", STORE3.replace("RECORDS-NAMES-SHA " + "6" * 64 + "\n", ""), 1),
    ]
    for i, (nm, txt, want) in enumerate(store_cases):
        plant("js-a%d" % i, "js", txt)
        rc_, o_ = quiet(do_storecheck, jl, "js-1", "js-a%d" % i, real=False)
        case(("storecheck PASS on " if want == 0 else "control: storecheck FAILs on ") + nm,
             rc_ == want and (("STORE: PASS" in o_) if want == 0 else ("STORE: FAIL" in o_)))
    plant("js-c", "js", STORE3)
    case("control: storecheck refuses a before read that is not the precheck's (exit 4)", quiet(do_storecheck, jl, "js-c", "js-c", real=False)[0] == 4)
    case("control: storecheck refuses an EARLIER js read the precheck did not PASS on (exit 4, not a judgement)",
         quiet(do_storecheck, jl, "js-a", "js-a0", real=False)[0] == 4)
    case("control: storecheck refuses an after read from before the restart (exit 4)", quiet(do_storecheck, jl, "js-1", "js-1", real=False)[0] == 4)
    sz = inp["imgbytes"]
    for i, (nm, rows, want) in enumerate((
            ("the new blob at prep's bytes, X237's still listed", [{"n": NEW_BLOB, "s": sz}, {"n": OLD["SUITE_IMAGE_BLOB"], "s": OLD_BYTES}], 0),
            ("the new blob at other bytes", [{"n": NEW_BLOB, "s": sz + 1}, {"n": OLD["SUITE_IMAGE_BLOB"], "s": OLD_BYTES}], 1),
            ("X440's blob (the way back) gone", [{"n": NEW_BLOB, "s": sz}], 1),
            ("the new blob absent", [{"n": OLD["SUITE_IMAGE_BLOB"], "s": OLD_BYTES}], 1))):
        plain("blob-a%d" % i, "blob-list", json.dumps(rows))
        rc_, o_ = quiet(do_blobcheck, jl, "blob-a%d" % i, real=False)
        case(("blobcheck PASS on " if want == 0 else "control: blobcheck FAILs on ") + nm, rc_ == want and (("BLOB: PASS" in o_) if want == 0 else ("BLOB: FAIL" in o_)))
    case("control: blobcheck refuses a blob-list read before the upload (exit 4)", quiet(do_blobcheck, jl, "blob-1", real=False)[0] == 4)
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
    plant("j5-x", "j5", J5.replace(img, OLD["SUITE_SERVER_IMAGE"]))
    quiet(do_svccheck, jl, "j5-x", "jh-ok", "jz-ok", real=False)
    plant("jp-x", "jp", jp(G200, G302, LOK))
    rc_, o_ = quiet(do_pagecheck, jl, "jp-x", real=False)
    case("control: pagecheck FAILs on the PASS shapes when svccheck has not PASSed on %s (the image the pages are judged on)" % NEW_IMAGE,
         rc_ == 1 and "svccheck has not PASSed on the server image " + NEW_IMAGE in o_)
    # the fake az of this build, and the refusals of the real az and of a fake of another build
    fk = os.path.join(root, "fakebin")
    rc_, o_ = quiet(do_fakeaz, fk)
    case("fakeaz writes the fake and its %d VM shims, printing each hash and the tool's" % len(SHIMS),
         rc_ == 0 and os.access(os.path.join(fk, "az"), os.X_OK) and o_.count("FAKE-SHIM ") == len(SHIMS) and "FAKE-BUILD tool vm3135.py sha256 " in o_)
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
    case("the fake of this build models seat X440's after state (compose.json of 17 members, the boot env, the blob, the 3-record store, the x307 backups) and a 302 Location with a query",
         "Suite__Devices__0__AdminPasswordSecret" in FAKE_AZ and "Suite__Entra__ClientId" in FAKE_AZ and "suite-images-3a52f970d0bb.tar" in FAKE_AZ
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


def do_dry_run(base, mac):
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
            args[args.index("@SCRIPT@")] = "<the back template sha256 %s... : /var/lib/datasec-suite/backups/x465/boot.env%s put back>" % (PINS[BACK_PIN][:12], " and compose.json" if LAB else "")
        print("DRY-RUN 8 %-10s az account show --output json   (identity check before the call)" % (entry + "-id"))
        print("DRY-RUN 8 %-10s az %s   [WRITE, once, WAY BACK ONLY: on the kit's Step 8 condition]" % (entry, " ".join(args)))
        k += 2
    print("DRY-RUN: the plan above plus %d way-back az commands (2 writes, conditional); nothing sent, no az called" % k)
    return 0


def main(a):
    if len(a) == 3 and a[0] == "--dry-run":
        return do_dry_run(a[1], a[2])
    if a == ["--selftest"]:
        return selftest()
    if a == ["list"]:
        return do_list()
    if len(a) == 3 and a[0] == "plan":
        return do_plan(a[1], a[2])
    if len(a) == 2 and a[0] == "fakeaz":
        return do_fakeaz(a[1])
    if len(a) == 4 and a[0] == "dryrun" and a[2] in ("fire", "refuse"):
        return dryrun(a[1], a[2], a[3])
    one = {"gate": do_gate, "ids": do_ids, "login": do_login, "result": do_result}
    if len(a) == 2 and a[0] in one:
        return one[a[0]](a[1])
    if len(a) == 4 and a[0] == "prep":
        return do_prep(a[1], a[2], a[3])
    if len(a) == 5 and a[0] == "run":
        return do_run(a[1], a[2], a[3], a[4])
    if len(a) == 5 and a[0] == "precheck":
        return do_precheck(a[1], a[2], a[3], a[4])
    one2 = {"blobcheck": do_blobcheck, "updcheck": do_updcheck, "keepcheck": do_keepcheck, "bootcheck": do_bootcheck,
            "listencheck": do_listencheck, "pagecheck": do_pagecheck}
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

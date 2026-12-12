#!/usr/bin/env python3
"""pc3136.py (kit B3136B, the PART C seat, cut by drafter B3136 for Tuesday s574) -- OXPd, Sunday 2026-12-13: the card
reader registration on the lab M577 and the card tap switched on, on the mock server VM, by run-command through ONE-OFF
host-network containers of the RUNNING server image, by the OXPd agent login inside resource group oxpd2-dev-rg ONLY.
NEVER RUN ON AZURE: every az line below has run only against the FAKE az of `--selftest`; no script has run on Ubuntu,
against a real docker, or against a device.

CUT FROM (each named, each read, none edited):
  * kit-tools-x465b/vm3135.py (B3135), its card tap ON mode: the store's response key checked present before the
    compose write (TAP_CHECK), the compose program that adds members to services.server.environment with a backup and a
    check program (LAB_UPD_PART), the way back from that backup (LAB_BACK_PART), and the members
    Suite__Oxpd1__CardTap=on and Suite__Oxpd1__CardTapAgentId=<id>. Changed: PART A already added
    Suite__UniversalPrint__LabHeldJobs=on, so the compose holds 18 members (vm3135: 17), the program REQUIRES that member
    "on" and adds only the TWO card tap members; the backup folder is x3136c; boot.env is never written here.
  * .tools/b2558-x233/gate/srun2558.py (B2558, seat X233, which RAN on Azure 2026-12-03, READY): the one-off container
    of the running image on the HOST network over the server container's own environment (RUN1, PYENV), the stop
    (compose stop server), STOPPED_CHECK, FWD_CHECK (the VM's loopback forwarder 127.0.0.1:7627 -> lab-to-site, seat
    X232), the hyco-site listener read, the closed-entry runner, the gate and the boundary probe.
  * dep2339.py (beside, sha256 pinned): login on a pseudo-terminal, identity_ok, save (masks), env_for, atomic_write,
    read_sp, proof_on_record, do_ids, the tenant, subscription, group and VM names.

A CLOSED entry list, agent mode only. Run-command writes, each once, in this order (ORDER):
  cs           stop the server container, then ONE one-off container: oxpd1-register-card-reader WITHOUT --execute
               (its plan and two UNDO lines; it calls no port and writes nothing)
  cx           THE EXECUTED RUN: oxpd1-register-card-reader --execute (on the M577: RegisterSecurityAgent, then
               RegisterActionAgent; in the store: the response key if none, a client secret, the device's client, the
               action token's hash), then the store's record names
  cm           THE COMPOSE WRITE: the response key checked present, compose.json backed up to backups/x3136c, the two card
               tap members added (the agent id from `agentid`, never typed)
  restart      az vm restart (the boot recreates the server from compose.json, as seat X440's and X465's restarts)
  way back:    ss (compose start server; only before cm was attempted), cb (compose.json put back from x3136c; only after
               cm was attempted), restart-back (after cb)
Reads: account-show, outside (the boundary probe, refused as required), hyco-site, jr (the REACH CHECK: the VM's
loopback forwarder, the device entry's host and port, ONE TLS handshake to 127.0.0.1:7627 and the leaf's SHA-256 against
the entry's pin; no SOAP), js (the store's record names, classes only), jc (after the restart: the members in the running
container, yes/no; the health status).
Refused by name (exit 3, nothing sent): see REFUSED below.

Usage (absolute paths; the project path holds '!', so single-quote it):
  pc3136.py --selftest | list
  pc3136.py ids|agentid|gate|login <lane>
  pc3136.py run agent <lane> <label> <entry>
  pc3136.py sitecheck <lane> <hyco-site label> up|down        SITE UP|DOWN: PASS | NOT YET (exit 2)
  pc3136.py reachcheck <lane> <jr label>                      REACH: PASS | FAIL
  pc3136.py storecheck <lane> <js label>                      STORE BEFORE: PASS | FAIL
  pc3136.py drycheck <lane> <cs label>                        DRY: PASS | FAIL
  pc3136.py execcheck <lane> <cx label>                       EXEC: PASS | FAIL
  pc3136.py memcheck <lane> <cm label>                        MEMBERS: PASS | FAIL
  pc3136.py tapcheck <lane> <jc label>                        TAP: PASS | NOT YET (exit 2) | FAIL
  pc3136.py logcheck <lane> <jl label>                        LOG: <n> record line(s), <n> action line(s), <n> unshaped
  pc3136.py result <lane>                                     the PART C line
Exit codes: az's own rc for an allowed entry; 1 a judge FAIL; 2 usage or NOT YET; 3 refused (entry, label, order,
second write); 4 bad file, pin or lane; 5 identity or boundary proof; 7 gate shut; 8 the boundary probe was NOT refused
as required; 9 token-shaped text in an answer (masked before save; a STOP).
"""
import hashlib, importlib.util, json, os, re, shutil, subprocess, sys, tempfile, time

HERE = os.path.dirname(os.path.abspath(__file__))
DEP_PATH = os.path.join(HERE, "dep2339.py")
DEP_SHA = "d6b09c23fa1fef67ad180ae355ef1367a418074d0c78b4326b1e28a4a5ad4c40"
STAMP_PATH = os.path.join(HERE, "stamp3136.json")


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

GUID_D = r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"
JWT = re.compile(r"eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}")


def die(code, msg):
    print(msg)
    sys.exit(code)


def load_stamp(path=STAMP_PATH):
    """stamp3136.json: exactly image (datasec-suite-server:<12 hex>, the image PART A's READY names), agent_file (an
    absolute path under the project's Briefs), agent_prefix (8 lower-case hex) and addressing ("2004" or "2005")."""
    try:
        d = json.load(open(path, encoding="utf-8"))
    except (OSError, ValueError):
        die(4, "REFUSED: stamp3136.json is missing or not JSON (%s)" % path)
    if not isinstance(d, dict) or sorted(d) != ["addressing", "agent_file", "agent_prefix", "image"]:
        die(4, "REFUSED: stamp3136.json must hold exactly image, agent_file, agent_prefix, addressing")
    if not re.fullmatch(r"datasec-suite-server:[0-9a-f]{12}", str(d["image"])):
        die(4, "REFUSED: stamp image is not datasec-suite-server:<12 lower-case hex>")
    if not re.fullmatch(r"[0-9a-f]{8}", str(d["agent_prefix"])):
        die(4, "REFUSED: stamp agent_prefix is not 8 lower-case hex")
    if d["addressing"] not in ("2004", "2005"):
        die(4, "REFUSED: stamp addressing is not 2004 or 2005")
    if not str(d["agent_file"]).startswith(dep.PROJECT + "/1_Project_Definition/Briefs/") or "'" in d["agent_file"]:
        die(4, "REFUSED: stamp agent_file is not a file under the project's Briefs")
    return d


STAMP = load_stamp()
IMAGE = STAMP["image"]
PROJECT = dep.PROJECT
LANE = PROJECT + "/.tools/b3136b-x500"
PANE = "Datasec/OXPd2-X500"
NEVER_BESIDE = ("Datasec/OXPd2-X440", "Datasec/OXPd2-X454", "Datasec/OXPd2-X464", "Datasec/OXPd2-X233",
                "Datasec/OXPd2-X232")
TENANT, SUB, RG, VMNAME, NS = dep.TENANT, dep.SUB, dep.RG, dep.VMNAME, dep.NS
S, G, VM = dep.S, dep.G, dep.VM
HCSITE_ID = dep.P + "Microsoft.Relay/namespaces/" + NS + "/hybridConnections/lab-to-site"
HOST = "printsuite.mock.datasec-rd.com"
TARGET = "https://" + HOST + "/oxpd1/agents/action"      # Oxpd1ActionRoute.Path; the verb refuses another host
VERB = "oxpd1-register-card-reader"
TAP_KEY, AGENT_KEY, LAB_KEY = "Suite__Oxpd1__CardTap", "Suite__Oxpd1__CardTapAgentId", "Suite__UniversalPrint__LabHeldJobs"
MEMBERS_BEFORE = 18                                      # X307's 17 plus PART A's LabHeldJobs (PREDICTED; cm refuses any other)
RESPONSE_KEY = "oxpd1/security-response-key"            # SecretStoreSecurityKeyStore (vm3135 :176, RELAYED)
VERB_PREFIXES = ("oxpd1/security-secrets/", "oxpd1/security-clients/", "oxpd1/action-tokens/")

# ---------- the run-command scripts (POSIX sh; each pinned by sha256 below; none prints a value or the serial) ----------

FILES = r"""R="${X3136_ROOT:-}"
E="$R/etc/datasec-suite/boot.env"
C="$R/etc/datasec-suite/compose.json"
M="$R/var/lib/datasec-suite"
Q="$M/server/secrets/server/records"
K="$R/run/datasec-suite/kv"
B="$M/backups/x3136c"
"""
HEAD = "set -u\numask 077\n" + FILES + "no() { printf 'PC-FAIL %s\\n' \"$1\"; exit 1; }\n"
RUNNING_CHECK = r"""[ "$(docker inspect -f '{{.State.Running}} {{.Config.Image}}' datasec-suite-server-1 2>&1)" = 'true @IMAGE@' ] || no 'the server container is not running the stamped image'
"""
STOPPED_CHECK = r"""[ "$(docker inspect -f '{{.State.Running}}' datasec-suite-server-1 2>&1)" = 'false' ] || no 'the server container is not stopped (the store is one process at a time)'
"""
FWD_CHECK = r"""[ "$(ss -H -ltn 'sport = :7627' 2>&1 | grep -c '127.0.0.1:7627')" = 1 ] || no 'nothing listens on 127.0.0.1:7627 (the VM end of lab-to-site)'
"""
STOP = r"""T="$(docker compose --project-name datasec-suite --env-file "$E" -f "$C" stop server 2>&1)" || no "compose stop server: $(printf '%s' "$T" | tail -n 1)"
"""
PYENV = r"""import json, sys
env = json.load(sys.stdin)
keep = [e for e in env if e.split("=", 1)[0].startswith(("Suite__", "Secrets__")) and "\n" not in e]
sys.stdout.write("".join(e + "\n" for e in keep))
"""
PYMASK = r"""import sys
s = sys.argv[1]
t = sys.stdin.read()
if s:
    t = t.replace(s, "<the serial>")
sys.stdout.write("".join("VERB-OUT " + l + "\n" for l in t.splitlines()[:12]))
"""
RUN1 = r"""U="$(grep '^SUITE_APP_UID=' "$E" | cut -d = -f 2)"
case "$U" in '' | *[!0-9]*) no 'SUITE_APP_UID is not a number' ;; esac
mkdir -p "$R/run/x3136" && chmod 0700 "$R/run/x3136" || no 'mkdir /run/x3136'
F="$(mktemp "$R/run/x3136/env.XXXXXX")" || no 'mktemp'
docker inspect -f '{{json .Config.Env}}' datasec-suite-server-1 | python3 -I -c '@PYENV@' > "$F" || no 'the env file'
[ "$(grep -c '^Suite__Devices__0__Serial=' "$F")" = 1 ] || no 'the env file holds no one device entry'
[ "$(grep -c '^Suite__Devices__1__' "$F")" = 0 ] || no 'the env file holds a second device entry'
grep -q -x -F 'Suite__HostName=@HOST@' "$F" || no 'the env file does not hold the pinned host name'
S="$(grep '^Suite__Devices__0__Serial=' "$F" | cut -d = -f 2)"
run1() { docker run --rm --pull never --network host --read-only --user "$U" --env-file "$F" -v "$K:/run/secrets/suite:ro" -v "$M/server:/var/lib/datasec-suite/server" '@IMAGE@' "$@"; }
show() { printf 'VERB-RC %s\n' "$1"; printf '%s\n' "$2" | python3 -I -c '@PYMASK@' "$S"; }
"""
JS_BODY = r"""python3 -I -c '
import json, os, sys
q = sys.argv[1]
fixed = ("entra/client-secret", "oxpd1/admin/m577", "oxpd1/security-response-key")
pre = ("oxpd1/callback-hashes/", "oxpd1/security-secrets/", "oxpd1/security-clients/", "oxpd1/action-tokens/", "sessions/")
if not os.path.isdir(q):
    print("RECORDS absent")
    sys.exit(0)
files = sorted(f for f in os.listdir(q) if f.endswith(".record"))
print("RECORDS %d" % len(files))
for f in files:
    try:
        n = json.load(open(os.path.join(q, f)))["name"]
    except Exception:
        print("RECORD-NAME <unreadable>")
        continue
    if n in fixed:
        print("RECORD-NAME " + n)
        continue
    p = [x for x in pre if n.startswith(x)]
    print("RECORD-NAME " + (p[0] + "<not printed>" if p else "<another name, not printed>"))
' "$Q"
"""
S_JS = "# x3136 js (read: the server store's record NAMES, classes only)\n" + HEAD + JS_BODY
S_JR = ("# x3136 jr (read: THE REACH CHECK: the VM end of lab-to-site, the device entry's host and port, ONE TLS handshake to 127.0.0.1:7627 and the leaf's SHA-256 against the entry's pin; no SOAP, nothing written)\n"
        + HEAD + RUNNING_CHECK + r"""printf 'REACH-LISTEN %s\n' "$(ss -H -ltn 'sport = :7627' 2>&1 | grep -c '127.0.0.1:7627')"
docker inspect -f '{{json .Config.Env}}' datasec-suite-server-1 | python3 -I -c '
import hashlib, json, socket, ssl, sys
env = dict(e.split("=", 1) for e in json.load(sys.stdin) if "=" in e)
host = env.get("Suite__Devices__0__Host", "")
port = env.get("Suite__Devices__0__SoapPort", "") or "7627"
pin = env.get("Suite__Devices__0__CertificateSha256", "").lower()
print("REACH-HOST-LOOPBACK %s" % ("yes" if host == "127.0.0.1" else "no"))
print("REACH-PORT-7627 %s" % ("yes" if port == "7627" else "no"))
ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
try:
    with socket.create_connection(("127.0.0.1", 7627), timeout=20) as s:
        with ctx.wrap_socket(s) as t:
            der = t.getpeercert(binary_form=True)
    print("REACH-TLS yes")
    print("REACH-PIN-MATCH %s" % ("yes" if pin and hashlib.sha256(der).hexdigest() == pin else "no"))
except Exception as x:
    print("REACH-TLS no %s" % type(x).__name__)
    print("REACH-PIN-MATCH no")
'
""")
T_CS = ("# x3136 cs (stop the server container, then ONE one-off container: " + VERB + " WITHOUT --execute: its plan and two UNDO lines; no port called, nothing written)\n"
        + HEAD + RUNNING_CHECK + FWD_CHECK + STOP + STOPPED_CHECK + "printf 'SERVER-STOPPED yes\\n'\n" + RUN1
        + "O=\"$(run1 " + VERB + " --serial \"$S\" --action-target '@TARGET@' --addressing '@ADDR@' 2>&1)\"\nshow \"$?\" \"$O\"\n")
T_CX = ("# x3136 cx (THE EXECUTED RUN: ONE one-off container, " + VERB + " --execute: on the M577 RegisterSecurityAgent then RegisterActionAgent; four store record classes; then the store's names)\n"
        + HEAD + STOPPED_CHECK + FWD_CHECK + RUN1
        + "O=\"$(run1 " + VERB + " --serial \"$S\" --action-target '@TARGET@' --addressing '@ADDR@' --execute 2>&1)\"\nshow \"$?\" \"$O\"\n" + JS_BODY)
# cut of vm3135.py TAP_CHECK (store names only, never a value)
KEY_CHECK = r"""python3 -I -c '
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
' "$Q" || no 'step 1: the store does not hold exactly one oxpd1/security-response-key record (the host would refuse its build by Suite:Oxpd1:CardTap)'
"""
# cut of vm3135.py LAB_UPD_PART (x465 -> x3136c; 17 -> 18 members with LabHeldJobs "on" REQUIRED; two members added)
MEM_PROGRAM = r"""import json, os, sys
c, n, agent = sys.argv[1], sys.argv[2], sys.argv[3]
add = (("Suite__Oxpd1__CardTap", "on"), ("Suite__Oxpd1__CardTapAgentId", agent))
d = json.loads(open(c, "rb").read().decode("utf-8"))
e = d["services"]["server"]["environment"]
if not isinstance(e, dict):
    print("PC-FAIL step 3: the environment is not a mapping")
    sys.exit(1)
for k, v in add:
    if k in e:
        print("PC-FAIL step 3: %s already exists (refused)" % k)
        sys.exit(1)
if e.get("Suite__UniversalPrint__LabHeldJobs") != "on":
    print("PC-FAIL step 3: Suite__UniversalPrint__LabHeldJobs is not on (PART A did not run as READY; refused)")
    sys.exit(1)
if "Suite__Devices__0__Serial" not in e:
    print("PC-FAIL step 3: Suite__Devices__0__Serial is absent (refused)")
    sys.exit(1)
if len(e) != 18:
    print("PC-FAIL step 3: the environment holds %d members, not 18 (refused)" % len(e))
    sys.exit(1)
for k, v in add:
    e[k] = v
st = os.stat(c)
fd = os.open(n, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
with os.fdopen(fd, "w", encoding="utf-8") as f:
    f.write(json.dumps(d, indent=2, ensure_ascii=True) + "\n")
os.chmod(n, st.st_mode & 0o7777)
try:
    os.chown(n, st.st_uid, st.st_gid)
except PermissionError:
    print("PC-FAIL step 3: chown")
    os.unlink(n)
    sys.exit(1)
"""
MEM_VERIFY = r"""import json, sys
cd = lambda d: json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
o = json.loads(open(sys.argv[1], "rb").read().decode("utf-8"))
n = json.loads(open(sys.argv[2], "rb").read().decode("utf-8"))
agent = sys.argv[3]
e = n["services"]["server"]["environment"]
ok = e.get("Suite__Oxpd1__CardTap") == "on" and e.get("Suite__Oxpd1__CardTapAgentId") == agent
e.pop("Suite__Oxpd1__CardTap", None)
e.pop("Suite__Oxpd1__CardTapAgentId", None)
sys.exit(0 if ok and cd(o) == cd(n) else 1)
"""
T_CM = ("# x3136 cm (THE COMPOSE WRITE: the response key checked present, compose.json backed up to backups/x3136c, the members Suite__Oxpd1__CardTap=on and Suite__Oxpd1__CardTapAgentId=<agent> added; boot.env never written; the server stays stopped)\n"
        + HEAD + STOPPED_CHECK + KEY_CHECK + r"""[ ! -e "$B" ] || no 'step 2: the backup folder x3136c exists already'
[ ! -e "$C.x3136new" ] || no 'step 2: a .x3136new file exists'
[ -f "$C" ] && [ ! -L "$C" ] || no 'step 2: compose.json is not a plain file'
mkdir -p "$B" && chmod 0700 "$B" || no 'step 2: mkdir the backup folder'
cp -p "$C" "$B/compose.json" || no 'step 2: copy compose.json'
chmod 0600 "$B/compose.json" || no 'step 2: chmod'
cmp -s "$C" "$B/compose.json" || no 'step 2: the compose backup differs from its file'
python3 -I -c '@MEMPROG@' "$C" "$C.x3136new" '@AGENT@' || no 'step 3: the program refused or failed (compose.json is unchanged)'
python3 -I -c '@MEMVERIFY@' "$B/compose.json" "$C.x3136new" '@AGENT@' || no 'step 3: the new file is not the old one plus exactly the two members (compose.json is unchanged)'
mv -f "$C.x3136new" "$C" || no 'step 4: move compose.json'
printf 'UPD-TAP %s=%s added\n' 'Suite__Oxpd1__CardTap' 'on'
printf 'UPD-TAP %s=%s added\n' 'Suite__Oxpd1__CardTapAgentId' '@AGENT@'
""")
# cut of vm3135.py LAB_BACK_PART
S_CB = ("# x3136 cb (THE WAY BACK: compose.json put back from backups/x3136c, so both card tap members are gone; nothing else written)\n"
        + HEAD + r"""[ -f "$B/compose.json" ] && [ ! -L "$B/compose.json" ] || no 'step 1: the compose backup is not there'
[ ! -e "$C.x3136new" ] || no 'step 1: a .x3136new file exists'
cp -p "$C" "$C.x3136new" || no 'step 2: copy compose.json (its mode and owner)'
cat "$B/compose.json" > "$C.x3136new" || no 'step 2: put the backup bytes in'
cmp -s "$B/compose.json" "$C.x3136new" || no 'step 2: the compose copy differs'
mv -f "$C.x3136new" "$C" || no 'step 3: move compose.json'
printf 'BACK-COMPOSE restored\n'
""")
S_SS = ("# x3136 ss (THE WAY BACK before cm: the server container started again by compose start; its state after)\n" + HEAD
        + r"""T="$(docker compose --project-name datasec-suite --env-file "$E" -f "$C" start server 2>&1)" || no "compose start server: $(printf '%s' "$T" | tail -n 1)"
n=0
while [ "$n" -lt 12 ]; do
  [ "$(docker inspect -f '{{.State.Running}}' datasec-suite-server-1 2>&1)" = 'true' ] && break
  n=$((n + 1))
  sleep 5
done
printf 'SERVER %s\n' "$(docker inspect -f '{{.State.Status}} {{.Config.Image}}' datasec-suite-server-1 2>&1)"
""")
T_JC = ("# x3136 jc (read, after the restart: the running container's image and state, the three lab members yes/no, the health status by the server's name on this VM)\n"
        + HEAD + r"""printf 'SERVER %s\n' "$(docker inspect -f '{{.State.Running}} {{.Config.Image}} {{.RestartCount}}' datasec-suite-server-1 2>&1)"
docker inspect -f '{{json .Config.Env}}' datasec-suite-server-1 | python3 -I -c '
import json, sys
env = dict(e.split("=", 1) for e in json.load(sys.stdin) if "=" in e)
print("MEMBER-TAP %s" % ("yes" if env.get("Suite__Oxpd1__CardTap") == "on" else "no"))
print("MEMBER-AGENT %s" % ("yes" if env.get("Suite__Oxpd1__CardTapAgentId") == sys.argv[1] else "no"))
print("MEMBER-LAB %s" % ("yes" if env.get("Suite__UniversalPrint__LabHeldJobs") == "on" else "no"))
' '@AGENT@'
printf 'HEALTH %s\n' "$(curl -s -k -o /dev/null -w '%{http_code}' --max-time 20 --resolve '@HOST@:443:127.0.0.1' 'https://@HOST@/health' 2>&1)"
""")

# the first-trigger record (kit B3136A) and the action route's own line, read from the container's log AFTER the window
# (never beside X465's forwarder): only the two fixed-word lines, each re-checked against its grammar; a line off its
# grammar is COUNTED, never printed.
S_JL = ("# x3136 jl (read: the server container's log lines of the action route and of the first-trigger record, fixed words only, each checked against its grammar; any other line counted, never printed)\n"
        + HEAD + r"""docker logs --since 36h datasec-suite-server-1 2>&1 | python3 -I -c '
import re, sys
rec = re.compile(r"OXPd 1\.x action record: (Basic|Bearer|none|other) (yes|no)\s*$")
act = re.compile(r"OXPd 1\.x action agent: ([A-Za-z]{1,40}) ([0-9]{3}) ([A-Za-z]{1,223}) ([0-9]{1,4})\s*$")
n = 0
for l in sys.stdin:
    if "OXPd 1.x action " not in l:
        continue
    m = rec.search(l) or act.search(l)
    if m is None:
        n += 1
        continue
    print(("LOG-RECORD " if m.re is rec else "LOG-ACTION ") + " ".join(m.groups()))
print("LOG-UNSHAPED %d" % n)
'
""")


def fill(t, agent=None):
    s = (t.replace("@MEMPROG@", MEM_PROGRAM).replace("@MEMVERIFY@", MEM_VERIFY).replace("@PYENV@", PYENV)
         .replace("@PYMASK@", PYMASK).replace("@IMAGE@", IMAGE).replace("@HOST@", HOST).replace("@TARGET@", TARGET)
         .replace("@ADDR@", STAMP["addressing"]))
    if "@AGENT@" in s:
        if agent is None or not re.fullmatch(GUID_D, agent) or agent == "00000000-0000-0000-0000-000000000000":
            die(3, "REFUSED: the agent id is not a lower-case GUID from `agentid`")
        s = s.replace("@AGENT@", agent)
    return s


SCRIPTS = {"jr": S_JR, "js": S_JS, "cs": T_CS, "cx": T_CX, "cm": T_CM, "cb": S_CB, "ss": S_SS, "jc": T_JC, "jl": S_JL}
# literal pins of the TEMPLATES (before fill), written by drafter B3136 from this file's own text; --selftest and list check each
PINS = {
    "jr": "268d3f03ad151d4f0d1ac63d500f83d384438ab2342daa16801b27548e854ffa", "js": "aa11489b9123bfd87521d1aecb3d08082fb231b87a83f801b9ef089fa871055a", "cs": "06490d34c3964c80be9d95fafa50c70138b30132d2497e58a3a88ff081915b34", "cx": "5ef518a8a4a2ed463bfc8cbf5de3d2fe798791c05047493a608092d245cc0728",
    "jl": "fe942e4940d8b03888bcccc558ad829fd1efb5e6f1bec7110c1f53507cd088c5",
    "cm": "8a0ba7497dffd2b9cc802bb716ef14678078c2c06d418e6b1c8e2d782f42c837", "cb": "9d45c1a8b1db8d56766a16be54389555868052aefa689facefad3c964b4aa8f3", "ss": "7dd3f05e1229bffc448bdde6ab06afdca3beb30f6ead13f37223597ff59a5cf3", "jc": "181283dffe9787e32e949726961c66005ee8564d74d96ad0940e51c1873c6fad",
}


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def pins_ok():
    return [k for k, v in SCRIPTS.items() if sha(v) != PINS[k]]


# ---------- the closed entry list ----------

def R(*a):
    return {"kind": "read", "args": list(a)}


def RCX(sid, kind="read"):
    return {"kind": kind, "script": sid, "args": ["vm", "run-command", "invoke", *G, *VM, "--command-id", "RunShellScript",
                                                  "--scripts", "@SCRIPT@", *S, "--output", "json"]}


def NO(why):
    return {"kind": "refused", "args": [], "why": why}


ENTRIES = {
    "account-show": R("account", "show", "--output", "json"),
    "outside": {"kind": "probe", "args": ["group", "create", "--name", "oxpd2-boundary-probe-x500", "--location", "australiaeast", *S, "--output", "json"]},
    "hyco-site": R("resource", "show", "--ids", HCSITE_ID, "--api-version", "2021-11-01", *S, "--output", "json"),
    "jr": RCX("jr"), "js": RCX("js"), "jc": RCX("jc"), "jl": RCX("jl"),
    "cs": dict(RCX("cs", "write"), board="OXPd mock client: the server container stopped for the card reader registration (its dry run first); A$0",
               undo="ss (compose start server) before cm; after cm the way back is cb then restart-back"),
    "cx": dict(RCX("cx", "write"), board="OXPd lab: the card reader registered on the M577 by the server's verb: ONE security agent and ONE action agent (ids in UNDO.md), four store record classes; A$0",
               undo="on the M577 the two UNDO lines the verb printed FIRST (unregister-action-agent <id>, unregister-security-agent <id>): NOT run by this seat (no unregister verb is built; Tuesday's); the store records stay (no delete verb)"),
    "cm": dict(RCX("cm", "write"), board="OXPd mock client: compose.json gained Suite__Oxpd1__CardTap=on and Suite__Oxpd1__CardTapAgentId=<the X233 agent id> (backup backups/x3136c/compose.json); A$0",
               undo="cb (compose.json put back from x3136c) then restart-back"),
    "restart": {"kind": "write", "args": ["vm", "restart", *G, *VM, *S, "--output", "json"], "board": "OXPd mock client: " + VMNAME + " restarted once, card tap on; A$0", "undo": "(none: a restart)"},
    "ss": dict(RCX("ss", "write"), board="OXPd mock client: the server container started again (way back before the compose write); A$0", undo="(none: a start)"),
    "cb": dict(RCX("cb", "write"), board="OXPd mock client: compose.json put back from x3136c (card tap members gone); A$0", undo="(none: the way back itself)"),
    "restart-back": {"kind": "write", "args": ["vm", "restart", *G, *VM, *S, "--output", "json"], "board": "OXPd mock client: " + VMNAME + " restarted, card tap off again; A$0", "undo": "(none: a restart)"},
    "up-img": NO("no image upload in this tool: a re-image is the vm3135 re-cut's (S6 Q-C2)"),
    "upd": NO("boot.env is never written by this tool"),
    "unregister": NO("an agent the device lists is never removed by this tool: Tuesday's"),
    "onboard": NO("no sign-in agent is registered by this tool: the card tap names X233's"),
    "owned-reader": NO("oxpd1-register-owned-reader is not this kit's (S6 Q-C5)"),
    "secret-put": NO("no secret-put"), "secret-show": NO("never a secret read"), "kv-write": NO("no vault write"),
    "docker-other": NO("no docker command but the pinned scripts'"), "deploy": NO("no template deploy"),
    "purge": NO("never a purge"), "delete": NO("never a delete"), "role": NO("no role"), "account-set": NO("never `account set`"),
    "restart-2": NO("one restart per way"), "cx-2": NO("ONE executed registration; a second is Tuesday's next kit"),
    "logout": {"kind": "logout", "args": ["logout"]},
    "acct-after": {"kind": "after", "args": ["account", "show", "--output", "json"]},
}
REFUSED = sorted(k for k, v in ENTRIES.items() if v["kind"] == "refused")
WRITES = ("cs", "cx", "cm", "restart", "ss", "cb", "restart-back")
PRE_PROOF = {"account-show", "outside", "logout", "acct-after"}
NEEDS_FWD = {"jr", "cs", "cx"}
# the judge records a write needs; ss needs cs ATTEMPTED and cm NOT attempted; cb needs cm attempted; restart-back needs cb attempted
ORDER = {"cs": ("site-up", "reach", "store"), "cx": ("dry",), "cm": ("exec", "agent"), "restart": ("mem",)}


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


def attempted(lane, name):
    return os.path.exists(os.path.join(lane, "attempt-%s.json" % name))


def order_ok(name, lane):
    if attempted(lane, name):
        return False, "a second %s (one attempt per lane)" % name
    if name == "ss":
        if not attempted(lane, "cs"):
            return False, "ss before cs was attempted"
        if attempted(lane, "cm"):
            return False, "ss after cm was attempted: the way back is cb then restart-back"
        return True, "way back before cm"
    if name == "cb":
        return (True, "way back after cm") if attempted(lane, "cm") else (False, "cb before cm was attempted")
    if name == "restart-back":
        return (True, "after cb") if attempted(lane, "cb") else (False, "restart-back before cb")
    if attempted(lane, "ss") or attempted(lane, "cb"):
        return False, "the way back was taken in this lane"
    for need in ORDER.get(name, ()):
        r = load_rec(lane, need)
        if not r or r.get("result") != "PASS":
            return False, "%s needs the judge %s PASS first" % (name, need)
    return True, "in order"


# ---------- gate, ids, agentid, login ----------

def gate_check(lane, pgrep_out=None, azb_out=None, panes_out=None, need_fwd=False):
    if pgrep_out is None:
        pgrep_out = dep.spawn([dep.PGREP, "-fl", "Caskroom/azure-cli"], capture_output=True, text=True).stdout
    if pgrep_out.strip():
        return False, "an az process runs: " + pgrep_out.strip().splitlines()[0][:120]
    if azb_out is None:
        azb_out = dep.spawn([dep.PGREP, "-fl", "azbridge"], capture_output=True, text=True).stdout
    lines = [l for l in azb_out.splitlines() if l.strip()]
    bad = [l for l in lines if " -L " in l or "lab-to-server" in l or "-R lab-to-site:" not in l]
    if bad:
        return False, "an azbridge process other than the -R lab-to-site forwarder runs: " + bad[0][:120]
    if len(lines) > 1:
        return False, "%d azbridge processes run (at most ONE -R lab-to-site)" % len(lines)
    if need_fwd and len(lines) != 1:
        return False, "the -R lab-to-site forwarder is not running (the verb and the reach check need it)"
    if panes_out is None:
        p = dep.spawn([dep.TMUX, "list-panes", "-a", "-F", "#{pane_id} #{@cockpit_name}"], capture_output=True, text=True)
        if p.returncode != 0:
            return False, "tmux list-panes rc %d" % p.returncode
        panes_out = p.stdout
    own, off = 0, []
    for line in panes_out.splitlines():
        parts = line.split(" ", 1)
        name = parts[1].strip() if len(parts) > 1 else ""
        if name == PANE:
            own += 1
        elif name in NEVER_BESIDE:
            off.append(name)
    if off:
        return False, "a pane never allowed beside runs: " + ", ".join(off)
    if own > 1:
        return False, "%d panes named %s" % (own, PANE)
    return True, "no az process; azbridge %s; no pane never allowed beside" % ("-R lab-to-site x1" if lines else "none")


def do_gate(lane, real=True, **kw):
    lane = check_lane(lane, real)
    ok, why = gate_check(lane, **kw)
    if not ok:
        die(7, "GATE: SHUT " + why)
    dep.atomic_write(os.path.join(lane, "gate.json"), json.dumps({"open": why}) + "\n")
    print("GATE: OPEN (%s)" % why)
    return 0


def do_ids(lane, real=True):
    return dep.do_ids(check_lane(lane, real), real=False, record=dep.RECORD)


AGENT_LINE = re.compile(r"^`?AGENT-ID (" + GUID_D + r") \(name Datasec X233 agent\)`?")


def do_agentid(lane, real=True, path=None):
    """The card tap's agent id: the authentication agent a reserve names (CardTapWiring.cs:23-24). It is NOT in the
    card reader verb's output (that prints the ACTION and SECURITY agents' ids only, Oxpd1RegisterCardReaderVerb.cs:241-245):
    it is read from seat X233's STATUS line `AGENT-ID <guid> (name Datasec X233 agent)`, exactly one such line, its first
    8 hex = the stamp's agent_prefix. Never typed."""
    lane = check_lane(lane, real)
    path = path or STAMP["agent_file"]
    try:
        lines = open(path, encoding="utf-8").read().splitlines()
    except OSError:
        die(4, "AGENT: REFUSED the agent file cannot be read")
    found = sorted({m.group(1) for m in (AGENT_LINE.match(l.strip()) for l in lines) if m})
    if len(found) != 1:
        die(1, "AGENT: FAIL %d distinct AGENT-ID lines (want exactly 1)" % len(found))
    agent = found[0]
    if agent[:8] != STAMP["agent_prefix"]:
        die(1, "AGENT: FAIL the id does not begin with the stamp's prefix")
    record(lane, "agent", {"result": "PASS", "agent": agent})
    print("AGENT: PASS %s... (from %s, never typed)" % (agent[:8], os.path.basename(path)))
    return 0


def agent_of(lane):
    r = load_rec(lane, "agent")
    if not r or r.get("result") != "PASS" or not re.fullmatch(GUID_D, r.get("agent", "")):
        die(4, "REFUSED: run `agentid` first")
    return r["agent"]


def do_login(lane, real=True, az=dep.AZ, cfgs=dep.CFG, spfile=dep.SPFILE, gate_kw=None):
    lane = check_lane(lane, real)
    if real and cfgs is not dep.CFG:
        die(4, "REFUSED: the Azure state folder is not the agent login's")
    if os.path.exists(os.path.join(lane, "logs", "login.rc")):
        die(3, "REFUSED: this lane logged in before (one login)")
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
    env = dep.env_for(cfgs["agent"])
    if any(pw in v for v in env.values()):
        die(4, "REFUSED: the secret is in the environment")
    p = dep.run_with_tty_secret(argv, env, pw)
    dep.save(lane, "login", p, "login --service-principal --username " + app + " --tenant " + tenant +
             " --output json (secret on az's own prompt on a pseudo-terminal, never on argv)", [pw])
    return p.returncode


# ---------- run ----------

def shown_of(name, args):
    if "--scripts" not in args:
        return " ".join(args)
    i = args.index("--scripts")
    sc = args[i + 1]
    return " ".join(args[:i + 1]) + " <the %s script, %d characters, sha256 %s...> " % (name, len(sc), sha(sc)[:12]) + " ".join(args[i + 2:])


def save(lane, label, p, shown, values):
    out, n1 = JWT.subn("<token masked>", p.stdout or "")
    err, n2 = JWT.subn("<token masked>", p.stderr or "")
    dep.save(lane, label, dep.Proc(p.returncode, out, err), shown, values)
    return n1 + n2


def write_records(lane):
    led = json.load(open(os.path.join(lane, "ledger.json"))) if os.path.isfile(os.path.join(lane, "ledger.json")) else []
    dep.atomic_write(os.path.join(lane, "UNDO.md"), "".join("- [%s] %s\n" % (x["label"], x["undo"]) for x in led))
    dep.atomic_write(os.path.join(lane, "BOARD.md"), "".join("- %s\n" % x["board"] for x in led))
    return led


def do_run(mode, lane, label, name, real=True, az=dep.AZ, cfgs=dep.CFG, spfile=dep.SPFILE, gate_kw=None):
    lane = check_lane(lane, real)
    if mode != "agent":
        die(3, "REFUSED: mode must be agent")
    if real and cfgs is not dep.CFG:
        die(4, "REFUSED: the Azure state folder is not the agent login's")
    if name not in ENTRIES:
        die(3, "REFUSED: no entry %s; nothing was sent" % name)
    e = ENTRIES[name]
    if e["kind"] == "refused":
        die(3, "REFUSED: %s is not run by this tool: %s; nothing was sent" % (name, e["why"]))
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,40}", label) or label.endswith("-id") or label == "login":
        die(3, "REFUSED: bad label " + label)
    logdir = os.path.join(lane, "logs")
    if os.path.exists(os.path.join(logdir, label + ".rc")):
        die(3, "REFUSED: label used before: " + label)
    if not os.path.exists(os.path.join(lane, "ids.json")):
        die(4, "REFUSED: run `ids` first")
    bad = pins_ok()
    if bad:
        die(4, "REFUSED: scripts off their pins: " + ", ".join(bad))
    if name in WRITES:
        good, why = order_ok(name, lane)
        if not good:
            die(3, "REFUSED: %s (%s); nothing was sent" % (name, why))
    args = list(e["args"])
    if "script" in e:
        sc = fill(SCRIPTS[e["script"]], agent_of(lane) if "@AGENT@" in SCRIPTS[e["script"]] else None)
        args[args.index("@SCRIPT@")] = sc
    app, _, pw = dep.read_sp(spfile)
    kind = e["kind"]
    if kind != "after":
        kw = dict(gate_kw or {})
        kw["need_fwd"] = name in NEEDS_FWD
        good, why = gate_check(lane, **kw)
        if not good:
            die(7, "GATE: SHUT " + why)
        print("GATE: OPEN (%s)" % why)
        p0 = dep.spawn([az, "account", "show", "--output", "json"], env=dep.env_for(cfgs["agent"]), capture_output=True, text=True)
        save(lane, label + "-id", p0, "account show --output json", [pw])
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
    p = dep.spawn([az] + args, env=dep.env_for(cfgs["agent"]), capture_output=True, text=True)
    tok = save(lane, label, p, shown_of(name, args), [pw])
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
    if kind == "write" and p.returncode == 0:
        lp = os.path.join(lane, "ledger.json")
        led = (json.load(open(lp)) if os.path.isfile(lp) else []) + [{"label": label, "entry": name, "undo": e["undo"], "board": e["board"]}]
        dep.atomic_write(lp, json.dumps(led) + "\n")
        write_records(lane)
        print("LEDGER: %d writes by this lane; A$0 new; UNDO.md and BOARD.md rewritten" % len(led))
    elif kind == "write" and ("AuthorizationFailed" in (p.stderr or "")):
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
        return json.loads(o)["value"][0]["message"]
    except (TypeError, ValueError, KeyError, IndexError):
        die(1, "FAIL: %s holds no run-command message" % label)


def kv(text, key):
    for l in text.splitlines():
        if l.startswith(key + " "):
            return l[len(key) + 1:].strip()
    return None


def judge_reach(msg):
    rows = [("the VM listens on 127.0.0.1:7627 (REACH-LISTEN 1)", kv(msg, "REACH-LISTEN") == "1"),
            ("the device entry's host is 127.0.0.1", kv(msg, "REACH-HOST-LOOPBACK") == "yes"),
            ("the device entry's port is 7627", kv(msg, "REACH-PORT-7627") == "yes"),
            ("ONE TLS handshake through lab-to-site completed", kv(msg, "REACH-TLS") == "yes"),
            ("the leaf's SHA-256 is the device entry's pin", kv(msg, "REACH-PIN-MATCH") == "yes"),
            ("no PC-FAIL line", "PC-FAIL" not in msg)]
    return all(g for _, g in rows), rows


def verb_lines(msg):
    return [l[len("VERB-OUT "):] for l in msg.splitlines() if l.startswith("VERB-OUT ")]


def judge_dry(msg):
    v = verb_lines(msg)
    rows = [("SERVER-STOPPED yes", kv(msg, "SERVER-STOPPED") == "yes"), ("VERB-RC 0", kv(msg, "VERB-RC") == "0"),
            ("the dry run's five lines in order", len(v) == 5 and v[0] == "PLAN register-security-agent" and v[1] == "PLAN register-action-agent"
             and re.fullmatch("UNDO unregister-action-agent " + GUID_D, v[2] or "") is not None
             and re.fullmatch("UNDO unregister-security-agent " + GUID_D, v[3] or "") is not None and v[4] == "DRY RUN: nothing sent"),
            ("no PC-FAIL line", "PC-FAIL" not in msg)]
    return all(g for _, g in rows), rows


def judge_exec(msg):
    v = verb_lines(msg)
    names = [l[len("RECORD-NAME "):] for l in msg.splitlines() if l.startswith("RECORD-NAME ")]
    undo = [l for l in v if l.startswith("UNDO ")]
    rows = [("VERB-RC 0", kv(msg, "VERB-RC") == "0"),
            ("the two UNDO lines FIRST", len(v) >= 2 and re.fullmatch("UNDO unregister-action-agent " + GUID_D, v[0]) is not None
             and re.fullmatch("UNDO unregister-security-agent " + GUID_D, v[1]) is not None),
            ("the verb's last line is `%s: registered`" % VERB, bool(v) and v[-1] == VERB + ": registered" and len(v) == 3),
            ("no OWED line", not any(l.startswith("OWED ") for l in v)),
            ("the store holds exactly one " + RESPONSE_KEY, names.count(RESPONSE_KEY) == 1)]
    rows += [("the store holds a record of " + p, any(n.startswith(p) for n in names)) for p in VERB_PREFIXES]
    rows.append(("no PC-FAIL line", "PC-FAIL" not in msg))
    return all(g for _, g in rows), rows, undo, [l for l in v if l.startswith("OWED ")]


def judge_mem(msg, agent):
    want = ["UPD-TAP Suite__Oxpd1__CardTap=on added", "UPD-TAP Suite__Oxpd1__CardTapAgentId=%s added" % agent]
    got = [l for l in msg.splitlines() if l.startswith("UPD-TAP ")]
    rows = [("exactly the two UPD-TAP lines", got == want), ("no PC-FAIL line", "PC-FAIL" not in msg)]
    return all(g for _, g in rows), rows


def judge_tap(msg):
    srv = kv(msg, "SERVER") or ""
    rows = [("the server runs the stamped image", srv.split(" ")[:2] == ["true", IMAGE]),
            ("MEMBER-TAP yes", kv(msg, "MEMBER-TAP") == "yes"), ("MEMBER-AGENT yes", kv(msg, "MEMBER-AGENT") == "yes"),
            ("MEMBER-LAB yes", kv(msg, "MEMBER-LAB") == "yes"), ("HEALTH 200", kv(msg, "HEALTH") == "200"),
            ("no PC-FAIL line", "PC-FAIL" not in msg)]
    notyet = srv.split(" ")[:1] != ["true"] or kv(msg, "HEALTH") in ("000", None)
    return all(g for _, g in rows), rows, notyet


def judge_store(msg):
    names = [l[len("RECORD-NAME "):] for l in msg.splitlines() if l.startswith("RECORD-NAME ")]
    n = kv(msg, "RECORDS")
    rows = [("RECORDS read", n is not None and n.isdigit() and int(n) == len(names)),
            ("no " + RESPONSE_KEY + " yet, or exactly one (kept: the verb issues none then)", names.count(RESPONSE_KEY) <= 1),
            ("no unreadable record", "<unreadable>" not in names), ("no PC-FAIL line", "PC-FAIL" not in msg)]
    return all(g for _, g in rows), rows, names


def show(title, ok, rows):
    for n, g in rows:
        print(("PASS " if g else "FAIL ") + n)
    print("%s: %s" % (title, "PASS" if ok else "FAIL"))
    return 0 if ok else 1


def do_judge(which, lane, label, real=True, extra=None):
    lane = check_lane(lane, real)
    if which == "sitecheck":
        o = need(lane, label, "hyco-site")
        try:
            n = int(json.loads(o)["properties"]["listenerCount"])
        except (TypeError, ValueError, KeyError):
            die(1, "SITE: FAIL no listenerCount")
        want = extra
        ok = (n >= 1) if want == "up" else (n == 0)
        print("SITE listenerCount %d" % n)
        if not ok:
            print("SITE %s: NOT YET" % want.upper())
            return 2
        if want == "up":
            record(lane, "site-up", {"result": "PASS"})
        print("SITE %s: PASS" % want.upper())
        return 0
    if which == "reachcheck":
        ok, rows = judge_reach(vm_msg(lane, label, "jr"))
        record(lane, "reach", {"result": "PASS" if ok else "FAIL"})
        return show("REACH", ok, rows)
    if which == "storecheck":
        ok, rows, names = judge_store(vm_msg(lane, label, "js"))
        record(lane, "store", {"result": "PASS" if ok else "FAIL", "names": names})
        return show("STORE BEFORE", ok, rows)
    if which == "drycheck":
        ok, rows = judge_dry(vm_msg(lane, label, "cs"))
        record(lane, "dry", {"result": "PASS" if ok else "FAIL"})
        return show("DRY", ok, rows)
    if which == "execcheck":
        ok, rows, undo, owed = judge_exec(vm_msg(lane, label, "cx"))
        record(lane, "exec", {"result": "PASS" if ok else "FAIL", "undo": undo, "owed": owed})
        for l in undo + owed:
            print("DEVICE " + l)
        return show("EXEC", ok, rows)
    if which == "memcheck":
        ok, rows = judge_mem(vm_msg(lane, label, "cm"), agent_of(lane))
        record(lane, "mem", {"result": "PASS" if ok else "FAIL"})
        return show("MEMBERS", ok, rows)
    if which == "logcheck":
        m = vm_msg(lane, label, "jl")
        rec = [l for l in m.splitlines() if l.startswith("LOG-RECORD ")]
        act = [l for l in m.splitlines() if l.startswith("LOG-ACTION ")]
        for l in rec + act:
            print(l)
        print("LOG: %d record line(s), %d action line(s), %s unshaped" % (len(rec), len(act), kv(m, "LOG-UNSHAPED")))
        return 0 if kv(m, "LOG-UNSHAPED") is not None else 1
    if which == "tapcheck":
        ok, rows, notyet = judge_tap(vm_msg(lane, label, "jc"))
        if not ok and notyet:
            print("TAP: NOT YET")
            return 2
        record(lane, "tap", {"result": "PASS" if ok else "FAIL"})
        return show("TAP", ok, rows)
    die(2, "usage")


def do_result(lane, real=True):
    lane = check_lane(lane, real)
    t, ex = load_rec(lane, "tap"), load_rec(lane, "exec")
    if t and t.get("result") == "PASS" and ex:
        print("RESULT: PART C READY %s | card reader registered (%d UNDO lines) | card tap on, agent %s... | health 200"
              % (IMAGE, len(ex.get("undo", [])), agent_of(lane)[:8]))
        return 0
    print("RESULT: PART C NOT READY (tap %s, exec %s)" % ((t or {}).get("result", "absent"), (ex or {}).get("result", "absent")))
    return 1


def do_list():
    bad = pins_ok()
    for k in sorted(SCRIPTS):
        print("SCRIPT %-3s %s %s" % (k, sha(SCRIPTS[k])[:16], "on its pin" if k not in bad else "OFF ITS PIN"))
    for k in sorted(ENTRIES):
        print("ENTRY %-13s %s" % (k, ENTRIES[k]["kind"]))
    n_w = len([k for k in ENTRIES if ENTRIES[k]["kind"] == "write"])
    print("LIST: %d entries, %d write entries (%s), %d refused entries, %d of %d scripts on their pins"
          % (len(ENTRIES), n_w, ", ".join(WRITES), len(REFUSED), len(SCRIPTS) - len(bad), len(SCRIPTS)))
    return 0 if not bad else 4


# ---------- selftest ----------

FAKE_AZ = r'''#!/usr/bin/env python3
import json, os, sys
a = sys.argv[1:]
d = os.environ["PC_FAKE_DIR"]
open(os.path.join(d, "calls.txt"), "a").write(" ".join(x if len(x) < 200 else "<script>" for x in a) + "\n")
def out(s, rc=0, err=""):
    sys.stdout.write(s)
    sys.stderr.write(err)
    sys.exit(rc)
if a[:2] == ["account", "show"]:
    if os.path.exists(os.path.join(d, "loggedout")):
        out("", 1, "Please run 'az login' to setup account.")
    out(json.dumps({"tenantId": os.environ["PC_T"], "id": os.environ["PC_S"], "user": {"type": "servicePrincipal", "name": "app-synth"}}))
if a[:1] == ["logout"]:
    open(os.path.join(d, "loggedout"), "w").write("1")
    out("")
if a[:2] == ["group", "create"]:
    out("", 1, "(AuthorizationFailed) synthetic")
if a[:2] == ["resource", "show"]:
    out(json.dumps({"properties": {"listenerCount": int(open(os.path.join(d, "listeners")).read())}}))
if a[:2] == ["vm", "restart"]:
    out("")
if a[:3] == ["vm", "run-command", "invoke"]:
    sc = a[a.index("--scripts") + 1]
    sid = sc.split("\n", 1)[0].split()[2]
    msg = open(os.path.join(d, "msg-" + sid)).read()
    out(json.dumps({"value": [{"message": msg}]}))
out("", 2, "fake az: unknown " + " ".join(a[:3]))
'''
U1, U2 = "11111111-2222-4333-8444-555555555555", "66666666-7777-4888-9999-aaaaaaaaaaaa"
AGENT_SYN = STAMP["agent_prefix"] + "-0000-4000-8000-0000000000a1"


def selftest():
    import contextlib, io
    tmp = tempfile.mkdtemp(prefix="b3136-pc-selftest-")
    res = []

    def ok(name, cond):
        res.append((name, bool(cond)))
        print(("PASS " if cond else "FAIL ") + name)

    def quiet(f, *a, **k):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            try:
                rc = f(*a, **k)
            except SystemExit as x:
                rc = x.code
        return rc, buf.getvalue()

    # 1 pins and list
    ok("every script on its pin", not pins_ok())
    rc, o = quiet(do_list)
    ok("list rc 0 and its last line", rc == 0 and o.strip().splitlines()[-1].startswith("LIST: %d entries" % len(ENTRIES)))
    ok("no script holds a placeholder after fill", all("@" + w + "@" not in fill(SCRIPTS[k], AGENT_SYN) for k in SCRIPTS
                                                         for w in ("IMAGE", "HOST", "TARGET", "ADDR", "AGENT", "PYENV", "PYMASK", "MEMPROG", "MEMVERIFY")))
    ok("cs and cx name the verb, the stamped target and addressing", all(("--action-target '%s' --addressing '%s'" % (TARGET, STAMP["addressing"])) in fill(SCRIPTS[k]) for k in ("cs", "cx")))
    ex_arg = "--addressing '%s' --execute" % STAMP["addressing"]
    ok("only cx runs the verb with --execute", [ex_arg in fill(SCRIPTS[k], AGENT_SYN) for k in sorted(SCRIPTS)].count(True) == 1 and ex_arg in fill(T_CX))
    ok("a fill with no agent id is refused (exit 3)", quiet(fill, T_CM)[0] == 3)
    ok("a fill with the empty GUID is refused (exit 3)", quiet(fill, T_CM, "00000000-0000-0000-0000-000000000000")[0] == 3)
    ok("a fill with an upper-case id is refused (exit 3)", quiet(fill, T_CM, AGENT_SYN.upper())[0] == 3)
    # 2 stamp refusals
    for nm, d in (("an extra key", dict(STAMP, x=1)), ("a bad image", dict(STAMP, image="datasec-suite-server:latest")),
                  ("a bad prefix", dict(STAMP, agent_prefix="33ECE68E")), ("a bad addressing", dict(STAMP, addressing="2006")),
                  ("an agent file outside Briefs", dict(STAMP, agent_file="/tmp/x.md"))):
        p = os.path.join(tmp, "st.json")
        open(p, "w").write(json.dumps(d))
        ok("the stamp with %s is refused (exit 4)" % nm, quiet(load_stamp, p)[0] == 4)
    # 3 agentid
    lane = os.path.join(tmp, "lane")
    os.makedirs(os.path.join(lane, "logs"))
    af = os.path.join(tmp, "x233.md")
    open(af, "w").write("x\n`AGENT-ID %s (name Datasec X233 agent)` (not a secret).\nTHE device write: ONE RegisterSignInAgent of agent %s\n" % (AGENT_SYN, AGENT_SYN))
    rc, o = quiet(do_agentid, lane, False, af)
    ok("agentid takes the one AGENT-ID line (PASS, the id recorded)", rc == 0 and load_rec(lane, "agent")["agent"] == AGENT_SYN)
    af2 = os.path.join(tmp, "x233b.md")
    open(af2, "w").write("`AGENT-ID %s (name Datasec X233 agent)`\n`AGENT-ID %s (name Datasec X233 agent)`\n" % (AGENT_SYN, U1))
    ok("agentid FAILs on two distinct AGENT-ID lines", quiet(do_agentid, os.path.join(tmp, "l2"), False, af2)[0] == 1)
    af3 = os.path.join(tmp, "x233c.md")
    open(af3, "w").write("`AGENT-ID %s (name Datasec X233 agent)`\n" % U1)
    ok("agentid FAILs on an id off the stamp's prefix", quiet(do_agentid, os.path.join(tmp, "l3"), False, af3)[0] == 1)
    ok("cs and cx take no agent id (the verb registers the action and security agents; the card tap id is X233's)", "@AGENT@" not in T_CS + T_CX and "@AGENT@" in T_CM)
    # 4 the compose program, run for real on synthetic files
    def compose(n, lab="on", extra=None):
        env = {"Suite__Devices__0__Serial": "SYNTH", "Suite__HostName": HOST}
        if lab is not None:
            env[LAB_KEY] = lab
        i = 0
        while len(env) < n:
            env["Suite__Synthetic__%d" % i] = "v"
            i += 1
        env.update(extra or {})
        return {"services": {"server": {"environment": env}, "db": {"image": "x"}}}

    def mem(case, d):
        w = os.path.join(tmp, "mem-" + case)
        os.makedirs(w)
        c = os.path.join(w, "compose.json")
        open(c, "w").write(json.dumps(d, indent=2) + "\n")
        p = subprocess.run([sys.executable, "-I", "-c", MEM_PROGRAM, c, c + ".new", AGENT_SYN], capture_output=True, text=True)
        v = subprocess.run([sys.executable, "-I", "-c", MEM_VERIFY, c, c + ".new", AGENT_SYN], capture_output=True, text=True) if p.returncode == 0 else None
        return p, v, c
    p, v, c = mem("good", compose(18))
    newenv = json.load(open(c + ".new"))["services"]["server"]["environment"] if p.returncode == 0 else {}
    ok("the compose program adds exactly the two members to 18 (20 after, verify rc 0)", p.returncode == 0 and v.returncode == 0 and len(newenv) == 20
       and newenv.get(TAP_KEY) == "on" and newenv.get(AGENT_KEY) == AGENT_SYN)
    p, v, c = mem("17", compose(17, lab=None))
    ok("the compose program refuses 17 members without LabHeldJobs (no new file)", p.returncode == 1 and "LabHeldJobs is not on" in p.stdout and not os.path.exists(c + ".new"))
    p, v, c = mem("19", compose(19))
    ok("the compose program refuses 19 members (no new file)", p.returncode == 1 and "not 18" in p.stdout and not os.path.exists(c + ".new"))
    p, v, c = mem("laboff", compose(18, lab="off"))
    ok("the compose program refuses LabHeldJobs off", p.returncode == 1 and "LabHeldJobs is not on" in p.stdout)
    p, v, c = mem("tapthere", compose(18, extra={TAP_KEY: "off"}))
    ok("the compose program refuses a card tap member already there", p.returncode == 1 and "already exists" in p.stdout)
    w = os.path.join(tmp, "mem-verify")
    os.makedirs(w)
    a, b = os.path.join(w, "a.json"), os.path.join(w, "b.json")
    open(a, "w").write(json.dumps(compose(18)))
    d2 = compose(18, extra={TAP_KEY: "on", AGENT_KEY: AGENT_SYN, "Suite__Other": "x"})
    open(b, "w").write(json.dumps(d2))
    ok("the verify program refuses a third added member", subprocess.run([sys.executable, "-I", "-c", MEM_VERIFY, a, b, AGENT_SYN]).returncode == 1)
    # 5 the response key check, run for real on synthetic record folders
    kc = KEY_CHECK.split("python3 -I -c '", 1)[1].split("\n' \"$Q\"", 1)[0]

    def keys(n):
        q = tempfile.mkdtemp(dir=tmp)
        for i in range(n):
            open(os.path.join(q, "k%d.record" % i), "w").write(json.dumps({"name": RESPONSE_KEY}))
        open(os.path.join(q, "o.record"), "w").write(json.dumps({"name": "entra/client-secret"}))
        return subprocess.run([sys.executable, "-I", "-c", kc, q]).returncode
    ok("the response key check: 0 keys refused, 1 passes, 2 refused", (keys(0), keys(1), keys(2)) == (1, 0, 1))
    # 6 judges on synthetic messages
    good_reach = "REACH-LISTEN 1\nREACH-HOST-LOOPBACK yes\nREACH-PORT-7627 yes\nREACH-TLS yes\nREACH-PIN-MATCH yes\n"
    ok("REACH PASS on the five yes lines", judge_reach(good_reach)[0])
    for nm, m in (("no listener", good_reach.replace("REACH-LISTEN 1", "REACH-LISTEN 0")),
                  ("a host that is not loopback", good_reach.replace("LOOPBACK yes", "LOOPBACK no")),
                  ("a TLS failure", good_reach.replace("REACH-TLS yes", "REACH-TLS no TimeoutError")),
                  ("a pin mismatch", good_reach.replace("PIN-MATCH yes", "PIN-MATCH no")),
                  ("a PC-FAIL line", good_reach + "PC-FAIL the server container is not running the stamped image\n")):
        ok("REACH FAIL on " + nm, not judge_reach(m)[0])
    dry = "SERVER-STOPPED yes\nVERB-RC 0\nVERB-OUT PLAN register-security-agent\nVERB-OUT PLAN register-action-agent\nVERB-OUT UNDO unregister-action-agent %s\nVERB-OUT UNDO unregister-security-agent %s\nVERB-OUT DRY RUN: nothing sent\n" % (U1, U2)
    ok("DRY PASS on the verb's five lines", judge_dry(dry)[0])
    ok("DRY FAIL on a refusal (`refused: action target`, rc 2)", not judge_dry("SERVER-STOPPED yes\nVERB-RC 2\nVERB-OUT %s: refused: action target\n" % VERB)[0])
    store_after = "RECORDS 7\n" + "".join("RECORD-NAME %s\n" % n for n in ("entra/client-secret", "oxpd1/admin/m577", "oxpd1/callback-hashes/<not printed>", RESPONSE_KEY, VERB_PREFIXES[0] + "<not printed>", VERB_PREFIXES[1] + "<not printed>", VERB_PREFIXES[2] + "<not printed>"))
    ex = "VERB-RC 0\nVERB-OUT UNDO unregister-action-agent %s\nVERB-OUT UNDO unregister-security-agent %s\nVERB-OUT %s: registered\n" % (U1, U2, VERB) + store_after
    g, rows, undo, owed = judge_exec(ex)
    ok("EXEC PASS on registered, two UNDO lines first and the four record classes", g and len(undo) == 2 and not owed)
    exno = ex.replace("VERB-RC 0", "VERB-RC 17").replace(VERB + ": registered", "OWED unregister-security-agent %s\nVERB-OUT %s: action agent not taken (Fault)" % (U2, VERB))
    g, rows, undo, owed = judge_exec(exno)
    ok("EXEC FAIL on `action agent not taken`, its OWED line kept", not g and owed == ["OWED unregister-security-agent " + U2])
    ok("EXEC FAIL with no response key in the store", not judge_exec(ex.replace("RECORD-NAME %s\n" % RESPONSE_KEY, ""))[0])
    ok("EXEC FAIL on `failed` (rc 8)", not judge_exec(ex.replace("VERB-RC 0", "VERB-RC 8").replace(VERB + ": registered", VERB + ": failed"))[0])
    memmsg = "UPD-TAP Suite__Oxpd1__CardTap=on added\nUPD-TAP Suite__Oxpd1__CardTapAgentId=%s added\n" % AGENT_SYN
    ok("MEMBERS PASS on the two lines", judge_mem(memmsg, AGENT_SYN)[0])
    ok("MEMBERS FAIL on another agent id", not judge_mem(memmsg, U1)[0])
    tapmsg = "SERVER true %s 0\nMEMBER-TAP yes\nMEMBER-AGENT yes\nMEMBER-LAB yes\nHEALTH 200\n" % IMAGE
    ok("TAP PASS on the five lines", judge_tap(tapmsg)[0])
    ok("TAP NOT YET while the server is not running", judge_tap(tapmsg.replace("SERVER true", "SERVER false"))[2])
    ok("TAP FAIL on the card tap member absent", not judge_tap(tapmsg.replace("MEMBER-TAP yes", "MEMBER-TAP no"))[0])
    # 6b the log grammar, run for real on synthetic log lines
    lp = S_JL.split("python3 -I -c '", 1)[1].rsplit("\n'\n", 1)[0]
    logs = ("info: Datasec.Suite.Server.Oxpd1.ActionRecord[0]\n      OXPd 1.x action record: Bearer no\n"
            "      OXPd 1.x action agent: ActionTriggered 401 HidReportEventTrigger 0\n"
            "      OXPd 1.x action record: Basic dXNlcjpwYXNz\n      unrelated line\n")
    p = subprocess.run([sys.executable, "-I", "-c", lp], input=logs, capture_output=True, text=True)
    ok("the log read prints the two shaped lines and COUNTS a line off its grammar, never printing it",
       p.stdout == "LOG-RECORD Bearer no\nLOG-ACTION ActionTriggered 401 HidReportEventTrigger 0\nLOG-UNSHAPED 1\n" and "dXNl" not in p.stdout)
    # 7 gate
    panes = "%0 Tuesday\n%9 " + PANE + "\n"
    fwd = "123 /Volumes/T/azbridge -e sb://x/ -R lab-to-site:192.168.8.157:7627 -o LogLevel:INFO\n"
    ok("GATE OPEN with no az, the -R forwarder and allowed panes", gate_check(lane, "", fwd, panes, need_fwd=True)[0])
    ok("GATE SHUT with an az process", not gate_check(lane, "9 /opt/homebrew/Caskroom/azure-cli/x", fwd, panes)[0])
    ok("GATE SHUT with the -L lab-to-server forwarder (X465's)", not gate_check(lane, "", "5 /V/azbridge -e sb://x/ -L 0.0.0.0:443:lab-to-server\n", panes)[0])
    ok("GATE SHUT with two forwarders", not gate_check(lane, "", fwd + fwd, panes)[0])
    ok("GATE SHUT for the verb with no forwarder", not gate_check(lane, "", "", panes, need_fwd=True)[0])
    ok("GATE OPEN beside X465's pane with no forwarder of its own", gate_check(lane, "", fwd, panes + "%5 Datasec/OXPd2-X465\n")[0])
    ok("GATE SHUT beside X465's pane with its -L lab-to-server forwarder running",
       not gate_check(lane, "", fwd + "5 /V/azbridge -e sb://x/ -L 0.0.0.0:443:lab-to-server\n", panes + "%5 Datasec/OXPd2-X465\n")[0])
    # 8 the runner against the FAKE az: refusals send nothing; the order; the whole forward sequence
    fd = os.path.join(tmp, "fake")
    os.makedirs(fd)
    fz = os.path.join(fd, "az")
    open(fz, "w").write(FAKE_AZ)
    os.chmod(fz, 0o700)
    spf = os.path.join(tmp, "sp.json")
    open(spf, "w").write(json.dumps({"appId": "app-synth", "tenant": TENANT, "password": "synthetic-password-not-real-0001"}))
    os.environ.update({"PC_FAKE_DIR": fd, "PC_T": TENANT, "PC_S": SUB})
    open(os.path.join(fd, "listeners"), "w").write("1")
    store_before = "RECORDS 3\nRECORD-NAME entra/client-secret\nRECORD-NAME oxpd1/admin/m577\nRECORD-NAME oxpd1/callback-hashes/<not printed>\n"
    msgs = {"jr": good_reach, "js": store_before,
            "cs": dry, "cx": ex, "cm": memmsg, "jc": tapmsg, "ss": "SERVER running x\n", "cb": "BACK-COMPOSE restored\n"}
    for k, m in msgs.items():
        open(os.path.join(fd, "msg-" + k), "w").write(m)
    rl = os.path.join(tmp, "runlane")
    os.makedirs(os.path.join(rl, "logs"))
    cf = {"agent": os.path.join(tmp, "azcfg")}
    kw = dict(real=False, az=fz, cfgs=cf, spfile=spf, gate_kw={"pgrep_out": "", "azb_out": fwd, "panes_out": panes})
    ok("run before ids is refused (exit 4)", quiet(do_run, "agent", rl, "a1", "account-show", **kw)[0] == 4)
    dep.atomic_write(os.path.join(rl, "ids.json"), "{}\n")
    n0 = len(dep.SPAWNED)
    for nm in REFUSED:
        rc, o = quiet(do_run, "agent", rl, "r-" + nm, nm, **kw)
        ok("entry %s refused (exit 3)" % nm, rc == 3)
    ok("the refused entries spawned nothing", len(dep.SPAWNED) == n0)
    ok("cs before its judges is refused (exit 3), nothing spawned", quiet(do_run, "agent", rl, "w0", "cs", **kw)[0] == 3 and len(dep.SPAWNED) == n0)
    ok("a read before the boundary probe is refused (exit 5)", quiet(do_run, "agent", rl, "w0b", "jr", **kw)[0] == 5)
    rc, o = quiet(do_run, "agent", rl, "outside", "outside", **kw)
    ok("the boundary probe refused as required", rc == 0 and "REFUSED AS REQUIRED" in o)
    seq = [("ht-1", "hyco-site", ("sitecheck", "up")), ("jr-1", "jr", ("reachcheck",)), ("js-1", "js", ("storecheck",)),
           ("cs", "cs", ("drycheck",)), ("cx", "cx", ("execcheck",))]
    allok = True
    for label, entry, judge in seq:
        rc, o = quiet(do_run, "agent", rl, label, entry, **kw)
        jr, jo = quiet(do_judge, judge[0], rl, label, False, judge[1] if len(judge) > 1 else None)
        allok = allok and rc == 0 and jr == 0
        if rc or jr:
            print(o + jo)
    ok("forward: site up, reach, store, dry run, executed run, each judged PASS", allok)
    ok("cm before agentid is refused (exit 3)", quiet(do_run, "agent", rl, "cm0", "cm", **kw)[0] == 3)
    quiet(do_agentid, rl, False, af)
    rc, o = quiet(do_run, "agent", rl, "cm", "cm", **kw)
    rc2, o2 = quiet(do_judge, "memcheck", rl, "cm", False)
    ok("cm then memcheck PASS", rc == 0 and rc2 == 0)
    ok("a second cx is refused (exit 3)", quiet(do_run, "agent", rl, "cx2", "cx", **kw)[0] == 3)
    ok("ss after cm is refused (exit 3)", quiet(do_run, "agent", rl, "ss", "ss", **kw)[0] == 3)
    rc, o = quiet(do_run, "agent", rl, "restart", "restart", **kw)
    rc2, o2 = quiet(do_run, "agent", rl, "jc-1", "jc", **kw)
    rc3, o3 = quiet(do_judge, "tapcheck", rl, "jc-1", False)
    rc4, o4 = quiet(do_result, rl, False)
    ok("restart, jc, TAP PASS and the RESULT line", rc == 0 and rc2 == 0 and rc3 == 0 and rc4 == 0 and "PART C READY " + IMAGE in o4)
    und = open(os.path.join(rl, "UNDO.md")).read()
    ok("UNDO.md holds 4 writes and names the verb's two UNDO lines", und.count("- [") == 4 and "UNDO lines the verb printed FIRST" in und)
    ok("the saved answers never hold the synthetic login secret", all("synthetic-password-not-real-0001" not in open(os.path.join(rl, "logs", f)).read() for f in os.listdir(os.path.join(rl, "logs"))))
    rc, o = quiet(do_run, "agent", rl, "lo", "logout", **kw)
    rc2, o2 = quiet(do_run, "agent", rl, "after", "acct-after", **kw)
    ok("logout then LOGGED-OUT: PASS", rc2 == 0 and "LOGGED-OUT: PASS" in o2)
    # 9 way back in a second lane: cs then ss; cb refused before cm
    bl = os.path.join(tmp, "backlane")
    os.makedirs(os.path.join(bl, "logs"))
    dep.atomic_write(os.path.join(bl, "ids.json"), "{}\n")
    os.unlink(os.path.join(fd, "loggedout"))
    quiet(do_run, "agent", bl, "outside", "outside", **kw)
    ok("cb before cm is refused (exit 3)", quiet(do_run, "agent", bl, "cb", "cb", **kw)[0] == 3)
    ok("ss before cs is refused (exit 3)", quiet(do_run, "agent", bl, "ss", "ss", **kw)[0] == 3)
    open(os.path.join(fd, "msg-jr"), "w").write(good_reach.replace("PIN-MATCH yes", "PIN-MATCH no"))
    quiet(do_run, "agent", bl, "ht-1", "hyco-site", **kw)
    quiet(do_judge, "sitecheck", bl, "ht-1", False, "up")
    quiet(do_run, "agent", bl, "jr-1", "jr", **kw)
    rc, o = quiet(do_judge, "reachcheck", bl, "jr-1", False)
    ok("a reach FAIL (pin mismatch) is judged FAIL (exit 1)", rc == 1 and "REACH: FAIL" in o)
    quiet(do_run, "agent", bl, "js-1", "js", **kw)
    quiet(do_judge, "storecheck", bl, "js-1", False)
    ok("after a reach FAIL, cs is refused (exit 3): no stop, no verb", quiet(do_run, "agent", bl, "cs", "cs", **kw)[0] == 3)
    n = sum(1 for _, g in res if g)
    print("SELFTEST-TMP: %s (left in place; never deleted)" % tmp)
    print("SELFTEST: %d of %d PASS" % (n, len(res)))
    return 0 if n == len(res) else 1


def main(argv):
    if argv[1:2] == ["--selftest"]:
        return selftest()
    if argv[1:2] == ["list"]:
        return do_list()
    if len(argv) == 3 and argv[1] in ("ids", "agentid", "gate", "login", "result"):
        return {"ids": do_ids, "agentid": do_agentid, "gate": do_gate, "login": do_login, "result": do_result}[argv[1]](argv[2])
    if len(argv) == 6 and argv[1] == "run":
        return do_run(argv[2], argv[3], argv[4], argv[5])
    if len(argv) == 5 and argv[1] == "sitecheck":
        return do_judge("sitecheck", argv[2], argv[3], True, argv[4] if argv[4] in ("up", "down") else die(2, "usage"))
    if len(argv) == 4 and argv[1] in ("reachcheck", "storecheck", "drycheck", "execcheck", "memcheck", "tapcheck", "logcheck"):
        return do_judge(argv[1], argv[2], argv[3])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))

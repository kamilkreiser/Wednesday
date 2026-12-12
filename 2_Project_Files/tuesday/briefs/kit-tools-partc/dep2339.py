#!/usr/bin/env python3
"""dep2339.py (kit B2339, seat X143) -- the RESUME of plan B2327 step S4 after seat X142 (kit B2337) stopped at its
Step 5 on two faults of dep2337.py. Seat X142's stage deploy is DONE (the Relay namespace's rule set reads Deny with
ONE IP rule and public access Disabled) and is never run again: this tool holds no deploy. It resumes at the VM
identity read: the principals, a post what-if of the stage set judged by the FIXED postjudge, the Relay Listener role
R8 and the Key Vault Secrets User role R9 for the server VM (owner mode), the vault secret `azbridge-config` on
standard input, ONE VM restart (two at most), and the reads that show azbridge enabled and listening on the VM.
Derived from dep2337.py (kit B2337): the gate, the pseudo-terminal login, the owner mode, the run-command reads, the
ledger, and the what-if judge with gate B2336 m2's checks are UNCHANGED in their rules. The two fixes:
  F1  `run` refuses every label ending `-id` (the suffix of its own identity files); dep2337's `principals` read
      the label `vm-id`, which `run` could never write. Here the VM identity read is written by `run` under the label
      `vm-ident` (VMID_LABEL), and `principals` reads that label and checks its saved command is the vm-id entry's.
  F2  `postjudge` compared every leaf by value, so the private DNS zone group config's server-set etag, re-issued by
      the Incremental re-PUT, FAILed it. Here ONE leaf class is exempt: its path ends `.etag`, its change type is the
      same in both answers, its `after` is the same, and only its `before` differs; the row's change type and its
      leaf paths must be the same in both. Every other difference still FAILs.
Drafted by the B2339 drafter; never run against Azure, the real login file or the owner sign-in by its drafter.

Usage (absolute paths; the project path holds '!', so single-quote it):
  dep2339.py --selftest
      a STUB az (agent and owner), stub panes and synthetic answers in a NEW temporary folder (never the real az,
      never Azure, never a login file). Each case must succeed or must refuse, with its control. Last line
      `SELFTEST: <n> of <n> PASS`.
  dep2339.py list
      every entry of both modes with its arguments; last line `LIST: <n> entries (agent <a>, owner <o>), <w> write
      entries, <r> refused entries, 0 write verbs in a read entry`.
  dep2339.py ids <lane> | gate <lane> | import <lane>
      ids: the tenant and subscription pinned below, found on the project's own record line. gate: the lane may use
      either identity only when no az process runs, the seats of kits B2328, B2329 and B2337 have ended, and no tmux
      pane whose name holds `OXPd2` runs but this seat's own and the names in <lane>/beside.txt (Tuesday's Stamp S3).
      import: copies, READ ONLY from seat X142's lane, each file pinned by sha256 below: the base what-if answer
      (as label x142-wi-base), the post what-if answer (x142-wi-stagepost), the built stage set, the azbridge
      configuration, the egress record, X142's judge record and ledger; X142's last STATUS line must start
      `STOPPED:` and its ledger must hold exactly the one stage deploy. Last line `IMPORT: OK ...` or
      `IMPORT: REFUSED <why>` (exit 4). Never writes into X142's lane.
  dep2339.py login <lane>
      agent only, once, after the gate: `az login --service-principal --username <appId> --tenant <tenant>` with NO
      --password on argv; the secret, read IN-PROCESS from the agent login file, is written to az's own `Password:`
      prompt on a pseudo-terminal (as dep2337.py, proved at seat X142's run). Replaced in every output byte.
  dep2339.py run agent|owner <lane> <label> <entry>
      before EVERY entry but acct-after: the gate (exit 7); `account show` under the mode's folder (saved as
      <label>-id): tenant and subscription equal ids.json and the user is the mode's identity (exit 5); every entry
      after the boundary probe needs it on record (exit 5). A REFUSED entry (deploy-stage: done by seat X142;
      deploy-open: Stamp S9 HELD) exits 3 before the gate and sends nothing. A write: once per lane (exit 3), the
      ceiling A$120 (exit 6), then on rc 0 ledger, UNDO and BOARD. A role row needs principals.json; its scope is
      one of two pinned scopes (exit 3). The VM identity read is `run agent <lane> vm-ident vm-id`.
  dep2339.py state <lane> <namespace label> <rule set label>
      the saved ns-show and nrs-show answers: the namespace publicNetworkAccess Disabled with every private endpoint
      connection Approved (at least one); the rule set Deny, ONE IP rule (Allow, the imported address, bare or /32),
      publicNetworkAccess Disabled, trusted services off, no virtual network rule. `STATE: PASS ...` | `STATE: FAIL`.
  dep2339.py judge <lane> <base label> <set label> <set>
      S3's judge with gate B2336 m2's checks (dep2337.py's, unchanged); writes no record (this tool has no deploy).
  dep2339.py postjudge <lane> <base label> <post label>
      the what-if of the stage set AFTER the deploy against the base answer BEFORE it: every other resource the same
      (F2: but for the etag leaf class, each named `ETAG-REISSUED`), the namespace exactly base's leaves, the rule
      set NoChange (or NoEffect leaves only). `POST <label>: PASS` | `POST <label>: L2 MASK FORM ...` (exit 2) | `FAIL`.
  dep2339.py principals <lane> | rolecheck <lane> <label> R8|R9 | bootcheck <lane> <label> | azbcheck <lane> <label>
  dep2339.py hycocheck <lane> <label> before|after | readout <lane> <label> | ledger <lane>

Fixed by the tool (never by an argument): the project root, the two Azure state folders, the agent login file, the
lane <project>/.tools/b2339-x143, seat X142's lane (read only), the group, the namespace, the hybrid connection
lab-to-server, the vault and the secret name azbridge-config, the VM, the deployment name X142 wrote, the tenant and
subscription, every pin below, the ceiling A$120, the existing spend A$116.28 (seat X129's A$88.54 and seat X142's
stage deploy A$27.74, read in X142's ledger at import).
Exit codes: az's own rc for an allowed entry; 1 a judge FAIL; 2 usage, or a judge's named second answer; 3 refused
(entry, label, second write, scope); 4 bad file or pin; 5 identity or boundary proof; 6 ceiling; 7 gate shut;
8 the boundary probe was NOT refused as required.
"""
import hashlib, ipaddress, json, os, re, shutil, subprocess, sys, tempfile

AZ = "/opt/homebrew/bin/az"
DIG = "/usr/bin/dig"
PGREP = "/usr/bin/pgrep"
TMUX = "/opt/homebrew/bin/tmux"
PROJECT = "/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2"
LANE = PROJECT + "/.tools/b2339-x143"
X142 = PROJECT + "/.tools/b2337-x142"  # seat X142's lane: READ ONLY (import copies from it, nothing writes it)
CFG = {"agent": PROJECT + "/4_Credentials/.azure-oxpd2-sp", "owner": PROJECT + "/4_Credentials/.azure"}
SPFILE = PROJECT + "/4_Credentials/oxpd2-claude-deploy.sp.json"
BRIEFS = PROJECT + "/1_Project_Definition/Briefs"
X142_STATUS = BRIEFS + "/2026-11-30_B2337_X142_STATUS.md"
ENDED = ((BRIEFS + "/2026-11-30_B2328_X140_STATUS.md", "B2328-X140"), (BRIEFS + "/2026-11-30_B2329_X141_STATUS.md", "B2329-X141"),
         (X142_STATUS, "B2337-X142"))
RECORD = (BRIEFS + "/2026-11-29_B2219_SEAT-X112_STATUS.md", 33)
OWN_PANE = "Datasec/OXPd2-X143"
TENANT = "ec01829b-fdcb-4503-9834-eb2ffbd99169"
SUB = "a6b8fe11-d1b5-4293-8727-b34aba08a705"
RG = "oxpd2-dev-rg"
NS = "oxpd2-mock-relay"
HC = "lab-to-server"
KV = "oxpd2-mock-kv"
SECRET = "azbridge-config"
VMNAME = "oxpd2-mock-vm-server"
DEPNAME = "oxpd2-mock-connector-b2337"  # the deployment seat X142 wrote (`-stage`); this tool only reads it
OWNER_DOMAIN = "@datasec-rd.com"
COMPILED = {"stage": "d39961426d16745776cd1e3261209276a2bc8cf2a86f950463f0c385831e1433"}  # kit B2337's stage pin
STAGE_PARAMS = "9c4c4944ef2296aef372e7c51ce26f08feeaf0a4dc7d5e83d9b90328bc8a2c38"  # X142's built stage parameters
AZB_FILL = {"@RELAY_NAMESPACE@": NS, "@SERVER_CONNECTION@": HC}
AZB_SHA = "77f4c9fe967991c857dd9a89b6051390375f7f105f56c79e953cf13d27530590"  # X142's AZBCONFIG line (and kit B2337)
# import: (X142 path, this lane's path, sha256 pin or None). A None pin is checked by structure, never by a hash
# (egress.json holds the lab address alone; a hash of it is not printed anywhere).
IMPORTS = (
    ("logs/wi-base.out", "logs/x142-wi-base.out", "4d56b1b130c99386081d36f371a54aa84a196c103f23eff98632ec9f21533e6c"),
    ("logs/wi-base.rc", "logs/x142-wi-base.rc", "9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa"),
    ("logs/wi-base.cmd", "logs/x142-wi-base.cmd", "5f603a2a7ffc4cd2ec45c24fb9e072be90de1f7d3930678442c8d98f3528a980"),
    ("logs/wi-stagepost.out", "logs/x142-wi-stagepost.out", "4146a94d5046f4ef00db96d177cbe8aba0552c6ee1ff4df665503eed7a342a9c"),
    ("logs/wi-stagepost.rc", "logs/x142-wi-stagepost.rc", "9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa"),
    ("logs/wi-stagepost.cmd", "logs/x142-wi-stagepost.cmd", "ebdd1f2b3a748edb8eabbac5d55c1deb52a1d328e7eb5c0463c4f95c5062f2bc"),
    ("whatif/stage/main.json", "whatif/stage/main.json", COMPILED["stage"]),
    ("whatif/stage/parameters.json", "whatif/stage/parameters.json", STAGE_PARAMS),
    ("whatif/stage/inputs.json", "whatif/stage/inputs.json", "6baa820d7cdb9a075eb9917ea8e88fcc6e836d09f81a7bd43361e59d0d84028d"),
    ("azbridge-config.yml", "azbridge-config.yml", AZB_SHA),
    ("judge-stage.json", "x142-judge-stage.json", "db65563886bfe0be4d80b2ec6f64737c6a3267923221dc253760d90d291c6aba"),
    ("ledger.json", "x142-ledger.json", "faf73e3a97dbac71ff17807a15ee2e2721ae5093b8428f4072b999a290752a84"),
    ("egress.json", "egress.json", None),
)
CEILING, EXISTING = 120.0, 116.28
X142_WRITE = ("deploy-stage", 27.74)  # the one write X142's ledger must hold
VMID_LABEL = "vm-ident"  # F1: the label `run` writes the VM identity read under, and the one `principals` reads
REDACT = "<redacted-secret>"
GUID = r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"
TERMINAL = ("READY ", "STOPPED:", "BLOCKED:", "HANDOVER ")
JWT = re.compile(r"eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}")
P = "/subscriptions/%s/resourceGroups/%s/providers/" % (SUB, RG)
NSID = ("/subscriptions/%s/resourcegroups/%s/providers/microsoft.relay/namespaces/%s" % (SUB, RG, NS)).lower()
NRSID = NSID + "/networkrulesets/default"
HCID = P + "Microsoft.Relay/namespaces/" + NS + "/hybridConnections/" + HC
SECID = P + "Microsoft.KeyVault/vaults/" + KV + "/secrets/" + SECRET
# The base rows seat X141 read (its STATUS, THE WHAT-IF JUDGE, the same 11 in its three judge runs): S3's green reading.
S3_BASE_ROWS = [
    "Modify microsoft.compute/disks/oxpd2-mock-disk-data (3 property changes)",
    "Ignore microsoft.compute/disks/oxpd2-mock-vm-server-osdisk (0 property changes)",
    "Modify microsoft.compute/virtualmachines/oxpd2-mock-vm-server (8 property changes)",
    "Modify microsoft.network/networkinterfaces/oxpd2-mock-nic-server (6 property changes)",
    "Ignore microsoft.network/networkinterfaces/oxpd2-mock-pe-relay.nic.f9dd004b-4e37-411d-a7a4-3a8a11a984d7 (0 property changes)",
    "Modify microsoft.network/privateendpoints/oxpd2-mock-pe-relay (1 property changes)",
    "Modify microsoft.network/privateendpoints/oxpd2-mock-pe-relay/privatednszonegroups/default (6 property changes)",
    "Modify microsoft.network/publicipaddresses/oxpd2-mock-pip-server (1 property changes)",
    "Ignore microsoft.network/virtualnetworks/oxpd2-boundary-proof-vnet (0 property changes)",
    "Modify microsoft.relay/namespaces/oxpd2-mock-relay (1 property changes)",
    "Modify microsoft.storage/storageaccounts/oxpd2mocksrvbkp/blobservices/default (1 property changes)",
]
S3_TAG = "same 23, namespace +1 leaf, rule set Modify"

S = ["--subscription", SUB]
G = ["--resource-group", RG]
VM = ["--name", VMNAME]


def WI(s):
    return {"kind": "whatif", "set": s, "args": ["deployment", "group", "what-if", *G, "--name", "oxpd2-mock-wi-" + s.lower(),
            "--template-file", "@LANE@/whatif/" + s + "/main.json", "--parameters", "@@LANE@/whatif/" + s + "/parameters.json",
            "--mode", "Incremental", "--result-format", "FullResourcePayloads", "--no-pretty-print", *S, "--output", "json"]}


def R(*a):
    return {"kind": "read", "args": list(a)}


def RS(rid):
    return R("resource", "show", "--ids", rid, "--api-version", "2021-11-01", "--output", "json")


# The run-command scripts (closed list; journal lines, states, modes, counts and a name resolution only).
J = {
    "j1": "journalctl -u datasec-suite-boot.service -b 0 -o cat --no-pager",
    "ja": ("printf 'ENABLED %s\\n' \"$(systemctl is-enabled azbridge 2>&1)\"; printf 'ACTIVE %s\\n' \"$(systemctl is-active azbridge 2>&1)\"; "
           "stat -c 'CONF %a %U %s' /etc/azbridge/azbridge_config.svc.yml 2>&1; "
           "printf 'CONF-AT %s\\n' \"$(grep -c '@' /etc/azbridge/azbridge_config.svc.yml 2>&1)\"; "
           "printf 'RESOLVE %s\\n' \"$(getent ahostsv4 " + NS + ".servicebus.windows.net | head -n 1 | cut -d ' ' -f 1)\"; "
           "journalctl -u azbridge -b 0 -o cat --no-pager | tail -n 60"),
}


def RC(jid):
    return {"kind": "read", "args": ["vm", "run-command", "invoke", *G, *VM, "--command-id", "RunShellScript",
                                     "--scripts", J[jid], *S, "--output", "json"]}


def W(kind, args, cost, undo, board):
    return {"kind": kind, "args": list(args), "cost": cost, "undo": undo, "board": board}


def RA(n, role, scope, sc_name):
    return W("role", ["role", "assignment", "create", "--assignee-object-id", "@VMPID@", "--assignee-principal-type",
                      "ServicePrincipal", "--role", role, "--scope", scope, *S, "--output", "json"], 0.0,
             "az role assignment delete --assignee <" + n + " assignee> --role '" + role + "' --scope " + scope +
             "  (owner sign-in; NOT run by this kit)",
             "OXPd mock client: role " + role + " for the server VM's identity (object id @VMPID8@...) on " + sc_name +
             ", made under the product owner's datasec-rd sign-in by an agent; A$0/month")


ROWS = {"R8": ("Azure Relay Listener", HCID, "Microsoft.Relay/namespaces/" + NS + "/hybridConnections/" + HC),
        "R9": ("Key Vault Secrets User", SECID, "Microsoft.KeyVault/vaults/" + KV + "/secrets/" + SECRET)}
SCOPES = {HCID, SECID}

ENTRIES = {
    "agent": {
        "account-show": R("account", "show", "--output", "json"),
        "outside": W("probe", ["group", "create", "--name", "oxpd2-boundary-probe-x143", "--location", "australiaeast", *S,
                               "--output", "json"], 0.0,
                     "(none: the probe must be refused; if it was made, the kit STOPS and Tuesday decides)", ""),
        "res-list": R("resource", "list", *G, *S, "--output", "json"),
        "ns-show": RS(P + "Microsoft.Relay/namespaces/" + NS),
        "nrs-show": RS(P + "Microsoft.Relay/namespaces/" + NS + "/networkRuleSets/default"),
        "hyco-show": RS(HCID),
        "ns-rules": R("relay", "namespace", "authorization-rule", "list", *G, "--namespace-name", NS, *S, "--output", "json"),
        "kv-list": R("keyvault", "secret", "list", "--vault-name", KV, "--query", "[].name", "--output", "json"),
        "whatif-stage": WI("stage"),
        "deploy-stage": {"kind": "refused", "args": [], "why": "the stage deploy ran once, by seat X142 (its ledger); it never runs again"},
        "deploy-open": {"kind": "refused", "args": [], "why": "Stamp S9 is HELD (the product owner has not ruled on the shared key); no open in this kit"},
        "dep-show": R("deployment", "group", "show", *G, "--name", DEPNAME + "-stage", *S, "--output", "json"),
        "vm-id": R("vm", "identity", "show", *G, *VM, *S, "--output", "json"),
        "kv-azb": W("secret", ["keyvault", "secret", "set", "--vault-name", KV, "--name", SECRET, "--file", "/dev/stdin",
                               "--encoding", "utf-8", "--output", "none"], 0.0,
                    "(none run) a new version of " + SECRET + " is never a delete; to stop azbridge at the next boot, Tuesday "
                    "decides between removing role R9 (the boot then reads HTTP 403 and skips azbridge) and a soft delete. NOT run by this kit",
                    "OXPd mock client: secret " + SECRET + " written to " + KV + " by the agent login (the server's azbridge "
                    "configuration from the repository, placeholders filled; no key, no connection string); A$0/month"),
        "restart-1": W("write", ["vm", "restart", *G, *VM, *S, "--output", "json"], 0.0, "(none: a restart)",
                       "OXPd mock client: " + VMNAME + " restarted so its boot enables azbridge; A$0"),
        "restart-2": W("write", ["vm", "restart", *G, *VM, *S, "--output", "json"], 0.0, "(none: a restart)",
                       "OXPd mock client: " + VMNAME + " restarted a second time (the first boot read the secret before its role reached the vault); A$0"),
        "vm-iv": R("vm", "get-instance-view", *G, *VM, "--query", "instanceView.statuses[].code", *S, "--output", "json"),
        "j1": RC("j1"),
        "ja": RC("ja"),
        "logout": {"kind": "logout", "args": ["logout"]},
        "acct-after": {"kind": "after", "args": ["account", "show", "--output", "json"]},
    },
    "owner": {
        "account-show": R("account", "show", "--output", "json"),
        "ra-r8": RA("R8", ROWS["R8"][0], HCID, ROWS["R8"][2]),
        "ra-r8-list": R("role", "assignment", "list", "--scope", HCID, "--fill-principal-name", "false", *S, "--output", "json"),
        "ra-r9": RA("R9", ROWS["R9"][0], SECID, ROWS["R9"][2]),
        "ra-r9-list": R("role", "assignment", "list", "--scope", SECID, "--fill-principal-name", "false", *S, "--output", "json"),
    },
}
PRE_PROOF = {"account-show", "outside", "logout", "acct-after"}
WRITE_KINDS = ("secret", "write", "role", "probe")  # no deploy kind: this tool holds no deploy
WRITE_VERBS = ("create", "update", "set", "delete", "purge", "deploy", "invoke", "start", "stop", "restart", "keys",
               "regenerate", "import", "upload", "add", "remove", "tag", "show-connection-string", "get-access-token")


def die(code, msg):
    print(msg)
    sys.exit(code)


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(p):
    with open(p, "rb") as f:
        return sha_bytes(f.read())


def atomic_write(path, body):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp-x143"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(body)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def check_lane(lane, real):
    if real and os.path.realpath(lane) != os.path.realpath(LANE):
        die(4, "REFUSED: the lane folder must be " + LANE + ": " + lane)
    return LANE if real else lane


def mask_ip(ip):
    return re.sub(r"^(\d+\.\d+\.\d+)\.\d+(/\d+)?$", lambda m: m.group(1) + ".x" + (m.group(2) or ""), str(ip))


def mask_text(t, ip):
    if ip:
        t = t.replace(ip, mask_ip(ip))
    return JWT.sub("<token masked>", t)


def spawn(argv, **kw):
    SPAWNED.append(list(argv))
    return subprocess.run(argv, **kw)


SPAWNED = []  # every argv this process starts (the selftest reads it)


class Proc:
    def __init__(self, rc, out, err=""):
        self.returncode, self.stdout, self.stderr = rc, out, err


def load_ip(lane):
    try:
        d = json.load(open(os.path.join(lane, "egress.json")))
        a = ipaddress.ip_address(d["ip"])
        if a.version == 4 and a.is_global:
            return str(a)
    except (OSError, ValueError, KeyError, TypeError):
        pass
    die(4, "REFUSED: <lane>/egress.json missing or not a global IPv4 address (run `import` first)")


def azb_fill(text):
    for k, v in AZB_FILL.items():
        if text.count(k) < 1:
            return None, "placeholder %s not found" % k
        text = text.replace(k, v)
    if "@" in text:
        return None, "an @ remains after the fill (a placeholder this tool does not fill)"
    if re.search(r"(?i)SharedAccess|ConnectionString|Key\s*:", text):
        return None, "the file names a key or a connection string"
    return text, "ok"


def azb_ok(text):
    """the filled configuration as imported: no `@`, no key or connection-string field, the namespace and connection named"""
    if "@" in text:
        return False, "an @ remains"
    if re.search(r"(?i)SharedAccess|ConnectionString|Key\s*:", text):
        return False, "the file names a key or a connection string"
    if ("sb://" + NS + ".servicebus.windows.net/") not in text or ('"' + HC + '"') not in text:
        return False, "the file does not name the namespace endpoint and the hybrid connection"
    return True, "ok"


# ---------- import (READ ONLY from seat X142's lane) ----------

def do_import(lane, real=True, src=X142, imports=IMPORTS, status=X142_STATUS, x142_write=X142_WRITE, write=True):
    lane = check_lane(lane, real)
    if os.path.realpath(src) == os.path.realpath(lane):
        die(4, "IMPORT: REFUSED the source is this lane")
    if os.path.exists(os.path.join(lane, "x142-ledger.json")):
        die(4, "IMPORT: REFUSED this lane imported before (one import)")
    ll = last_line(status)
    if ll is None or not ll.startswith("STOPPED:"):
        die(4, "IMPORT: REFUSED seat X142's STATUS last line does not start STOPPED: (%s)" % (str(ll)[:80]))
    print("X142-LAST-LINE: starts STOPPED: (%d characters)" % len(ll))
    bodies = {}
    for s_rel, d_rel, pin in imports:
        sp = os.path.join(src, s_rel)
        try:
            b = open(sp, "rb").read()
        except OSError:
            die(4, "IMPORT: REFUSED %s is missing in X142's lane" % s_rel)
        h = sha_bytes(b)
        if pin is not None and h != pin:
            die(4, "IMPORT: REFUSED %s sha256 %s... is not its pin %s..." % (s_rel, h[:16], pin[:16]))
        if os.path.exists(os.path.join(lane, d_rel)):
            die(4, "IMPORT: REFUSED %s exists in this lane" % d_rel)
        bodies[d_rel] = b
        print("IMPORT-FILE %s -> %s: %s" % (s_rel, d_rel, ("sha256 %s... = pin" % h[:16]) if pin else "checked by structure below"))
    # structure: X142's ledger holds exactly the stage deploy; its judge record PASS/EQUAL on the stage set's pins
    led = json.loads(bodies["x142-ledger.json"].decode("utf-8"))
    if [(e.get("entry"), e.get("monthly")) for e in led] != [x142_write]:
        die(4, "IMPORT: REFUSED X142's ledger is not exactly one %s at A$%.2f" % x142_write)
    js = json.loads(bodies["x142-judge-stage.json"].decode("utf-8"))
    inp = json.loads(bodies["whatif/stage/inputs.json"].decode("utf-8"))
    if js.get("verdict") != "PASS" or js.get("shape") != "EQUAL" or js.get("main") != inp.get("main") or js.get("parameters") != inp.get("parameters"):
        die(4, "IMPORT: REFUSED X142's judge record is not PASS/EQUAL on the stage set it built")
    if inp.get("main") != sha_bytes(bodies["whatif/stage/main.json"]) or inp.get("parameters") != sha_bytes(bodies["whatif/stage/parameters.json"]):
        die(4, "IMPORT: REFUSED the stage set's files are not the ones X142's inputs.json names")
    ok, why = azb_ok(bodies["azbridge-config.yml"].decode("utf-8"))
    if not ok:
        die(4, "IMPORT: REFUSED azbridge-config.yml: " + why)
    try:
        ipv = json.loads(bodies["egress.json"].decode("utf-8"))["ip"]
        a = ipaddress.ip_address(ipv)
        pv = json.loads(bodies["whatif/stage/parameters.json"].decode("utf-8"))["parameters"]["relayAllowedIpAddress"]["value"]
    except (ValueError, KeyError, TypeError):
        die(4, "IMPORT: REFUSED egress.json or the stage parameters do not hold one address")
    if a.version != 4 or not a.is_global or pv != ipv:
        die(4, "IMPORT: REFUSED the egress record is not the global IPv4 address the stage parameters hold")
    for rel in ("logs/x142-wi-base.rc", "logs/x142-wi-stagepost.rc"):
        if bodies[rel].strip() != b"0":
            die(4, "IMPORT: REFUSED %s is not 0" % rel)
    for d_rel, b in (bodies.items() if write else ()):
        path = os.path.join(lane, d_rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        tmp = path + ".tmp-x143"
        with open(tmp, "wb") as f:
            f.write(b)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    print("IMPORT-CHECK ledger: 1 write (%s A$%.2f); judge record PASS EQUAL; stage set = inputs; azbridge-config no @ no key; "
          "egress = the stage parameters' address (%s)" % (x142_write[0], x142_write[1], mask_ip(ipv)))
    print("IMPORT: OK %d files from X142's lane (read only), %d by pin, %d by structure" % (
        len(bodies), sum(1 for x in imports if x[2]), sum(1 for x in imports if not x[2])))
    return 0


# ---------- the state after X142's stage deploy (F-resume Step 1) ----------

def state_judge(ns, nrs, ip, out=print):
    fails = []
    pr = (ns or {}).get("properties") or {}
    conns = [((c.get("properties") or {}).get("privateLinkServiceConnectionState") or {}).get("status") for c in pr.get("privateEndpointConnections") or []]
    out("STATE namespace publicNetworkAccess %s; privateEndpointConnections %s" % (pr.get("publicNetworkAccess"), conns))
    if pr.get("publicNetworkAccess") != "Disabled":
        fails.append("namespace publicNetworkAccess %s" % pr.get("publicNetworkAccess"))
    if not conns or any(c != "Approved" for c in conns):
        fails.append("a private endpoint connection is not Approved")
    rp = (nrs or {}).get("properties") or {}
    rules = rp.get("ipRules") or []
    out("STATE rule set defaultAction %s; ipRules %d %s; publicNetworkAccess %s; trustedServiceAccessEnabled %s; virtualNetworkRules %d" % (
        rp.get("defaultAction"), len(rules), [mask_ip(str(r.get("ipMask"))) + " " + str(r.get("action")) for r in rules],
        rp.get("publicNetworkAccess"), rp.get("trustedServiceAccessEnabled"), len(rp.get("virtualNetworkRules") or [])))
    if rp.get("defaultAction") != "Deny":
        fails.append("rule set defaultAction %s" % rp.get("defaultAction"))
    if len(rules) != 1:
        fails.append("rule set holds %d IP rules" % len(rules))
    elif str(rules[0].get("ipMask", "")) not in (ip, ip + "/32") or rules[0].get("action") != "Allow":
        fails.append("the one IP rule is not Allow for the imported address")
    if rp.get("publicNetworkAccess") != "Disabled":
        fails.append("rule set publicNetworkAccess %s" % rp.get("publicNetworkAccess"))
    if rp.get("trustedServiceAccessEnabled") is not False:
        fails.append("trusted services not off")
    if rp.get("virtualNetworkRules") or []:
        fails.append("virtual network rules present")
    if fails:
        out("STATE: FAIL %d (%s)" % (len(fails), "; ".join(fails)))
        return 1
    out("STATE: PASS (namespace Disabled, connection Approved; rule set Deny, ONE rule for the imported address, public Disabled)")
    return 0


def do_state(lane, lns, lrs, real=True):
    lane = check_lane(lane, real)
    r1, o1 = load_out(lane, lns)
    r2, o2 = load_out(lane, lrs)
    c1 = (open(os.path.join(lane, "logs", lns + ".cmd")).read() if r1 is not None else "")
    c2 = (open(os.path.join(lane, "logs", lrs + ".cmd")).read() if r2 is not None else "")
    if r1 != "0" or r2 != "0" or c1.rstrip("\n") != "az " + " ".join(ENTRIES["agent"]["ns-show"]["args"]) or \
            c2.rstrip("\n") != "az " + " ".join(ENTRIES["agent"]["nrs-show"]["args"]):
        die(1, "STATE: FAIL (the two labels are not rc-0 answers of ns-show and nrs-show)")
    try:
        ns, nrs = json.loads(o1), json.loads(o2)
    except ValueError:
        die(1, "STATE: FAIL (no JSON)")
    return state_judge(ns, nrs, load_ip(lane))


# ---------- gate ----------

def last_line(path):
    try:
        lines = [l.rstrip("\n") for l in open(path, encoding="utf-8") if l.strip()]
    except OSError:
        return None
    return lines[-1] if lines else ""


def gate_check(lane, ended=ENDED, pgrep_out=None, panes_out=None):
    for path, mark in ended:
        ll = last_line(path)
        if ll is None:
            return False, "the STATUS file of %s is missing" % mark
        if not ll.startswith(TERMINAL):
            return False, "seat %s has not ended (its last line: %s)" % (mark, ll[:100])
    if pgrep_out is None:
        pgrep_out = spawn([PGREP, "-fl", "Caskroom/azure-cli"], capture_output=True, text=True).stdout
    if pgrep_out.strip():
        return False, "an az process runs: " + pgrep_out.strip().splitlines()[0][:120]
    if panes_out is None:
        p = spawn([TMUX, "list-panes", "-a", "-F", "#{pane_id} #{@cockpit_name}"], capture_output=True, text=True)
        if p.returncode != 0:
            return False, "tmux list-panes rc %d" % p.returncode
        panes_out = p.stdout
    try:
        beside = [l.strip() for l in open(os.path.join(lane, "beside.txt"), encoding="utf-8") if l.strip()]
    except OSError:
        return False, "<lane>/beside.txt is missing (Step 0 writes it from Stamp S3)"
    others = []
    for line in panes_out.splitlines():
        parts = line.split(" ", 1)
        name = parts[1].strip() if len(parts) > 1 else ""
        if "oxpd2" in name.lower() and name != OWN_PANE and name not in beside:
            others.append(name)
    if others:
        return False, "another OXPd2 pane runs: " + ", ".join(others)
    return True, "%s ended, no az process, OXPd2 panes beside: %s" % (", ".join(m for _, m in ended), ", ".join(beside) or "none")


def do_gate(lane, real=True, **kw):
    lane = check_lane(lane, real)
    ok, why = gate_check(lane, **kw)
    if not ok:
        die(7, "GATE: SHUT " + why)
    atomic_write(os.path.join(lane, "gate.json"), json.dumps({"open": why}) + "\n")
    print("GATE: OPEN (%s)" % why)
    return 0


# ---------- ids, identity, login ----------

def do_ids(lane, real=True, record=RECORD):
    lane = check_lane(lane, real)
    try:
        line = [l for i, l in enumerate(open(record[0], encoding="utf-8"), 1) if i == record[1]][0]
    except (OSError, IndexError):
        die(4, "IDS: REFUSED the record line cannot be read")
    if TENANT not in line or SUB not in line:
        die(4, "IDS: REFUSED the record line does not name the pinned tenant and subscription")
    atomic_write(os.path.join(lane, "ids.json"), json.dumps({"tenant": TENANT, "subscription": SUB}) + "\n")
    print("RECORD %s:%d names both" % record)
    print("IDS: OK tenant %s subscription %s" % (TENANT, SUB))
    return 0


def env_for(cfg):
    env = {k: v for k, v in os.environ.items() if not k.startswith("AZURE_")}
    env["AZURE_CONFIG_DIR"] = cfg
    env["AZURE_CORE_COLLECT_TELEMETRY"] = "no"
    return env


def mask(t, values):
    n = 0
    for v in sorted({x for x in values if x}, key=len, reverse=True):
        c = t.count(v)
        if c:
            n += c
            t = t.replace(v, REDACT)
    return t, n


def save(lane, label, p, shown, values):
    logdir = os.path.join(lane, "logs")
    os.makedirs(logdir, exist_ok=True)
    out, n1 = mask(p.stdout, values)
    err, n2 = mask(p.stderr, values)
    for ext, body in ((".out", out), (".err", err), (".rc", "%d\n" % p.returncode), (".cmd", "az " + shown + "\n")):
        atomic_write(os.path.join(logdir, label + ext), body)
    ip = None
    try:
        ip = json.load(open(os.path.join(lane, "egress.json"))).get("ip")
    except (OSError, ValueError, AttributeError):
        pass
    print("CMD: az " + mask_text(shown, ip))
    print("RC %d" % p.returncode)
    print("SECRET-IN-OUTPUT: stdout %d, stderr %d (each replaced before print and save)" % (n1, n2))
    print("STDERR-BEGIN\n" + mask_text(err.rstrip("\n")[:4000], ip) + "\nSTDERR-END")
    print("STDOUT: %d bytes saved to %s.out" % (len(out), os.path.join(logdir, label)))
    return n1 + n2


def read_sp(spfile):
    d = json.load(open(spfile, encoding="utf-8"))
    for k in ("appId", "tenant", "password"):
        if not isinstance(d.get(k), str) or not d[k]:
            die(4, "REFUSED: the login file lacks the field " + k)
    return d["appId"], d["tenant"], d["password"]


def identity_ok(raw, mode, appid):
    try:
        d = json.loads(raw)
    except ValueError:
        return False, ["FAIL account show did not answer JSON"]
    u = d.get("user") or {}
    if mode == "agent":
        who = ("user is the agent login (servicePrincipal named the login file's appId)",
               str(u.get("type", "")).lower() == "serviceprincipal" and u.get("name") == appid)
    else:
        who = ("user is a user account of the datasec-rd.com domain (name masked)",
               str(u.get("type", "")).lower() == "user" and str(u.get("name", "")).lower().endswith(OWNER_DOMAIN))
    rows = [("tenantId equals ids", d.get("tenantId") == TENANT), ("id (subscription) equals ids", d.get("id") == SUB), who]
    return all(g for _, g in rows), [("PASS " if g else "FAIL ") + n for n, g in rows]


def run_with_tty_secret(argv, env, secret, prompt=b"Password:", timeout=300):
    import pty, select, signal, time
    SPAWNED.append(list(argv))
    pid, fd = pty.fork()
    if pid == 0:
        try:
            os.execve(argv[0], argv, env)
        finally:
            os._exit(127)
    out, sent, end = b"", False, time.time() + timeout
    while True:
        if time.time() > end:
            os.kill(pid, signal.SIGKILL)
            out += b"\n[dep2337: timed out]\n"
            break
        r, _, _ = select.select([fd], [], [], 1.0)
        if fd in r:
            try:
                data = os.read(fd, 4096)
            except OSError:
                break
            if not data:
                break
            out += data
            if not sent and prompt in out:
                os.write(fd, secret.encode("utf-8") + b"\n")
                sent = True
    _, status = os.waitpid(pid, 0)
    os.close(fd)
    rc = os.waitstatus_to_exitcode(status)
    note = "" if sent else "[dep2337: az showed no Password prompt; nothing was written to it]\n"
    return Proc(rc, out.decode("utf-8", "replace").replace("\r\n", "\n"), note)


def do_login(lane, real=True, az=AZ, cfgs=CFG, spfile=SPFILE, gate_kw=None):
    lane = check_lane(lane, real)
    if os.path.exists(os.path.join(lane, "logs", "login.rc")):
        die(3, "REFUSED: this lane logged in before (one login)")
    ok, why = gate_check(lane, **(gate_kw or {}))
    if not ok:
        die(7, "GATE: SHUT " + why)
    print("GATE: OPEN (%s)" % why)
    if not os.path.exists(os.path.join(lane, "ids.json")):
        die(4, "REFUSED: run `ids` first")
    app, tenant, pw = read_sp(spfile)
    if tenant != TENANT:
        die(4, "REFUSED: the login file's tenant is not the pinned tenant")
    argv = [az, "login", "--service-principal", "--username", app, "--tenant", tenant, "--output", "json"]
    env = env_for(cfgs["agent"])
    if any(pw in v for v in env.values()):
        die(4, "REFUSED: the secret is in the environment")
    p = run_with_tty_secret(argv, env, pw)
    save(lane, "login", p, "login --service-principal --username " + app + " --tenant " + tenant +
         " --output json (secret written to az's own prompt on a pseudo-terminal, never on argv)", [pw])
    return p.returncode


# ---------- ledger ----------

def ledger_load(lane):
    p = os.path.join(lane, "ledger.json")
    if os.path.isfile(p):
        return json.load(open(p, encoding="utf-8"))
    return []


def write_records(lane, ledger, existing):
    atomic_write(os.path.join(lane, "ledger.json"), json.dumps(ledger, indent=2) + "\n")
    tot = sum(e["monthly"] for e in ledger)
    undo = ["# UNDO B2339 (newest first; NOT run by the kit; Tuesday's)", ""]
    board = ["# BOARD LINES B2339 (Tuesday posts them from STATUS; the seat never posts)", ""]
    for e in ledger:
        if e.get("board"):
            board.append("- " + e["board"] + " | this lane A$%.2f; the environment A$%.2f of A$%.0f" % (tot, existing + tot, CEILING))
    for e in reversed(ledger):
        undo.append("- [" + e["label"] + "] " + e["undo"])
    atomic_write(os.path.join(lane, "UNDO.md"), "\n".join(undo) + "\n")
    atomic_write(os.path.join(lane, "BOARD.md"), "\n".join(board) + "\n")
    return tot


def proof_on_record(logdir):
    try:
        rc = open(os.path.join(logdir, "outside.rc")).read().strip()
        err = open(os.path.join(logdir, "outside.err"), encoding="utf-8").read()
    except OSError:
        return False, "the boundary probe has not run (run `run agent <lane> outside outside` first)"
    if rc == "0" or "AuthorizationFailed" not in err:
        return False, "the boundary probe was not refused with AuthorizationFailed"
    return True, "refused"


def load_principal(lane):
    try:
        d = json.load(open(os.path.join(lane, "principals.json"), encoding="utf-8"))
        if re.fullmatch(GUID, d["vm"]):
            return d["vm"]
    except (OSError, ValueError, KeyError, TypeError):
        pass
    die(4, "REFUSED: <lane>/principals.json missing (run `principals` after dep-show and " + VMID_LABEL + ")")


# ---------- run ----------

def do_run(mode, lane, label, entry, real=True, az=AZ, cfgs=CFG, spfile=SPFILE, gate_kw=None, existing=EXISTING,
           compiled=COMPILED, azb_sha=AZB_SHA):
    lane = check_lane(lane, real)
    if mode not in ENTRIES:
        die(3, "REFUSED: mode must be agent or owner")
    if entry not in ENTRIES[mode]:
        die(3, "REFUSED: no entry %s in mode %s" % (entry, mode))
    if ENTRIES[mode][entry]["kind"] == "refused":
        die(3, "REFUSED: %s is not run by this tool: %s; nothing was sent" % (entry, ENTRIES[mode][entry]["why"]))
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,40}", label) or label.endswith("-id") or label == "login":
        die(3, "REFUSED: bad label " + label)
    logdir = os.path.join(lane, "logs")
    if os.path.exists(os.path.join(logdir, label + ".rc")):
        die(3, "REFUSED: label used before: " + label)
    if not os.path.exists(os.path.join(lane, "ids.json")):
        die(4, "REFUSED: run `ids` first")
    e = ENTRIES[mode][entry]
    kind = e["kind"]
    cfg = cfgs[mode]
    app, _, pw = read_sp(spfile)
    values = [pw]
    if kind != "after":
        ok, why = gate_check(lane, **(gate_kw or {}))
        if not ok:
            die(7, "GATE: SHUT " + why)
        print("GATE: OPEN (%s)" % why)
        p0 = spawn([az, "account", "show", "--output", "json"], env=env_for(cfg), capture_output=True, text=True)
        save(lane, label + "-id", p0, "account show --output json", values)
        good, rows = identity_ok(p0.stdout if p0.returncode == 0 else "", mode, app)
        for r in rows:
            print("IDENTITY " + r)
        if not good:
            die(5, "IDENTITY: FAIL (nothing run)")
        print("IDENTITY: PASS")
        if entry not in PRE_PROOF:
            good, why = proof_on_record(logdir)
            if not good:
                die(5, "BOUNDARY: REFUSED " + why + "; nothing was sent")
            print("BOUNDARY: on record")
    args = [a.replace("@LANE@", lane) for a in e["args"]]
    stdin_text = None
    if kind == "whatif":
        d = os.path.join(lane, "whatif", e["set"])
        try:
            rec = json.load(open(os.path.join(d, "inputs.json")))
        except (OSError, ValueError):
            die(4, "REFUSED: the set %s was not built" % e["set"])
        mj, pj = sha_file(os.path.join(d, "main.json")), sha_file(os.path.join(d, "parameters.json"))
        print("INPUT sha256 %s main.json (pin %s)" % (mj, compiled[e["set"]]))
        print("INPUT sha256 %s parameters.json (built %s)" % (pj, rec.get("parameters")))
        if mj != compiled[e["set"]] or mj != rec.get("main") or pj != rec.get("parameters"):
            die(4, "REFUSED: the set's files are not the ones X142 built (import them first)")
    if kind == "role":
        pid = load_principal(lane)
        scope = args[args.index("--scope") + 1]
        if scope not in SCOPES:
            die(3, "REFUSED: a role scope outside the two pinned scopes: " + scope)
        args = [a.replace("@VMPID@", pid) for a in args]
    if kind == "secret":
        try:
            stdin_text = open(os.path.join(lane, "azbridge-config.yml"), encoding="utf-8").read()
        except OSError:
            die(4, "REFUSED: run `import` first")
        filled, why = azb_fill(stdin_text) if "@" in stdin_text else (stdin_text, "ok")
        if filled is None or "@" in stdin_text:
            die(4, "REFUSED: the configuration still holds a placeholder")
        ok, why = azb_ok(stdin_text)
        if not ok or sha_bytes(stdin_text.encode()) != azb_sha:
            die(4, "REFUSED: the configuration is not the imported one (%s; sha256 pin %s)" % (why, azb_sha[:8]))
        print("VALUE: <lane>/azbridge-config.yml sha256 %s, %d lines, on standard input" % (sha_bytes(stdin_text.encode()), len(stdin_text.splitlines())))
    ledger = ledger_load(lane)
    if kind in WRITE_KINDS:
        if any(x["entry"] == entry for x in ledger) or (kind == "probe" and os.path.exists(os.path.join(logdir, "outside.rc"))):
            die(3, "REFUSED: " + entry + " ran before in this lane (each write once)")
        tot = sum(x["monthly"] for x in ledger)
        new = existing + tot + e["cost"]
        print("COST: this write A$%.2f/month; this lane so far A$%.2f; the environment after A$%.2f; ceiling A$%.0f" % (
            e["cost"], tot, new, CEILING))
        if new > CEILING + 1e-9:
            die(6, "COST: OVER; nothing was sent")
        print("COST: UNDER")
    p = spawn([az] + args, env=env_for(cfg), capture_output=True, text=True, input=stdin_text)
    shown = " ".join(args) + ("  (value on standard input)" if stdin_text is not None else "")
    if kind == "read" and args[:3] == ["vm", "run-command", "invoke"]:
        shown = " ".join(args[:args.index("--scripts") + 1]) + " <the " + entry + " script, %d characters> " % len(args[args.index("--scripts") + 1]) + " ".join(args[args.index("--scripts") + 2:])
    save(lane, label, p, shown, values)
    if kind == "after":
        gone = p.returncode != 0 and re.search(r"(?i)az login|no subscription|please run", p.stderr)
        print("LOGGED-OUT: " + ("PASS" if gone else "FAIL"))
        return 0 if gone else 1
    if kind == "probe":
        if p.returncode == 0:
            print("BOUNDARY: BREACHED (rc 0: the probe group may exist; nothing deleted)")
            return 8
        if "AuthorizationFailed" in p.stderr:
            print("BOUNDARY: REFUSED AS REQUIRED (AuthorizationFailed)")
            return 0
        print("BOUNDARY: FAILED OTHERWISE (rc %d)" % p.returncode)
        return 8
    if kind in WRITE_KINDS and p.returncode == 0:
        row = {"label": label, "entry": entry, "mode": mode, "monthly": e["cost"], "undo": e["undo"], "board": e["board"]}
        if kind == "role":
            row["undo"] = row["undo"].replace("<R8 assignee>", pid).replace("<R9 assignee>", pid)
            row["board"] = row["board"].replace("@VMPID8@", pid[:8])
        ledger.append(row)
        t = write_records(lane, ledger, existing)
        print("LEDGER: %d writes by this lane; A$%.2f/month new; the environment A$%.2f of A$%.0f; UNDO.md and BOARD.md rewritten" % (
            len(ledger), t, existing + t, CEILING))
    return p.returncode


# ---------- judge (wi2329.py's rules, unchanged) ----------

def flatten(delta, prefix=""):
    out = []
    for x in delta or []:
        path = (prefix + "." if prefix else "") + str(x.get("path"))
        if x.get("children"):
            out.append((path, x.get("propertyChangeType"), "<children>", "<children>"))
            out += flatten(x["children"], path)
        else:
            out.append((path, x.get("propertyChangeType"), json.dumps(x.get("before"), sort_keys=True),
                        json.dumps(x.get("after"), sort_keys=True)))
    return out


def rows_of(answer):
    rows = {}
    for c in answer.get("changes") or []:
        rid = str(c.get("resourceId", "")).lower()
        rows.setdefault(rid, []).append(c)
    return rows


def sig(c):
    s = {"changeType": c.get("changeType"), "leaves": sorted(flatten(c.get("delta")))}
    if c.get("changeType") == "Create":
        s["after"] = json.dumps(dict(c.get("after") or {}), sort_keys=True)
    return s


def short(rid):
    return rid.split("/providers/")[-1]


def base_rows(base):
    out = []
    for rid, cs in sorted(rows_of(base).items()):
        for c in cs:
            if c.get("changeType") != "NoChange":
                out.append("%s %s (%d property changes)" % (c.get("changeType"), short(rid), len(flatten(c.get("delta")))))
    return out


RS_KEYS = {"publicNetworkAccess", "defaultAction", "trustedServiceAccessEnabled", "ipRules", "virtualNetworkRules"}
EXPECT = {  # set -> (the namespace's added leaves, the rule set's publicNetworkAccess, defaultAction, base may list the rule set)
    "green": ([("properties.publicNetworkAccess", "Modify", '"Disabled"', '"Enabled"')], "Enabled", "Deny", False),
    "mAllow": ([("properties.publicNetworkAccess", "Modify", '"Disabled"', '"Enabled"')], "Enabled", "Allow", False),
    "stage": ([], "Disabled", "Deny", False),
    "open": ([("properties.publicNetworkAccess", "Modify", '"Disabled"', '"Enabled"')], "Enabled", "Deny", True),
}


def judge(base, other, setname, ip, out=print):
    fails = []
    ns_extra, want_pna, want_action, base_rs_ok = EXPECT[setname]
    for name, a in (("base", base), (setname, other)):
        if a.get("status") != "Succeeded" or a.get("error"):
            fails.append("%s answer status %s" % (name, a.get("status")))
        # gate B2336 m2 (1): a change listed only under potentialChanges is never passed unread
        if a.get("potentialChanges"):
            fails.append("%s answer holds %d potentialChanges" % (name, len(a["potentialChanges"])))
    rb, ro = rows_of(base), rows_of(other)
    for line in base_rows(base):
        out("BASE-ROW " + line)
    for rid in sorted(set(rb) | set(ro)):
        if len(rb.get(rid, [])) > 1 or len(ro.get(rid, [])) > 1:
            fails.append("a resource listed twice: " + short(rid))
    same = 0
    for rid in sorted(set(rb) | set(ro)):
        if rid in (NSID, NRSID):
            continue
        if rid not in rb or rid not in ro:
            fails.append("only in %s: %s" % ("base" if rid in rb else setname, short(rid)))
            out("DIFF only in %s: %s" % ("base" if rid in rb else setname, short(rid)))
            continue
        if sig(rb[rid][0]) != sig(ro[rid][0]):
            fails.append("differs: " + short(rid))
            out("DIFF %s: base %s, %s %s" % (short(rid), rb[rid][0].get("changeType"), setname, ro[rid][0].get("changeType")))
        else:
            same += 1
    nsb, nso = rb.get(NSID, [None])[0], ro.get(NSID, [None])[0]
    nextra = -1
    if nsb is None or nso is None:
        fails.append("the namespace is not in both answers")
    else:
        lb, lo = flatten(nsb.get("delta")), flatten(nso.get("delta"))
        if nsb.get("changeType") not in ("NoChange", "Modify"):
            fails.append("base namespace reads " + str(nsb.get("changeType")))
        extra = [l for l in lo if l not in lb]
        missing = [l for l in lb if l not in lo]
        nextra = len(extra)
        out("NAMESPACE base %s %d leaves; %s %s %d leaves; added %s; missing %d" % (
            nsb.get("changeType"), len(lb), setname, nso.get("changeType"), len(lo),
            [(l[0], l[1], l[2], l[3]) for l in extra], len(missing)))
        want_ct = "Modify" if (ns_extra or lb) else ("NoChange", "Modify")
        if (nso.get("changeType") not in (want_ct if isinstance(want_ct, tuple) else (want_ct,))) or extra != ns_extra or missing:
            fails.append("the namespace does not read exactly base's changes plus %s" % (
                "publicNetworkAccess Disabled -> Enabled" if ns_extra else "nothing"))
        # gate B2336 m2 (4): the namespace's planned state may differ from base's only in publicNetworkAccess
        ab = dict((nsb.get("after") or {}).get("properties") or {})
        ao = dict((nso.get("after") or {}).get("properties") or {})
        pb, po = ab.pop("publicNetworkAccess", None), ao.pop("publicNetworkAccess", None)
        if json.dumps(ab, sort_keys=True) != json.dumps(ao, sort_keys=True):
            fails.append("the namespace's planned properties differ beyond publicNetworkAccess")
            out("DIFF namespace after-only properties")
        if (nsb.get("after") or nso.get("after")) and po != ("Enabled" if ns_extra else pb):
            fails.append("the namespace's planned publicNetworkAccess is %s" % po)
    rsb = rb.get(NRSID, [None])[0]
    if rsb is not None and not (base_rs_ok and rsb.get("changeType") in ("NoChange", "Ignore")):
        fails.append("the base answer lists the rule set (%s)" % rsb.get("changeType"))
    nr = ro.get(NRSID, [None])[0]
    if nr is None:
        fails.append("the rule set default is not in the answer")
        kind = "absent"
    else:
        kind = nr.get("changeType")
        props = ((nr.get("after") or {}).get("properties") or {})
        rules = props.get("ipRules") or []
        got = {"publicNetworkAccess": props.get("publicNetworkAccess"), "defaultAction": props.get("defaultAction"),
               "trustedServiceAccessEnabled": props.get("trustedServiceAccessEnabled"),
               "ipRules": [{"ipMask": r.get("ipMask"), "action": r.get("action")} for r in rules]}
        exp = {"publicNetworkAccess": want_pna, "defaultAction": want_action, "trustedServiceAccessEnabled": False,
               "ipRules": [{"ipMask": ip, "action": "Allow"}]}
        for k in exp:
            g = got[k]
            if k == "ipRules":
                g = [{"ipMask": mask_ip(str(r["ipMask"])) if r["ipMask"] else r["ipMask"], "action": r["action"]} for r in g]
            out("RULESET %s %s: %s (expected %s) %s" % (kind, k, json.dumps(g),
                json.dumps(exp[k] if k != "ipRules" else [{"ipMask": mask_ip(ip), "action": "Allow"}]),
                "PASS" if got[k] == exp[k] else "FAIL"))
            if got[k] != exp[k]:
                fails.append("rule set " + k)
        # gate B2336 m2 (2) and (3): no key on an IP rule but ipMask and action; no property but the five known
        for r in rules:
            if set(r) - {"ipMask", "action"}:
                fails.append("an IP rule carries another key: %s" % sorted(set(r) - {"ipMask", "action"}))
        if set(props) - RS_KEYS:
            fails.append("the rule set's planned state carries another property: %s" % sorted(set(props) - RS_KEYS))
        if props.get("virtualNetworkRules") or []:
            fails.append("rule set holds virtual network rules")
        if kind not in ("Create", "Modify"):
            fails.append("the rule set reads " + str(kind))
        if kind == "Modify":
            allowed = ("properties.publicNetworkAccess", "properties.defaultAction", "properties.trustedServiceAccessEnabled",
                       "properties.ipRules")
            for l in flatten(nr.get("delta")):
                if l[1] != "NoEffect" and not l[0].startswith(allowed):
                    fails.append("rule set leaf outside the change: " + l[0])
                    out("DIFF rule set leaf %s %s" % (l[0], l[1]))
                # gate B2336 m2 (5): a delta leaf under ipRules must agree with the planned state
                if l[0].startswith("properties.ipRules") and l[3] not in ("<children>", "null"):
                    v = json.loads(l[3])
                    vals = [v] if isinstance(v, str) else [x.get("ipMask") for x in v if isinstance(x, dict)] if isinstance(v, list) else []
                    for x in vals:
                        if isinstance(x, str) and "." in x and x != ip:
                            fails.append("an ipRules delta leaf names another address")
    tag = "same %d, namespace +%d leaf, rule set %s" % (same, max(nextra, 0), kind)
    if fails:
        out("WHATIF-DIFF %s: FAIL %d (%s)" % (setname, len(fails), "; ".join(fails)))
        return 1, tag
    out("WHATIF-DIFF %s: PASS (%s)" % (setname, tag))
    return 0, tag


def shape(base, tag, expected_rows=None, expected_tag=S3_TAG):
    er = S3_BASE_ROWS if expected_rows is None else expected_rows
    got = base_rows(base)
    extra = [r for r in got if r not in er]
    missing = [r for r in er if r not in got]
    eq = not extra and not missing and len(got) == len(er) and tag == expected_tag
    return eq, "base rows %d (S3 %d), not in S3 %d, missing %d, tag %s" % (len(got), len(er), len(extra), len(missing),
                                                                           "equal" if tag == expected_tag else "'" + tag + "'")


def load_answer(lane, label):
    ld = os.path.join(lane, "logs")
    rc = open(os.path.join(ld, label + ".rc")).read().strip()
    if rc != "0":
        return None, rc
    return json.load(open(os.path.join(ld, label + ".out"))), rc


S3_TAGS = {"green": S3_TAG, "mAllow": S3_TAG, "stage": "same 23, namespace +0 leaf, rule set Modify"}


def do_judge(lane, lb, lo, setname, real=True):
    lane = check_lane(lane, real)
    if setname not in EXPECT:
        die(2, "judge: the set is stage, green, mAllow or open")
    a, rca = load_answer(lane, lb)
    b, rcb = load_answer(lane, lo)
    if a is None or b is None:
        die(1, "WHATIF-DIFF %s: FAIL 1 (a what-if rc not 0: %s %s, %s %s)" % (setname, lb, rca, lo, rcb))
    out = lambda s: print(s.replace("WHATIF-DIFF %s:" % setname, "WHATIF-DIFF %s %s:" % (lo, setname)))
    rc, tag = judge(a, b, setname, load_ip(lane), out=out)
    if setname == "open":
        sh = "NOT-APPLIED"
        print("S3-SHAPE %s: NOT-APPLIED (the base is the group after the stage deploy)" % lo)
    else:
        eq, why = shape(a, tag, expected_tag=S3_TAGS[setname])
        sh = "EQUAL" if eq else "DIFFERENT"
        print("S3-SHAPE %s: %s (%s)" % (lo, sh, why))
    print("JUDGE-RECORD: none (this tool holds no deploy)")
    return rc if rc else (0 if sh in ("EQUAL", "NOT-APPLIED") else 1)


ETAG_NAMED = ("properties.privateDnsZoneConfigs.0.etag",)  # the zone group's config etag seat X142 read re-issued


def etag_leaf(path):
    return path.endswith(".etag") or path in ETAG_NAMED


def etag_only(cb, cp):
    """F2: the two rows of one resource are the same but for server-set etag leaves whose `before` alone changed.
    Returns (True, [(path, leaf change type)]) or (False, why). Same row change type; not Create; the same leaf paths, each path once;
    a leaf that differs must be an etag leaf with the same change type and the same `after` in both answers."""
    if cb.get("changeType") != cp.get("changeType"):
        return False, "the row's change type differs"
    if cb.get("changeType") == "Create":
        return False, "a Create row is compared whole"
    lb, lp = flatten(cb.get("delta")), flatten(cp.get("delta"))
    db, dp = {l[0]: l for l in lb}, {l[0]: l for l in lp}
    if len(db) != len(lb) or len(dp) != len(lp):
        return False, "a leaf path is listed twice"
    if set(db) != set(dp):
        return False, "the leaf paths differ"
    paths = []
    for k in sorted(db):
        b, p = db[k], dp[k]
        if b == p:
            continue
        if etag_leaf(k) and b[1] == p[1] and b[3] == p[3] and b[2] != p[2]:
            paths.append((k, b[1]))
            continue
        return False, "leaf %s differs beyond an etag's before" % k
    return (True, paths) if paths else (False, "no etag leaf explains the difference")


def postjudge(base, post, ip, out=print):
    fails, l2 = [], None
    if post.get("status") != "Succeeded" or post.get("error"):
        fails.append("post answer status %s" % post.get("status"))
    if post.get("potentialChanges"):
        fails.append("post answer holds %d potentialChanges" % len(post["potentialChanges"]))
    rb, rp = rows_of(base), rows_of(post)
    for rid in sorted(set(rb) | set(rp)):
        if len(rb.get(rid, [])) > 1 or len(rp.get(rid, [])) > 1:
            fails.append("a resource listed twice: " + short(rid))
    same = reissued = 0
    for rid in sorted(set(rb) | set(rp)):
        if rid in (NSID, NRSID):
            continue
        if rid not in rb or rid not in rp:
            fails.append("only in %s: %s" % ("base" if rid in rb else "post", short(rid)))
            continue
        if sig(rb[rid][0]) != sig(rp[rid][0]):
            ok, why = etag_only(rb[rid][0], rp[rid][0])
            if ok:
                reissued += 1
                for k, lct in why:
                    out("ETAG-REISSUED %s %s (leaf %s in both, row %s in both; after equal; only before re-issued)" % (
                        short(rid), k, lct, rb[rid][0].get("changeType")))
                continue
            fails.append("differs: " + short(rid))
            out("DIFF %s: base %s, post %s (%s)" % (short(rid), rb[rid][0].get("changeType"), rp[rid][0].get("changeType"), why))
        else:
            same += 1
    nsb, nsp = rb.get(NSID, [None])[0], rp.get(NSID, [None])[0]
    if nsb is None or nsp is None:
        fails.append("the namespace is not in both answers")
    else:
        lb, lp = sorted(flatten(nsb.get("delta"))), sorted(flatten(nsp.get("delta")))
        out("NAMESPACE base %s %d leaves; post %s %d leaves" % (nsb.get("changeType"), len(lb), nsp.get("changeType"), len(lp)))
        if lb != lp:
            fails.append("the namespace's leaves after the deploy are not base's")
    nr = rp.get(NRSID, [None])[0]
    if nr is None:
        fails.append("the rule set is not in the post answer")
        kind = "absent"
    else:
        kind = nr.get("changeType")
        leaves = [l for l in flatten(nr.get("delta")) if l[1] != "NoEffect" and l[2] != "<children>"]
        out("RULESET post %s, %d leaves not NoEffect" % (kind, len(leaves)))
        if kind not in ("NoChange", "Modify"):
            fails.append("the rule set reads " + str(kind))
        for l in leaves:
            if l[0].startswith("properties.ipRules") and l[0].endswith("ipMask"):
                b, a = json.loads(l[2]), json.loads(l[3])
                if isinstance(b, str) and isinstance(a, str) and b.split("/")[0] == a.split("/")[0] == ip:
                    l2 = (mask_ip(b), mask_ip(a))
                    continue
            fails.append("rule set leaf after the deploy: %s %s" % (l[0], l[1]))
    if fails:
        out("POST: FAIL %d (%s)" % (len(fails), "; ".join(fails)))
        return 1
    if l2:
        out("POST: L2 MASK FORM %s -> %s (Azure stores the address in another form; same %d, etag re-issued %d)" % (l2[0], l2[1], same, reissued))
        return 2
    out("POST: PASS (same %d, etag re-issued %d, namespace as base, rule set %s)" % (same, reissued, kind))
    return 0


def do_postjudge(lane, lb, lp, real=True):
    lane = check_lane(lane, real)
    a, rca = load_answer(lane, lb)
    b, rcb = load_answer(lane, lp)
    if a is None or b is None:
        die(1, "POST: FAIL 1 (a what-if rc not 0)")
    return postjudge(a, b, load_ip(lane), out=lambda s: print(s.replace("POST:", "POST %s:" % lp, 1)))


# ---------- reads of saved answers ----------

def load_out(lane, label):
    ld = os.path.join(lane, "logs")
    try:
        rc = open(os.path.join(ld, label + ".rc")).read().strip()
        return rc, open(os.path.join(ld, label + ".out"), encoding="utf-8").read()
    except OSError:
        return None, None


def saved_cmd_is(lane, label, mode, entry):
    try:
        return open(os.path.join(lane, "logs", label + ".cmd"), encoding="utf-8").read().rstrip("\n") == \
            "az " + " ".join(ENTRIES[mode][entry]["args"])
    except OSError:
        return False


def do_principals(lane, real=True, vmid_label=VMID_LABEL):
    lane = check_lane(lane, real)
    rc1, o1 = load_out(lane, "dep-show")
    rc2, o2 = load_out(lane, vmid_label)
    # F1: the two answers must be rc-0 logs that `run` wrote for the entries dep-show and vm-id
    if not saved_cmd_is(lane, "dep-show", "agent", "dep-show") or not saved_cmd_is(lane, vmid_label, "agent", "vm-id"):
        die(4, "PRINCIPALS: REFUSED the labels dep-show and %s are not run's answers of the entries dep-show and vm-id" % vmid_label)
    try:
        a = json.loads(o1)["properties"]["outputs"]["serverPrincipalId"]["value"]
        st = json.loads(o1)["properties"]["provisioningState"]
        b = json.loads(o2)["principalId"]
    except (TypeError, ValueError, KeyError):
        die(4, "PRINCIPALS: REFUSED dep-show or %s is missing or not the expected answer" % vmid_label)
    print("DEPLOYMENT provisioningState %s" % st)
    if rc1 != "0" or rc2 != "0" or st != "Succeeded" or not re.fullmatch(GUID, str(a)) or a != b:
        die(4, "PRINCIPALS: REFUSED the deployment output and the VM's identity do not give one principal (%s... %s...)" % (str(a)[:8], str(b)[:8]))
    atomic_write(os.path.join(lane, "principals.json"), json.dumps({"vm": a}) + "\n")
    print("PRINCIPALS: OK vm %s... (the deployment's output and the VM's identity agree)" % a[:8])
    return 0


def do_rolecheck(lane, label, row, real=True):
    lane = check_lane(lane, real)
    if row not in ROWS:
        die(2, "rolecheck: R8 or R9")
    pid = load_principal(lane)
    role, scope, _ = ROWS[row]
    rc, o = load_out(lane, label)
    try:
        rows = json.loads(o)
    except (TypeError, ValueError):
        die(1, "ROLECHECK %s %s: FAIL (no answer)" % (label, row))
    n = sum(1 for r in rows if r.get("principalId") == pid and r.get("roleDefinitionName") == role and
            str(r.get("scope", "")).lower() == scope.lower())
    print("rows %d; of %s... with %s at the scope exactly: %d" % (len(rows), pid[:8], role, n))
    ok = rc == "0" and n == 1
    print("ROLECHECK %s %s: %s" % (label, row, "PASS" if ok else "FAIL"))
    return 0 if ok else 1


def rc_message(lane, label):
    rc, o = load_out(lane, label)
    try:
        return rc, json.loads(o)["value"][0]["message"]
    except (TypeError, ValueError, KeyError, IndexError):
        return rc, None


def do_bootcheck(lane, label, real=True):
    lane = check_lane(lane, real)
    rc, msg = rc_message(lane, label)
    if msg is None or rc != "0":
        die(1, "BOOT %s: FAILED (no run-command answer, rc %s)" % (label, rc))
    lines = [l for l in msg.splitlines() if "datasec-suite-boot:" in l]
    for l in lines:
        print("JOURNAL " + l.strip())
    failed = [l for l in lines if ": failed " in l]
    if failed:
        die(1, "BOOT %s: FAILED %s" % (label, failed[0].strip()))
    if not any("boot: ok done" in l for l in lines):
        die(1, "BOOT %s: RUNNING (no `boot: ok done` yet)" % label)
    m = [l for l in lines if "azbridge: skipped not configured" in l]
    if m:
        code = re.search(r"HTTP (\d{3})", m[0])
        print("BOOT %s: AZBRIDGE-SKIPPED %s" % (label, code.group(1) if code else "?"))
        return 2
    if any("azbridge: ok installed and enabled" in l for l in lines):
        print("BOOT %s: OK AZBRIDGE-ENABLED" % label)
        return 0
    die(1, "BOOT %s: FAILED (no azbridge line)" % label)


def do_azbcheck(lane, label, real=True):
    lane = check_lane(lane, real)
    rc, msg = rc_message(lane, label)
    if msg is None or rc != "0":
        die(1, "AZB %s: FAIL (no run-command answer, rc %s)" % (label, rc))
    ip = None
    try:
        ip = json.load(open(os.path.join(lane, "egress.json"))).get("ip")
    except (OSError, ValueError, AttributeError):
        pass
    msg = mask_text(msg, ip)
    for l in msg.splitlines():
        print("VM " + l)
    get = lambda k: (re.search(r"^" + k + r" (.*)$", msg, re.M) or [None, ""])[1].strip()
    fails = []
    if get("ENABLED") != "enabled":
        fails.append("not enabled")
    if get("ACTIVE") != "active":
        fails.append("not active")
    conf = get("CONF").split()
    if len(conf) < 2 or conf[0] != "600" or conf[1] != "root":
        fails.append("config mode or owner not 600 root")
    if get("CONF-AT") != "0":
        fails.append("the config holds an @")
    try:
        a = ipaddress.ip_address(get("RESOLVE"))
        if a not in ipaddress.ip_network("10.232.0.64/28"):
            fails.append("the namespace resolves outside the private endpoint subnet")
    except ValueError:
        fails.append("the namespace did not resolve")
    if fails:
        print("AZB %s: FAIL %d (%s)" % (label, len(fails), "; ".join(fails)))
        return 1
    print("AZB %s: PASS (enabled, active, config 600 root with no placeholder, the namespace resolves to the private endpoint)" % label)
    return 0


def do_hycocheck(lane, label, when, real=True):
    lane = check_lane(lane, real)
    rc, o = load_out(lane, label)
    try:
        pr = json.loads(o)["properties"]
    except (TypeError, ValueError, KeyError):
        die(1, "HYCO %s: FAIL (no answer)" % label)
    n, auth = pr.get("listenerCount"), pr.get("requiresClientAuthorization")
    print("HYCO %s listenerCount %s requiresClientAuthorization %s" % (label, n, auth))
    ok = rc == "0" and auth is True and isinstance(n, int) and ((n == 0) if when == "before" else (n >= 1))
    print("HYCO %s %s: %s" % (label, when, "PASS" if ok else "FAIL"))
    return 0 if ok else 1


def do_readout(lane, label, real=True):
    """Prints the facts of a saved read, by its entry (recorded in <label>.cmd), with the egress address masked."""
    lane = check_lane(lane, real)
    rc, o = load_out(lane, label)
    cmd = open(os.path.join(lane, "logs", label + ".cmd")).read()
    ip = None
    try:
        ip = json.load(open(os.path.join(lane, "egress.json"))).get("ip")
    except (OSError, ValueError, AttributeError):
        pass
    print("READOUT %s rc %s" % (label, rc))
    try:
        d = json.loads(o)
    except (TypeError, ValueError):
        print("READOUT %s: no JSON" % label)
        return 1
    if "resource list" in cmd:
        for r in sorted(d, key=lambda r: (r.get("type"), r.get("name"))):
            print("ROW %s | %s | %s" % (r.get("type"), r.get("name"), r.get("provisioningState")))
        print("ROWS %d" % len(d))
    elif "networkRuleSets" in cmd:
        pr = d.get("properties") or {}
        masks = [str(r.get("ipMask")) for r in pr.get("ipRules") or []]
        print("RULESET defaultAction %s; ipRules %d %s; publicNetworkAccess %s; trustedServiceAccessEnabled %s; suffix /32 %s" % (
            pr.get("defaultAction"), len(masks), [mask_ip(m) for m in masks], pr.get("publicNetworkAccess"),
            pr.get("trustedServiceAccessEnabled"), [m.endswith("/32") for m in masks]))
    elif "hybridConnections" in cmd:
        pr = d.get("properties") or {}
        print("HYCO listenerCount %s requiresClientAuthorization %s" % (pr.get("listenerCount"), pr.get("requiresClientAuthorization")))
    elif "Microsoft.Relay/namespaces" in cmd:
        pr = d.get("properties") or {}
        print("NAMESPACE publicNetworkAccess %s; provisioningState %s; status %s; privateEndpointConnections %s; disableLocalAuth %s" % (
            pr.get("publicNetworkAccess"), pr.get("provisioningState"), pr.get("status"),
            [((c.get("properties") or {}).get("privateLinkServiceConnectionState") or {}).get("status") for c in pr.get("privateEndpointConnections") or []],
            ("absent from the answer" if "disableLocalAuth" not in pr else pr.get("disableLocalAuth"))))
    elif "authorization-rule" in cmd:
        for r in d:
            print("RULE %s rights %s" % (r.get("name"), r.get("rights")))
        print("RULES %d" % len(d))
    elif "secret list" in cmd:
        print("SECRETS %s; %s present %s" % (sorted(d), SECRET, SECRET in d))
    else:
        print(mask_text(json.dumps(d)[:2000], ip))
    return 0


def do_ledger(lane, real=True):
    lane = check_lane(lane, real)
    led = ledger_load(lane)
    for e in led:
        print("WRITE %s %s %s A$%.2f" % (e["label"], e["mode"], e["entry"], e["monthly"]))
    tot = sum(e["monthly"] for e in led)
    print("LEDGER: %d writes; A$%.2f/month new; the environment A$%.2f of A$%.0f" % (len(led), tot, EXISTING + tot, CEILING))
    return 0


def do_list():
    n = bad = w = refused = 0
    for mode in ("agent", "owner"):
        for k, e in ENTRIES[mode].items():
            a = " ".join(e["args"])
            if e["args"][:3] == ["vm", "run-command", "invoke"]:
                a = a.replace(e["args"][e["args"].index("--scripts") + 1], "<script " + k + ">")
            print("%s %-14s %-7s az %s" % (mode.upper(), k, e["kind"], a))
            n += 1
            words = [x for x in e["args"] if not x.startswith("-") and "/" not in x and "@" not in x and " " not in x]
            if e["kind"] in WRITE_KINDS:
                w += 1
            elif e["kind"] == "refused":
                refused += 1
            elif e["kind"] in ("read", "whatif", "after") and any(x in WRITE_VERBS for x in words if not (x == "invoke" and e["args"][:2] == ["vm", "run-command"])):
                bad += 1
    print("LIST: %d entries (agent %d, owner %d), %d write entries, %d refused entries, %d write verbs in a read entry" % (
        n, len(ENTRIES["agent"]), len(ENTRIES["owner"]), w, refused, bad))
    return 0 if bad == 0 else 1


# ---------- selftest ----------

def selftest():
    res = []

    def case(name, good):
        res.append(bool(good))
        print(("PASS " if good else "FAIL ") + name)

    def code(fn, *a, **k):
        try:
            return fn(*a, **k)
        except SystemExit as e:
            return e.code

    root = tempfile.mkdtemp(prefix="b2339-dep-selftest-")
    lane = os.path.join(root, "lane")
    os.makedirs(os.path.join(lane, "logs"))
    ip = "8.8.4.4"  # a global IPv4 stand-in (import and load_ip admit only a global address); never the lab's
    q = lambda s: None
    # list
    case("list: 0 write verbs in a read entry", code(do_list) == 0)
    ENTRIES["agent"]["bad"] = R("group", "delete", "--name", "x")
    case("control: a planted delete in a read entry is counted by list", code(do_list) == 1)
    del ENTRIES["agent"]["bad"]
    case("list holds no deploy kind and no rollback (this tool holds no deploy)",
         not any(e["kind"] == "deploy" for m in ENTRIES.values() for e in m.values()) and "rollback" not in ENTRIES["agent"])
    # gate (X140, X141 and X142 must have ended)
    st = [os.path.join(root, "x%d.md" % n) for n in (140, 141, 142)]
    ended = ((st[0], "B2328-X140"), (st[1], "B2329-X141"), (st[2], "B2337-X142"))
    open(st[0], "w").write("x\nREADY B2328-X140: done\n")
    open(st[1], "w").write("x\nREADY B2329-X141: edcf9e33\n")
    open(st[2], "w").write("x\nSTOPPED: NEEDS TUESDAY the stage deploy landed\n")
    open(os.path.join(lane, "beside.txt"), "w").write("Datasec/OXPd2-X139\n")
    panes_ok = "%1 Datasec/OXPd2-X143\n%2 Datasec/OXPd2-X139\n%3 Datasec/NexusAI-N198\n"
    GK = dict(ended=ended, pgrep_out="", panes_out=panes_ok)
    case("gate OPEN: three seats ended, no az, only allowed panes", code(do_gate, lane, real=False, **GK) == 0)
    case("control: gate SHUT when another OXPd2 pane runs (X142's own name)",
         code(do_gate, lane, real=False, ended=ended, pgrep_out="", panes_out=panes_ok + "%4 Datasec/OXPd2-X142\n") == 7)
    case("control: gate SHUT when an az process runs",
         code(do_gate, lane, real=False, ended=ended, pgrep_out="9 /opt/homebrew/Caskroom/azure-cli/2.92.0/x\n", panes_out=panes_ok) == 7)
    open(st[2], "w").write("x\nWORKING: Step 5\n")
    case("control: gate SHUT while seat X142 works", code(do_gate, lane, real=False, **GK) == 7)
    open(st[2], "w").write("x\nSTOPPED: NEEDS TUESDAY the stage deploy landed\n")
    os.rename(os.path.join(lane, "beside.txt"), os.path.join(lane, "beside.off"))
    case("control: gate SHUT without beside.txt", code(do_gate, lane, real=False, **GK) == 7)
    os.rename(os.path.join(lane, "beside.off"), os.path.join(lane, "beside.txt"))
    # the azbridge configuration rules
    azsrc = ('# x\nAddressFamily : inet\nAzureRelayEndpoint : "sb://@RELAY_NAMESPACE@.servicebus.windows.net/"\nLogLevel : INFO\n'
             'RemoteForward :\n  - RelayName : "@SERVER_CONNECTION@"\n    Host : 127.0.0.1\n    HostPort : 443\n')
    azcfg = azb_fill(azsrc)[0]
    case("azb_fill fills the two placeholders; azb_ok admits the result", azcfg is not None and azb_ok(azcfg)[0])
    case("control: a third placeholder left is refused", azb_fill(azsrc + "X : \"@LAB_CONNECTOR_ADDRESS@\"\n")[0] is None)
    case("control: a key field is refused", azb_fill(azsrc + "AzureRelaySharedAccessKey : abc\n")[0] is None)
    case("control: azb_ok refuses a key field", not azb_ok(azcfg + "SharedAccessKey : abc\n")[0])
    case("control: azb_ok refuses a file naming another namespace", not azb_ok(azcfg.replace(NS, "other-relay"))[0])
    # import from a stand-in X142 lane (pins computed here; the real pins are the module's)
    src = os.path.join(root, "x142lane")
    sbody = {"whatif/stage/main.json": b'{"m":1}', "azbridge-config.yml": azcfg.encode()}
    sbody["whatif/stage/parameters.json"] = json.dumps({"parameters": {"relayAllowedIpAddress": {"value": ip}}}).encode()
    sbody["whatif/stage/inputs.json"] = json.dumps({"main": sha_bytes(sbody["whatif/stage/main.json"]),
                                                    "parameters": sha_bytes(sbody["whatif/stage/parameters.json"])}).encode()
    sbody["judge-stage.json"] = json.dumps({"verdict": "PASS", "shape": "EQUAL", "main": sha_bytes(sbody["whatif/stage/main.json"]),
                                            "parameters": sha_bytes(sbody["whatif/stage/parameters.json"])}).encode()
    sbody["ledger.json"] = json.dumps([{"label": "dstage", "entry": "deploy-stage", "monthly": 27.74}]).encode()
    sbody["egress.json"] = json.dumps({"ip": ip}).encode()
    for lab in ("wi-base", "wi-stagepost"):
        sbody["logs/%s.out" % lab] = b'{"status": "Succeeded", "changes": []}'
        sbody["logs/%s.rc" % lab] = b"0\n"
        sbody["logs/%s.cmd" % lab] = b"az deployment group what-if\n"
    for k, b in sbody.items():
        os.makedirs(os.path.dirname(os.path.join(src, k)), exist_ok=True)
        open(os.path.join(src, k), "wb").write(b)
    imps = tuple((s_, d_, (None if pin is None else sha_bytes(sbody[s_]))) for s_, d_, pin in IMPORTS)
    case("control: import refuses a source off its pin (the module's real pins)",
         code(do_import, lane, real=False, src=src, status=st[2]) == 4 and not os.path.exists(os.path.join(lane, "x142-ledger.json")))
    open(st[2], "w").write("x\nWORKING: Step 5\n")
    case("control: import refuses while X142's last line is not STOPPED:", code(do_import, lane, real=False, src=src, imports=imps, status=st[2]) == 4)
    open(st[2], "w").write("x\nSTOPPED: NEEDS TUESDAY the stage deploy landed\n")
    good_led = sbody["ledger.json"]
    open(os.path.join(src, "ledger.json"), "wb").write(json.dumps([]).encode())
    imps0 = tuple((s_, d_, (None if pin is None else sha_bytes(open(os.path.join(src, s_), "rb").read()))) for s_, d_, pin in IMPORTS)
    case("control: import refuses an X142 ledger without the stage deploy", code(do_import, lane, real=False, src=src, imports=imps0, status=st[2]) == 4)
    open(os.path.join(src, "ledger.json"), "wb").write(good_led)
    open(os.path.join(src, "egress.json"), "wb").write(json.dumps({"ip": "198.51.100.1"}).encode())
    case("control: import refuses an egress record that is not the stage parameters' address",
         code(do_import, lane, real=False, src=src, imports=imps, status=st[2]) == 4)
    open(os.path.join(src, "egress.json"), "wb").write(sbody["egress.json"])
    case("control: import refuses its own lane as the source", code(do_import, lane, real=False, src=lane, imports=imps, status=st[2]) == 4)
    case("import copies 13 files from the stand-in X142 lane", code(do_import, lane, real=False, src=src, imports=imps, status=st[2]) == 0
         and all(open(os.path.join(lane, d_), "rb").read() == sbody[s_] for s_, d_, _ in IMPORTS))
    case("control: a second import is refused", code(do_import, lane, real=False, src=src, imports=imps, status=st[2]) == 4)
    case("import wrote nothing into the X142 lane (its files unchanged)",
         all(open(os.path.join(src, k), "rb").read() == b for k, b in sbody.items()))
    # stub az: agent and owner identities by config folder; refuses --password; echoes stdin; answers the identity reads
    fakeaz = os.path.join(root, "az")
    acct_a, acct_o = os.path.join(root, "acct-a.json"), os.path.join(root, "acct-o.json")
    vmidf, depf = os.path.join(root, "vmid.json"), os.path.join(root, "dep.json")
    open(fakeaz, "w").write(
        "#!/usr/bin/env python3\nimport sys,os,json,hashlib\na=sys.argv[1:]\ncfg=os.environ.get('AZURE_CONFIG_DIR','')\n"
        "acct=json.load(open(%r if cfg.endswith('agent') else %r))\n"
        "if a[:1]==['login']:\n if any(x.startswith(('--password','-p')) for x in a): print('ARGV-PASSWORD'); sys.exit(3)\n"
        " import getpass; s=getpass.getpass('Password: '); print('GOT '+hashlib.sha256(s.encode()).hexdigest()); print(s); sys.exit(0)\n"
        "if a[:2]==['account','show']:\n print(json.dumps(acct)); sys.exit(0)\n"
        "if a[:2]==['group','create']:\n sys.stderr.write('ERROR: (AuthorizationFailed) no\\n'); sys.exit(1)\n"
        "if a[:3]==['keyvault','secret','set']:\n d=sys.stdin.read(); print('STDIN '+hashlib.sha256(d.encode()).hexdigest()); sys.exit(0)\n"
        "if a[:3]==['vm','identity','show']:\n print(open(%r).read()); sys.exit(0)\n"
        "if a[:3]==['deployment','group','show']:\n print(open(%r).read()); sys.exit(0)\n"
        "print('{}')\n" % (acct_a, acct_o, vmidf, depf))
    os.chmod(fakeaz, 0o755)
    spf = os.path.join(root, "sp.json")
    pw = "S3cr3t-" + "y" * 30
    appid = "11111111-2222-3333-4444-555555555555"
    json.dump({"appId": appid, "tenant": TENANT, "password": pw}, open(spf, "w"))
    rec = os.path.join(root, "rec.md")
    open(rec, "w").write("x\n- tenantId %s, id %s\n" % (TENANT, SUB))
    case("ids from a record line naming both", code(do_ids, lane, real=False, record=(rec, 2)) == 0)
    cfgs = {"agent": os.path.join(root, "cfg-agent"), "owner": os.path.join(root, "cfg-owner")}
    stub_compiled = {"stage": sha_bytes(sbody["whatif/stage/main.json"])}
    K = dict(real=False, az=fakeaz, cfgs=cfgs, spfile=spf, gate_kw=GK, compiled=stub_compiled, azb_sha=sha_bytes(azcfg.encode()))
    good_a = {"tenantId": TENANT, "id": SUB, "user": {"type": "servicePrincipal", "name": appid}}
    good_o = {"tenantId": TENANT, "id": SUB, "user": {"type": "user", "name": "owner@datasec-rd.com"}}
    json.dump(good_a, open(acct_a, "w"))
    json.dump(good_o, open(acct_o, "w"))
    SPAWNED.clear()
    case("login rc 0", code(do_login, lane, real=False, az=fakeaz, cfgs=cfgs, spfile=spf, gate_kw=GK) == 0)
    lo = open(os.path.join(lane, "logs", "login.out")).read() + open(os.path.join(lane, "logs", "login.err")).read()
    case("control: the secret is on no argv the tool started (%d argv recorded)" % len(SPAWNED),
         len(SPAWNED) >= 1 and not any(pw in x for a in SPAWNED for x in a))
    case("login gave az the secret at its own prompt (the stub's digest matches)", ("GOT " + hashlib.sha256(pw.encode()).hexdigest()) in lo)
    case("control: the secret echoed by the stub is replaced in login's logs", pw not in lo and REDACT in lo)
    case("control: a second login is refused", code(do_login, lane, real=False, az=fakeaz, cfgs=cfgs, spfile=spf, gate_kw=GK) == 3)
    case("run agent account-show", code(do_run, "agent", lane, "acct-1", "account-show", **K) == 0)
    case("control: an owner entry in agent mode is refused", code(do_run, "agent", lane, "x1", "ra-r8", **K) == 3)
    case("control: an agent write in owner mode is refused", code(do_run, "owner", lane, "x2", "kv-azb", **K) == 3)
    case("control: a read before the boundary proof is refused (exit 5)", code(do_run, "agent", lane, "rl-0", "res-list", **K) == 5)
    case("the boundary probe is refused as required", code(do_run, "agent", lane, "outside", "outside", **K) == 0)
    case("control: a second probe is refused", code(do_run, "agent", lane, "outside2", "outside", **K) == 3)
    case("run agent res-list after the proof", code(do_run, "agent", lane, "before", "res-list", **K) == 0)
    case("control: a label used twice is refused", code(do_run, "agent", lane, "before", "res-list", **K) == 3)
    json.dump({"tenantId": TENANT, "id": SUB, "user": {"type": "user", "name": "someone@example.com"}}, open(acct_o, "w"))
    case("control: owner mode under a user of another domain is refused (exit 5)", code(do_run, "owner", lane, "o-1", "account-show", **K) == 5)
    json.dump(good_a, open(acct_o, "w"))
    case("control: owner mode under the agent login is refused (exit 5)", code(do_run, "owner", lane, "o-2", "account-show", **K) == 5)
    json.dump(good_o, open(acct_o, "w"))
    json.dump({"tenantId": TENANT, "id": "00000000-0000-0000-0000-000000000000", "user": good_a["user"]}, open(acct_a, "w"))
    case("control: another subscription is refused (exit 5)", code(do_run, "agent", lane, "a-3", "account-show", **K) == 5)
    json.dump(good_a, open(acct_a, "w"))
    case("control: run refuses when the gate shuts (exit 7)", code(do_run, "agent", lane, "a-4", "account-show", **dict(K,
         gate_kw=dict(GK, panes_out=panes_ok + "%9 Datasec/OXPd2-X150\n"))) == 7)
    # the stage deploy is done and the open is held: both refused before anything is sent
    SPAWNED.clear()
    case("control: deploy-stage is refused (exit 3) and nothing is spawned", code(do_run, "agent", lane, "dstage", "deploy-stage", **K) == 3
         and not SPAWNED and not os.path.exists(os.path.join(lane, "logs", "dstage-id.rc")))
    case("control: deploy-open is refused (exit 3) and nothing is spawned", code(do_run, "agent", lane, "open", "deploy-open", **K) == 3
         and not SPAWNED)
    case("control: an unknown entry rollback is refused (exit 3)", code(do_run, "agent", lane, "rb", "rollback", **K) == 3)
    # the post what-if runs on the imported stage set; a changed set is refused
    case("whatif-stage runs on the imported set (stub)", code(do_run, "agent", lane, "wi-post", "whatif-stage", **K) == 0)
    pj = os.path.join(lane, "whatif", "stage", "parameters.json")
    keep = open(pj, "rb").read()
    open(pj, "wb").write(keep + b" ")
    case("control: whatif-stage refused when the set's parameters changed (exit 4)", code(do_run, "agent", lane, "wi-post2", "whatif-stage", **K) == 4)
    open(pj, "wb").write(keep)
    # F1: the VM identity read goes through run under VMID_LABEL; principals reads that label
    vmp = "e9610000-1111-2222-3333-444444444444"
    open(depf, "w").write(json.dumps({"properties": {"provisioningState": "Succeeded", "outputs": {"serverPrincipalId": {"value": vmp}}}}))
    open(vmidf, "w").write(json.dumps({"principalId": "e9619999-1111-2222-3333-444444444444", "type": "SystemAssigned"}))
    case("control: run still refuses a label ending -id (exit 3): vm-id", code(do_run, "agent", lane, "vm-id", "vm-id", **K) == 3)
    case("control: principals refuses before the two reads exist (exit 4)", code(do_principals, lane, real=False) == 4)
    case("run agent dep-show (stub)", code(do_run, "agent", lane, "dep-show", "dep-show", **K) == 0)
    sub = os.path.join(root, "lane2")
    shutil.copytree(lane, sub)
    case("run agent %s vm-id (stub): run admits the label principals reads" % VMID_LABEL,
         code(do_run, "agent", sub, VMID_LABEL, "vm-id", **K) == 0 and os.path.isfile(os.path.join(sub, "logs", VMID_LABEL + ".out")))
    case("control: principals refuses when the deployment output and the VM identity differ", code(do_principals, sub, real=False) == 4)
    open(vmidf, "w").write(json.dumps({"principalId": vmp, "type": "SystemAssigned"}))
    case("run agent %s vm-id (stub), agreeing answer" % VMID_LABEL, code(do_run, "agent", lane, VMID_LABEL, "vm-id", **K) == 0)
    case("principals over the two logs run wrote (no hand-written log)", code(do_principals, lane, real=False) == 0
         and json.load(open(os.path.join(lane, "principals.json")))["vm"] == vmp)
    c3 = os.path.join(root, "lane3")
    shutil.copytree(lane, c3)
    if os.path.exists(os.path.join(c3, "principals.json")):
        os.remove(os.path.join(c3, "principals.json"))
    open(os.path.join(c3, "logs", VMID_LABEL + ".cmd"), "w").write("az resource list\n")
    case("control: principals refuses a %s log another entry wrote" % VMID_LABEL, code(do_principals, c3, real=False) == 4)
    # roles
    case("owner ra-r8 runs with the principal and the pinned scope", code(do_run, "owner", lane, "ra-r8", "ra-r8", **K) == 0)
    cmd8 = open(os.path.join(lane, "logs", "ra-r8.cmd")).read()
    case("ra-r8's command names the VM principal, Azure Relay Listener and the hybrid connection", vmp in cmd8 and "Azure Relay Listener" in cmd8 and HCID in cmd8)
    ENTRIES["owner"]["ra-bad"] = RA("R8", "Owner", P.rstrip("/"), "the group")
    case("control: a role row at another scope is refused (exit 3)", code(do_run, "owner", lane, "ra-bad", "ra-bad", **K) == 3)
    del ENTRIES["owner"]["ra-bad"]
    open(os.path.join(lane, "logs", "r8l.out"), "w").write(json.dumps([{"principalId": vmp, "roleDefinitionName": "Azure Relay Listener", "scope": HCID}]))
    open(os.path.join(lane, "logs", "r8l.rc"), "w").write("0\n")
    case("rolecheck R8 PASS on one row", code(do_rolecheck, lane, "r8l", "R8", real=False) == 0)
    open(os.path.join(lane, "logs", "r8m.out"), "w").write(json.dumps([{"principalId": vmp, "roleDefinitionName": "Azure Relay Sender", "scope": HCID}]))
    open(os.path.join(lane, "logs", "r8m.rc"), "w").write("0\n")
    case("control: rolecheck R8 FAIL on the wrong role", code(do_rolecheck, lane, "r8m", "R8", real=False) == 1)
    # the secret on stdin
    SPAWNED.clear()
    case("kv-azb runs with the value on standard input", code(do_run, "agent", lane, "kv-azb", "kv-azb", **K) == 0)
    kout = open(os.path.join(lane, "logs", "kv-azb.out")).read()
    val = open(os.path.join(lane, "azbridge-config.yml")).read()
    case("the stub read exactly the imported configuration on stdin", ("STDIN " + sha_bytes(val.encode())) in kout)
    case("control: the value is on no argv", not any(val.strip().splitlines()[2] in x for a in SPAWNED for x in a))
    c4 = os.path.join(root, "lane4")
    shutil.copytree(lane, c4)
    if os.path.exists(os.path.join(c4, "ledger.json")):
        os.remove(os.path.join(c4, "ledger.json"))
    open(os.path.join(c4, "azbridge-config.yml"), "w").write(val + "X : @LAB_CONNECTOR_ADDRESS@\n")
    case("control: a value with a placeholder is refused (exit 4)", code(do_run, "agent", c4, "kv-azb2", "kv-azb", **K) == 4)
    open(os.path.join(c4, "azbridge-config.yml"), "w").write(val + "# changed\n")
    case("control: a value off the imported pin is refused (exit 4)", code(do_run, "agent", c4, "kv-azb3", "kv-azb", **K) == 4)
    case("control: a second kv-azb in one lane is refused (exit 3)", code(do_run, "agent", lane, "kv-azb4", "kv-azb", **K) == 3)
    case("control: a write over the ceiling is refused (exit 6)", code(do_run, "agent", lane, "rs-x", "restart-1", **dict(K, existing=120.5)) == 6)
    case("the ledger starts from the environment A$116.28 (X129 and X142)", "A$116.28 of A$120" in open(os.path.join(lane, "BOARD.md")).read())
    # the state after X142's stage deploy (Step 1)
    nsok = {"properties": {"publicNetworkAccess": "Disabled", "privateEndpointConnections": [
        {"properties": {"privateLinkServiceConnectionState": {"status": "Approved"}}}]}}
    rsok = {"properties": {"defaultAction": "Deny", "ipRules": [{"ipMask": ip, "action": "Allow"}], "publicNetworkAccess": "Disabled",
                           "trustedServiceAccessEnabled": False, "virtualNetworkRules": []}}

    def st_(ns=None, nrs=None, **kw):
        import copy
        a_, b_ = copy.deepcopy(ns or nsok), copy.deepcopy(nrs or rsok)
        for k, v in kw.items():
            b_["properties"][k] = v
        return state_judge(a_, b_, ip, out=q)
    case("state PASS (Deny, one rule, public Disabled, connection Approved)", st_() == 0)
    case("state PASS with the stored form /32", st_(ipRules=[{"ipMask": ip + "/32", "action": "Allow"}]) == 0)
    case("control: state FAIL on Allow", st_(defaultAction="Allow") == 1)
    case("control: state FAIL on two rules", st_(ipRules=[{"ipMask": ip, "action": "Allow"}, {"ipMask": "0.0.0.0/0", "action": "Allow"}]) == 1)
    case("control: state FAIL on zero rules", st_(ipRules=[]) == 1)
    case("control: state FAIL on another address", st_(ipRules=[{"ipMask": "198.51.100.1", "action": "Allow"}]) == 1)
    case("control: state FAIL on the rule set's public access Enabled", st_(publicNetworkAccess="Enabled") == 1)
    case("control: state FAIL on trusted services on", st_(trustedServiceAccessEnabled=True) == 1)
    case("control: state FAIL on the namespace Enabled", st_(ns={"properties": dict(nsok["properties"], publicNetworkAccess="Enabled")}) == 1)
    case("control: state FAIL on a connection not Approved", st_(ns={"properties": {"publicNetworkAccess": "Disabled", "privateEndpointConnections": [
        {"properties": {"privateLinkServiceConnectionState": {"status": "Pending"}}}]}}) == 1)
    # boot, azbridge, listener judges
    def rcm(label, msg):
        open(os.path.join(lane, "logs", label + ".out"), "w").write(json.dumps({"value": [{"code": "ProvisioningState/succeeded", "message": msg}]}))
        open(os.path.join(lane, "logs", label + ".rc"), "w").write("0\n")
    rcm("j1a", "Enable succeeded:\n[stdout]\ndatasec-suite-boot: azbridge: ok installed and enabled\ndatasec-suite-boot: boot: ok done\n")
    case("bootcheck OK AZBRIDGE-ENABLED", code(do_bootcheck, lane, "j1a", real=False) == 0)
    rcm("j1b", "datasec-suite-boot: azbridge: skipped not configured (HTTP 403)\ndatasec-suite-boot: boot: ok done\n")
    case("control: bootcheck reads a 403 skip as AZBRIDGE-SKIPPED (exit 2)", code(do_bootcheck, lane, "j1b", real=False) == 2)
    rcm("j1c", "datasec-suite-boot: azbridge: failed config secret: HTTP 500\n")
    case("control: bootcheck FAILED on a failed line", code(do_bootcheck, lane, "j1c", real=False) == 1)
    rcm("j1d", "datasec-suite-boot: azbridge: ok installed and enabled\n")
    case("control: bootcheck RUNNING (exit 1) before `boot: ok done`", code(do_bootcheck, lane, "j1d", real=False) == 1)
    rcm("jaa", "ENABLED enabled\nACTIVE active\nCONF 600 root 230\nCONF-AT 0\nRESOLVE 10.232.0.68\nlistening\n")
    case("azbcheck PASS", code(do_azbcheck, lane, "jaa", real=False) == 0)
    rcm("jab", "ENABLED enabled\nACTIVE active\nCONF 600 root 230\nCONF-AT 0\nRESOLVE 40.112.1.1\n")
    case("control: azbcheck FAIL when the namespace resolves to a public address", code(do_azbcheck, lane, "jab", real=False) == 1)
    rcm("jac", "ENABLED enabled\nACTIVE failed\nCONF 600 root 230\nCONF-AT 0\nRESOLVE 10.232.0.68\n")
    case("control: azbcheck FAIL when the service is not active", code(do_azbcheck, lane, "jac", real=False) == 1)
    for lab, n in (("hb", 0), ("ha", 1), ("hz", 0)):
        open(os.path.join(lane, "logs", lab + ".out"), "w").write(json.dumps({"properties": {"listenerCount": n, "requiresClientAuthorization": True}}))
        open(os.path.join(lane, "logs", lab + ".rc"), "w").write("0\n")
    case("hycocheck before 0 PASS", code(do_hycocheck, lane, "hb", "before", real=False) == 0)
    case("hycocheck after 1 PASS", code(do_hycocheck, lane, "ha", "after", real=False) == 0)
    case("control: hycocheck after 0 FAIL", code(do_hycocheck, lane, "hz", "after", real=False) == 1)
    # the what-if judge (dep2337.py's, with gate B2336 m2's checks, unchanged) over synthetic answers
    pref = P

    def row(rid, ct, delta=None, after=None):
        return {"resourceId": rid, "changeType": ct, "delta": delta or [], "after": after}
    nsr = pref + "Microsoft.Relay/namespaces/" + NS
    noise = {"path": "properties.privateEndpointConnections", "propertyChangeType": "Delete", "before": [{"x": 1}], "after": None, "children": None}
    pna = {"path": "properties.publicNetworkAccess", "propertyChangeType": "Modify", "before": "Disabled", "after": "Enabled", "children": None}
    vmr = row(pref + "Microsoft.Compute/virtualMachines/" + VMNAME, "NoChange")

    def nsrow(leaves, pnav="Disabled", extra=None):
        pr = {"publicNetworkAccess": pnav, "status": "Active"}
        pr.update(extra or {})
        return row(nsr, "Modify", leaves, {"properties": pr})
    base = {"status": "Succeeded", "error": None, "changes": [vmr, nsrow([noise])]}

    def rs(ct="Modify", action="Deny", rules=None, delta=None, pnav="Enabled", extra=None):
        pr = {"publicNetworkAccess": pnav, "defaultAction": action, "trustedServiceAccessEnabled": False,
              "ipRules": rules if rules is not None else [{"ipMask": ip, "action": "Allow"}]}
        pr.update(extra or {})
        return row(nsr + "/networkRuleSets/default", ct, delta, {"properties": pr})

    def green(ns=None, **kw):
        return {"status": "Succeeded", "error": None, "changes": [vmr, ns or nsrow([noise, pna], "Enabled"), rs(**kw)]}

    def stage(ns=None, **kw):
        kw.setdefault("pnav", "Disabled")
        return {"status": "Succeeded", "error": None, "changes": [vmr, ns or nsrow([noise]), rs(**kw)]}
    case("judge: green PASS", judge(base, green(), "green", ip, out=q)[0] == 0)
    case("control: mAllow's answer judged as green FAILS", judge(base, green(action="Allow"), "green", ip, out=q)[0] == 1)
    case("control: two IP rules FAIL", judge(base, green(rules=[{"ipMask": ip, "action": "Allow"}, {"ipMask": "0.0.0.0/0", "action": "Allow"}]), "green", ip, out=q)[0] == 1)
    case("judge: stage PASS (namespace unchanged, rule set Deny with public access Disabled)", judge(base, stage(), "stage", ip, out=q)[0] == 0)
    case("control: green's answer judged as stage FAILS (it opens the namespace)", judge(base, green(), "stage", ip, out=q)[0] == 1)
    case("control: a stage answer whose namespace delta alone opens it FAILS",
         judge(base, stage(ns=nsrow([noise, pna], "Disabled")), "stage", ip, out=q)[0] == 1)
    case("control: a stage answer whose rule set says Enabled FAILS", judge(base, stage(pnav="Enabled"), "stage", ip, out=q)[0] == 1)
    case("control (m2-1): a change only under potentialChanges FAILS",
         judge(base, dict(green(), potentialChanges=[row(pref + "Microsoft.Network/publicIPAddresses/x", "Create")]), "green", ip, out=q)[0] == 1)
    case("control (m2-2): an IP rule with another key FAILS", judge(base, green(rules=[{"ipMask": ip, "action": "Allow", "x": 1}]), "green", ip, out=q)[0] == 1)
    case("control (m2-3): an unknown property in the rule set's planned state FAILS", judge(base, green(extra={"zz": True}), "green", ip, out=q)[0] == 1)
    case("control (m2-4): a namespace after-only change FAILS",
         judge(base, green(ns=nsrow([noise, pna], "Enabled", {"zoneRedundant": True})), "green", ip, out=q)[0] == 1)
    case("control (m2-5): an ipRules delta leaf naming another address FAILS", judge(base, green(delta=[
        {"path": "properties.ipRules", "propertyChangeType": "Array", "children": [{"path": "0", "propertyChangeType": "Modify", "children": [
            {"path": "ipMask", "propertyChangeType": "Modify", "before": None, "after": "198.51.100.1", "children": None}]}]}]), "green", ip, out=q)[0] == 1)
    sbase = {"status": "Succeeded", "error": None, "changes": [vmr, nsrow([noise]), rs(ct="NoChange", pnav="Disabled")]}
    case("judge: open PASS against the group after the stage (base lists the rule set NoChange)", judge(sbase, green(), "open", ip, out=q)[0] == 0)
    case("control: the open judged against a base whose rule set still changes FAILS",
         judge({"status": "Succeeded", "error": None, "changes": [vmr, nsrow([noise]), rs(ct="Modify", pnav="Disabled")]}, green(), "open", ip, out=q)[0] == 1)
    rows1 = base_rows(base)
    tag1 = judge(base, green(), "green", ip, out=q)[1]
    case("shape EQUAL against the rows and tag it was given", shape(base, tag1, expected_rows=rows1, expected_tag=tag1)[0])
    case("control: shape DIFFERENT with one base row more", not shape({"status": "Succeeded", "changes": base["changes"] + [
        row(pref + "Microsoft.Network/publicIPAddresses/extra", "Modify", [noise])]}, tag1, expected_rows=rows1, expected_tag=tag1)[0])
    case("control: S3's own pinned shape is DIFFERENT for the synthetic answer", not shape(base, tag1)[0])
    # postjudge (S3's rules) and F2: the etag leaf class
    post = {"status": "Succeeded", "error": None, "changes": [vmr, row(nsr, "Modify", [noise]), rs(ct="NoChange")]}
    case("postjudge PASS (namespace as base, rule set NoChange)", postjudge(base, post, ip, out=q) == 0)
    post2 = {"status": "Succeeded", "error": None, "changes": [vmr, row(nsr, "Modify", [noise, pna]), rs(ct="NoChange")]}
    case("control: postjudge FAIL when the namespace still changes", postjudge(base, post2, ip, out=q) == 1)
    post3 = {"status": "Succeeded", "error": None, "changes": [vmr, row(nsr, "Modify", [noise]), rs(ct="Modify", delta=[
        {"path": "properties.ipRules", "propertyChangeType": "Array", "children": [{"path": "0", "propertyChangeType": "Modify", "children": [
            {"path": "ipMask", "propertyChangeType": "Modify", "before": ip + "/32", "after": ip, "children": None}]}]}])]}
    case("postjudge names the L2 mask form (exit 2)", postjudge(base, post3, ip, out=q) == 2)
    post4 = {"status": "Succeeded", "error": None, "changes": [vmr, row(nsr, "Modify", [noise]), rs(ct="Modify", delta=[
        {"path": "properties.defaultAction", "propertyChangeType": "Modify", "before": "Allow", "after": "Deny", "children": None}])]}
    case("control: postjudge FAIL when the rule set still changes", postjudge(base, post4, ip, out=q) == 1)
    zgid = pref + "Microsoft.Network/privateEndpoints/oxpd2-mock-pe-relay/privateDnsZoneGroups/default"

    def zg(etag_before='W/"aaaa"', etag_ct="Delete", etag_after=None, id_before="/sub/x", ct="Modify", leafpath="etag", extra=None):
        kids = [{"path": leafpath, "propertyChangeType": etag_ct, "before": etag_before, "after": etag_after, "children": None},
                {"path": "id", "propertyChangeType": "Delete", "before": id_before, "after": None, "children": None}]
        kids += extra or []
        d = [{"path": "properties.privateDnsZoneConfigs", "propertyChangeType": "Array", "children": [
            {"path": "0", "propertyChangeType": "Modify", "children": kids}]}]
        return row(zgid, ct, d)

    def pj(zrow, base_zrow=None):
        b_ = {"status": "Succeeded", "error": None, "changes": [vmr, base_zrow or zg(), nsrow([noise])]}
        p_ = {"status": "Succeeded", "error": None, "changes": [vmr, zrow, row(nsr, "Modify", [noise]), rs(ct="NoChange")]}
        return postjudge(b_, p_, ip, out=q)
    case("F2: postjudge PASS when only the zone group config etag's before is re-issued", pj(zg(etag_before='W/"bbbb"')) == 0)
    case("F2: the same rows with the etag unchanged PASS too (no exemption needed)", pj(zg()) == 0)
    case("control F2: a non-etag leaf's before that differs FAILS", pj(zg(etag_before='W/"bbbb"', id_before="/sub/y")) == 1)
    case("control F2: an etag leaf with another change type FAILS", pj(zg(etag_before='W/"bbbb"', etag_ct="Modify")) == 1)
    case("control F2: an etag leaf whose after differs FAILS", pj(zg(etag_before='W/"bbbb"', etag_after='W/"cccc"')) == 1)
    case("control F2: the row's change type differs (Modify vs NoChange) FAILS", pj(zg(etag_before='W/"bbbb"', ct="NoChange")) == 1)
    case("control F2: a leaf named etagX (not ending .etag) whose before differs FAILS",
         pj(zg(etag_before='W/"bbbb"', leafpath="etagX"), base_zrow=zg(leafpath="etagX")) == 1)
    case("control F2: an extra leaf in the post row FAILS", pj(zg(etag_before='W/"bbbb"', extra=[
        {"path": "type", "propertyChangeType": "Delete", "before": "t", "after": None, "children": None}])) == 1)
    case("control F2: the exemption never reaches the namespace (an etag leaf there FAILS)", postjudge(
        {"status": "Succeeded", "error": None, "changes": [vmr, row(nsr, "Modify", [noise, {"path": "etag", "propertyChangeType": "Delete", "before": "a", "after": None, "children": None}])]},
        {"status": "Succeeded", "error": None, "changes": [vmr, row(nsr, "Modify", [noise, {"path": "etag", "propertyChangeType": "Delete", "before": "b", "after": None, "children": None}]), rs(ct="NoChange")]},
        ip, out=q) == 1)
    case("control: postjudge FAIL on a potentialChanges entry", postjudge(base, dict(post, potentialChanges=[row(zgid, "Modify")]), ip, out=q) == 1)
    print("SELFTEST-TMP: " + root + " (left in place; never deleted)")
    print("SELFTEST: %d of %d PASS" % (sum(res), len(res)))
    return 0 if all(res) else 1


def main(a):
    if a == ["--selftest"]:
        return selftest()
    if a == ["list"]:
        return do_list()
    one = {"gate": do_gate, "ids": do_ids, "import": do_import, "login": do_login, "principals": do_principals,
           "ledger": do_ledger}
    if len(a) == 2 and a[0] in one:
        return one[a[0]](a[1])
    if len(a) == 4 and a[0] == "state":
        return do_state(a[1], a[2], a[3])
    if len(a) == 5 and a[0] == "run":
        return do_run(a[1], a[2], a[3], a[4])
    if len(a) == 5 and a[0] == "judge":
        return do_judge(a[1], a[2], a[3], a[4])
    if len(a) == 4 and a[0] == "postjudge":
        return do_postjudge(a[1], a[2], a[3])
    if len(a) == 4 and a[0] == "rolecheck":
        return do_rolecheck(a[1], a[2], a[3])
    if len(a) == 3 and a[0] in ("bootcheck", "azbcheck", "readout"):
        return {"bootcheck": do_bootcheck, "azbcheck": do_azbcheck, "readout": do_readout}[a[0]](a[1], a[2])
    if len(a) == 4 and a[0] == "hycocheck":
        return do_hycocheck(a[1], a[2], a[3])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

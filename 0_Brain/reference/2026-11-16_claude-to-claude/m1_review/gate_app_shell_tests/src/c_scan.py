#!/usr/bin/env python3
"""(C)+(V)+(A) program scans over an app tree (default Q/h/apps/desktop). Run with -I.
usage: c_scan.py [app_dir]   -- prints tables; exit 1 if any expectation fails."""
import json, os, re, sys

APP = sys.argv[1] if len(sys.argv) > 1 else "/private/tmp/qa-as-b4011c/h/apps/desktop"
COMMANDS = ["status", "invite", "join", "send", "inbox_read", "inbox_ack", "wait", "verify_start",
            "verify_confirm", "end", "gate", "activity", "audit_seal", "shutdown"]
EIGHT = ["status", "invite", "join", "end", "activity", "audit_seal", "verify_start", "verify_confirm"]
CMDS = ["cmd_status", "cmd_invite", "cmd_join", "cmd_end", "cmd_activity", "cmd_audit_seal",
        "cmd_verify_start", "cmd_verify_confirm"]
ok = True


def say(cond, what):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + what)


def files(sub, exts=None):
    out = {}
    base = os.path.join(APP, sub)
    if os.path.isfile(base):
        return {sub: open(base, encoding="utf-8").read()}
    for r, _, fs in os.walk(base):
        for f in sorted(fs):
            p = os.path.join(r, f)
            if exts and not f.endswith(exts):
                continue
            out[os.path.relpath(p, APP)] = open(p, encoding="utf-8", errors="replace").read()
    return out


src = files("src-tauri/src", (".rs",))
ui = files("ui")
conf_t = files("src-tauri/tauri.conf.json")
caps = files("src-tauri/capabilities")
allsrc = {**src, **ui}

print("== (C) quoted wire-command strings (any quote) in src/** and ui/**")
for c in COMMANDS:
    hits = []
    for p, s in allsrc.items():
        for q in "\"'`":
            for m in re.finditer(re.escape(q + c + q), s):
                ln = s.count("\n", 0, m.start()) + 1
                hits.append("%s:%d" % (p, ln))
    print("  %-15s %s" % (c, hits))
    if c in EIGHT:
        say(len(hits) == 1 and hits[0].startswith("src-tauri/src/client.rs:1"), "wire %s once, in client.rs fn wire" % c)
    else:
        say(len(hits) == 0, "refused %s absent" % c)

print("== coagent_ipc:: paths")
ipc = sorted({(p, m.group(0)) for p, s in src.items() for m in re.finditer(r"coagent_ipc::[A-Za-z_:]+", s)})
print("  ", ipc)
say({x[1] for x in ipc} == {"coagent_ipc::connect", "coagent_ipc::recv_json_line::"} or
    {x[1] for x in ipc} <= {"coagent_ipc::connect", "coagent_ipc::recv_json_line", "coagent_ipc::recv_json_line::"},
    "coagent_ipc: only connect and recv_json_line")
say(all(p == "src-tauri/src/client.rs" for p, _ in ipc), "coagent_ipc used in client.rs only")

print("== coagent_daemon:: paths (RULING 3's seven)")
SEVEN = {"coagent_daemon::ipc::IPC_VERSION", "coagent_daemon::ipc::MAX_RESPONSE_LINE", "coagent_daemon::datadir::ipc_path",
         "coagent_daemon::watch::render", "coagent_daemon::watch::NOTICE", "coagent_daemon::watch::HEADER",
         "coagent_daemon::watch::GATE_OFF_TEXT"}
dm = sorted({(p, m.group(0)) for p, s in src.items() for m in re.finditer(r"coagent_daemon(::[A-Za-z_]+)*", s)})
for x in dm:
    print("  ", x)
say({x[1] for x in dm} <= SEVEN, "every coagent_daemon path is one of the seven")
for k in ["\\u{", "char::escape", "escape_default", "escape_unicode", "escape_debug", "is_control"]:
    n = sum(s.count(k) for s in src.values())
    say(n == 0, "local escape token %r count %d in src/**" % (k, n))

print("== invoke( names in ui/**")
inv = [(p, m.group(1)) for p, s in ui.items() for m in re.finditer(r"invoke\(\s*([\"'`]?)([^\"'`,)]*)\1", s) for _ in [0]]
inv = [(p, m.group(2)) for p, s in ui.items() for m in re.finditer(r"invoke\(\s*([\"'`]?)([^\"'`,)\s]*)", s)]
print("  ", inv)
names = [n for _, n in inv if n != "name"]
say(set(names) <= set(CMDS) and set(names) == set(CMDS), "page invokes exactly the eight cmd_* (and the helper's `name`)")
say(sum(s.count("__TAURI__") for s in ui.values()) == 1, "__TAURI__ once in ui/**")

print("== Tauri commands and their parameters")
cmdrs = src.get("src-tauri/src/commands.rs", "")
n_attr = sum(s.count("#[tauri::command]") for s in src.values())
say(n_attr == 8 and cmdrs.count("#[tauri::command]") == 8, "#[tauri::command] = %d, all in commands.rs" % n_attr)
for m in re.finditer(r"#\[tauri::command\]\s*pub async fn (\w+)\s*\(([^)]*)\)", cmdrs, re.S):
    params = [x.strip() for x in m.group(2).split(",") if x.strip()]
    strs = [x for x in params if re.search(r"String|&str|serde_json::Value|Value\b", x)]
    print("  %-20s params=%s  string-like=%s" % (m.group(1), params, strs))
lib = src.get("src-tauri/src/lib.rs", "")
hl = re.search(r"generate_handler!\[(.*?)\]", lib, re.S)
hnames = sorted(x.strip().replace("commands::", "") for x in hl.group(1).split(",") if x.strip()) if hl else []
say(hnames == sorted(CMDS), "generate_handler list = the eight: %s" % hnames)

print("== absences (counts over src/**; ui for eval)")
for k in ["send_json_line", "json!", "invoke_handler", "on_page_load", "register_uri_scheme_protocol",
          "register_asynchronous_uri_scheme_protocol", "ipc::Channel", "Invoke", ".eval(", "eval(", "on_navigation",
          "std::process", "Command::new", "reqwest", "TcpStream", "UdpSocket", "http://", "https://"]:
    n = sum(s.count(k) for s in src.values())
    exp = 1 if k in ("invoke_handler",) else 0
    if k == "json!":
        # json! is allowed only inside #[cfg(test)] modules (unit tests)
        n = sum(s.split("#[cfg(test)]")[0].count(k) for s in src.values())
    if k == "Invoke":
        n = sum(len(re.findall(r"\bInvoke\b", s)) for s in src.values())
    say(n == exp, "%-45s count %d (want %d)" % (k, n, exp))
say(sum(s.count(".plugin(") for s in src.values()) == 1, ".plugin( once in src/**")

print("== (V) conf, capabilities, CSP")
conf = json.loads(conf_t["src-tauri/tauri.conf.json"])
CSP = ("default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; font-src 'self'; object-src 'none'; "
       "frame-src 'none'; base-uri 'none'; form-action 'none'; connect-src ipc: http://ipc.localhost")
csp = conf["app"]["security"]["csp"]
say(csp == CSP, "CSP string = ruled list + default-src/base-uri/form-action 'none'")
parts = {d.split()[0]: d.split()[1:] for d in (x.strip() for x in csp.split(";"))}
for k, v in {"script-src": ["'self'"], "style-src": ["'self'"], "img-src": ["'self'"], "font-src": ["'self'"],
             "object-src": ["'none'"], "frame-src": ["'none'"], "connect-src": ["ipc:", "http://ipc.localhost"]}.items():
    say(parts.get(k) == v, "CSP %s = %s" % (k, parts.get(k)))


def keys(v):
    if isinstance(v, dict):
        for k, x in v.items():
            yield k
            yield from keys(x)
    elif isinstance(v, list):
        for x in v:
            yield from keys(x)


allkeys = set(keys(conf))
for c in caps.values():
    allkeys |= set(keys(json.loads(c)))
for k in ["devUrl", "devCsp", "dangerousDisableAssetCspModification", "remote", "externalBin", "beforeDevCommand",
          "beforeBuildCommand", "dangerousRemoteDomainIpcAccess", "url"]:
    say(k not in allkeys, "no key %s in conf or capabilities" % k)
say(conf["app"].get("withGlobalTauri") is True, "withGlobalTauri true")
say(conf["bundle"].get("active") is False, "bundle.active false")
say(conf["build"].get("frontendDist") == "../ui", "frontendDist ../ui")
for p, c in caps.items():
    j = json.loads(c)
    say(j.get("permissions") == [] and j.get("windows") == ["main", "activity-window"], "%s: permissions [] windows %s" % (p, j.get("windows")))
schemes = ["http:", "https:", "ws:", "wss:", "file:", "data:", "blob:"]
for p, s in {**ui, **conf_t, **caps}.items():
    t = s.replace("http://ipc.localhost", "") if p.endswith("tauri.conf.json") else s
    hits = [x for x in schemes if x in t.lower()]
    say(not hits, "%s: no scheme %s" % (p, hits))
SINKS = ["innerHTML", "outerHTML", "insertAdjacentHTML", "document.write", "eval(", "Function(", "srcdoc",
         "createContextualFragment", "<style", " style=", "setAttribute(\"on", "javascript:"]
for p, s in ui.items():
    for k in SINKS:
        say(k.lower() not in s.lower(), "%s: no sink %s" % (p, k))
    if p.endswith(".html"):
        scripts = re.findall(r"<script[^>]*>", s, re.I)
        say(scripts == ['<script src="app.js" defer>'], "%s: scripts %s" % (p, scripts))
        inl = re.findall(r"\son[a-z]+\s*=", s, re.I)
        say(not inl, "%s: inline handlers %s" % (p, inl))
print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)

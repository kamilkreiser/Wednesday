"""R1's expected answer per probe case, from the brief's words (not the daemon's code).
usage: python3 -B -I expect.py cases.jsonl scanhelp_bin expected.jsonl"""
import json, subprocess, sys
cases = [json.loads(l) for l in open(sys.argv[1])]
SH = sys.argv[2]
SHARE = {"mcp__plugin_coagent_link__send", "mcp__plugin_coagent_link__share"}
MAX_REQ = 128 * 1024
def scan_all(strs):
    if not strs:
        return []
    p = subprocess.run([SH], input="".join(json.dumps(s) + "\n" for s in strs), capture_output=True, text=True, check=True)
    return p.stdout.splitlines()
out = []
for c in cases:
    raw = c["raw"].replace("@CWD@", "/private/tmp/qsw-d6ffb56/tools/tmp/pg/xxxxxx/w").replace("@SID@", "0b5e55ed-0000-4000-8000-00000000qsw1")
    e = {"id": c["id"]}
    if len(raw.encode()) > 1024 * 1024:
        e["expect"] = "BLOCKED exit 2 (stdin over 1 MiB, hook)"; out.append(e); continue
    try:
        ev = json.loads(raw)
    except Exception:
        e["expect"] = "D == H (unreadable)"; out.append(e); continue
    req = json.dumps({"v": 1, "id": 1, "cmd": "gate", "args": {"event": ev}}, ensure_ascii=False, separators=(",", ":"))
    if c["tool"] not in SHARE or ev.get("hook_event_name") != "PreToolUse":
        e["expect"] = "D == H (not an own share PreToolUse)"; out.append(e); continue
    if len(req.encode()) > MAX_REQ:
        e["expect"] = "deny TOO_LARGE by the hook (request line %d > %d), D == H" % (len(req.encode()), MAX_REQ); out.append(e); continue
    ti = ev.get("tool_input", None)
    verdicts = []
    if not isinstance(ti, dict):
        sf = None; why = "tool_input not an object"
    else:
        strs = []; bad = None
        for k, v in ti.items():
            if v is None: continue
            if isinstance(v, str): strs.append(v)
            else: bad = k
        if bad is not None:
            sf = None; why = "non-string value at %r" % bad
        elif not strs:
            sf = None; why = "no string value"
        else:
            verdicts = scan_all(strs)
            sf = any(v != "Clean" for v in verdicts); why = "scanned %d strings" % len(strs)
    tier = "T2" if sf is False else "T3"
    mode = ev.get("permission_mode")
    if mode == "dontAsk":
        e["expect"] = "deny naming (Share, %s), no flagged line" % tier
    else:
        e["expect"] = "ask (Share, %s)%s" % (tier, " with 'shares content that was flagged or not scanned'" if tier == "T3" else ", no flagged line")
    e["share_flagged"] = repr(sf) if sf is not None else "None"; e["why"] = why; e["verdicts"] = verdicts
    out.append(e)
with open(sys.argv[3], "w") as f:
    for e in out:
        f.write(json.dumps(e) + "\n")
for e in out:
    print("%-48s %-8s %s | %s" % (e["id"][:48], e.get("share_flagged", ""), e["expect"], ";".join(e.get("verdicts", []))[:60]))

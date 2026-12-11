"""Compare probe outputs at H and D, and H against R1's expectations.
usage: python3 -B -I analyze.py out_h.jsonl out_d.jsonl expected.jsonl unit_h.jsonl [--plant]"""
import json, sys, re
LINE = "shares content that was flagged or not scanned"
def load(p):
    rows = [json.loads(l) for l in open(p)]
    meta = rows[0]["meta"]; tail = rows[-1]
    body = {r["id"]: r for r in rows[1:-1]}
    return meta, body, tail
def norm(r, meta):
    s = json.dumps({k: v for k, v in r.items() if k != "ms"}, sort_keys=True)
    s = s.replace(meta["ws"], "<WS>").replace(meta["root"], "<ROOT>")
    j = json.loads(s)
    for a in j["act"]:
        a.pop("at_ms", None)
    return j
mh, H, th = load(sys.argv[1]); md, D, td = load(sys.argv[2])
plant = "--plant" in sys.argv
if plant:  # must-fire control: one byte changed in a non-share answer, one in an at_ms, one in the run folder
    k = "other.mcp__other__send.flagged"
    H[k] = json.loads(json.dumps(H[k])); H[k]["stdout"] = H[k]["stdout"].replace("T3", "T2", 1)
    k2 = "other.Bash.163" if "other.Bash.163" in H else [x for x in H if x.startswith("other.Bash")][0]
    H[k2] = json.loads(json.dumps(H[k2])); H[k2]["act"][0]["at_ms"] = 1
    k3 = [x for x in H if x.startswith("other.Read")][0]
    H[k3] = json.loads(json.dumps(H[k3])); H[k3]["stdout"] = H[k3]["stdout"] + " "
print("roots: H %r (%d)  D %r (%d)" % (mh["root"], len(mh["root"]), md["root"], len(md["root"])))
exp = {json.loads(l)["id"]: json.loads(l) for l in open(sys.argv[3])}
unit = {}
try:
    for l in open(sys.argv[4]):
        u = json.loads(l); unit[u["id"]] = u.get("share_verdict", u.get("parse_error"))
except FileNotFoundError:
    pass
def dec(r):
    try:
        o = json.loads(r["stdout"].strip().split("\n")[0])["hookSpecificOutput"]
        return o["permissionDecision"], o["permissionDecisionReason"]
    except Exception:
        return None, None
fails = []; nshare = nother = neq = 0; rows = []
for cid in D:
    if cid not in H: fails.append((cid, "missing at H")); continue
    nh, nd = norm(H[cid], mh), norm(D[cid], md)
    share = cid.startswith("send.") or cid.startswith("share.")
    dh, rh = dec(H[cid]); dd, rd = dec(D[cid])
    acth = [(a["decision"], a["reason"]) for a in H[cid]["act"]]
    e = exp[cid]["expect"]
    if not share:
        nother += 1
        if nh == nd: neq += 1
        else: fails.append((cid, "NON-SHARE DIFFERS D vs H: D=%r H=%r" % (nd, nh)))
        continue
    nshare += 1
    tier = re.search(r"\(Share, (T\d)\)", rh or ""); tier = tier[1] if tier else "-"
    has = LINE in (rh or "")
    ok = True; why = ""
    if e.startswith("ask (Share, T2)"):
        ok = dh == "ask" and tier == "T2" and not has
    elif e.startswith("ask (Share, T3)"):
        tool = "mcp__plugin_coagent_link__send" if cid.startswith("send.") else "mcp__plugin_coagent_link__share"
        ok = dh == "ask" and tier == "T3" and (rh or "").startswith("coagent asks: %s (Share, T3); why: %s" % (tool, LINE))
    elif e.startswith("deny naming (Share, T2)"):
        ok = dh == "deny" and "(Share, T2)" in rh and not has
    elif e.startswith("deny naming (Share, T3)"):
        ok = dh == "deny" and "(Share, T3)" in rh and not has
    elif e.startswith("deny TOO_LARGE") or e.startswith("BLOCKED"):
        ok = nh == nd and (H[cid]["code"] == 2 if e.startswith("BLOCKED") else dh == "deny" and "too large" in rh)
    if dh is not None and acth and acth[-1] != (dh, rh): ok = False; why += " activity!=hook"
    if H[cid]["stderr"] and not e.startswith("BLOCKED"): ok = False; why += " hook stderr"
    # D side: every share T3 (or the same hook-only answer)
    dt = re.search(r"\(Share, (T\d)\)", rd or ""); dt = dt[1] if dt else "-"
    # the allowed class: H may differ from D only by T3->T2 and the why clause, only where expected T2
    if e.startswith("ask (Share, T2)") or e.startswith("deny naming (Share, T2)"):
        t = (rd or "").replace("(Share, T3); why: " + LINE + "; ", "(Share, T2); ", 1).replace("(Share, T3)", "(Share, T2)", 1)
        allowed = t == rh and dd == dh and H[cid]["code"] == D[cid]["code"]
    else:
        allowed = nh == nd
    if not allowed: ok = False; why += " outside allowed class vs D"
    rows.append((cid, e[:28], unit.get(cid, "-"), dd, dt, dh, tier, has, H[cid]["code"], "OK" if ok else "FAIL" + why))
    if not ok: fails.append((cid, "share: " + why + " | H=%r" % rh))
for r in rows:
    print("%-44s %-28s sv=%-12s D:%s/%s H:%s/%s line=%s code=%s %s" % r)
print("share cases %d, non-share %d (byte-equal %d)" % (nshare, nother, neq))
print("daemon stderr H %d bytes, D %d bytes" % (len(th["daemon_stderr"]), len(td["daemon_stderr"])))
print("FAILURES %d" % len(fails))
for f in fails: print("  ", f[0], f[1][:400])
sys.exit(1 if fails else 0)

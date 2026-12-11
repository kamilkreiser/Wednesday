"""Must-fire plants (rule 7) made in COPIES of the real H output fh_900783662.jsonl."""
import json, sys, importlib.util
Q = "/private/tmp/qsw-d6ffb56"
spec = importlib.util.spec_from_file_location("qc", Q + "/harness/qsw_compare.py"); qc = importlib.util.module_from_spec(spec); spec.loader.exec_module(qc)
src = Q + "/harness/out/fh_900783662.jsonl"; base = Q + "/harness/out/fd_900783662.jsonl"
rows = [json.loads(l) for l in open(src)]; brows = {r["label"]: r for r in (json.loads(l) for l in open(base)) if "label" in r}
sh = Q + "/tsh/release/qsw-scanhelp"
def cls(r):
    ev = qc.strict_json(bytes.fromhex(r["stdin_hex"]))
    if not qc.is_share_event(ev): return "other"
    s = qc.r1(ev, sh); return {None: "unscanned", True: "flagged", False: "clean"}[s]
done = {}
for kind in ("a_looser_flagged_T2", "b_stricter_clean_left_T3", "c_nonshare_byte", "d_activity_field"):
    out = [dict(r) for r in rows]
    for r in out:
        if "label" not in r or "(Share, T3)" not in r.get("stdout", "") and kind in ("a_looser_flagged_T2",): continue
        c = cls(r) if "label" in r else None
        if kind == "a_looser_flagged_T2" and c == "flagged" and r["code"] == 0:
            r["stdout"] = r["stdout"].replace("(Share, T3)", "(Share, T2)", 1); done[kind] = r["label"]; break
        if kind == "b_stricter_clean_left_T3" and c == "clean" and "(Share, T2)" in r["stdout"]:
            r["stdout"] = brows[r["label"]]["stdout"].replace(json.loads(open(base).readline())["root"], json.loads(open(src).readline())["root"]); done[kind] = r["label"]; break
        if kind == "c_nonshare_byte" and c == "other" and r["stdout"].strip():
            r["stdout"] = r["stdout"].replace("ask", "asK", 1) if "ask" in r["stdout"] else r["stdout"] + " "; done[kind] = r["label"]; break
    if kind == "d_activity_field":
        for r in out:
            if "activity_chunk" in r and r["lines"]:
                r["lines"] = [dict(x) for x in r["lines"]]; r["lines"][5]["mode"] = "plan" if r["lines"][5].get("mode") != "plan" else "default"; done[kind] = "chunk %s seq %s" % (r["activity_chunk"], r["lines"][5]["seq"]); break
    with open(Q + "/harness/plants/%s.jsonl" % kind, "w") as f:
        for r in out: f.write(json.dumps(r) + "\n")
for k, v in done.items(): print("planted", k, "at", v)

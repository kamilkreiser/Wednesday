"""QA-SCANNER-WIRE's own comparer for the lane's zz_sw_diff outputs (written from <lb> section 6 and
docs/DAEMON.md §8 at H; never from the daemon's code). usage:
python3 -B -I qsw_compare.py <base.jsonl> <head.jsonl> <scanhelp> [--verbose]
Exit 0 = no failure; 1 = failures (printed). Both directions count (the check brief's RULED 8):
LOOSER  = a share whose texts are not all clean asked lower, or ANY non-share byte / activity field moved;
STRICTER = a share whose every text is clean left at T3 / with the flagged-or-unscanned sentence."""
import json, subprocess, sys
LINE = "shares content that was flagged or not scanned"
SHARE = ("mcp__plugin_coagent_link__send", "mcp__plugin_coagent_link__share")
MAX_REQ = 128 * 1024

def load(p):
    head, cases, acts, tail = None, [], {}, None
    for l in open(p, encoding="utf-8"):
        r = json.loads(l)
        if "root" in r and "seed" in r: head = r
        elif "activity_chunk" in r: acts[r["activity_chunk"]] = r["lines"]
        elif "cases" in r and len(r) == 1: tail = r
        else: cases.append(r)
    return head, cases, acts, tail

def strict_json(b):
    """serde_json-like: UTF-8 only, no NaN/Infinity, no trailing data, no lone surrogate."""
    try:
        s = b.decode("utf-8")
    except UnicodeDecodeError:
        return None
    def bad(_): raise ValueError("constant")
    try:
        v = json.loads(s, parse_constant=bad)
    except Exception:
        return None
    try:
        json.dumps(v, ensure_ascii=False).encode("utf-8")
    except UnicodeEncodeError:
        return None
    return v

_cache = {}
def verdicts(strs, sh):
    need = [s for s in strs if s not in _cache]
    if need:
        p = subprocess.run([sh], input="".join(json.dumps(s) + "\n" for s in need), capture_output=True, text=True, check=True)
        for s, v in zip(need, p.stdout.splitlines()): _cache[s] = v
    return [_cache[s] for s in strs]

def r1(ev, sh):
    """R1: None / True / False for an own share event."""
    ti = ev.get("tool_input", None)
    if not isinstance(ti, dict): return None
    strs = []
    for v in ti.values():
        if v is None: continue
        if isinstance(v, str): strs.append(v); continue
        return None
    if not strs: return None
    return any(x != "Clean" for x in verdicts(strs, sh))

def is_share_event(ev):
    return (isinstance(ev, dict) and ev.get("hook_event_name") == "PreToolUse" and ev.get("tool_name") in SHARE
            and isinstance(ev.get("session_id"), str) and isinstance(ev.get("cwd"), str))

def transform(reason):
    """The allowed change for a clean share: T3 -> T2 and the sentence gone from the why clause."""
    if reason is None: return None
    out = reason.replace("(Share, T3)", "(Share, T2)", 1)
    for a, b in (("; why: " + LINE + "; ", "; "), ("; why: " + LINE + ", ", "; why: "), (", " + LINE, ""), ("; why: " + LINE, "")):
        if a in out:
            out = out.replace(a, b, 1); break
    return out

def reason_of(stdout):
    try:
        o = json.loads(stdout.strip())["hookSpecificOutput"]
        return o["permissionDecision"], o["permissionDecisionReason"]
    except Exception:
        return None, None

def compare(bp, hp, sh, verbose=False, B=None, Hh=None):
    hb, cb, ab, tb = B if B else load(bp)
    hh, ch, ah, th = Hh if Hh else load(hp)
    fails = []; stats = {"cases": len(cb), "share_clean": 0, "share_flagged": 0, "share_unscanned": 0, "share_hook_only": 0, "other": 0,
                          "clean_changed_as_ruled": 0, "equal": 0, "activity_lines": 0}
    rb, rh = hb["root"], hh["root"]
    if hb["seed"] != hh["seed"]: fails.append(("header", "seed differs"))
    if len(cb) != len(ch): fails.append(("header", "case count %d vs %d" % (len(cb), len(ch))))
    nb = lambda s: s.replace(rb, "<ROOT>"); nh = lambda s: s.replace(rh, "<ROOT>")
    clean_reasons = {}
    for b, h in zip(cb, ch):
        lab = b["label"]
        sb = bytes.fromhex(b["stdin_hex"]); shh = bytes.fromhex(h["stdin_hex"])
        if nb(sb.decode("latin-1")) != nh(shh.decode("latin-1")) or b["label"] != h["label"]:
            fails.append((lab, "corpus differs")); continue
        ev = strict_json(sb.replace(rb.encode(), b"<ROOT>"))
        B_ = (b["code"], nb(b["stdout"]), nb(b["stderr"])); H_ = (h["code"], nh(h["stdout"]), nh(h["stderr"]))
        if not is_share_event(ev):
            stats["other"] += 1
            if B_ == H_: stats["equal"] += 1
            else: fails.append((lab, "LOOSER/CHANGED non-share answer: base %r head %r" % (B_[1][:200], H_[1][:200])))
            continue
        req = len(json.dumps({"v": 1, "id": 1, "cmd": "gate", "args": {"event": ev}}, ensure_ascii=False, separators=(",", ":")).encode())
        if len(sb) > 1024 * 1024 or req > MAX_REQ:
            stats["share_hook_only"] += 1
            if B_ != H_: fails.append((lab, "hook-only share answer changed"))
            else: stats["equal"] += 1
            continue
        s = r1(ev, sh)
        key = {None: "share_unscanned", True: "share_flagged", False: "share_clean"}[s]; stats[key] += 1
        db, rsb = reason_of(B_[1]); dh, rsh = reason_of(H_[1])
        if s is False:
            exp_reason = transform(rsb)
            ok = False
            if rsb is not None and rsh is not None:
                ob = json.loads(B_[1].strip()); oh = json.loads(H_[1].strip())
                ob["hookSpecificOutput"]["permissionDecisionReason"] = exp_reason
                ok = ob == oh and B_[0] == H_[0] and B_[2] == H_[2] and H_[1].count("\n") == B_[1].count("\n")
            if rsb is not None and exp_reason == rsb:
                fails.append((lab, "base answer for a clean share has nothing to transform (base already lower?): %r" % rsb[:160]))
            elif not ok:
                kind = "STRICTER (clean share not lowered)" if rsh == rsb else "WRONG change for a clean share"
                fails.append((lab, "%s: base %r head %r" % (kind, (rsb or "")[:160], (rsh or "")[:160])))
            else:
                stats["clean_changed_as_ruled"] += 1
                clean_reasons.setdefault(h["chunk"], []).append((rsb, rsh))
        else:
            if B_ == H_: stats["equal"] += 1
            else: fails.append((lab, "LOOSER (%s share changed): base %r head %r" % ("flagged" if s else "unscanned", (rsb or "")[:160], (rsh or "")[:160])))
    # activity lines, positionally per chunk; every field but at_ms
    for k in sorted(set(ab) | set(ah)):
        lb_, lh_ = ab.get(k, []), ah.get(k, [])
        if len(lb_) != len(lh_): fails.append(("activity chunk %s" % k, "line count %d vs %d" % (len(lb_), len(lh_)))); continue
        allowed = list(clean_reasons.get(k, []))
        for x, y in zip(lb_, lh_):
            stats["activity_lines"] += 1
            x = {a: (nb(v) if isinstance(v, str) else v) for a, v in x.items() if a != "at_ms"}
            y = {a: (nh(v) if isinstance(v, str) else v) for a, v in y.items() if a != "at_ms"}
            if x == y: continue
            xd = dict(x); xd["reason"] = transform(x.get("reason"))
            if xd == y and y.get("tool") in SHARE and (x.get("reason"), y.get("reason")) in [(nb(a), nh(c)) for a, c in allowed]:
                allowed.remove(next((a, c) for a, c in allowed if (nb(a), nh(c)) == (x.get("reason"), y.get("reason"))))
                continue
            fails.append(("activity chunk %s seq %s" % (k, x.get("seq")), "activity line differs: %r vs %r" % (str(x)[:200], str(y)[:200])))
    return fails, stats

def equal_mode(bp, hp):
    """Noise control: two runs of ONE tree; every case's code/stdout/stderr and every activity field but at_ms equal (root normalised)."""
    hb, cb, ab, _ = load(bp); hh, ch, ah, _ = load(hp)
    nb = lambda s: s.replace(hb["root"], "<ROOT>"); nh = lambda s: s.replace(hh["root"], "<ROOT>")
    fails = []
    if len(cb) != len(ch): fails.append(("header", "case count"))
    for b, h in zip(cb, ch):
        if (b["label"], nb(bytes.fromhex(b["stdin_hex"]).decode("latin-1")), b["code"], nb(b["stdout"]), nb(b["stderr"])) != (h["label"], nh(bytes.fromhex(h["stdin_hex"]).decode("latin-1")), h["code"], nh(h["stdout"]), nh(h["stderr"])):
            fails.append((b["label"], "differs"))
    n = 0
    for k in sorted(set(ab) | set(ah)):
        x_, y_ = ab.get(k, []), ah.get(k, [])
        if len(x_) != len(y_): fails.append(("chunk %s" % k, "count")); continue
        for x, y in zip(x_, y_):
            n += 1
            if {a: (nb(v) if isinstance(v, str) else v) for a, v in x.items() if a != "at_ms"} != {a: (nh(v) if isinstance(v, str) else v) for a, v in y.items() if a != "at_ms"}:
                fails.append(("chunk %s seq %s" % (k, x.get("seq")), "activity differs"))
    return fails, {"cases": len(cb), "activity_lines": n}

if __name__ == "__main__":
    if sys.argv[1] == "--equal":
        fails, stats = equal_mode(sys.argv[2], sys.argv[3])
        print("STATS", json.dumps(stats)); print("FAILURES", len(fails))
        for f in fails[:60]: print("  FAIL", f[0], "|", f[1][:300])
        sys.exit(1 if fails else 0)
    bp, hp, sh = sys.argv[1:4]
    fails, stats = compare(bp, hp, sh)
    print("STATS", json.dumps(stats))
    print("FAILURES", len(fails))
    for f in fails[:60]: print("  FAIL", f[0], "|", f[1][:300])
    sys.exit(1 if fails else 0)

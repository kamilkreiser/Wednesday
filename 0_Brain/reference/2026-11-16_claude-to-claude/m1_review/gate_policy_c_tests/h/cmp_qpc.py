# QA-POLICY-C comparer (the check's OWN; rules R0..R8 as written in STATUS before any run).
# usage: python3 -B -I cmp_qpc.py <b5.jsonl> <main.jsonl> <head.jsonl> <fixture root> [--a6|--plain]   (head rule: A6 by default)
import json, sys, collections
B5, MAIN, HEAD, ROOT = sys.argv[1:5]
HEAD_RULE = "plain" if "--plain" in sys.argv else "a6"
PLAIN = set(";&|<>()`$={},:'\"\\@[]")
fails = collections.Counter(); ex = collections.defaultdict(list); allowed = collections.Counter(); stats = collections.Counter()
def fail(rule, e):
    fails[rule] += 1
    if len(ex[rule]) < 6: ex[rule].append(e)
def unmask(p): return p.replace("<root>", ROOT)
def my_work(p):
    if len(p) <= 2 and not any(c in p for c in "./\\"): return 6
    comps = len([c for c in p.replace("\\", "/").split("/") if c])
    return 16 + comps + len([c for c in p if c not in "/\\"]) // 8
def strip(p): return p.replace("[", "").replace("]", "")
def rank(c, d):
    if c.startswith("W"): return (2, int(c[2:]) if c[2:].isdigit() else 9)
    if c in ("X", "H", "L", "r", "b") or c.startswith("D:"): return (3, 0)
    # R1 correction 1 (its only one): an `allow:*` code is an allow, not an ask (it was ranked as an ask of tier 9)
    if c.startswith("allow"): return (1, 0)
    if c.startswith("a"): return (2, int(c[1:]) if c[1:].isdigit() else 9)
    return (1, 0)
def arith(r, rule):
    P = [unmask(p) for p in r["b_pieces"]]
    extra = r.get("oracle1") is not None
    if rule == "a6" and extra and r.get("kpre") is not None:
        kp, kc = r["kpre"], r["kcan"]
        C = P[kp:kc]; S = P[kc:]
        resp = {strip(q) for q in C}
        unc = [p for p in S if p in resp]
        uset = set(unc)
        counted = sum(my_work(p) for p in P[:kc]) + sum(my_work(p) for p in S if p not in uset)
        return counted, len(P) > 1024 or counted > 8000, sum(my_work(p) for p in unc), sum(my_work(p) for p in C), len(P)
    w = sum(my_work(p) for p in P)
    return w, len(P) > 1024 or w > 8000, 0, None, len(P)
def is_cmd(r): return r["tool"] in ("Bash", "PowerShell", "Monitor") and not any(w["k"] == "url" for w in r["wins"])
n = 0
with open(B5) as f5, open(MAIN) as fm, open(HEAD) as fh:
    m5, mm, mh = (json.loads(next(x)) for x in (f5, fm, fh))
    assert m5["states"] == mm["states"] == mh["states"] and m5["rows"] == mm["rows"] == mh["rows"], "meta differs"
    print("meta", json.dumps({k: mh[k] for k in ("seed", "rows", "states")}))
    for l5, lm, lh in zip(f5, fm, fh):
        r5, rm, rh = json.loads(l5), json.loads(lm), json.loads(lh); n += 1
        assert r5["id"] == rm["id"] == rh["id"], (r5["id"], rm["id"], rh["id"])
        rid = rh["id"]; grp = rh["grp"]; tool = rh["tool"]
        nonstr = rh.get("oracle1") is not None
        # R0
        for nm, r in (("main", rm), ("head", rh)):
            if r["b_ad"] is not None and not r["b_ad"]["eq_action"]: fail("R0 adapter != action " + nm, rid)
        # R5 / R6
        ar = None
        if rh["b_ad"] is not None:
            ar = arith(rh, HEAD_RULE)
            if (ar[0], ar[1]) != (rh["b_ad"]["work"], rh["b_ad"]["over"]): fail("R5 head work/over != my arithmetic", (rid, ar[:2], rh["b_ad"]["work"], rh["b_ad"]["over"]))
            # R6 (correction 1, found by its own must-fire control before any real run): judged on the HEAD's over, not mine
            if not rh["b_ad"]["over"] and (ar[0] > 8000 or ar[4] > 1024): fail("R6 head admitted beyond counted/pieces bound", (rid, ar))
            if ar[3] is not None and ar[2] > ar[3]: fail("R6 uncounted > canonical counted", (rid, ar))
            if ar[1] and ar[4] > 1025: fail("R6 pieces > 1025", (rid, ar[4]))
            if ar[2] > 0: stats["rows with uncounted work"] += 1; stats["max uncounted"] = max(stats["max uncounted"], ar[2])
            if not ar[1]: stats["max admitted counted"] = max(stats["max admitted counted"], ar[0]); stats["max admitted checked (counted+uncounted)"] = max(stats["max admitted checked (counted+uncounted)"], ar[0] + ar[2])
        if rm["b_ad"] is not None:
            am = arith(rm, "plain")
            if (am[0], am[1]) != (rm["b_ad"]["work"], rm["b_ad"]["over"]): fail("R5 main work/over != plain arithmetic", (rid, am[:2], rm["b_ad"]["work"]))
        # R4
        if not rh["it_h"].startswith(rm["it_h"]): fail("R4 main InText not a prefix of head", rid)
        if not rh["it_h"].startswith(r5["it_h"]): fail("R4 base InText not a prefix of head", rid)
        # R3
        cmd = is_cmd(rh)
        if cmd:
            stats["command rows"] += 1
            if rh["cmds"] != rm["cmds"]: fail("R3 command scan != main", rid)
            if rh["cmds"] != r5["cmds"]: fail("R3 command scan != base", rid)
        # R8 no silent cut
        if rh["b_ad"] is not None and not rh["b_ad"]["over"]:
            have = set(unmask(p) for p in rh["a_pieces"]) | set(unmask(p) for p in rh["b_pieces"])
            words = [unmask(w) for w in rh.get("ow") or []] + [unmask(w) for w in (rh.get("oracle2") or [])]
            for w in words:
                if w and not w.startswith("-") and not (set(w) & PLAIN) and w not in have:
                    fail("R8 oracle word not a piece (silent cut?)", (rid, w)); break
        # cells
        for s5, sm, sh in zip(r5["states"], rm["states"], rh["states"]):
            st = sh["st"]
            for ci, (c5, cm, ch) in enumerate(zip(s5["cols"], sm["cols"], sh["cols"])):
                stats["decisions"] += 1
                # R1 against the base
                k5, kh = rank(c5["c"], c5["d"]), rank(ch["c"], ch["d"])
                if kh < k5: fail("R1 LOOSER than 5cab5e4", (rid, st, ci, c5["c"], ch["c"]))
                elif kh == k5 and kh[0] == 2 and not set(c5["d"].get("rs", [])) <= set(ch["d"].get("rs", [])): fail("R1 LOOSER than 5cab5e4 (ask lost a reason)", (rid, st, ci))
                if cmd and (c5["c"], c5["h"]) != (ch["c"], ch["h"]): fail("R3 command cell != base", (rid, st, ci, c5["c"], ch["c"]))
                # R2 against main
                if (cm["c"], cm["h"]) == (ch["c"], ch["h"]): continue
                if cmd: fail("R3 command cell != main", (rid, st, ci, cm["c"], ch["c"])); continue
                if cm["c"] == "L" and tool == "WebFetch" and nonstr:
                    if ch["c"] == "X" and sh.get("tw") == "X":
                        allowed[("a L->X (oracle word listed)", grp)] += 1; continue
                    if ar is not None and not ar[1] and sh.get("cn") and ch["c"] == sh["cn"][ci]:
                        allowed[(f"b L->{ch['c']} (canonical reading, under my bound)", grp)] += 1; continue
                fail("R2/R7 differs from main outside the allowed class", (rid, st, ci, cm["c"], ch["c"], sh.get("tw"), (sh.get("cn") or [None] * 12)[ci], ar[:2] if ar else None))
print(f"rows {n} decisions {stats['decisions']} head rule {HEAD_RULE}")
for k in sorted(stats): print("stat", k, stats[k])
print("ALLOWED CLASS:")
for k in sorted(allowed): print("  ", k, allowed[k])
print("FAILURES:" if fails else "FAILURES: none")
for k in sorted(fails):
    print(f"  {k}: {fails[k]}")
    for e in ex[k]: print("     e.g.", json.dumps(e, ensure_ascii=False)[:400])
sys.exit(1 if fails else 0)

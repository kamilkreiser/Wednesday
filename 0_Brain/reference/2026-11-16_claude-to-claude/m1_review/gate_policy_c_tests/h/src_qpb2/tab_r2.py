# QA-POLICY-B-R2: table of rows over three trees (base, c7, head). Work arithmetic written from the docs' bounds row
# (docs/POLICY.md:648 at 8051c84), never from piece_work: 16 per piece + one per path component + one per 8 characters
# other than `/` and `\`; a short word (at most two characters, none of `.`, `/`, `\`) weighs 6.
# usage: python3 -B tab_r2.py <base.jsonl> <c7.jsonl> <head.jsonl> <states csv> [id substring filter]
import json, sys

def my_work(p):
    if len(p) <= 2 and not any(c in p for c in "./\\"):
        return 6
    comps = len([c for c in p.replace("\\", "/").split("/") if c])
    chars = len([c for c in p if c not in "/\\"])
    return 16 + comps + chars // 8

def my_work_c7(p):  # the measure at cd7b6fd (no short weight), for the c7 column
    comps = len([c for c in p.replace("\\", "/").split("/") if c])
    chars = len([c for c in p if c not in "/\\"])
    return 16 + comps + chars // 8

def load(f):
    d = {}
    for l in open(f, encoding="utf-8"):
        v = json.loads(l)
        if v.get("meta"):
            continue
        d[v["id"]] = v
    return d

if __name__ == "__main__":
    b, c, h = (load(x) for x in sys.argv[1:4])
    sts = sys.argv[4].split(",")
    flt = sys.argv[5] if len(sys.argv) > 5 else ""
    for rid, hv in h.items():
        if flt and flt not in rid:
            continue
        bv, cv = b[rid], c[rid]
        hp = hv.get("b_pieces") or []
        cp = cv.get("b_pieces") or []
        hw = sum(my_work(p) for p in hp)
        cw = sum(my_work_c7(p) for p in cp)
        ad = hv["b_ad"]
        line = [rid, f"Bn {len(hp)} myW {hw} adW {ad['work']} ov {ad['over']} eq {ad['eq_action']} | c7 Bn {len(cp)} myW {cw}"]
        for s in sts:
            f = lambda v: next(x["f4"] for x in v["states"] if x["st"] == s)
            line.append(f"{s}: {f(bv)} | {f(cv)} | {f(hv)}")
        print("  ".join(line))

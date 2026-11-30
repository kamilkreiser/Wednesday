# QA-POLICY-C: rows of a head output with the most checked work (counted + uncounted by my A6 arithmetic) among admitted calls.
import json, sys, importlib.util
spec = importlib.util.spec_from_file_location("c", sys.argv[2]); 
F = open(sys.argv[1]); next(F); ROOT = sys.argv[3]
def unmask(p): return p.replace("<root>", ROOT)
def my_work(p):
    if len(p) <= 2 and not any(c in p for c in "./\\"): return 6
    return 16 + len([c for c in p.replace("\\", "/").split("/") if c]) + len([c for c in p if c not in "/\\"]) // 8
out = []
for l in F:
    r = json.loads(l)
    if r.get("oracle1") is None or r["b_ad"] is None or r["b_ad"]["over"] or r.get("kpre") is None: continue
    P = [unmask(p) for p in r["b_pieces"]]; kp, kc = r["kpre"], r["kcan"]
    resp = {q.replace("[", "").replace("]", "") for q in P[kp:kc]}
    unc = sum(my_work(p) for p in P[kc:] if p in resp)
    out.append((r["b_ad"]["work"] + unc, r["b_ad"]["work"], unc, len(P), r["id"], r["clen"], r["states"][1]["f4"]))
out.sort(reverse=True)
for o in out[:12]: print(o)

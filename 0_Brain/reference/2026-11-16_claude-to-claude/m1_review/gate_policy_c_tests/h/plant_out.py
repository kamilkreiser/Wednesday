# QA-POLICY-C: must-fire controls of the comparer: a COPY of an output with ONE planted change. usage: plant_out.py <b5> <main> <head> <rule> <out copy>
import json, sys
B5, MAIN, HEAD, RULE, OUT = sys.argv[1:6]
L5 = open(B5).read().splitlines(); LM = open(MAIN).read().splitlines(); LH = open(HEAD).read().splitlines()
done = None
for i in range(1, len(LH)):
    r5, rm, rh = json.loads(L5[i]), json.loads(LM[i]), json.loads(LH[i])
    def put():
        global done; LH[i] = json.dumps(rh, ensure_ascii=False); done = (rh["id"], RULE)
    if RULE == "R1":
        for s5, sh in zip(r5["states"], rh["states"]):
            for c5, ch in zip(s5["cols"], sh["cols"]):
                if c5["c"] == "X" and ch["c"] == "X": ch["c"] = "a2"; put(); break
            if done: break
    elif RULE == "R2":
        for sm, sh in zip(rm["states"], rh["states"]):
            if sm["cols"][0]["c"] == "a2" and sh["cols"][0]["c"] == "a2": sh["cols"][0]["h"] = "0" * 16; put(); break
    elif RULE == "R3" and rh["tool"] == "Bash" and rh["cmds"]:
        rh["cmds"][0]["pieces"] = "0" * 16; put()
    elif RULE == "R4" and len(rm["it_h"]) >= 16:
        rh["it_h"] = rh["it_h"][8:]; put()
    elif RULE == "R5" and rh["b_ad"] and rh["b_ad"]["work"] > 0:
        rh["b_ad"]["work"] += 1; put()
    elif RULE == "R6" and rh["b_ad"] and not rh["b_ad"]["over"] and rh.get("oracle1") is not None:
        rh["b_pieces"] += [f"zz{k}/" + "/".join(["q"] * 40) for k in range(150)]; put()
    elif RULE == "R8" and rh["b_ad"] and not rh["b_ad"]["over"]:
        for w in rh.get("ow") or []:
            if w in rh["b_pieces"] and w.isalnum() and w not in rh["a_pieces"]:
                rh["b_pieces"].remove(w); put(); break
    elif RULE == "R7a" and rh.get("oracle1") is not None:
        for sm, sh in zip(rm["states"], rh["states"]):
            if sm["cols"][0]["c"] == "L" and sh["cols"][0]["c"] == "X" and sh.get("tw") == "X" and sh.get("cn", ["X"])[0] != "X": sh["tw"] = "a2"; put(); break
    elif RULE == "R7b" and rh.get("oracle1") is not None:
        for sm, sh in zip(rm["states"], rh["states"]):
            if sm["cols"][0]["c"] == "L" and sh["cols"][0]["c"] == "a2" and sh.get("cn", [None])[0] == "a2": sh["cn"][0] = "L"; put(); break
    if done: break
open(OUT, "w").write("\n".join(LH) + "\n")
print("planted", done)

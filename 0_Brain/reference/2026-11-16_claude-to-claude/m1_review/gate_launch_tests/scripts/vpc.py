import json
for n in range(1,11):
    r=json.load(open("/private/tmp/ql2-68cd610/rows/v%dw/result.json"%n))
    s=[x for x in r["steps"] if "vboth" in x][0]["vboth"]
    print("V%d run=%s"%(n,s["run"][:80]))
    for k in ("mac","pc"): print("   %-3s ok=%s %s"%(k,s[k]["ok"]," | ".join(s[k]["lines"][1:])[:260]))

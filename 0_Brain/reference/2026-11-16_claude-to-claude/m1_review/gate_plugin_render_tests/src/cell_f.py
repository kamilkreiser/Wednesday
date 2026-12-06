import json, os, sys, unicodedata
sys.path.insert(0, "/private/tmp/qa-pr-f84b5f/w")
from lib import *

OUT = Q + "/F2"
os.makedirs(OUT, exist_ok=True)
base = Q + "/hm2/"
pad7 = 46 - len(base + "c7")   # home of 46 bytes -> socket 103
cases = [
    ("c1", base + "c1", "c1/bin"),
    ("c2", base + "c2 a!b", "c2/b in!"),
    ("c3", base + "c3" + unicodedata.normalize("NFC", "éü"), "c3/b" + "é"),
    ("c4", base + "c4é", "c4/bin"),
    ("c5", base + "c5\U0001F600", "c5/bin"),
    ("c6", base + 'c6"q', "c6/bin"),
    ("c7", base + "c7" + "x" * pad7, "c7/bin"),
    ("c8", base + "c8" + "x" * (pad7 + 1 - 1) + "x", "c8/bin"),
    ("c9", base + "c9'q", "c9/bin"),
    ("c10", base + "c10*q", "c10/bin"),
    ("c11", base + "c11[q", "c11/bin"),
    ("c12", base + "c12\\q", "c12/bin"),
]
assert len(os.fsencode(cases[6][1])) == 46 and len(os.fsencode(cases[7][1])) == 47
results = []
for name, home, binrel in cases:
    bindir = Q + "/cmp2/" + binrel
    mkhome(home)
    stubs(bindir)
    before = listing(home)
    outp = Q + "/cmp2/" + name + "/script"
    os.makedirs(outp)
    s = run_script(home, bindir, D(home), outp + "/plugin")
    r = run_harness("qa_render", {"HOME": home, "CLAUDE_CONFIG_DIR": home + "/ccd", "QA_BIN": bindir, "QA_CASE": name})
    after = listing(home)
    row = {"case": name, "home": home, "home_bytes": len(os.fsencode(home)), "socket_bytes": sock_bytes(home),
           "script_exit": s["exit"], "script_stderr": s["stderr"].strip(), "script_seconds": s["seconds"],
           "renderer": r["qa"], "renderer_exit": r["exit"], "renderer_seconds": r["seconds"]}
    if s["exit"] == 0 and r["qa"] and r["qa"][0].get("result") == "Written":
        row["compare"] = tree_compare(P(home), outp + "/plugin")
        row["home_diff"] = diff_listing(before, after, allowed_new=("Library/Application Support/CoAgent",))
    else:
        row["home_unchanged"] = diff_listing(before, after)
    results.append(row)
    print(json.dumps(row, ensure_ascii=False))
json.dump(results, open(OUT + "/cases.json", "w"), ensure_ascii=False, indent=1)

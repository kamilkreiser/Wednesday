import sys, os, json, glob, subprocess, time
sys.path.insert(0, "/private/tmp/qa-pr-f84b5f/w")
import lib
from lib import *
c = [p for p in glob.glob(Q + "/tm3x/debug/build/coagent-app/*/out/qa_pr_render-*") if os.access(p, os.X_OK) and not p.endswith(".d")]
assert len(c) == 1, c
lib.harness_bin = lambda: c[0]
home = Q + "/hm3/k4m3"; mkhome(home, decoys=True)
os.symlink(home + "/.claude", home + "/Library/Application Support/CoAgent")
lb, ob = listing(home), listing(Q + "/out")
r = run_harness("qa_render", {"HOME": home, "CLAUDE_CONFIG_DIR": home + "/ccd", "QA_BIN": Q + "/cmp2/k/bin", "QA_CASE": "k4-on-M3"})
la, oa = listing(home), listing(Q + "/out")
res = {"binary": c[0], "qa": r["qa"], "home_problems": diff_listing(lb, la), "out_problems": diff_listing(ob, oa), "seconds": r["seconds"]}
print(json.dumps(res, indent=1)); json.dump(res, open(Q + "/C/m3x_k4.json", "w"), indent=1)

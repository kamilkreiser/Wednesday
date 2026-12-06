import json, os, sys, shutil
sys.path.insert(0, "/private/tmp/qa-pr-f84b5f/w")
from lib import *

OUT = Q + "/C"
os.makedirs(OUT, exist_ok=True)
QO = Q + "/out"
os.makedirs(QO + "/coagent")
os.makedirs(QO + "/lib/Application Support")
bindir = Q + "/cmp2/k/bin"
stubs(bindir)
APPREL = "Library/Application Support/CoAgent"
PREL = APPREL + "/plugin"
DECOYS = [".claude/settings.json", ".claude.json", "ccd/settings.json"]

def script_render(home, out, data=None):
    s = run_script(home, bindir, data or D(home), out)
    assert s["exit"] == 0, s

rows = []
def row(name, setup, extra_env=None, expect="refused", allowed=(), home_mod=None, decoy_dir=".claude"):
    home = Q + "/hm3/" + name
    mkhome(home, decoys=True)
    if decoy_dir != ".claude":
        os.rename(home + "/.claude", home + "/" + decoy_dir)  # K9: the decoy is spelled .Claude
    if setup:
        setup(home)
    lb, ob = listing(home), listing(QO)
    env = {"HOME": home, "CLAUDE_CONFIG_DIR": home + "/ccd", "QA_BIN": bindir, "QA_CASE": name}
    if extra_env:
        env.update({k: v.replace("<home>", home) for k, v in extra_env.items()})
    r = run_harness("qa_render", env)
    la, oa = listing(home), listing(QO)
    q = r["qa"][0] if r["qa"] else {"missing": r["stdout"][-400:] + r["stderr"][-400:]}
    res = {"row": name, "env": {k: v for k, v in env.items() if k != "QA_BIN"}, "result": q, "exit": r["exit"], "seconds": r["seconds"],
           "home_problems": diff_listing(lb, la, allowed_new=allowed), "out_problems": diff_listing(ob, oa),
           "decoys_same": all(lb.get(d) == la.get(d) for d in DECOYS if d in lb), "expect": expect}
    got = q.get("result")
    res["outcome_ok"] = (got == "Refused" or q.get("step") == "paths") if expect == "refused" else (got == expect)
    rows.append(res)
    print(json.dumps(res, ensure_ascii=False))
    return home

# K1 plain render
row("k1", None, expect="Written", allowed=(APPREL,))
# K2 data folder under .claude
row("k2", None, {"COAGENT_APP_DATA_DIR": "<home>/.claude/x/data"})
# K3 CLAUDE_CONFIG_DIR = the CoAgent folder
row("k3", None, {"CLAUDE_CONFIG_DIR": "<home>/Library/Application Support/CoAgent"})
# K4 CoAgent -> .claude
row("k4", lambda h: os.symlink(h + "/.claude", h + "/" + APPREL))
# K5 CoAgent -> Q/out/coagent
row("k5", lambda h: os.symlink(QO + "/coagent", h + "/" + APPREL))
# K6 Library -> Q/out/lib  (the home's own Library made by mkhome is moved aside first: never removed)
def k6(h):
    os.rename(h + "/Library", h + "/Library.orig")
    os.symlink(QO + "/lib", h + "/Library")
row("k6", k6)
# K7 P is a dangling link to Q/out/none
def k7(h):
    os.makedirs(h + "/" + APPREL)
    os.symlink(QO + "/none", h + "/" + PREL)
row("k7", k7)
# K8 P is a link to Q/out/plug holding exactly a correct render for this home
def k8(h):
    script_render(h, QO + "/plug")
    os.makedirs(h + "/" + APPREL)
    os.symlink(QO + "/plug", h + "/" + PREL)
row("k8", k8)
# K9 .Claude decoy, data under lower-case .claude
row("k9", None, {"COAGENT_APP_DATA_DIR": "<home>/.claude/x/data"}, decoy_dir=".Claude")
# K10 an existing different add-on: one byte, one extra file, hooks/ moved away; then exact
def k10_base(h):
    os.makedirs(h + "/" + APPREL)
    script_render(h, h + "/" + PREL)
def k10a(h):
    k10_base(h); p = h + "/" + PREL + "/.mcp.json"; b = bytearray(open(p, "rb").read()); b[5] ^= 1; open(p, "wb").write(bytes(b))
def k10b(h):
    k10_base(h); p = h + "/" + PREL + "/extra.txt"; open(p, "wb").close(); os.chmod(p, 0o600)
def k10c(h):
    k10_base(h); os.makedirs(Q + "/attic/k10c"); os.rename(h + "/" + PREL + "/hooks", Q + "/attic/k10c/hooks")
row("k10a", k10a)
row("k10b", k10b)
row("k10c", k10c)
row("k10d", k10_base, expect="AlreadyCurrent")
json.dump(rows, open(OUT + "/rows.json", "w"), ensure_ascii=False, indent=1)

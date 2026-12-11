"""(D) grant checks, hunk by hunk. usage: python3 -B -I grants.py <dir with *.D *.H *.diff>"""
import re, sys, os
F = sys.argv[1]
def rd(n, s): return open(os.path.join(F, n + "." + s), "rb").read()
def hunks(n):
    out = []; cur = None
    for l in rd(n, "diff").decode().split("\n"):
        m = re.match(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@(.*)$", l)
        if m:
            cur = {"old": int(m[1]), "oldn": int(m[2] or 1), "new": int(m[3]), "newn": int(m[4] or 1), "ctx": m[5], "minus": [], "plus": []}
            out.append(cur)
        elif cur is not None and l.startswith("-") and not l.startswith("---"):
            cur["minus"].append(l[1:])
        elif cur is not None and l.startswith("+") and not l.startswith("+++"):
            cur["plus"].append(l[1:])
    return out
res = {}
def say(k, ok, info=""):
    res[k] = ok; print(("OK  " if ok else "BAD ") + k, info)

# gate.rs
g = "crates_coagent-daemon_src_gate.rs"
gh = hunks(g)
for h in gh:
    print("  gate hunk -%d,%d +%d,%d ctx=%r minus=%d plus=%d" % (h["old"], h["oldn"], h["new"], h["newn"], h["ctx"].strip()[:50], len(h["minus"]), len(h["plus"])))
    for m in h["minus"]: print("    - " + m)
Hs = rd(g, "H").decode(); Ds = rd(g, "D").decode()
def body(s, name):
    i = s.index("    fn " + name + "(")
    j = s.index("\n    }\n", i)
    return s[i:j]
pd, ph = body(Ds, "pre_tool_use"), body(Hs, "pre_tool_use")
start = ph.index("        // Lane SCANNER-WIRE: an own share call"); end = ph.index("        }\n", start) + len("        }\n")
say("gate pre_tool_use = D + one scan block", ph[:start] + ph[end:] == pd, "(block %d bytes)" % (end - start))
say("gate one decide call in pre_tool_use", ph.count("decide(&action") == 1 and pd.count("decide(&action") == 1)
order = ["HookInput::parse", "gate_unknown_allow", "is_tainted", "state_for", "classify(", "share_verdict(", "action.origin", "state.link", "context_from.clear", "decide(&action", "verdict(&d)", "WitnessTool::of"]
pos = [ph.index(o) for o in order]
say("gate order parse..classify,scan,origin,link,context,decide,verdict,witness", pos == sorted(pos))
minus_all = [m for h in gh for m in h["minus"]]
say("gate only '-' lines are the coagent_policy import", minus_all == ["    classify, decide, Card, Decision, Env, HookInput, HostOs, LinkPhase, Origin, PosixNormaliser,", "    State, StateConfig, Surface, Timestamp,"])
# import re-wrap: tokens equal plus Kind
def toks(lines): return sorted(t.strip() for l in lines for t in l.split(",") if t.strip())
imp_plus = [p for p in gh[1]["plus"] if not p.startswith("use ")]
say("gate import tokens = D tokens + Kind", toks(imp_plus) == sorted(toks(minus_all) + ["Kind"]), str(gh[1]["plus"]))
# every other file content outside the hunks identical => by construction of diff; also check new fn sits before `fn cut` and tests at end
say("gate new fn before fn cut", Hs.index("pub fn share_verdict") < Hs.index("fn cut(") )
say("gate new unit tests named sw_* only", re.findall(r"fn (sw_\w+)\(", Hs) and all(t.startswith("sw_") for t in re.findall(r"#\[test\]\s*fn (\w+)", "".join(p + "\n" for p in gh[-1]["plus"]))), str(re.findall(r"#\[test\]\s*fn (\w+)", "".join(p + "\n" for p in gh[-1]["plus"]))))

# Cargo.toml / Cargo.lock
for n in ["crates_coagent-daemon_Cargo.toml", "Cargo.lock"]:
    hs = hunks(n); pl = [p for h in hs for p in h["plus"]]; mi = [m for h in hs for m in h["minus"]]
    say(n + " exactly one + and no -", len(pl) == 1 and not mi, repr(pl))
def lockcheck(D, Hb):
    dl, hl = D.split(b"\n"), Hb.split(b"\n")
    import difflib
    ops = [o for o in difflib.SequenceMatcher(None, dl, hl, autojunk=False).get_opcodes() if o[0] != "equal"]
    return ops
ops = lockcheck(rd("Cargo.lock", "D"), rd("Cargo.lock", "H"))
ok = len(ops) == 1 and ops[0][0] == "insert" and ops[0][4] - ops[0][3] == 1 and rd("Cargo.lock", "H").split(b"\n")[ops[0][3]] == b' "coagent-scanner",'
hl = rd("Cargo.lock", "H").split(b"\n"); i = ops[0][3]
k = i
while not hl[k].startswith(b"name = "): k -= 1
say("Cargo.lock the one insert is ' \"coagent-scanner\",' in package " + hl[k].decode(), ok and hl[k] == b'name = "coagent-daemon"')
ctl = rd("Cargo.lock", "H").replace(b'name = "serde_json"', b'name = "serde_jsoX"', 1)
say("CONTROL Cargo.lock copy with one more changed line is reported", len(lockcheck(rd("Cargo.lock", "D"), ctl)) == 2)

# build.rs
b = "crates_coagent-daemon_build.rs"; bd, bh = rd(b, "D").decode(), rd(b, "H").decode()
hs = hunks(b)
say("build.rs no - line", not [m for h in hs for m in h["minus"]])
blk_s = bh.index("    // Lane SCANNER-WIRE: the same, for COAGENT_RED_SW"); blk_e = bh.index("\n}\n", blk_s) + 1
lst_s = bh.index("\n// Lane SCANNER-WIRE: its red controls");
stripped = bh[:blk_s] + bh[blk_e:lst_s] + "\n"
say("build.rs H minus the two appended blocks == D byte for byte", stripped == bd, "(%d vs %d bytes)" % (len(stripped), len(bd)))
block = bh[blk_s:blk_e]
names = re.findall(r'std::env::var\("(COAGENT_RED_[A-Z0-9]+)"\)\.is_err\(\)', block)
say("build.rs exclusion names exactly the eight", sorted(names) == sorted(["COAGENT_RED_DAEMON","COAGENT_RED_P1P","COAGENT_RED_RR","COAGENT_RED_WD","COAGENT_RED_LA","COAGENT_RED_DN","COAGENT_RED_AW","COAGENT_RED_AN"]) and len(names) == 8, str(names))
say("build.rs SW_RED list is at the end of the file", bh.rstrip().endswith("];") and bh.rindex("const SW_RED") > bh.rindex("const AN_RED"))
say("build.rs block sits after the AN block inside main", bh.index('std::env::var("COAGENT_RED_AN")') < blk_s and bh.index("fn main()") < blk_s)

# red script
s = "scripts_red-controls-daemon.sh"; sd, sh = rd(s, "D").decode().split("\n"), rd(s, "H").decode().split("\n")
def rows(lines): return [l for l in lines if re.match(r'^  "COAGENT_RED', l)]
rd_, rh = rows(sd), rows(sh)
def rowcheck(rd_, rh, sh):
    return rh[:len(rd_)] == rd_ and len(rh) == len(rd_) + 7
say("red script base rows identical, in order, first", rowcheck(rd_, rh, sh), "D rows %d, H rows %d" % (len(rd_), len(rh)))
ci = sh.index(")", sh.index("ROWS=("))
blkl = sh[sh.index(rh[len(rd_)]) - 2: ci]
say("red script lane block contiguous (2 comment lines + 7 rows) right before ')'", len(blkl) == 9 and blkl[0].startswith("  # SCANNER-WIRE") and all(r.startswith('  "COAGENT_RED_SW|') for r in blkl[2:]))
hs = hunks(s)
say("red script one hunk, no - line, 9 + lines", len(hs) == 1 and not hs[0]["minus"] and len(hs[0]["plus"]) == 9)
mv = list(rh); mv[3], mv[4] = mv[4], mv[3]
say("CONTROL red script copy with a base row moved is reported", not rowcheck(rd_, mv, sh))

# DAEMON.md
dm = "docs_DAEMON.md"; dh = rd(dm, "H").decode().split("\n")
for h in hunks(dm):
    k = h["new"] - 1
    while k >= 0 and not dh[k].startswith("#"): k -= 1
    print("  DAEMON.md hunk +%d,%d minus=%d under heading: %s" % (h["new"], h["newn"], len(h["minus"]), dh[k]))
# SCANNER.md
sm = hunks("docs_SCANNER.md")
say("SCANNER.md one hunk replacing exactly old lines 4-5", len(sm) == 1 and sm[0]["old"] == 4 and sm[0]["oldn"] == 2 and len(sm[0]["plus"]) == 1, str(sm[0]["minus"]))
# BACKLOG prefix
bd_, bh_ = rd("BACKLOG.md", "D"), rd("BACKLOG.md", "H")
say("BACKLOG D is a byte prefix of H", bh_.startswith(bd_), "%d -> %d bytes" % (len(bd_), len(bh_)))
flip = bytearray(bh_); flip[1000] ^= 1
say("CONTROL BACKLOG one flipped byte in the base part is reported", not bytes(flip).startswith(bd_))
print("M0-OUTCOMES touched:", os.path.exists(os.path.join(F, "docs_M0-OUTCOMES.md.H")))
print("ALL OK" if all(res.values()) else "SOME BAD")

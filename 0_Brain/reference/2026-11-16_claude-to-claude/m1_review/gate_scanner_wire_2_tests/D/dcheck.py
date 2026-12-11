import subprocess, sys, re, hashlib
R=sys.argv[1]; LB=sys.argv[2]
H="a02ebe771486410f5ae92ca9618909863bc4e232"; H0="d6ffb56deb8136016c224a365ad31d42b507e5bc"
D="d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c"; M="fc59c31c648cbfaf0d3c1846ca25af8904edc860"; X="380a4eb8601fb587c110b1346a418b6d40e2aca9"
def g(*a, binary=False):
    out=subprocess.run(["git","-C",R]+list(a),capture_output=True,check=True).stdout
    return out if binary else out.decode()
def names(a,b): return [l for l in g("diff","--name-only",a,b).splitlines() if l]
# 1. scope filter
scope=["crates/coagent-daemon/src/gate.rs","crates/coagent-daemon/build.rs","crates/coagent-daemon/tests/sw_scan.rs","scripts/red-controls-daemon.sh","docs/DAEMON.md"]
open(sys.argv[3]+"/scope_patterns.txt","w").write("\n".join(scope)+"\n")
def filt(lst): return [p for p in lst if p not in scope]
xh=names(X,H); print("1. X..H paths:",len(xh), xh)
print("   outside scope:", filt(xh))
print("   control (filter over D..H0):", filt(names(D,H0)))
print("   scope paths missing from X..H:", [p for p in scope if p not in xh])
# 2. hunks
def hunks(path):
    d=g("diff","-U0",X,H,"--",path); out=[]; cur=None
    for l in d.splitlines():
        m=re.match(r"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@",l)
        if m:
            cur={"old":int(m.group(1)),"oldn":int(m.group(2) or 1),"new":int(m.group(3)),"newn":int(m.group(4) or 1),"plus":[],"minus":[]}; out.append(cur)
        elif cur is not None and l.startswith("+") and not l.startswith("+++"): cur["plus"].append(l[1:])
        elif cur is not None and l.startswith("-") and not l.startswith("---"): cur["minus"].append(l[1:])
    return out
# gate.rs: locate share_verdict span and mod tests span at H
gH=g("show",f"{H}:crates/coagent-daemon/src/gate.rs").split("\n")
sv=next(i for i,l in enumerate(gH,1) if l.startswith("pub fn share_verdict("))
sv_end=next(i for i in range(sv,len(gH)+1) if gH[i-1]=="}")
mt=next(i for i,l in enumerate(gH,1) if l.strip()=="mod tests {")
mt_end=len(gH) - next(i for i,l in enumerate(reversed(gH)) if l.strip()=="}" )
print(f"2. gate.rs at H: share_verdict {sv}-{sv_end}; mod tests {mt}-{mt_end}")
for h in hunks("crates/coagent-daemon/src/gate.rs"):
    a,b=h["new"],h["new"]+h["newn"]-1
    where="share_verdict" if sv<=a and b<=sv_end else ("mod tests" if mt<=a and b<=mt_end else "OUTSIDE")
    print(f"   gate.rs hunk +{a}..{b} ({h['newn']} +, {len(h['minus'])} -): {where}")
bH=g("show",f"{H}:crates/coagent-daemon/build.rs").split("\n")
s0=next(i for i,l in enumerate(bH,1) if l.startswith("const SW_RED"))
s1=next(i for i in range(s0,len(bH)+1) if bH[i-1]=="];")
for h in hunks("crates/coagent-daemon/build.rs"):
    a,b=h["new"],h["new"]+h["newn"]-1
    print(f"   build.rs hunk +{a}..{b} {h['plus']} minus={h['minus']}; SW_RED {s0}-{s1}: {'inside' if s0<a and b<s1 else 'OUTSIDE'}")
rH=g("show",f"{H}:scripts/red-controls-daemon.sh").split("\n")
rX=g("show",f"{X}:scripts/red-controls-daemon.sh").split("\n")
rows_close=next(i for i in range(rH.index("ROWS=(")+1,len(rH)+1) if rH[i-1]==")")
lastrowX=max(i for i,l in enumerate(rX,1) if l.startswith('  "COAGENT_RED'))
for h in hunks("scripts/red-controls-daemon.sh"):
    a,b=h["new"],h["new"]+h["newn"]-1
    print(f"   red script hunk +{a}..{b} minus={h['minus']}; last row at X :{lastrowX}, ')' at H :{rows_close}: {'appended after last row, before )' if a==lastrowX+1 and b==rows_close-1 else 'OTHER'}")
    for p in h["plus"]: print("     +",p)
for h in hunks("docs/DAEMON.md"):
    print(f"   DAEMON.md hunk -{h['old']},{h['oldn']} +{h['new']},{h['newn']}")
    for m_ in h["minus"]: print("     -",m_)
    for p in h["plus"]: print("     +",p)
print("   BACKLOG.md blob X == H:", g("rev-parse",f"{X}:BACKLOG.md").strip()==g("rev-parse",f"{H}:BACKLOG.md").strip())
# 3. lane as it will land
mh=g("diff","--name-only",M,H); dh0=g("diff","--name-only",D,H0)
print("3. M..H == D..H0 names:", mh==dh0, len(mh.splitlines()))
ctl="\n".join(dh0.splitlines()[1:])+"\n"; print("   control (one dropped) equal?:", mh==ctl)
for p in mh.splitlines():
    if p in xh or p=="BACKLOG.md": continue
    print("   ", p, "blob H0==H:", g("rev-parse",f"{H0}:{p}").strip()==g("rev-parse",f"{H}:{p}").strip())
# 4. protected sha256 from lb by program
lb=open(LB).read()
blk=lb.split("**Protected sha256 at `d3f9f3f`**",1)[1].split("```",2)[1]
prot=[l.split() for l in blk.strip().splitlines()]
print("4. protected lines extracted:", len(prot))
bad=0
for sha,p in prot:
    h=hashlib.sha256(g("show",f"{H}:{p}",binary=True)).hexdigest()
    if h!=sha: bad+=1; print("   DIFF", p, sha, h)
print("   differ:", bad)
gr=hashlib.sha256(g("show",f"{H}:crates/coagent-daemon/src/gate.rs",binary=True)).hexdigest()
print("   control gate.rs at H", gr[:8], "vs lb owned 37c5ae59…:", "reported different" if not gr.startswith("37c5ae59") else "SAME")
tids=dict(re.findall(r"`(crates/coagent-scanner|crates/coagent-policy|apps)` `([0-9a-f]{40})`", lb))
for p in ["crates/coagent-scanner","crates/coagent-policy","apps"]:
    hid=g("rev-parse",f"{H}:{p}").strip(); mid=g("rev-parse",f"{M}:{p}").strip()
    print(f"   tree {p}: H {hid} lb {tids.get(p)} M {mid} ->", "eq lb" if hid==tids.get(p) else "≠ lb", "/", "eq M" if hid==mid else "≠ M")
# 5. Cargo.lock / daemon Cargo.toml vs M
def pm(path, a=M, b=H):
    d=g("diff","-U0",a,b,"--",path).splitlines()
    return [l for l in d if l.startswith("+") and not l.startswith("+++")],[l for l in d if l.startswith("-") and not l.startswith("---")]
for p in ["Cargo.lock","crates/coagent-daemon/Cargo.toml"]: print("5.",p, pm(p))
print("   control (D..H gate.rs as a 'copy with more changed lines'): +",len(pm("crates/coagent-daemon/src/gate.rs",D,H)[0]))
# 6. forbidden tokens in added lines of X..H
added=[l[1:] for l in g("diff",X,H).splitlines() if l.startswith("+") and not l.startswith("+++")]
pat=re.compile(r"\bunsafe\b|OwnerAllow|decide_with_owner_allow|decide_with_mode")
print("6. added lines:",len(added),"forbidden hits:",[l for l in added if pat.search(l)])
print("   control (planted):", [l for l in added+["    unsafe { x }"] if pat.search(l)])

import sys, re, hashlib, urllib.parse, subprocess
R, Q = sys.argv[1], sys.argv[2]; needles=[n for n in sys.argv[3:] if n]
X="380a4eb8601fb587c110b1346a418b6d40e2aca9"; H="a02ebe771486410f5ae92ca9618909863bc4e232"; H0="d6ffb56deb8136016c224a365ad31d42b507e5bc"
def g(*a): return subprocess.run(["git","-C",R]+list(a),capture_output=True,check=True).stdout
added=[l[1:] for l in g("diff",X,H).split(b"\n") if l.startswith(b"+") and not l.startswith(b"+++")]
msgs=g("log","--first-parent","--format=%B%x00",f"{H0}..{H}")
def forms(n):
    s={n, n.replace("/","\\/"), n.replace(" ","\\ "), urllib.parse.quote(n), urllib.parse.quote(n,safe=""), re.sub(r"[^a-z0-9]+","-",n.lower()).strip("-"), re.sub(r"[^a-z0-9]+","_",n.lower()).strip("_"), n.replace(" ","")}
    return {f for f in s if len(f)>=3}
def scan(blob, label):
    low=blob.lower(); tot=0
    for n in needles:
        c=sum(low.count(f.lower().encode()) for f in forms(n))
        if c: print(f"  HIT {label}: needle#{hashlib.sha256(n.encode()).hexdigest()[:12]} count {c}"); tot+=c
    return tot
print("needles:",len(needles),"forms:",sum(len(forms(n)) for n in needles))
print("added lines scanned:",len(added),"(lines starting '+' but not '+++' in git diff X H)")
a=scan(b"\n".join(added),"added lines"); m=scan(msgs,"first-parent commit messages H0..H (2)")
print("hits: added",a,"messages",m)
# controls
src=g("show",f"{H}:crates/coagent-daemon/tests/sw_scan.rs")
open(Q+"/N/planted_sw_scan.rs","wb").write(src+b"\n// planted "+needles[0].encode()+b"\n")
open(Q+"/N/planted.bin","wb").write(bytes(range(256))+needles[-1].encode()+bytes(range(255,-1,-1)))
c1=scan(open(Q+"/N/planted_sw_scan.rs","rb").read(),"CONTROL planted text copy"); c2=scan(open(Q+"/N/planted.bin","rb").read(),"CONTROL planted binary")
print("controls fired:", c1>0, c2>0)
# id shapes and credential shapes in added lines
pats={"toolu":rb"toolu_[A-Za-z0-9]+","uuid":rb"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}","hex32":rb"(?<![0-9a-fA-F])[0-9a-fA-F]{32,}(?![0-9a-fA-F])",
 "cred":rb"-----BEGIN|AKIA[0-9A-Z]{8}|ghp_[A-Za-z0-9]{10}|eyJ[A-Za-z0-9_-]{10}|xox[bp]-|sk-[A-Za-z0-9]{10}|Bearer [A-Za-z0-9]{8}|[A-Za-z0-9+/]{24,}|password\s*=|api_key\s*="}
for k,p in pats.items():
    hs=[(i,l) for i,l in enumerate(added) for _ in [0] if re.search(p,l)]
    print(f"shape {k}: {len(hs)}", [l.decode()[:110] for i,l in hs])
    hm=re.findall(p,msgs); print(f"  in messages: {len(hm)}")

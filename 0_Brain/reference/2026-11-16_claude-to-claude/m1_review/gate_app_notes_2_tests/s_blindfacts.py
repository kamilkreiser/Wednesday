import subprocess, sys, re
repo, H, N3 = sys.argv[1:4]
def git(*a): return subprocess.run(["git","-C",repo,*a],capture_output=True,check=True).stdout
d = git("diff","-U0",H,N3,"--","apps/desktop/src-tauri/tests").decode()
def scan(text):
    tests, rows = [], []
    ls = text.split("\n")
    for i,l in enumerate(ls):
        if re.match(r"^\+\s*fn \w+\(\) \{", l) and i and "#[test]" in ls[i-1]: tests.append(l[1:].strip())
        if re.match(r"^\+\s*\(w\.", l): rows.append(l[1:].strip())
    return tests, rows
t, r = scan(d)
print("tests added:", t); print("rows added:", len(r)); [print("  ",x) for x in r]
ct, cr = scan(d + "\n+#[test]\n+fn planted() {\n+        (w.run.join(\"planted\"), None),\n")
print("control (one planted test, one planted row):", len(ct)-len(t), len(cr)-len(r))
S="apps/desktop/src-tauri/src/"
wf=git("show",f"{N3}:{S}service/workfolder.rs"); ck=git("show",f"{N3}:{S}plugin/checks.rs"); sm=git("show",f"{N3}:{S}service/mod.rs")
def at(b,a,n):
    c=b.count(a); print(n,"count",c,"line", b[:b.find(a)].count(b"\n")+1 if c else None)
at(wf,b"    if checks::forbidden(work, env).is_err() || claude.iter().any(|c| inside(c)) {\n","BM1'/O1 anchor workfolder.rs")
at(ck,b"        if f.split('/').any(|n| n == \".claude\") {\n","O2 anchor checks.rs")
at(sm,b"""                            Probe::Up(s) => {
                                if !self.found(st, s) {
                                    return Ok(done.ended);
                                }
                                None
                            }
""","BM3'/O3 anchor mod.rs")

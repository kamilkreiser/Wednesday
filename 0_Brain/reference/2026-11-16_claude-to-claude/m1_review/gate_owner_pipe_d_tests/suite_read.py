import re, sys, subprocess, collections
L = open("/private/tmp/qop/suite.log", errors="replace").read()
for s in re.findall(r"^STEP .*", L, re.M): print(s)
for s in sorted(set(re.findall(r"^rustc .*|^TC .*|.*(?:Compiling|Checking) coagent-daemon.*", L, re.M))): print(s.strip())
run = re.findall(r"^\s+Running .*|^\s+Doc-tests .*", L, re.M); res = re.findall(r"^test result: (\w+)\. (\d+) passed; (\d+) failed; (\d+) ignored", L, re.M)
print("Running/Doc-tests lines", len(run), "result lines", len(res))
# split daemon/mcp by the step lines
d, m = L.split("STEP bins exit")[1].split("STEP daemon exit")[0], L.split("STEP daemon exit")[1].split("STEP mcp exit")[0]
for n, t in [("daemon", d), ("mcp", m)]:
    r = re.findall(r"^test result: (\w+)\. (\d+) passed; (\d+) failed; (\d+) ignored", t, re.M)
    print(n, "passed", sum(int(x[1]) for x in r), "failed", sum(int(x[2]) for x in r), "ignored", sum(int(x[3]) for x in r), "programs", len(r), "(sum over 'test result:' lines)")
repo = "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files"
D = subprocess.run(["git", "-C", repo, "diff", "-U0", "1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac", "8d69cc56b508396fa2e39b3051f38b84a50726ca"], capture_output=True, text=True).stdout
def added(t): return re.findall(r"^\+\s*#\[test\]\n\+\s*fn (\w+)", t, re.M)
assert added("+#[test]\n+fn a() {\n+    #[test]\n+    fn b() {") == ["a", "b"]
A = added(D); print("added tests", len(A))
for a in A:
    x = re.findall(rf"^test (?:\S*::)?{a} \.\.\. (.*)$", L, re.M); print("  ", a, x)
ls = L.split("\n")
print("panicked at:", sum("panicked at" in l for l in ls))
for i, l in enumerate(ls):
    if "panicked at" in l: print("  ", l[:150], "|", ls[i+1][:120])
print("warnings:", collections.Counter(l.strip()[:120] for l in ls if l.startswith("warning")))
print("FAILED:", [l for l in ls if "FAILED" in l][:10])

"""absolutes.py : the words never, every, only, always, nothing, all, no + noun in the added lines (docs, comments, messages)."""
import subprocess, re
repo = "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files"
H = "8d69cc56b508396fa2e39b3051f38b84a50726ca"; B = "1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac"
g = lambda *a: subprocess.run(["git", "-C", repo, *a], capture_output=True, text=True, check=True).stdout
W = re.compile(r"\b(never|every|only|always|nothing|all|no|none|nowhere)\b", re.I)
assert W.search("never x") and W.search("    it is Always so") and not W.search("nonce northing allow")
cur, n = None, 0
for l in g("diff", "-U0", B, H).split("\n"):
    if l.startswith("+++ b/"): cur = l[6:]; continue
    if l.startswith("@@"): ln = int(re.search(r"\+(\d+)", l).group(1)) - 1; continue
    if l.startswith("+") and cur:
        ln += 1; t = l[1:]
        if cur.endswith((".rs", ".sh")):
            m = re.search(r"(//|#).*", t)
            if not m: continue
            c = m.group(0)
        else: c = t
        if W.search(c): n += 1; print(f"{cur.split('/')[-1]}:{ln}: {','.join(x.lower() for x in W.findall(c))} | {c.strip()[:210]}")
for s in g("log", "--format=%H", f"{B}..{H}").split():
    for k, l in enumerate(g("log", "-1", "--format=%B", s).split("\n")):
        if W.search(l): n += 1; print(f"message {s[:7]}:{k+1}: {l[:200]}")
print("lines", n)

# QA-POLICY-B-R2: the phrases pinned by t25 property 11 (t25_owner_allow.rs:706-758), each counted in docs/POLICY.md at a tree
import re, sys
tree = sys.argv[1]
src = open(f"{tree}/crates/coagent-policy/tests/t25_owner_allow.rs", encoding="utf-8").read()
lines = src.split("\n")
start = next(i for i, l in enumerate(lines) if "Property 11" in l)
end = next(i for i in range(start, len(lines)) if "T25-DOCS" in lines[i])
block = "\n".join(lines[start:end])
# string literals inside the phrase array: plain "..." (with \" escapes) and r"..."/r#"..."#
lits = re.findall(r'r#"(.*?)"#|r"(.*?)"|"((?:[^"\\]|\\.)*)"', block, re.S)
ph = []
for a, b, c in lits:
    s = a or b or (bytes(c, "utf-8").decode("unicode_escape").encode("latin-1").decode("utf-8") if c else "")
    if s and "docs/POLICY.md" not in s and "../../" not in s:
        ph.append(s)
doc = open(f"{tree}/docs/POLICY.md", encoding="utf-8").read()
bad = 0
for p in ph:
    n = doc.count(p)
    if n != 1:
        bad += 1
        print("COUNT", n, repr(p[:80]))
print(f"{tree}: phrases {len(ph)}, not exactly once {bad}")

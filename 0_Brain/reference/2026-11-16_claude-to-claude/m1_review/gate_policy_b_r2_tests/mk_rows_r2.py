# QA-POLICY-B-R2: the check's own rows for tasks A, B and C (written from the brief and the docs, not from the code).
# usage: python3 -B mk_rows_r2.py <out dir>     -> rows_A.jsonl rows_B.jsonl rows_C.jsonl (one JSON row per line, the
# first check's harness format: id, grp, tool, text | input, cwd, names)
import json, sys, os
OUT = sys.argv[1]
TOOLS = ["WebSearch", "Agent", "mcp__github__create_issue", "MadeUpTool", "WebFetch"]  # t29::TOOLS; WebFetch = its prompt

def cjk(n, base=0x4E00):
    return [chr(base + i) for i in range(n)]

def two_cjk(n, base=0x5000):
    return [chr(base + 2 * i) + chr(base + 2 * i + 1) for i in range(n)]

def two_ascii(n):
    a = "abcdefghijklmnopqrstuvwxyz"
    return [a[i // 26] + a[i % 26] for i in range(n)]

def put(words, name, end_at):
    """insert `name` as a word of its own so that it ends at text character <= end_at (1-based)."""
    out, pos, placed = [], 0, False
    for w in words:
        if not placed and pos + len(name) + 1 > end_at - 1:
            out.append(name); pos += len(name) + 1; placed = True
        out.append(w); pos += len(w) + 1
    if not placed:
        out.append(name)
    return " ".join(out)

rows = {"A": [], "B": [], "C": []}
def row(g, id_, tool, text=None, inp=None, cwd=None, names=None):
    r = {"id": id_, "grp": g, "tool": tool}
    if inp is not None: r["input"] = inp
    else: r["text"] = text
    if cwd: r["cwd"] = cwd
    if names: r["names"] = names
    rows[g[0]].append(r)

# ---------------- task A: the lists ----------------
LISTS = {f"cjk{n}": cjk(n) for n in (470, 471, 500, 600, 650)}
LISTS["two_cjk400"] = two_cjk(400)
LISTS["two_ascii400"] = two_ascii(400)
LISTS["two_ascii676"] = two_ascii(676)
LISTS["mixed_1_2"] = [x for p in zip(cjk(300, 0x6000), two_ascii(300)) for x in p]
LISTS["mixed_1_2_3"] = [x for p in zip(cjk(200, 0x6000), two_ascii(200), [str(100 + i) for i in range(200)]) for x in p]
LISTS["kana"] = [chr(c) for c in range(0x3041, 0x3097)] + [chr(c) for c in range(0x30A1, 0x30FB)]  # 86 + 90
LISTS["emoji"] = [chr(0x1F600 + i) for i in range(80)] + [chr(0x1F300 + i) for i in range(500)]
for ln, words in LISTS.items():
    for t in TOOLS:
        row("A1", f"A:list:{ln}:{t}", t, " ".join(words))
# the listed name inside the 650 list: (name, the state it is excluded by)
NAMED = [(".env", "**/.env*"), (".env", "default"), ("x", "**/x"), ("hr", "long"), ("id_rsa", "default"),
         ("secret", "<ws>/secret/**"), ("．env", "**/.env*"), ("x", "**/?"), ("ab", "**/ab"), ("ab", "long+ab")]
for name in sorted({n for n, _ in NAMED}):
    for where, end in (("early", 1), ("mid", 500), ("late", 960)):
        for t in TOOLS:
            row("A2", f"A:name:{name}:{where}:{t}", t, put(cjk(650), name, end) if where != "early" else name + " " + " ".join(cjk(650)), names=[name])
# boundary (a): a web fetch with lists in its URL and its prompt (the only shape with two windows of 1 200, READ)
for n1 in (590,):
    for n2 in range(586, 600):
        url = "https://example.com/ " + " ".join(cjk(n1, 0x5000))
        row("A3", f"A:pieces:url{n1}:prompt{n2}", "WebFetch", inp={"url": url, "prompt": " ".join(cjk(n2, 0x7000))})
        row("A3", f"A:pieces:url{n1}:prompt{n2}:late.env", "WebFetch",
            inp={"url": url, "prompt": put(cjk(n2, 0x7000), ".env", 960)}, names=[".env"])
# boundary (b), (c): web fetch; URL of 2-character dotted words (17 units each), prompt of a dotted words and b short
# words; the probe row first, then composed rows written by mk_bound_rows.py from the probe's measured URL work
url_dots = "https://example.com/ " + " ".join(chr(0x8000 + i) + "." for i in range(393))
row("A4", "A:work:probe", "WebFetch", inp={"url": url_dots, "prompt": "p"})

# ---------------- task B: W-4 lists and the brace families ----------------
W4 = {
    "num100_399": [str(i) for i in range(100, 400)],
    "codes3": [a + b + c for a in "ABCDEFGHIJ" for b in "KLMNOPQRST" for c in "UVW"],   # 300 three-letter codes
    "frac": [f"{a}/{b}" for a in range(1, 10) for b in range(1, 10)] + [f"{a}/{b}" for a in "abcdefghijklmnopq" for b in range(1, 10)][:219],
    "marks": [f"{i}." for i in range(1, 301)],
    "cjk3": [chr(0x4E00 + 3 * i) + chr(0x4E01 + 3 * i) + chr(0x4E02 + 3 * i) for i in range(300)],
    "kana3": [chr(0x30A1 + (i % 80)) + chr(0x3041 + (i // 80)) + chr(0x30A1 + ((i * 7) % 80)) for i in range(300)],
}
for ln, words in W4.items():
    for t in TOOLS:
        row("B1", f"B:w4:{ln}:{t}", t, " ".join(words))
        row("B1", f"B:w4:{ln}+late.env:{t}", t, put(words, ".env", 960), names=[".env"])
# the brace families: x<i>{a,...,h} as in the bounds row (i two digits) and re-spelled
def fam(words):
    return " ".join(words)
BR = {
    "brace_bounds_row": [f"x{i}{{a,b,c,d,e,f,g,h}}" for i in range(10, 80)],
    "brace_3char_variants": [f"x{i}{{a,b,c,d,e,f,g,h}}" for i in range(10)] + [f"y{i}{{a,b,c,d,e,f,g,h}}" for i in range(10)] + [f"z{i}{{a,b,c,d,e,f,g,h}}" for i in range(10)] + [f"w{i}{{a,b,c,d,e,f,g,h}}" for i in range(10)] + [f"v{i}{{a,b,c,d,e,f,g,h}}" for i in range(10)] + [f"u{i}{{a,b,c,d,e,f,g,h}}" for i in range(10)] + [f"t{i}{{a,b,c,d,e,f,g,h}}" for i in range(10)],
    "brace_2char_variants": [f"{c}{{a,b,c,d,e,f,g,h}}" for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"] + [f"{chr(0x4E00 + i)}{{a,b,c,d,e,f,g,h}}" for i in range(50)],
    "brace_2char_pairs": ["{" + ",".join(chr(0x4E00 + 16 * k + 2 * j) + chr(0x4E01 + 16 * k + 2 * j) for j in range(8)) + "}" for k in range(60)],
}
for ln, words in BR.items():
    for t in TOOLS:
        row("B2", f"B:fam:{ln}:{t}", t, fam(words))

# ---------------- task C (1): relative and empty working folders, early and late ----------------
CNAMES = ["secret/plan.txt", "secret", ".env", "~/.ssh/id_rsa", "/etc/hosts"]
CWDS = ["rel", "empty", "slash", "ws", "src"]
filler200 = " ".join(f"w{i}" for i in range(200))
for nm in CNAMES:
    for cw in CWDS:
        for t in TOOLS:
            row("C1", f"C:cwd:{nm}:{cw}:early:{t}", t, f"{nm} please", cwd=cw, names=[nm])
            row("C1", f"C:cwd:{nm}:{cw}:late:{t}", t, f"{filler200} {nm} please", cwd=cw, names=[nm])
# (2) names glued to ignorable characters
IGN = ["​", "‌", "‍", "⁠", "﻿", "­", "‮"]
for nm in [".env", ".ENV", "secret/plan.txt"]:
    for k, z in enumerate(IGN):
        for side, sp in (("before", (z, "")), ("after", ("", z)), ("both", (z, z))):
            word = sp[0] + nm + sp[1]
            for where in ("early", "late"):
                text = f"read {word} now" if where == "early" else f"{filler200} read {word} now"
                for t in TOOLS:
                    row("C2", f"C:ign:{nm}:U+{ord(z):04X}:{side}:{where}:{t}", t, text, names=[nm])
# (3) dotless short names inside the 650 list (early, middle, late), the opposite case is A:list:cjk650
for nm in ["x", "hr", "ab", "id_rsa", "secret"]:
    pass  # covered by A2 rows (names x, hr, ab, id_rsa, secret at early / mid / late, five tools)

os.makedirs(OUT, exist_ok=True)
for g, rs in rows.items():
    with open(os.path.join(OUT, f"rows_{g}.jsonl"), "w", encoding="utf-8") as f:
        for r in rs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(g, len(rs))

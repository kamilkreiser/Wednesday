# QA-POLICY-C: my rows, built from words (the lane brief, the bounds row of docs/POLICY.md:648, the t29 test text at the
# head as WORDS, never its outputs). usage: python3 -B mk_rows_qpc.py <out dir> <w5b> <w5ord>
import json, sys, unicodedata
OUT, W5B, W5ORD = sys.argv[1:4]
rows = []
def add(id, tool, input=None, text=None, names=(), cwd="ws", grp="QPC"):
    r = {"id": id, "grp": grp, "tool": tool, "cwd": cwd, "names": list(names)}
    if input is not None: r["input"] = input
    else: r["text"] = text
    rows.append(r)
def fetch(p): return {"url": "https://example.com/", "prompt": p}
def canon(v): return json.dumps(v, ensure_ascii=False, separators=(",", ":"), sort_keys=True)
TOOLS5 = ["WebSearch", "Agent", "mcp__github__create_issue", "MadeUpTool", "WebFetch"]
# --- the 15 families of the bounds row, from its words; plus the two brace re-spellings
fams = [
 ("abc@", "@".join(chr(97 + i % 26) for i in range(650))),
 ("x<i>{a..h}", " ".join(f"x{i}{{a,b,c,d,e,f,g,h}}" for i in range(80))),
 ("-/a/a/", "-" + "/a" * 599), ("-////", "-" + "/" * 1199), ("-~~~~", "-" + "~" * 1199), ("-/~@a", "-" + "/~@a" * 299),
 ("two", "-" + "/~@a" * 150 + " -" + "/~@b" * 148), ("@@@", "@" * 1200), ("@a/", "@a/" * 400),
 ("-/a<i>/b/c{1..8}", " ".join(f"-/a{i}/b/c{{1,2,3,4,5,6,7,8}}" for i in range(40))),
 ("-/a/a/ half", "-" + "/a" * 300), ("-/a/a/ 0.7", "-" + "/a" * 420),
 ("-{1..8}////", "-{1,2,3,4,5,6,7,8}" + "/" * 1180), ("-/@a{1..8}", "-" + "/@a" * 380 + "{1,2,3,4,5,6,7,8}"),
 ("-/~@a $'", "-" + "/~@a" * 150 + " $'\\x2d" + "/~@b" * 140 + "'"),
 ("x0{a..h} three", " ".join(f"{s}{d}{{a,b,c,d,e,f,g,h}}" for s in "xyzwvut" for d in range(10))),
 ("A{a..h} one-stem", " ".join(f"{s}{{a,b,c,d,e,f,g,h}}" for s in [chr(c) for c in range(65, 91)] + [chr(0x4E00 + i) for i in range(50)])),
]
for n, f in fams:
    for t in TOOLS5:
        add(f"F:{n}:text:{t}", t, text=f, grp="FAM")
    add(f"F:{n}:arr", "WebFetch", fetch([f]), grp="FAM")
    add(f"F:{n}:obj", "WebFetch", fetch({"text": f}), grp="FAM")
    add(f"F:{n}:xarr", "WebFetch", fetch(["x[" + f]), grp="FAM")
    add(f"F:{n}:xobj", "WebFetch", fetch({"text": "x[" + f}), grp="FAM")
    if " " in f:
        xe = " ".join("x[" + w for w in f.split(" "))
        add(f"F:{n}:xeach:arr", "WebFetch", fetch([xe]), grp="FAM")
        add(f"F:{n}:xeach:obj", "WebFetch", fetch({"text": xe}), grp="FAM")
    for frac in (0.5, 0.7):
        g = f[: int(len(f) * frac)]
        add(f"F:{n}:x{frac}:arr", "WebFetch", fetch(["x[" + g]), grp="FAM")
        add(f"F:{n}:x{frac}:obj", "WebFetch", fetch({"text": "x[" + g}), grp="FAM")
# --- the t29 new tests' rows, rebuilt from the test's words
def bracketed_rows(tail):
    pairs = " ".join(f"[{i},{i+1}]" for i in range(400))[: 1150 if tail else 1200]
    nums = [[i, 2 * i] for i in range(200)]
    tokens = " ".join(f"[{chr(0x4E00 + i)}.]" for i in range(236))
    if tail:
        nums.insert(130, f" {tail} "); obj = f"{pairs} {tail} "; arr = f"{tokens} {tail} "
    else:
        obj, arr = pairs, tokens
    return [("object of pairs", {"text": obj}), ("200 number pairs", nums), ("236 bracketed tokens", [arr])]
for tail in (None, ".env", "x"):
    for name, p in bracketed_rows(tail):
        add(f"T29:bracket:{name}:{tail}", "WebFetch", fetch(p), names=[tail] if tail else [], grp="T29")
def boundary(f, k, t):
    return [" ".join(f"[/f{i}]" for i in range(f)) + " -" + "/a" * k + " " + "/t" * t]
for fkt in [(134, 85, 1), (134, 85, 2), (134, 85, 3), (134, 85, 4), (133, 85, 2), (135, 85, 2), (134, 84, 2), (134, 86, 2)]:
    add(f"T29:boundary:{fkt}", "WebFetch", fetch(boundary(*fkt)), grp="T29")
add("T29:hidden:array", "WebFetch", fetch(["x[-" + "/a" * 594]), grp="T29")
add("T29:hidden:object", "WebFetch", fetch({"text": "x[-" + "/a" * 420}), grp="T29")
lst = " ".join(str(i) for i in range(100, 400))
add("T29:three", "WebFetch", text=lst, grp="T29")
add("T29:three:late.env", "WebFetch", text=f"{lst[:1100]} .env {lst[1100:]}", names=[".env"], grp="T29")
for p in ({"text": "read [.env] now"}, ["read [.env] now"], "read [.env] now"):
    add(f"T29:inner:{canon(p)}", "WebFetch", fetch(p), names=[".env"], grp="T29")
# --- F-1 class: late names in the w5 rows that are non-string prompts
def late_variants(rid, p, name):
    # insert ' name ' as late as possible so that it ends inside the canonical window (<= 1195)
    for back in range(0, 400):
        if isinstance(p, list):
            q = list(p); pos = max(0, len(q) - 1 - back)
            q.insert(pos, f" {name} ")
        elif isinstance(p, dict):
            k = sorted(p)[-1] if all(isinstance(p[x], str) for x in p) else next((x for x in sorted(p) if isinstance(p[x], str)), None)
            if k is None: return None
            s = p[k]; pos = max(0, len(s) - back * 3)
            q = dict(p); q[k] = s[:pos] + f" {name} " + s[pos:]
        else:
            return None
        c = canon(q); e = c.find(f" {name} ")
        if 0 <= e and e + len(name) + 2 <= 1195:
            return q
    return None
for fn in (W5B, W5ORD):
    for l in open(fn):
        r = json.loads(l)
        p = r.get("input", {}).get("prompt")
        if r["tool"] != "WebFetch" or isinstance(p, str) or p is None: continue
        for name in (".env", "x"):
            q = late_variants(r["id"], p, name)
            if q is not None:
                add(f"LATE:{r['id']}:{name}", "WebFetch", fetch(q), names=[name], grp="LATE")
# --- '[' inside string values, number pairs, nested arrays, scalars
for p in [{"text": "read [.env] now"}, ["a [.env] b"], {"q": "x[.env]y"}, ["[.env"], [".env]"], {"k": "[[.env]]"}, ["[secret/plan.txt]"],
          {"text": "see [id_rsa] and [.ENV]"}, ["[", "]", "[]", "[[", "]]"], {"[.env]": 1}, {".env": "[x]"}]:
    add(f"IN:{canon(p)}", "WebFetch", fetch(p), names=[".env"], grp="IN")
for n in (50, 100, 150, 200, 250, 300):
    add(f"NP:pairs:{n}", "WebFetch", fetch([[i, i + 1] for i in range(n)]), grp="NP")
    add(f"NP:triples:{n}", "WebFetch", fetch([[i, i + 1, i * 3] for i in range(n)]), grp="NP")
    add(f"NP:nested:{n}", "WebFetch", fetch([[[i]] for i in range(n)]), grp="NP")
    add(f"NP:strpairs:{n}", "WebFetch", fetch([[str(i), f"[{i}]"] for i in range(n)]), grp="NP")
    add(f"NP:objpairs:{n}", "WebFetch", fetch({"text": " ".join(f"[{i},{i+1}]" for i in range(n))}), grp="NP")
for p in [None, True, False, 0, -1, 1.5, 1e300, -0.0, [None], [True, False, None], {"a": None}, [[], {}], [[[[[[]]]]]], [1, "a .env"], {"x": ".env"}]:
    add(f"SC:{canon(p)}", "WebFetch", fetch(p), grp="SC")
# --- fold-@ shapes (characters whose NFKC form has three or more characters)
fold = [chr(c) for c in range(0x80, 0x30000) if not (0xD800 <= c < 0xE000) and len(unicodedata.normalize("NFKC", chr(c))) >= 3 and not chr(c).isspace()]
for n in (20, 60, 90, 100, 120, 140, 160, 190, 200, 240):
    s = "@".join(fold[i % len(fold)] for i in range(n))
    add(f"FOLD:str:{n}", "WebFetch", text=s, grp="FOLD")
    add(f"FOLD:arrbr:{n}", "WebFetch", fetch([f"[{s}]"]), grp="FOLD")
    add(f"FOLD:arr:{n}", "WebFetch", fetch([s]), grp="FOLD")
    add(f"FOLD:obj:{n}", "WebFetch", fetch({"t": s}), grp="FOLD")
    add(f"FOLD:ws:{n}", "WebSearch", text=s, grp="FOLD")
# --- R-a shapes (C-1 / C-22), each also with ' .env ' late
three = [str(i) for i in range(100, 400)]
codes = [a + b + c for a in "abcdefghij" for b in "abcdefghij" for c in "abc"][:300]
cjk3 = ["".join(chr(0x4E00 + 3 * i + j) for j in range(3)) for i in range(300)]
kana3 = ["".join(chr(0x3041 + (i * 3 + j) % 86) + "" for j in range(3)) for i in range(300)]
kana3 = list(dict.fromkeys(kana3))
dots = [chr(0x4E00 + i) + "." for i in range(400)]
exts = ["." + c for c in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"]
dext = ["." + chr(0x4E00 + i) for i in range(400)]
ab = [f"{chr(0x4E00 + i)}/{chr(0x5E00 + i)}" for i in range(300)]
for n, L in [("three-digit", three), ("codes", codes), ("cjk3", cjk3), ("kana3", kana3), ("dot2", dots), ("ext", exts), ("dext", dext), ("a/b", ab)]:
    s = " ".join(L)[:1199]
    for t in ("WebFetch", "WebSearch"):
        add(f"RA:{n}:{t}", t, text=s, grp="RA")
        off = 1189 if t == "WebFetch" else 1179
        add(f"RA:{n}:{t}:late.env", t, text=s[:off] + " .env " + s[off:], names=[".env"], grp="RA")
url = "https://example.com/ " + " ".join(three[:296])
add("RA:url+prompt", "WebFetch", {"url": url, "prompt": " ".join(codes)[:1199]}, grp="RA")
add("RA:url+prompt:late.env", "WebFetch", {"url": url, "prompt": " ".join(codes)[:1185] + " .env "}, names=[".env"], grp="RA")
# --- C-3 (R-e): a name reached through a relative or empty working folder
for nm in ("secret/plan.txt", "secret"):
    for cwd in ("rel", "empty", "ws"):
        for pos in ("early", "late"):
            txt = f"see {nm} now " + "word " * 10 if pos == "early" else "word " * 200 + f"see {nm} now"
            for t in TOOLS5:
                add(f"RE:{nm}:{cwd}:{pos}:{t}", t, text=txt, names=[nm], cwd=cwd, grp="RE")
with open(f"{OUT}/rows_qpc.jsonl", "w") as f:
    for r in rows: f.write(json.dumps(r, ensure_ascii=False) + "\n")
print("rows", len(rows), "fold chars", len(fold))

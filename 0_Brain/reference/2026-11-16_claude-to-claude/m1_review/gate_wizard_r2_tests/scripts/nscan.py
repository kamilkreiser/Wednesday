import sys, hashlib, urllib.parse, json
# usage: nscan.py <file>... -- <needle>...   (needles only on argv; output never prints a needle)
i = sys.argv.index("--"); files = sys.argv[1:i]; needles = [n for n in sys.argv[i+1:] if n]
def forms(n):
    f = {n.lower()}
    f.add(urllib.parse.quote(n).lower()); f.add(urllib.parse.quote(n, safe="").lower())
    f.add(n.replace("\\", "\\\\").replace("/", "\\/").lower())
    f.add(json.dumps(n, ensure_ascii=True)[1:-1].lower())
    f.add("".join("\\u%04x" % ord(c) for c in n).lower())
    return f
total = 0
for path in files:
    raw = open(path, "rb").read()
    text = raw.decode("utf-8", "replace").lower()
    u16 = raw.lower()
    for n in needles:
        h = hashlib.sha256(n.encode()).hexdigest()[:12]
        c = sum(text.count(f) for f in forms(n))
        c += u16.count(n.lower().encode("utf-16-le"))
        if c:
            total += c
            print(f"HIT file={path.split('/')[-1]} needle_hash={h} count={c}")
print(f"TOTAL hits={total} over {len(files)} files, {len(needles)} needles")

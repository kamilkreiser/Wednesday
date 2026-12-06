"""(G) byte scan. usage: names.py <root-of-files> <list-file-of-relpaths> <commit-msg-file> -- needle...
Needles come only from argv; output names a needle by its index, never its text."""
import sys, os, urllib.parse, re
i = sys.argv.index("--")
root, listf, msgf = sys.argv[1:4]
needles = [n for n in sys.argv[i + 1:] if n]
SHORT = 3

def forms(n):
    out = {n, n.lower(), n.upper(), urllib.parse.quote(n), n.replace("\\", "\\\\"),
           "".join("\\u%04x" % ord(c) for c in n)}
    return out

def scan_bytes(data, label, hits):
    low = data.lower()
    for k, n in enumerate(needles):
        short = len(n) <= SHORT
        for f in forms(n):
            for enc in ("utf-8", "utf-16-le"):
                b = f.encode(enc)
                if short:
                    # short needles: exact case, as a whole path component or word
                    pat = re.compile(rb"(?<![A-Za-z0-9])" + re.escape(f.encode("utf-8")) + rb"(?![A-Za-z0-9])") if enc == "utf-8" else None
                    if pat and pat.search(data):
                        hits.append((label, k, "short-exact", enc))
                    elif enc == "utf-16-le" and b in data:
                        hits.append((label, k, "short-exact", enc))
                else:
                    if b.lower() in low:
                        hits.append((label, k, f[:0] + "form", enc))
    # card ids
    if re.search(rb"general-c2c-[a-z0-9-]+-\d{4}", data, re.I):
        hits.append((label, -1, "card-id", "utf-8"))

hits = []
files = [l.rstrip("\n") for l in open(listf, encoding="utf-8") if l.strip()]
for rel in files:
    scan_bytes(open(os.path.join(root, rel), "rb").read(), rel, hits)
scan_bytes(open(msgf, "rb").read(), "<commit messages>", hits)
seen = sorted(set(hits))
print("files scanned:", len(files), "+ commit messages; needles:", len(needles), "; hits:", len(seen))
for h in seen:
    print("HIT", h)

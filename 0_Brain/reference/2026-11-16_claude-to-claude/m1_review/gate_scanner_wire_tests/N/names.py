"""(N) needle scan. Needles come ONLY from argv (never written to a file); output is a count and a
12-hex sha256 prefix per needle, never the needle. usage:
python3 -B -I names.py <added_lines_file> <base_lines_file> <msgs_file> <plant_file> <plant_bin> -- needle...
Each needle is matched in letter-case-insensitive form, plain, backslash-escaped (space and ! ), URL-encoded,
and as a slug (lower case, runs of non-alphanumerics -> '-' and '_' and '')."""
import sys, re, hashlib, urllib.parse
i = sys.argv.index("--")
files = sys.argv[1:i]; needles = [n for n in sys.argv[i + 1:] if n]
added, base, msgs, plant, plantbin = files
def forms(n):
    f = {n, n.replace(" ", "\\ ").replace("!", "\\!"), urllib.parse.quote(n), urllib.parse.quote(n, safe=""),
         n.replace(" ", "%20"), n.replace("!", "%21")}
    slug = re.sub(r"[^a-z0-9]+", "-", n.lower()).strip("-")
    if slug:
        f |= {slug, slug.replace("-", "_"), slug.replace("-", "")}
    return {x.lower() for x in f if len(x) >= 3}
def h(n): return hashlib.sha256(n.encode()).hexdigest()[:12]
base_lines = set(open(base, "rb").read().decode("utf-8", "replace").split("\n"))
def scan_text(name, text, lines_mode=True):
    hits = {}
    units = text.split("\n") if lines_mode else [text]
    for ln in units:
        low = ln.lower()
        for n in needles:
            if any(f in low for f in forms(n)):
                key = h(n); old = ln in base_lines
                hits.setdefault(key, [0, 0])[1 if old else 0] += 1
    tot_new = sum(v[0] for v in hits.values()); tot_old = sum(v[1] for v in hits.values())
    print("%s: %d units scanned; hits on NEW lines %d, on lines byte-identical to a D line %d" % (name, len(units), tot_new, tot_old))
    for k, v in sorted(hits.items()):
        print("   needle %s: new %d, base-identical %d" % (k, v[0], v[1]))
    return tot_new
a = open(added, "rb").read().decode("utf-8", "replace")
n_added = scan_text("added lines of git diff D H", a)
scan_text("commit messages D..H", open(msgs, "rb").read().decode("utf-8", "replace"))
p = scan_text("CONTROL planted text copy", open(plant, "rb").read().decode("utf-8", "replace"))
b = open(plantbin, "rb").read()
bl = b.decode("latin-1").lower()
pb = sum(1 for n in needles if any(f in bl for f in forms(n)))
print("CONTROL planted binary: needles found %d" % pb)
# id shapes
ids = {"toolu": r"toolu_[A-Za-z0-9]+", "uuid": r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}", "hex32": r"\b[0-9a-fA-F]{32,}\b"}
for k, rx in ids.items():
    m = [ln for ln in a.split("\n") if re.search(rx, ln)]
    print("id shape %s in added lines: %d %s" % (k, len(m), [hashlib.sha256(x.encode()).hexdigest()[:12] for x in m]))

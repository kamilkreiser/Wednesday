#!/usr/bin/env python3
"""(G) byte scan, outside the repository. Words come ONLY from the command line (never a file).
usage: python3 -I -B scan.py <gho> <base> <head> <commits csv> <extra file:path ...> -- <word> ...
Scans, as bytes, every file the branch changes (whole, at <head>) and the commit messages of <commits>,
plus the extra (planted control) files. For each word: plain, URL-encoded, backslash-escaped, slug, any case.
Plus patterns: toolu_ ids, UUIDs, 32-hex. A hit on a line byte-identical to a line of the base file is
listed as OLD (not graded)."""
import re, subprocess, sys, urllib.parse

a = sys.argv[1:]
sep = a.index("--")
gho, base, head, commits = a[0], a[1], a[2], a[3].split(",")
extras = a[4:sep]
words = a[sep + 1:]


def git(*x):
    return subprocess.run(["git", "--no-optional-locks", "-C", gho, *x], capture_output=True).stdout


variants = set()
for w in words:
    for v in {w, urllib.parse.quote(w), urllib.parse.quote(w, safe=""), urllib.parse.quote_plus(w),
              re.sub(r"([ !\\$&'()*;<>?`{|}\[\]#~\"])", r"\\\1", w), re.sub(r"[^a-z0-9]+", "-", w.lower()).strip("-"),
              w.replace(" ", "_"), w.replace("/", "\\/")}:
        if v:
            variants.add(v.encode())
pats = [(v, re.compile(re.escape(v), re.I)) for v in sorted(variants)]
pats += [(b"<toolu_ id>", re.compile(rb"toolu_[A-Za-z0-9]{8,}")),
         (b"<uuid>", re.compile(rb"\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\b")),
         (b"<32-hex>", re.compile(rb"(?<![0-9a-fA-F])[0-9a-fA-F]{32}(?![0-9a-fA-F])"))]

items = []
for f in git("diff", "--name-only", base, head).decode().split():
    items.append((f, git("show", f"{head}:{f}"), set(git("show", f"{base}:{f}").split(b"\n"))))
for c in commits:
    items.append((f"commit message {c}", git("show", "-s", "--format=%B", c), set()))
for e in extras:
    items.append((e, open(e, "rb").read(), set()))
hits_new, hits_old = [], []
for name, data, baselines in items:
    for n, line in enumerate(data.split(b"\n"), 1):
        for v, p in pats:
            for m in p.finditer(line):
                rec = (name, n, v.decode(errors="replace")[:40], line[max(0, m.start() - 30):m.end() + 30].decode(errors="replace"))
                (hits_old if line in baselines else hits_new).append(rec)
print(f"scanned {len(items)} items ({len(words)} words, {len(variants)} spellings, 3 patterns)")
print(f"hits on NEW lines (or commit messages / controls): {len(hits_new)}")
for h in hits_new:
    print("  NEW", h[0], h[1], repr(h[2]), "…" + h[3] + "…")
print(f"hits on lines byte-identical to a base line (listed, not graded): {len(hits_old)}")
from collections import Counter
for (f, v), k in Counter((h[0], h[2]) for h in hits_old).most_common():
    print("  OLD", f, repr(v), k)

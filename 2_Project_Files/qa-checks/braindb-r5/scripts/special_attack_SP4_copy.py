#!/usr/bin/env python3
"""special_attack.py <work dir> <socket dir> [drive dir] - shapes that need their own tree or a moving target.
SP1 two files whose names are equal once format characters are removed; SP2/SP3 names differing only in
normalisation or case (on the scratch volume and, when <drive dir> is given, on the drive volume);
SP4 the rules index edited DURING rebuilds; SP5 a lesson renamed between listing and open; SP6 a lesson that
grows while it is read; SP8 a 300 MB sparse lesson."""
import os, sys, time, unicodedata, threading, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *   # ADAPTED COPY (fourth checker): only the SP4 section of the third checker's special_attack.py is kept; SP1 to SP3, SP5, SP6 (the unbounded writer) and SP8 are CUT OUT; qlib -> rlib

work, sock = sys.argv[1], sys.argv[2]
drive = sys.argv[3] if len(sys.argv) > 3 else None
pgd = os.path.join(work, "pg")
P = lambda s: print(s, flush=True)


def les(root, name, tok, front=FM, body=""):
    w(root, L + name, front + "\n# Lesson\n\nThe word is %s here.\n%s" % (tok, body))


def build(root, rows):
    w(root, L + "_rules_index.tsv", "# header\n" + "\n".join(rows) + "\n")


def rebuild(root, label):
    rc, out = tool(["rebuild"], root, pgd, sock)
    open(os.path.join(work, label + ".rebuild.out"), "w").write(out)
    d = None
    if rc == 0:
        d, err = dump(sock)
    return rc, out, d or ""


def last(out):
    return out.strip().split("\n")[-1][:260]


# ---------------------------------------------------------------- SP4
P("== SP4. the rules index edited DURING rebuilds")
P("   states: A = (lesson text qzflipOWN, row scoped all), B = (lesson text qzflipOTHER, row scoped tuesday).")
P("   the writer goes A->B row first then text, B->A text first then row: at EVERY instant on disk, text OTHER implies row tuesday.")
root = os.path.join(work, "sp4"); rows = base_tree(root)
Z = "2027-01-02_q-flip.md"
for i in range(300):
    n = "2027-06-%02d_q-fill-%03d.md" % (i % 28 + 1, i); les(root, n, "qzfill%03d" % i); rows.append(row(n))
zpath = os.path.join(root, L + Z); ipath = os.path.join(root, L + "_rules_index.tsv")
TXT = lambda t: FM + "\n# Flip\n\nThe word is %s here.\n" % t
IDX = lambda seats: "# header\n" + "\n".join(rows + [row(Z, seats, rule="When testing: qzfliprule%s do it." % seats)]) + "\n"


def put(path, text):
    tmp = os.path.join(work, "sp4.tmp")
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.replace(tmp, path)


put(zpath, TXT("qzflipOWN")); put(ipath, IDX("all"))
stop = threading.Event(); flips = [0]


def writer():
    while not stop.is_set():
        put(ipath, IDX("tuesday")); put(zpath, TXT("qzflipOTHER")); time.sleep(0.003)
        put(zpath, TXT("qzflipOWN")); put(ipath, IDX("all")); time.sleep(0.003)
        flips[0] += 1


th = threading.Thread(target=writer); th.start()
own = other = neither = fail = torn_rule = 0
N4 = 40
for i in range(N4):
    rc, out, d = rebuild(root, "sp4")
    if rc != 0:
        fail += 1; continue
    o, x = d.count("qzflipOWN"), d.count("qzflipOTHER")
    if x:
        other += 1
        open(os.path.join(work, "sp4.leak-%d.rebuild.out" % i), "w").write(out)
    elif o:
        own += 1
    else:
        neither += 1
    if "qzfliprule" in d and not o and not x:
        torn_rule += 1
stop.set(); th.join()
P("  %d rebuilds while the pair flipped %d times: indexed with OWN text %d, left out %d, rebuild failed %d, **indexed with OTHER text %d**" % (N4, flips[0], own, neither, fail, other))
P("  (control: the instrument saw both states: own %d > 0 and left out %d > 0)" % (own, neither))


rcs, so = tool(["stop"], root, pgd, sock); P("stop rc %d: %s" % (rcs, so.strip().split("\n")[-1][-80:]))

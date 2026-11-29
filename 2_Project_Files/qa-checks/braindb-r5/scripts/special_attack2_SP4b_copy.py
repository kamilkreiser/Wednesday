#!/usr/bin/env python3
"""special_attack2.py <work dir> <socket dir> - SP4b (the aftermath of one torn rebuild), SP6 bounded, SP8."""
import os, sys, time, threading
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *   # ADAPTED COPY (fourth checker): only the SP4b section of the third checker's special_attack2.py is kept; its SP6 and SP8 sections are CUT OUT; qlib -> rlib

work, sock = sys.argv[1], sys.argv[2]
pgd = os.path.join(work, "pg")
P = lambda s: print(s, flush=True)


def les(root, name, tok):
    w(root, L + name, FM + "\n# Lesson\n\nThe word is %s here.\n" % tok)


P("== SP4b. one torn rebuild, then what search, check and doctor say (the writer is stopped in state A: own text, row all)")
root = os.path.join(work, "sp4b"); rows = base_tree(root)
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
stop = threading.Event()


def writer():
    while not stop.is_set():
        put(ipath, IDX("tuesday")); put(zpath, TXT("qzflipOTHER")); time.sleep(0.003)   # A -> B: row first, then text
        put(zpath, TXT("qzflipOWN")); put(ipath, IDX("all")); time.sleep(0.003)          # B -> A: text first, then row


th = threading.Thread(target=writer); th.start()
got = None
for i in range(80):
    rc, out = tool(["rebuild"], root, pgd, sock)
    d, err = dump(sock)
    if rc == 0 and d and "qzflipOTHER" in d:
        got = i; break
stop.set(); th.join()
P("  disk now: lesson text holds %s; index row seats = %s" % ("qzflipOWN" if "qzflipOWN" in open(zpath).read() else "qzflipOTHER",
                                                                [l.split("\t")[2] for l in open(ipath).read().split("\n") if l.startswith(Z)]))
if got is None:
    P("  no torn rebuild in 80 tries (INSTRUMENT: nothing shown this run)")
else:
    P("  rebuild number %d returned rc 0 with the OTHER text indexed; its last line: %s" % (got + 1, out.strip().split("\n")[-1]))
    P("  the report names the lesson as left out: %s" % (Z in out))
    rc, so = tool(["search", "qzflipOTHER"], root, pgd, sock)
    P("  search qzflipOTHER rc %d:\n%s" % (rc, "\n".join("      " + l for l in so.strip().split("\n")[:6])))
    rc, ao = tool(["at", "drive"], root, pgd, sock)
    P("  at drive: rule line for the lesson present %d (which seats word it carries: %s)" % (ao.count("qzfliprule"), "all" if "qzfliprulall" in ao.replace("rule", "rul") else "?"))
    rc, co = tool(["check"], root, pgd, sock)
    P("  check rc %d: %s" % (rc, " / ".join(co.strip().split("\n")[:2])[:300]))
    rc, do = tool(["doctor"], root, pgd, sock)
    P("  doctor rc %d: %s" % (rc, do.strip()[:160]))
    rc, uo = tool(["up"], root, pgd, sock)
    d, err = dump(sock)
    P("  after `up` (which rebuilds because check is red): rc %d, OTHER text in the index %d, OWN text %d" % (rc, d.count("qzflipOTHER"), d.count("qzflipOWN")))


rc, so = tool(["stop"], root, pgd, sock); P("stop rc %d: %s" % (rc, so.strip().split("\n")[-1][-80:]))

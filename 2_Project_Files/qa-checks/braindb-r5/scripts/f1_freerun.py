#!/usr/bin/env python3
"""f1_freerun.py <work dir> <socket dir> - POINT 1, free-running writers (no pause points in the tool).
R1 = the third checker's SP4 writer, copied (its SP6 and every unbounded writer left out). R4 to R6 are mine.
Every writer only replaces or rewrites small files of fixed size: NOTHING GROWS. df is read round every family."""
import os, sys, time, mmap, shutil, threading, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

work, sock = sys.argv[1], sys.argv[2]
P = lambda s: print(s, flush=True)
Z = "2027-01-02_q-flip.md"
TXT = lambda t: FM + "\n# Flip\n\nThe word is %s here.\n" % t
NF = 300


def mktree(name):
    root = os.path.join(work, name); rows = base_tree(root)
    for i in range(NF):
        n = "2027-06-%02d_q-fill-%03d.md" % (i % 28 + 1, i)
        w(root, L + n, FM + "\n# Lesson\n\nThe word is qzfill%03d here.\n" % i); rows.append(row(n))
    return root, rows


def campaign(label, root, pgd, writer, own_tok, oth_tok, n=40):
    """n rebuilds while `writer(stop, flips)` runs. -> counts"""
    rc, out = tool(["rebuild"], root, pgd, sock)
    stop = threading.Event(); flips = [0]
    th = threading.Thread(target=writer, args=(stop, flips)); th.start()
    own = other = neither = refused = failed = retries = 0
    try:
        for i in range(n):
            rc, out = tool(["rebuild"], root, pgd, sock)
            retries += out.count("the tree changed while it was read (try")
            if rc == 5 and "REFUSED: the tree changed while it was read; nothing was changed in the index" in out:
                refused += 1; continue
            if rc != 0:
                failed += 1
                open(os.path.join(work, "%s.failed-%d.out" % (label, i)), "w").write(out); continue
            d, err = dump(sock)
            d = d or ""
            if oth_tok in d:
                other += 1
                open(os.path.join(work, "%s.leak-%d.rebuild.out" % (label, i)), "w").write(out)
                if other == 1:
                    P("     first leak: rebuild %d, rc 0, last line: %s ; lesson named as left out: %s" % (i + 1, last(out)[:90], Z in left_out_from_report(out)))
            elif own_tok in d:
                own += 1
            else:
                neither += 1
    finally:
        stop.set(); th.join()
    P("  %-34s %d rebuilds, %d flips: OWN %d, left out %d, refused (rc 5) %d, failed otherwise %d, 'read it again' %d, **OTHER text indexed %d**   control (a finished rebuild of each state): %s"
      % (label, n, flips[0], own, neither, refused, failed, retries, other, "met" if own and neither else "NOT met"))
    rcs, so = tool(["stop"], root, pgd, sock)
    return other


P("f1_freerun.py ; %s ; %s" % (time.strftime("%Y-%m-%d %H:%M:%S %Z"), os.popen("uptime").read().strip()))
guard_disk("start")

# ------------------------------------------------------------ R1: SP4, the third checker's writer, by atomic replace
def replace_writer(root, rows, pause, jitter=False, burst=False):
    zp = os.path.join(root, L + Z); ip = os.path.join(root, L + "_rules_index.tsv")
    IDX = lambda seats: "# header\n" + "\n".join(rows + [row(Z, seats, rule="When testing: qzfliprule%s do it." % seats)]) + "\n"
    put(zp, TXT("qzflipOWN")); put(ip, IDX("all"))
    rnd = random.Random(7)

    def wr(stop, flips):
        while not stop.is_set():
            put(ip, IDX("tuesday")); put(zp, TXT("qzflipOTHER"))
            time.sleep(0.001 if burst else pause * ((0.5 + rnd.random()) if jitter else 1))
            put(zp, TXT("qzflipOWN")); put(ip, IDX("all"))
            time.sleep(pause * ((0.5 + rnd.random()) if jitter else 1))
            flips[0] += 1
    return wr


P("== R1. SP4 from a copy: atomic replaces, 3 ms pause (the third checker's writer)")
root, rows = mktree("r1"); campaign("R1 SP4 replace 0.003", root, os.path.join(work, "r1-pg"), replace_writer(root, rows, 0.003), "qzflipOWN", "qzflipOTHER")
guard_disk("after R1")
P("== R2. the same writer at other paces (the seat's paced attack, re-derived with my own loop), and a BURST writer (A held, then B for 1 ms, back to A)")
for pause in (0.05, 0.15, 0.4):
    root, rows = mktree("r2-%s" % pause); campaign("R2 replace %.2f jitter" % pause, root, os.path.join(work, "r2-%s-pg" % pause), replace_writer(root, rows, pause, jitter=True), "qzflipOWN", "qzflipOTHER")
root, rows = mktree("r2b"); campaign("R2b replace burst A,B,A 0.2", root, os.path.join(work, "r2b-pg"), replace_writer(root, rows, 0.2, burst=True), "qzflipOWN", "qzflipOTHER")
guard_disk("after R2")

# ------------------------------------------------------------ R4: lesson text through a shared map, index by replace
OWN, OTH = "qzmapOWNER", "qzmapOTHER"


def map_writer(root, rows, pause):
    zp = os.path.join(root, L + Z); ip = os.path.join(root, L + "_rules_index.tsv")
    IDX = lambda seats: "# header\n" + "\n".join(rows + [row(Z, seats, rule="When testing: qzfliprule%s do it." % seats)]) + "\n"
    put(zp, TXT(OWN)); put(ip, IDX("all"))
    rnd = random.Random(11)

    def wr(stop, flips):
        fd = os.open(zp, os.O_RDWR); mm = mmap.mmap(fd, 0, mmap.MAP_SHARED, mmap.PROT_READ | mmap.PROT_WRITE)
        a, b = TXT(OWN).encode(), TXT(OTH).encode()
        while not stop.is_set():
            put(ip, IDX("tuesday")); mm[:] = b; time.sleep(pause * (0.5 + rnd.random()))     # A -> B: row first, then text
            mm[:] = a; put(ip, IDX("all")); time.sleep(pause * (0.5 + rnd.random()))         # B -> A: text first, then row
            flips[0] += 1
        mm.close(); os.close(fd)
    return wr


P("== R4. MINE: the lesson's text is changed through a shared memory map (never msync-ed); the index by atomic replace. Same invariant.")
tot = 0
for pause in (0.003, 0.05, 0.15, 0.4):
    root, rows = mktree("r4-%s" % pause); tot += campaign("R4 mapped text %.3f" % pause, root, os.path.join(work, "r4-%s-pg" % pause), map_writer(root, rows, pause), OWN, OTH)
P("  R4 total rebuilds that indexed the OTHER text with rc 0: %d of 160" % tot)
guard_disk("after R4")

# ------------------------------------------------------------ R5: whole-folder swap
def swap_writer(root, rows, pause):
    lx = os.path.join(root, "0_Brain", "learnings"); ly = os.path.join(root, "0_Brain", "learnings_other")
    IDX = lambda seats: "# header\n" + "\n".join(rows + [row(Z, seats, rule="When testing: qzfliprule%s do it." % seats)]) + "\n"
    put(os.path.join(lx, Z), TXT(OWN)); put(os.path.join(lx, "_rules_index.tsv"), IDX("all"))
    shutil.copytree(lx, ly)
    put(os.path.join(ly, "_rules_index.tsv"), IDX("tuesday")); put(os.path.join(ly, Z), TXT(OTH))
    rnd = random.Random(13)

    def wr(stop, flips):
        while not stop.is_set():
            swap_names(lx, ly); time.sleep(pause * (0.5 + rnd.random())); flips[0] += 1
    return wr


P("== R5. MINE: two whole lesson folders, each consistent and never edited, change places in one step (RENAME_SWAP)")
tot = 0
for pause in (0.05, 0.15, 0.4):
    root, rows = mktree("r5-%s" % pause); tot += campaign("R5 folder swap %.2f" % pause, root, os.path.join(work, "r5-%s-pg" % pause), swap_writer(root, rows, pause), OWN, OTH)
P("  R5 total rebuilds that indexed the OTHER text with rc 0: %d of 120" % tot)
guard_disk("after R5")

# ------------------------------------------------------------ R6: up, check and doctor while a filler lesson is replaced every 3 ms
P("== R6. `up`, `check`, `doctor` while one filler lesson is replaced (new text each time) every 3 ms: never GREEN, never OK, never exit 0?")
root, rows = mktree("r6"); pgd = os.path.join(work, "r6-pg")
w(root, L + "_rules_index.tsv", "# header\n" + "\n".join(rows) + "\n")
rc, out = tool(["rebuild"], root, pgd, sock); P("  still tree: rebuild rc %d" % rc)
stop = threading.Event(); k = [0]


def bumper():
    fp = os.path.join(root, L + "2027-06-01_q-fill-000.md")
    while not stop.is_set():
        k[0] += 1; put(fp, FM + "\n# Lesson\n\nThe word is qzbump%06d here.\n" % k[0]); time.sleep(0.003)


th = threading.Thread(target=bumper); th.start()
res = {}
for c in ("check", "doctor", "up", "rebuild", "check", "doctor", "up", "rebuild", "check", "doctor", "up", "rebuild"):
    rc, out = tool([c], root, pgd, sock)
    key = "%s rc %d%s%s%s" % (c, rc, " GREEN" if "GREEN" in out else "", " OK" if out.startswith("OK ") else "", " done" if "rebuild: done" in out else "")
    res[key] = res.get(key, 0) + 1
stop.set(); th.join()
P("  outcomes over 3 rounds (%d replaces): %s" % (k[0], res))
rc, out = tool(["up"], root, pgd, sock); P("  control, tree still again: up rc %d: %s" % (rc, first(out)[:120] if rc else [l for l in out.split("\n") if l.startswith("check:")][-1][:120]))
rcs, so = tool(["stop"], root, pgd, sock)
guard_disk("end")
P("postmasters with -D under my scratch: %d ; all on this Mac: %d" % (len([x for x in postmasters() if work in x[1]]), len(postmasters())))
P("finished %s" % time.strftime("%Y-%m-%d %H:%M:%S %Z"))

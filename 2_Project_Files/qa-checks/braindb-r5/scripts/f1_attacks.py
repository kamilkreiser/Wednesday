#!/usr/bin/env python3
"""f1_attacks.py <work dir> <socket dir> - POINT 1 (F1, the torn read), exact interleavings through the tool's own
test-only pause points. In every case the invariant on disk is: at EVERY instant, text OTHER implies the row is `tuesday`.
State A = (text qzmapOWNER, row all), state B = (text qzmapOTHER, row tuesday). A->B: row first, then text. B->A: text first, then row.
Nothing here grows: every write replaces or rewrites a file of a few hundred bytes."""
import os, sys, time, mmap, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

work, sock = sys.argv[1], sys.argv[2]
P = lambda s: print(s, flush=True)
Z = "2027-01-02_q-flip.md"
TXT = lambda t: FM + "\n# Flip\n\nThe word is %s here.\n" % t
OWN, OTH = "qzmapOWNER", "qzmapOTHER"
NFILL = 40


def les(root, name, tok):
    w(root, L + name, FM + "\n# Lesson\n\nThe word is %s here.\n" % tok)


class Tree:
    def __init__(self, name, state):
        self.root = os.path.join(work, name); self.pgd = os.path.join(work, name + "-pg")
        self.rows = base_tree(self.root)
        for i in range(NFILL):
            n = "2027-06-%02d_q-fill-%03d.md" % (i % 28 + 1, i); les(self.root, n, "qzfill%03d" % i); self.rows.append(row(n))
        self.z = os.path.join(self.root, L + Z); self.i = os.path.join(self.root, L + "_rules_index.tsv")
        self.fill0 = os.path.join(self.root, L + "2027-06-01_q-fill-000.md")
        self.set(state)

    def idx(self, seats):
        return "# header\n" + "\n".join(self.rows + [row(Z, seats, rule="When testing: qzfliprule%s do it." % seats)]) + "\n"

    def set(self, state):
        if state == "A":
            put(self.z, TXT(OWN)); put(self.i, self.idx("all"))
        else:
            put(self.i, self.idx("tuesday")); put(self.z, TXT(OTH))

    def to_A_replace(self):
        put(self.z, TXT(OWN)); put(self.i, self.idx("all"))

    def to_B_replace(self):
        put(self.i, self.idx("tuesday")); put(self.z, TXT(OTH))

    def run(self, args, actions, extra=None):
        return tool_holds(args, self.root, self.pgd, sock, actions, extra)

    def plain(self, args):
        return tool(args, self.root, self.pgd, sock)

    def counts(self):
        d, err = dump(sock)
        if d is None:
            return "NO DUMP (%s)" % err.strip()[:80]
        return "OTHER text %d, OWNER text %d, rule line for `all` %d, control %d" % (d.count(OTH), d.count(OWN), d.count("qzfliprulall") + d.count("qzfliprueall") + d.count("qzflipruleall"), d.count("qzcontrol"))

    def stop(self):
        rc, out = self.plain(["stop"]); return "stop rc %d: %s" % (rc, last(out))


def report(tag, t, rc, out, reached, want_other):
    d, err = dump(sock)
    n_other = d.count(OTH) if d else -1
    P("  %s: rebuild rc %d; pause points reached %s" % (tag, rc, reached))
    P("     retries said: %s" % ([l[9:140] for l in out.split("\n") if "the tree changed while it was read" in l] or "none"))
    P("     last line: %s" % last(out)[:300])
    P("     in the index: %s" % t.counts())
    P("     >>> OTHER text indexed: %s (expected by me before the run: %s)" % ("YES, %d time(s)" % n_other if n_other > 0 else "no", want_other))
    return n_other


P("f1_attacks.py ; %s ; %s" % (time.strftime("%Y-%m-%d %H:%M:%S %Z"), os.popen("uptime").read().strip()))
guard_disk("start")

# ---------------------------------------------------------------- C0 control: the third checker's F1, exact
P("== C0 (control, the fix at work). The lesson is read in state B; the tree then goes to A by ATOMIC REPLACE; then the index is read.")
t = Tree("c0", "B")
rc, out, reached = t.run(["rebuild"], [("1-" + Z, t.to_A_replace)])
report("C0", t, rc, out, reached, "no")
P("     " + t.stop())

# ---------------------------------------------------------------- M1 the mapped write
P("== M1. The same instant, but the writer changes the lesson's text THROUGH A SHARED MEMORY MAP (no msync), then replaces the index.")
P("   (fsprobe.txt P2: on this file system a mapped write is seen by every reader at once and moves none of the five numbers until msync.)")
t = Tree("m1", "B")
fd = os.open(t.z, os.O_RDWR); mm = mmap.mmap(fd, 0, mmap.MAP_SHARED, mmap.PROT_READ | mmap.PROT_WRITE)
assert len(TXT(OWN)) == len(TXT(OTH)) == len(mm)
st_before = os.stat(t.z)


def m1_to_A():
    mm[:] = TXT(OWN).encode()                 # text first (B -> A): now the text on disk is OWNER
    put(t.i, t.idx("all"))                    # then the row


rc, out, reached = t.run(["rebuild"], [("1-" + Z, m1_to_A)])
st_after = os.stat(t.z)
n = report("M1", t, rc, out, reached, "YES")
open(os.path.join(work, "m1.rebuild.out"), "w").write(out)
P("     the lesson file's five numbers before the rebuild and after it are equal: %s ; a plain read of the file now gives: %r" % (
    (st_before.st_dev, st_before.st_ino, st_before.st_size, st_before.st_mtime_ns, st_before.st_ctime_ns) ==
    (st_after.st_dev, st_after.st_ino, st_after.st_size, st_after.st_mtime_ns, st_after.st_ctime_ns), open(t.z).read().split("\n")[-2]))
P("     is the lesson named as left out in the rebuild report: %s" % (Z in left_out_from_report(out)))
rc, o = t.plain(["search", OTH]); P("     search %s -> rc %d: %s" % (OTH, rc, " | ".join(l.strip()[:150] for l in o.strip().split("\n")[:4])))
rc, o = t.plain(["check"]); P("     check afterwards (writer idle, state A on disk) rc %d: %s" % (rc, first(o)))
rc, o = tool(["doctor"], t.root, t.pgd, sock); P("     doctor rc %d: %s" % (rc, first(o)[:200]))
mm.close(); os.close(fd)
P("     " + t.stop())

# ---------------------------------------------------------------- M1c control for M1: the same moment with a plain write()
P("== M1c (control for M1). The same moment, the same bytes, written IN PLACE with write() instead of through the map.")
t = Tree("m1c", "B")


def m1c_to_A():
    with open(t.z, "r+b") as f:
        f.write(TXT(OWN).encode())
    put(t.i, t.idx("all"))


rc, out, reached = t.run(["rebuild"], [("1-" + Z, m1c_to_A)])
report("M1c", t, rc, out, reached, "no")
P("     " + t.stop())

# ---------------------------------------------------------------- M2 in place, modification time put back
P("== M2. In place with write(), then the modification time is put back with utime (the seat's F1.5, re-derived).")
t = Tree("m2", "B")


def m2_to_A():
    s = os.stat(t.z)
    with open(t.z, "r+b") as f:
        f.write(TXT(OWN).encode())
    os.utime(t.z, ns=(s.st_atime_ns, s.st_mtime_ns))
    put(t.i, t.idx("all"))


rc, out, reached = t.run(["rebuild"], [("1-" + Z, m2_to_A)])
report("M2", t, rc, out, reached, "no")
P("     " + t.stop())

# ---------------------------------------------------------------- S1 the folder swap
P("== S1. The lesson's FOLDER is swapped. Two whole folders, each consistent and never edited:")
P("   X = (text OTHER, row tuesday), Y = (text OWNER, row all). After the lesson is read from X the two change places in ONE step")
P("   (renamex_np RENAME_SWAP, no symlink). The allow line for the rules index then opens the folder by name again.")
t = Tree("s1", "B")
alt = os.path.join(t.root, "0_Brain", "learnings_other")
shutil.copytree(os.path.join(t.root, "0_Brain", "learnings"), alt)
put(os.path.join(alt, Z), TXT(OWN)); put(os.path.join(alt, "_rules_index.tsv"), t.idx("all"))
rc, out, reached = t.run(["rebuild"], [("1-" + Z, lambda: swap_names(os.path.join(t.root, "0_Brain", "learnings"), alt))])
n = report("S1", t, rc, out, reached, "YES")
open(os.path.join(work, "s1.rebuild.out"), "w").write(out)
P("     is the lesson named as left out: %s" % (Z in left_out_from_report(out)))
rc, o = t.plain(["check"]); P("     check afterwards rc %d: %s" % (rc, first(o)))
P("     " + t.stop())

# ---------------------------------------------------------------- V1 between the two validation steps
P("== V1. The tree is in A throughout the read; BETWEEN the two validation steps (index hashed again, lessons not yet stat-ed) it goes to B.")
t = Tree("v1", "A")
rc, out, reached = t.run(["rebuild"], [("1-MIDVALIDATE", t.to_B_replace)])
report("V1", t, rc, out, reached, "no")
P("     named as left out: %s" % (left_out_from_report(out).get(Z),))
P("     " + t.stop())

# ---------------------------------------------------------------- V2 A, B, A across the validation with replaces
P("== V2. A,B,A with atomic replaces: lesson read in B; A while the index is read and hashed again; back to B between the two validation steps.")
t = Tree("v2", "B")
rc, out, reached = t.run(["rebuild"], [("1-" + Z, t.to_A_replace), ("1-MIDVALIDATE", t.to_B_replace)])
report("V2", t, rc, out, reached, "no")
P("     " + t.stop())

# ---------------------------------------------------------------- T3 only the third try is attacked
P("== T3. Tries 1 and 2 are made to fail by replacing a FILLER lesson (new text) at their validation; the tear (C0's) happens only in try 3.")
t = Tree("t3", "A")
rc, out = t.plain(["rebuild"]); P("  baseline rebuild in state A rc %d: %s" % (rc, last(out)[:120]))
base, _ = dump(sock)
t.to_B_replace()
bump = lambda k: (lambda: put(t.fill0, FM + "\n# Lesson\n\nThe word is qzfillbump%d here.\n" % k))
rc, out, reached = t.run(["rebuild"], [("1-VALIDATE", bump(1)), ("2-VALIDATE", bump(2)), ("3-" + Z, t.to_A_replace)])
P("  T3: rebuild rc %d (want 5); reached %s" % (rc, reached))
P("     stderr lines: %s" % [l[9:120] for l in out.split("\n") if "the tree changed" in l])
P("     last line: %s" % last(out)[:260])
after, _ = dump(sock)
P("     index byte-identical to the baseline after the refusal: %s (baseline %d bytes; control: baseline holds OWNER %d, bump %d)" % (after == base, len(base), base.count(OWN), base.count("qzfillbump")))
rc, o = t.plain(["check"]); P("     check after the refused rebuild rc %d: %s" % (rc, first(o, 2)))
rc, o = tool(["doctor"], t.root, t.pgd, sock); P("     doctor rc %d: %s" % (rc, first(o)[:260]))
P("  T3b: the same three pause points, but try 3 is left alone (the tree is still): the rebuild must succeed on try 3")
rc, out, reached = t.run(["rebuild"], [("1-VALIDATE", bump(3)), ("2-VALIDATE", bump(4))])
P("     rebuild rc %d (want 0); last line: %s" % (rc, last(out)[:120])); P("     in the index: %s ; bump4 %d (want >0), bump3 %d (want 0)" % (t.counts(), dump(sock)[0].count("qzfillbump4"), dump(sock)[0].count("qzfillbump3")))
P("  T3c: check and doctor while all three tries move (a filler replaced at each validation)")
rc, out, reached = t.run(["check"], [("1-VALIDATE", bump(5)), ("2-VALIDATE", bump(6)), ("3-VALIDATE", bump(7))])
P("     check rc %d (want 5): %s" % (rc, last(out)[:200])); P("     says GREEN anywhere: %s" % ("GREEN" in out))
rc, out, reached = t.run(["doctor"], [("1-VALIDATE", bump(8)), ("2-VALIDATE", bump(9)), ("3-VALIDATE", bump(10))])
P("     doctor rc %d (want 1): %s" % (rc, first(out)[:260]))
rc, out, reached = t.run(["up"], [("1-VALIDATE", bump(11)), ("2-VALIDATE", bump(12)), ("3-VALIDATE", bump(13))])
P("     up rc %d (want 5): %s" % (rc, last(out)[:200]))
P("     " + t.stop())
guard_disk("end")
P("postmasters with -D under my scratch: %d (all on this Mac: %s)" % (len([x for x in postmasters() if x[1].startswith(work)]), [(p, d[-40:]) for p, d in postmasters()]))

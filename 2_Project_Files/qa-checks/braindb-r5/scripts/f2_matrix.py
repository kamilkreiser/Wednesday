#!/usr/bin/env python3
"""f2_matrix.py <work dir> <socket dir> - POINT 2 (F2): every kind of gap x every kind of input, server running and stopped.
For each cell: apply ONE gap to a clean, GREEN tree, then ask check, doctor, up, rebuild, check, doctor, and doctor with the
server stopped. A cell is a HOLE when any of them says GREEN / OK / exit 0 / `rebuild: done` while the gap is there.
After each cell the gap is undone and the tree must read GREEN again (the control that the instrument can see GREEN).
Nothing grows: the largest file written is one 90,000-character row."""
import os, sys, time, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

work, sock = sys.argv[1], sys.argv[2]
only = sys.argv[3].split(",") if len(sys.argv) > 3 else None
root, pgd = os.path.join(work, "tree"), os.path.join(work, "pg")
P = lambda s: print(s, flush=True)
T = lambda a: tool(a, root, pgd, sock)

rows = base_tree(root)
w(root, L + "_rules_index.tsv", "# h\n" + "\n".join(rows) + "\n")
w(root, L + "_ledger_archive.md", "# Archive\n\n| Date | What |\n|---|---|\n| 2026-12-01 | **qzarchive thing** Rule: keep it. | x |\n")
w(root, "0_Brain/daily/2027-01-20.md", "# d\n\n## Sessions\n- 06:19 the word is qzdaily here.\n")
w(root, "0_Brain/identity/persona.md", "# persona\n\nqzidentity\n")
w(root, "0_Brain/people/kam.md", "# kam\n\nqzpeople\n")
w(root, "1_Project_Definition/Architecture/arch.md", "# arch\n\nqzarchitecture\n")
LONG = "word " * 18000          # 90,000 characters: over the 80,000 row limit
LONGRULE = "rule " * 5000       # 25,000 characters: over the 20,000 rule-line limit

FILES = [  # (label, kind, rel path, text that adds an over-long row to it or None)
    ("rules(root)", "CLAUDE.md", lambda s: s + "\n1. **Long.** " + LONG + "\n"),
    ("rules(brain)", "0_Brain/CLAUDE.md", lambda s: s + "\n## Long\n\n" + LONG + "\n"),
    ("lesson", L + "2027-01-01_q-control.md", lambda s: s + "\n## Long\n\n" + LONG + "\n"),
    ("rules_index", L + "_rules_index.tsv", lambda s: s.replace("When testing: qzcontrolrule do it.", "When testing: " + LONGRULE + "do it.")),
    ("ledger", L + "_ledger.md", lambda s: s + "| 2027-01-02 | **long** " + LONG + " | x |\n"),
    ("ledger archive", L + "_ledger_archive.md", lambda s: s + "| 2026-12-02 | **long** " + LONG + " | x |\n"),
    ("daily", "0_Brain/daily/2027-01-20.md", lambda s: s + "- 07:00 " + LONG + "\n"),
    ("skill", "0_Brain/skills/ritual.md", lambda s: s + "\n## Long\n\n" + LONG + "\n"),
    ("identity", "0_Brain/identity/persona.md", lambda s: s + "\n## Long\n\n" + LONG + "\n"),
    ("people", "0_Brain/people/kam.md", lambda s: s + "\n## Long\n\n" + LONG + "\n"),
    ("architecture", "1_Project_Definition/Architecture/arch.md", lambda s: s + "\n## Long\n\n" + LONG + "\n"),
]
FOLDERS = [("learnings", "0_Brain/learnings"), ("daily", "0_Brain/daily"), ("skills", "0_Brain/skills"), ("identity", "0_Brain/identity"),
           ("people", "0_Brain/people"), ("Architecture", "1_Project_Definition/Architecture")]
PARENTS = [("0_Brain (parent of six folders)", "0_Brain"), ("1_Project_Definition (parent of Architecture)", "1_Project_Definition")]
aside = os.path.join(work, "aside"); os.makedirs(aside, exist_ok=True)


def file_gaps(rel, cut):
    p = os.path.join(root, rel); keep = os.path.join(aside, "kept-file")
    def g_000():
        os.chmod(p, 0); return lambda: os.chmod(p, 0o644)
    def g_symlink():
        os.rename(p, p + ".real"); os.symlink(os.path.basename(p) + ".real", p)
        return lambda: (os.unlink(p), os.rename(p + ".real", p))
    def g_hardlink():
        os.link(p, p + ".hl"); return lambda: os.unlink(p + ".hl")
    def g_dir():
        os.rename(p, keep); os.mkdir(p); return lambda: (os.rmdir(p), os.rename(keep, p))
    def g_fifo():
        os.rename(p, keep); os.mkfifo(p); return lambda: (os.unlink(p), os.rename(keep, p))
    def g_cut():
        s = open(p, encoding="utf-8").read(); shutil.copy2(p, keep)
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write(cut(s))
        return lambda: os.replace(keep, p)
    return [("unreadable file (mode 000)", g_000), ("symlink", g_symlink), ("hard link", g_hardlink), ("a directory of that name", g_dir),
            ("FIFO", g_fifo), ("a row over the size limit (cut)", g_cut)]


def folder_gaps(rel):
    p = os.path.join(root, rel); keep = os.path.join(aside, "kept-dir")
    def g_000():
        os.chmod(p, 0); return lambda: os.chmod(p, 0o755)
    def g_symlink():
        os.rename(p, keep); os.symlink(keep, p); return lambda: (os.unlink(p), os.rename(keep, p))
    def g_dangling():
        os.rename(p, keep); os.symlink(os.path.join(aside, "no-such-folder"), p); return lambda: (os.unlink(p), os.rename(keep, p))
    def g_file():
        os.rename(p, keep); open(p, "w").write("not a folder\n"); return lambda: (os.unlink(p), os.rename(keep, p))
    def g_noexec():
        os.chmod(p, 0o600); return lambda: os.chmod(p, 0o755)
    return [("unreadable folder (mode 000)", g_000), ("folder readable but not searchable (mode 600)", g_noexec), ("folder is a symlink to the real folder", g_symlink),
            ("folder replaced by a dangling symlink", g_dangling), ("folder replaced by a plain file", g_file)]


def parent_gaps(rel):
    p = os.path.join(root, rel)
    def g_000():
        os.chmod(p, 0); return lambda: os.chmod(p, 0o755)
    def g_noexec():
        os.chmod(p, 0o600); return lambda: os.chmod(p, 0o755)
    return [("PARENT folder unreadable (mode 000)", g_000), ("PARENT folder not searchable (mode 600)", g_noexec)]


def word(out):
    for l in out.split("\n"):
        if l.startswith("check: "):
            return l.split()[1].rstrip(",")
        if l.startswith(("OK ", "WARN ")):
            return l.split()[0]
        if "REFUSED" in l:
            return "REFUSED"
    return "?"


def reb_word(out):
    l = last(out)
    return "done" if l.startswith("rebuild: done") else "DONE WITH FAULTS" if l.startswith("rebuild: DONE WITH FAULTS") else "REFUSED" if "REFUSED" in out else "FAILED" if "REBUILD FAILED" in l else "?"


def gapnums(out):
    m = re.search(r"(\d+) other file\(s\) matched the allow-list and are NOT indexed \(unreadable (\d+), not a plain file (\d+), cut ([^)]*)\), and (\d+) lesson", out)
    return "N%s(U%s L%s C%s) K%s" % (m.group(1), m.group(2), m.group(3), m.group(4)[:9], m.group(5)) if m else "no count line"


holes, cells, stopped_ok = [], 0, []


def cell(label, gapname, apply):
    global cells
    cells += 1
    undo = apply()
    try:
        r = []
        rc, o = T(["check"]); r.append(("check", rc, word(o), gapnums(o))); bad = [(rc == 0 or "GREEN" in o) and "check says GREEN / rc 0 BEFORE any rebuild"]
        rc, o = T(["doctor"]); r.append(("doctor", rc, word(o), "")); bad.append((rc == 0 or o.startswith("OK ")) and "doctor OK before rebuild")
        rc, o = T(["up"]); r.append(("up", rc, word("\n".join(l for l in o.split("\n") if l.startswith("check:"))[-400:]) if "check:" in o else word(o), "")); bad.append(rc == 0 and "up exits 0")
        rc, o = T(["rebuild"]); rw = reb_word(o); r.append(("rebuild", rc, rw, gapnums(last(o)))); bad.append(rw == "done" and "rebuild's last line says done")
        reb_out = o
        rc, o = T(["check"]); r.append(("check", rc, word(o), gapnums(o))); bad.append((rc == 0 or "GREEN" in o) and "check says GREEN after the rebuild")
        chk_out = o
        rc, o = T(["doctor"]); r.append(("doctor", rc, word(o), "")); bad.append((rc == 0 or o.startswith("OK ")) and "doctor says OK after the rebuild")
        doc_out = o
        T(["stop"])
        rc, o = tool(["doctor"], root, pgd, sock); r.append(("doctor, server STOPPED", rc, word(o), ""))
        st_ok = rc == 0 or o.startswith("OK ")
        doc_stopped = o
        bad = [b for b in bad if b]
        line = "; ".join("%s rc %s %s%s" % (c, rc_, w_, (" [" + g + "]") if g else "") for c, rc_, w_, g in r)
        if bad:
            holes.append((label, gapname, bad))
            P("  HOLE  %-16s | %-48s | %s" % (label, gapname, line))
            P("        >> %s" % "; ".join(bad))
            P("        rebuild last line: %s" % last(reb_out)[:300])
            P("        check line 1     : %s" % first(chk_out)[:300])
            P("        doctor           : %s" % first(doc_out)[:300])
        else:
            P("  held  %-16s | %-48s | %s" % (label, gapname, line))
        if st_ok:
            stopped_ok.append((label, gapname, first(doc_stopped)[:300]))
            P("        (server stopped) doctor says: %s" % first(doc_stopped)[:300])
    finally:
        undo()
    rc, o = T(["rebuild"]); rc2, o2 = T(["check"])
    if rc2 != 0 or "check: GREEN" not in o2:
        P("        !! CONTROL BROKEN: after undoing the gap check is not GREEN (rc %d): %s" % (rc2, first(o2)[:200]))


P("f2_matrix.py ; %s ; %s" % (time.strftime("%Y-%m-%d %H:%M:%S %Z"), os.popen("uptime").read().strip()))
guard_disk("start")
rc, o = T(["rebuild"]); P("clean tree: rebuild rc %d: %s" % (rc, last(o)[:200]))
rc, o = T(["check"]); P("clean tree: check rc %d: %s" % (rc, first(o)[:200]))
rc, o = T(["doctor"]); P("clean tree: doctor rc %d: %s" % (rc, first(o)[:200]))
P("")
P("== A. one FILE, six kinds of gap, eleven kinds of input (66 cells)")
for label, rel, cut in FILES:
    for gapname, g in file_gaps(rel, cut):
        if only and "A" not in only: continue
        cell(label, gapname, g)
guard_disk("after A")
P("== B. one FOLDER, five kinds of gap, six folders (30 cells)")
for label, rel in FOLDERS:
    for gapname, g in folder_gaps(rel):
        if only and "B" not in only: continue
        cell(label + "/", gapname, g)
P("== C. the folder ABOVE (4 cells)")
for label, rel in PARENTS:
    for gapname, g in parent_gaps(rel):
        if only and "C" not in only: continue
        cell(label, gapname, g)
guard_disk("after B, C")
P("")
P("SUMMARY: %d cells; HOLES (a GREEN, an OK, an exit 0 or a `done` over the gap, server running): %d" % (cells, len(holes)))
for h in holes:
    P("   HOLE: %s | %s | %s" % h)
P("server STOPPED, doctor said OK over the gap in %d cell(s):" % len(stopped_ok))
for h in stopped_ok:
    P("   %s | %s | %s" % h)
rc, o = T(["stop"]); P("stop rc %d ; postmasters with -D under my work dir: %d" % (rc, len([x for x in postmasters() if work in x[1]])))
P("finished %s" % time.strftime("%Y-%m-%d %H:%M:%S %Z"))

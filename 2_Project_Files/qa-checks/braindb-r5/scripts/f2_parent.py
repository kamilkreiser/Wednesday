#!/usr/bin/env python3
"""f2_parent.py <work dir> <socket dir> - the exact reproduction of the hole f2_matrix.py found: a folder the tool cannot
examine (the folder above it is unreadable) or that is not a folder (a dangling symlink) is skipped SILENTLY.
Run on round 5b's code and, for comparison, on round 4b's (R4B_TOOL)."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *
work, sock = sys.argv[1], sys.argv[2]
P = lambda s: print(s, flush=True)
P("f2_parent.py ; %s ; %s" % (time.strftime("%Y-%m-%d %H:%M:%S %Z"), os.popen("uptime").read().strip()))


def mk(name):
    root = work + "/" + name; rows = base_tree(root); w(root, L + "_rules_index.tsv", "# h\n" + "\n".join(rows) + "\n")
    w(root, "0_Brain/daily/2027-01-20.md", "# d\n\n## Sessions\n- 06:19 the word is qzdaily here.\n")
    for i in range(3):
        w(root, "1_Project_Definition/Architecture/arch%d.md" % i, "# arch %d\n\nThe word is qzarchitecture%d here.\n" % (i, i))
    return root


def say(label, root, pgd, tp, cmds):
    for c in cmds:
        rc, o = tool(c, root, pgd, sock, toolpath=tp)
        if c[0] == "rebuild": line = last(o)
        elif c[0] == "up": line = ([l for l in o.split("\n") if l.startswith("check:")] or [last(o)])[-1]
        elif c[0] == "search": line = " / ".join(l.strip() for l in o.strip().split("\n")[-2:])
        else: line = first(o)
        P("  [%s] %-8s rc %d : %s" % (label, " ".join(c)[:8], rc, line[:300]))
        if c[0] == "check":
            for l in o.split("\n")[1:5]:
                if "gone from disk" in l or "NOT indexed" in l: P("             %s" % l.strip()[:150])


for label, tp in (("5b", TOOL), ("4b", os.environ.get("R4B_TOOL"))):
    if not tp: continue
    P("== P1 [round %s]. three architecture files indexed; then the folder ABOVE them, 1_Project_Definition, loses its permissions (mode 000)" % label)
    root = mk("p1-" + label); pgd = work + "/pg1-" + label
    say(label, root, pgd, tp, (["rebuild"], ["check"]))
    os.chmod(root + "/1_Project_Definition", 0)
    P("  -- chmod 000 1_Project_Definition ; the three files are still on disk and still match `allow architecture 1_Project_Definition/Architecture/*.md`")
    say(label, root, pgd, tp, (["check"], ["doctor"], ["up"], ["check"], ["doctor"], ["rebuild"], ["search", "qzarchitecture1"]))
    tool(["stop"], root, pgd, sock, toolpath=tp)
    say(label + ", server stopped", root, pgd, tp, (["doctor"],))
    P("== P2 [round %s]. the same tree in a cluster that never held them (no RED at any point)" % label)
    pgd2 = work + "/pg2-" + label
    say(label, root, pgd2, tp, (["rebuild"], ["check"], ["doctor"], ["up"]))
    tool(["stop"], root, pgd2, sock, toolpath=tp)
    os.chmod(root + "/1_Project_Definition", 0o755)
    P("== P3 [round %s]. the seat's own DAILY folder is a symlink: first to a real folder (target there), then the target is gone (as when a drive is not mounted)" % label)
    root = mk("p3-" + label); pgd = work + "/pg3-" + label; tgt = work + "/elsewhere-" + label
    os.rename(root + "/0_Brain/daily", tgt); os.symlink(tgt, root + "/0_Brain/daily")
    say(label + ", target present", root, pgd, tp, (["rebuild"], ["check"], ["doctor"]))
    os.rename(tgt, tgt + ".unmounted")
    say(label + ", target GONE", root, pgd, tp, (["rebuild"], ["check"], ["doctor"], ["up"], ["search", "qzdaily"]))
    tool(["stop"], root, pgd, sock, toolpath=tp)
P("postmasters with -D under my work dir: %d" % len([x for x in postmasters() if work in x[1]]))

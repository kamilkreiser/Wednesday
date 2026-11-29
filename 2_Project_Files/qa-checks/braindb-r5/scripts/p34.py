#!/usr/bin/env python3
"""p34.py <work dir> <socket dir> - POINT 3 (F4: init/start/stop and the scope) and POINT 4 (K18 / F3 fails loud).
The third checker's DB12 and M2 sequences are re-made here (their text adapted to my paths), then my own."""
import os, sys, time, shutil, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *
work, sock = sys.argv[1], sys.argv[2]
P = lambda s: print(s, flush=True)
lane = os.path.dirname(TOOL); pf = os.path.dirname(lane)
mine = lambda: [x for x in postmasters() if work in x[1]]
P("p34.py ; %s ; %s" % (time.strftime("%Y-%m-%d %H:%M:%S %Z"), os.popen("uptime").read().strip()))
root = work + "/tree"; rows = base_tree(root); w(root, L + "_rules_index.tsv", "# h\n" + "\n".join(rows) + "\n")
good = open(lane + "/scope/wednesday.scope").read()


def seq(label, cmds, pgd, **kw):
    for c in cmds:
        rc, o = tool(c, root, pgd, sock, **kw)
        P("  %-22s %-8s rc %d ; cluster dir: %-5s ; lock file: %-5s ; my postmasters: %d ; %s" % (label, c[0], rc, os.path.exists(pgd), os.path.exists(pgd + ".lock"), len(mine()), last(o)[:140]))


ALL = (["status"], ["doctor"], ["check"], ["rebuild"], ["search", "x"], ["at", "drive"], ["up"], ["init"], ["start"], ["stop"])
P("== 3a. (M2) a tree named TUESDAY with NO scope file")
t = work + "/sim/TUESDAY/2_Project_Files"; os.makedirs(t + "/fleet/cockpit"); os.makedirs(t + "/tools")
shutil.copytree(lane, t + "/brain-db", ignore=shutil.ignore_patterns("evidence", "__pycache__"))
shutil.copy(pf + "/fleet/cockpit/seat_resolve.sh", t + "/fleet/cockpit/"); shutil.copy(pf + "/tools/seat_note.sh", t + "/tools/")
seq("no scope file", ALL, work + "/pg-tue", toolpath=t + "/brain-db/braindb.sh")
P("== 3b. (DB12 and more) a scope file that EXISTS and is refused, eight ways")
bads = {"seat tuesday": good.replace("seat wednesday", "seat tuesday"),
        "deny_clients line": good + "\ndeny_clients datasec\n",
        "allow another ledger": good + "\nallow ledger 0_Brain/learnings/_ledger_friday.md\n",
        "allow 4_Credentials": good + "\nallow skill 4_Credentials/*.md\n",
        "no allow lines": "seat wednesday\nown_clients secuura\n",
        "empty file": "",
        "unknown directive": good + "\nfrobnicate yes\n",
        "own client 'x'": good.replace("own_clients secuura", "own_clients x secuura")}
n = 0
for what, text in bads.items():
    n += 1; sc = work + "/bad%d.scope" % n; open(sc, "w").write(text)
    seq(what, ALL, work + "/c12-%d" % n, scope=sc)
os.makedirs(work + "/dir.scope"); seq("scope is a directory", ALL, work + "/c12-dir", scope=work + "/dir.scope")
open(work + "/bin.scope", "wb").write(good.encode() + b"\n# \xff\xfe\n"); seq("scope not UTF-8", (["init"], ["start"], ["up"], ["stop"]), work + "/c12-bin", scope=work + "/bin.scope")
P("  POSITIVE CONTROL (the instrument can see a directory, a lock file and a process): the same sequence under the GOOD scope")
seq("good scope", (["init"], ["start"], ["status"]), work + "/c-good")
P("== 3c. a RUNNING server (the one just started) must always be stoppable")
pgd = work + "/c-good"; sc = work + "/bad1.scope"
rc, o = tool(["start"], root, pgd, sock, scope=sc); P("  start under a refused scope while it already runs: rc %d ; %s ; my postmasters %d" % (rc, last(o)[:120], len(mine())))
rc, o = tool(["stop"], root, pgd, sock, scope=sc); P("  STOP under a REFUSED scope (seat tuesday): rc %d ; %s ; my postmasters %d (want 0)" % (rc, last(o)[:120], len(mine())))
rc, o = tool(["start"], root, pgd, sock, scope=sc); P("  start under the refused scope, cluster EXISTS and is stopped: rc %d ; %s ; my postmasters %d (want 0)" % (rc, last(o)[:120], len(mine())))
rc, o = tool(["start"], root, pgd, sock); P("  start again under the good scope: rc %d ; my postmasters %d (want 1)" % (rc, len(mine())))
rc, o = tool(["stop"], root, pgd, sock, scope=work + "/no-such.scope"); P("  STOP under a MISSING scope file: rc %d ; %s ; my postmasters %d (want 0)" % (rc, last(o)[:120], len(mine())))
rc, o = tool(["start"], root, pgd, sock); P("  start again: rc %d ; my postmasters %d" % (rc, len(mine())))
rc, o = tool(["stop"], root, pgd, sock, scope=work + "/dir.scope"); P("  STOP when the scope path is a directory: rc %d ; %s ; my postmasters %d (want 0)" % (rc, last(o)[:120], len(mine())))
rc, o = tool(["start"], root, pgd, sock); P("  start again: rc %d ; my postmasters %d" % (rc, len(mine())))
rc, o = tool(["stop"], root, pgd, sock, extra={"WED_AGENT": "tuesday"}); P("  STOP with WED_AGENT=tuesday in the caller's shell (the seat is refused, not the scope): rc %d ; %s ; my postmasters %d" % (rc, last(o)[:200], len(mine())))
rc, o = tool(["stop"], root, pgd, sock); P("  stop, plain: rc %d ; %s ; my postmasters %d (want 0)" % (rc, last(o)[:100], len(mine())))
P("== 3d. `stop` where no cluster exists takes no lock (the seat's own addition); and where one exists it does")
rc, o = tool(["stop"], root, work + "/never", sock); P("  no cluster: rc %d ; %s ; lock file created: %s" % (rc, last(o)[:110], os.path.exists(work + "/never.lock")))
os.rename(work + "/c-good.lock", work + "/c-good.lock.moved")
rc, o = tool(["stop"], root, pgd, sock); P("  control, cluster exists and is stopped: rc %d ; %s ; lock file created again: %s" % (rc, last(o)[:110], os.path.exists(work + "/c-good.lock")))
P("== 3e. the data directory is MOVED while its server runs; then `stop` and `status` (round 5b's code, then round 4b's code)")
for label, tp in (("round 5b", TOOL), ("round 4b", os.environ.get("R4B_TOOL"))):
    if not tp:
        continue
    pg = work + "/mv-" + label.replace(" ", ""); 
    rc, o = tool(["init"], root, pg, sock, toolpath=tp); rc, o = tool(["start"], root, pg, sock, toolpath=tp)
    P("  [%s] started: rc %d ; my postmasters %d" % (label, rc, len(mine())))
    os.rename(pg, pg + ".moved")
    rc, o = tool(["stop"], root, pg, sock, toolpath=tp); P("  [%s] stop after the move: rc %d ; says: %s ; my postmasters STILL RUNNING: %d" % (label, rc, last(o)[:120], len(mine())))
    rc, o = tool(["status"], root, pg, sock, toolpath=tp); P("  [%s] status: rc %d ; %s" % (label, rc, [l for l in o.split("\n") if l.startswith("server")]))
    os.rename(pg + ".moved", pg)
    rc, o = tool(["stop"], root, pg, sock, toolpath=tp); P("  [%s] moved back, stop: rc %d ; %s ; my postmasters %d (want 0)" % (label, rc, last(o)[:80], len(mine())))

P("== 4. K18 / F3: two lesson files whose names are equal once format characters are removed")
import re as _re
strip = lambda d: "\n".join(l for l in (d or "").split("\n") if "built_at" not in l and not _re.match(r"^.(un)?restrict ", l))
root4 = work + "/k18"; rows = base_tree(root4); X = "2027-05-01_q-dup.md"; XZ = "2027-05-01_q-dup​.md"; pg4 = work + "/pg-k18"
w(root4, L + X, FM + "\n# dup\n\nThe word is qzk18own here.\n")
w(root4, L + "_rules_index.tsv", "# h\n" + "\n".join(rows + [row(X, rule="When testing: qzk18rule do it.")]) + "\n")
rc, o = tool(["rebuild"], root4, pg4, sock); P("  one file: rebuild rc %d: %s" % (rc, last(o)[:60]))
d0, _ = dump(sock)
w(root4, L + XZ, FM + "\n# twin\n\nThe word is qzk18twin here.\n")
rc, o = tool(["rebuild"], root4, pg4, sock); d1, _ = dump(sock)
P("  the twin added: rebuild rc %d (want 1) ; LAST line: %s" % (rc, last(o)[:150]))
P("     says 'rebuild: done' or 'DONE WITH FAULTS' anywhere: %s ; psql's own error shown: %s" % ("rebuild: done" in o or "DONE WITH FAULTS" in o, [l[:90] for l in o.split("\n") if "duplicate key" in l][:1]))
P("     index identical to the one before (built_at and pg_dump's restrict lines left out of the comparison): %s ; twin text in it %d ; own text %d (control > 0)" % (strip(d0) == strip(d1), d1.count("qzk18twin"), d1.count("qzk18own")))
for c in (["check"], ["doctor"], ["up"]):
    rc, o = tool(c, root4, pg4, sock); P("     then %-6s rc %d: %s" % (c[0], rc, (first(o) if c[0] != "up" else last(o))[:170]))
rc, o = tool(["search", "qzk18twin"], root4, pg4, sock); P("     search for the twin's word: %s" % last(o)[:60])
P("  on a cluster with NO previous index:")
pg5 = work + "/pg-k18b"; rc, o = tool(["rebuild"], root4, pg5, sock); P("     rebuild rc %d ; last line: %s" % (rc, last(o)[:120]))
rc, o = tool(["check"], root4, pg5, sock); P("     check rc %d: %s" % (rc, first(o)[:120]))
rc, o = tool(["up"], root4, pg5, sock); P("     up rc %d: %s" % (rc, last(o)[:120]))
tool(["stop"], root4, pg5, sock); tool(["stop"], root4, pg4, sock)
P("postmasters with -D under my work dir at the end: %d ; on this Mac: %d" % (len(mine()), len(postmasters())))
P("finished %s" % time.strftime("%Y-%m-%d %H:%M:%S %Z"))
